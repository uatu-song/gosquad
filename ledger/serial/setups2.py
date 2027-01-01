"""Setups, reminders and payoffs of a later book: setups_bN.txt is the only source of concepts 630, 635 and 640 for its beats and rulings.
Joe's own (J, his words in the decisions logs), worded by Claude and approved by Joe (A), and a reader's picks are kept apart."""
import re,json,glob,collections
T={'S':630,'R':635,'P':640}
OUT=['## Read and left out','','- Jericho being Faraz: Joe withdrew it (B-0266).','- The shooter being an Ahdia from another timeline: Joe left it undecided, and the later ruling is Jericho.',
     '- Ruth having to choose between Korede and Leta: a maybe, and it moved to Book 3 with Leta\'s death.','- The scene of Ahdia as a child obsessed with time travel, and Tess brutalizing Webb: later scenes with nothing tied to Book 2 yet.',
     '- Ahdia stopping time to turn Ruth around at moves 25 and 26: Joe called it a direction and not the specifics.','- Kain\'s followers standing in front of him by choice at the end (B-0621, B-0622): Joe dropped it (B-0663).','- Kain\'s orders about Ahdia: an idea with no ruling. (CR-8 is ruled, B-1040, and is out of Book 2, B-1044.)','']
def z(s):
    for a,b in(('’',"'"),('‘',"'"),('“','"'),('”','"'),('\u00a0',' ')):s=s.replace(a,b)
    return re.sub(r'\s+',' ',s.replace('**','')).lower()
def register(f,reg,bad,new):
    for l in open(f):
        if l[0]=='=' and '|' in l:
            k,s,n=l[2:].strip().split('|')
            if k in reg:bad.append('DUP KEY '+k)
            else:reg[k]=dict(shelf=int(s),name=n,old='',al=[]);new.append(k)
def logs():
    """every decisions entry: (ruling ids it covers, text)"""
    out=[]
    for f in ['../DECISIONS_LOG.md']+sorted(glob.glob('../decisions/*.md')):
        for s in re.split(r'\n(?=## )',open(f).read()):
            ids=set(re.findall(r'\b[A-Z]{1,2}-\d{4}\b',s))
            for a,b in re.findall(r'B-(\d+)(?: to |\.\.)B-(\d+)',s):ids|={f'B-{i:04d}' for i in range(int(a),int(b)+1)}
            out.append((ids,z(s)))
    return out
def rulings():
    R={}
    for f in glob.glob('../*.jsonl'):
        for l in open(f):
            if not l.strip():continue
            r=json.loads(l)
            if r.get('source')=='ruling' and r.get('id'):R[r['id']]=r
    return R
def read(f,N,reg,ST,craft,CH,line,stat,bad):
    L=logs();R=rulings();E=collections.OrderedDict();k=None
    for l in open(f):
        l=l.strip()
        if not l or l[0]=='#':continue
        if l[0]=='=':
            k=l[2:].split('|')[0].strip()
            if k not in reg:bad.append('setups: key '+k+' not in register')
            if k in E:bad.append('setups: '+k+' twice')
            E[k]=dict(J=[],A=[],N=[],S=[],R=[],P=[]);continue
        e=E[k];m=re.match(r'([JA])(\??) (\S+) "(.+)"$',l)
        if m:
            i,q=m[3],z(m[4])
            if not any((i=='LOG' or i in ids) and q in s for ids,s in L):bad.append(f'setups {k}: words not in the log of {i}: {m[4]}')
            if i!='LOG' and (R.get(i) or {}).get('superseded_by') and m[1]=='A':bad.append(f'setups {k}: {i} is replaced')
            e[m[1]].append((i,m[4],bool(m[2])));continue
        if l[:2]=='N ':e['N'].append(l[2:]);continue
        m=re.match(r'([SRP])([*?]*) ([^\s@]+)(?:@(\w+))? (.+?)(?: ## (.*))?$',l)
        if not m:bad.append('setups cannot read: '+l);continue
        p=m[3];b=re.match(r'1:(\w+):(\d+)$',p);c=re.match(r'([A-Z]+\d*|\d+):(\S+)$',p)
        if b:src=line(b[1],int(b[2]));kind='page'
        elif c:
            n=craft.bn(c[2])
            if (c[1],n) not in ST:bad.append(f'setups {k}: no beat {p}');continue
            src=ST[c[1],n];kind=stat(c[1],n) or 'RATIFIED';p=(c[1],n)
        else:
            r=R.get(p)
            if not r:bad.append(f'setups {k}: no ruling {p}');continue
            if r.get('superseded_by'):bad.append(f'setups {k}: ruling {p} is replaced by {r["superseded_by"]}')
            src=' '.join(str(r.get(x) or '') for x in('value','note','how','title'));kind='RULED'
        if z(m[5]) not in z(src):bad.append(f'setups {k}: words not at {m[3]}: {m[5]}')
        if '*' in m[2] and not e['J']+e['A']:bad.append(f'setups {k}: a starred place without Joe\'s words')
        e[m[1]].append(dict(p=p,ref=m[3],kind=kind,at=m[4],q=m[5],note=m[6] or '',joe='*' in m[2],maybe='?' in m[2]))
    for k,e in E.items():
        if not e['S'] and not e['P']:bad.append(f'setups {k}: nothing in it')
    return E
def state(e):
    """how far the payoff has got, on what exists today"""
    P=[p for p in e['P'] if not p['maybe']];P=[p for p in P if p['joe']] or P   # where Joe named the payoff, only that one counts
    for kd,s in(('RATIFIED','paid'),('PROVISIONAL','prov'),('PROPOSED','prop')):
        if any(p['kind']==kd for p in P):
            return s
    if any(p['kind']=='RULED' and not p['at'] for p in P):return 'ruled'
    if P:return 'later'
    return 'open'
def page(f,N,E,reg,code,INFO,nrul,DRAFT=False):
    HEAD=[('open','No payoff yet'),('ruled','Payoff ruled, no beat yet'),('later','Pays off in a later book'),('prop','Pays off in a proposed beat'),('prov','Pays off in a provisional beat, expected to change'),('paid','Pays off in a ratified beat')]
    if DRAFT:HEAD=[(a,{'prop':'Pays off in a first-draft beat that was only proposed','prov':'Pays off in a first-draft beat that was only holding a place','paid':'Pays off in a first-draft beat'}.get(a,h)) for a,h in HEAD]
    G=lambda e:'J' if e['J'] else 'A' if e['A'] else 'M'
    def ref(p):
        w={'page':'Book 1 ','RULED':'ruling ','PROVISIONAL':'provisional ','PROPOSED':'proposed ',**({'RATIFIED':'draft ','PROVISIONAL':'draft ','PROPOSED':'draft '} if DRAFT else {})}.get(p['kind'],'')
        if isinstance(p['p'],tuple):
            c,n=p['p'];nm=INFO[c][1];r=f"chapter {c} shot {n}" if c.isdigit() else f'{nm} {n}'
        else:r=p['ref'][2:] if p['kind']=='page' else p['ref']
        return w+r
    def cell(e,x):
        o=[]
        for p in e[x]:
            t=f"**{ref(p)}** \"{p['q']}\""+(f" ({p['note']})" if p['note'] else '')
            if p['at']:t+=f" [{'later books' if p['at']=='later' else 'Book '+p['at']}]"
            if p['maybe']:t+=' [Joe: maybe]'
            if e['J']+e['A'] and not p['joe']:t+=' [reader\'s pick]'
            o.append(t.replace('|','/'))
        return '<br>'.join(o)
    n=lambda g=None,s=None:sum((not g or G(e)==g) and (not s or state(e)==s) for e in E.values())
    t=[f'# Setups and payoffs, Book {N} so far','',f'{len(E)} setups. Joe\'s own: {n("J")}. Worded by Claude and approved by Joe: {n("A")}. A reader\'s picks: {n("M")}. The three kinds are in separate parts of this page.','',*(['The laid-out moves are a FIRST DRAFT: Joe started Book 2 over on 2026-12-30 from the assigning of pieces. Joe\'s words here still stand. The draft shots only show where each one sat, and no payoff in them is settled.',''] if DRAFT else []),
       '| | Joe\'s own | Approved by Joe | Reader\'s picks | All |','|---|---|---|---|---|']
    for s,h in HEAD:
        if n(None,s):t.append(f'| {h} | {n("J",s) or ""} | {n("A",s) or ""} | {n("M",s) or ""} | {n(None,s)} |')
    t+=['','- Joe\'s own means Joe\'s messages either call it a setup, payoff, reveal or hint, or give both halves of it. The words are quoted.',
        '- Covered: every beat in the beats file, every ruling in force for Book 2 and the series, all of Joe\'s messages in the decisions logs for them, and the Book 1 lines they reach back to.',
        '- Not covered: finished pages (none exist for Book 2) and the older 19-chapter draft. Moves with no beats are here only through their rulings.',
        '- A setup is listed once, under the furthest its payoff has got. Where Joe named the payoff, only that one counts. A setup can still have a second payoff to come; the last column says what is not placed.',
        '- "Ruling" means Joe ruled it and no beat has it yet. '+('"Draft" means a shot in the first draft of the moves, which no longer stands.' if DRAFT else '"Provisional" means moves 8 to 11, which hold the place.')+' [Joe: maybe] means Joe offered it as a maybe. [reader\'s pick] marks a place Joe did not name, inside a setup that is Joe\'s.',
        '- The quotes and places are checked by machine. Which of Joe\'s messages state a setup, and every reader\'s pick, is one reader\'s judgment; the list is not guaranteed to be every one there is.','']
    for g,title in(('J','Joe\'s own'),('A','Worded by Claude, approved by Joe'),('M','A reader\'s picks, not stated by Joe')):
        t+=[f'## {title} ({n(g)})','']
        for s,h in HEAD:
            ks=[k for k in E if G(E[k])==g and state(E[k])==s]
            if not ks:continue
            q=g!='M'
            t+=[f'### {h} ({len(ks)})','','| Setup |'+(' Joe\'s words |' if q else '')+' Planted | Returns | Pays off | Not set yet |','|---|'+('---|' if q else '')+'---|---|---|---|']
            for k in ks:
                e=E[k];w='<br>'.join([f'"{b}" ({"decisions log" if i=="LOG" else i}{", a maybe" if y else ""})' for i,b,y in e['J']]+[f'Joe\'s answer: "{b}" ({i})' for i,b,y in e['A']]).replace('|','/')
                t.append(f"| {code(k)} {reg[k]['name']} |"+(f' {w} |' if q else '')+f" {cell(e,'S') or 'nothing planted yet'} | {cell(e,'R')} | {cell(e,'P') or 'open'} | {' '.join(e['N'])} |")
            t.append('')
    t+=OUT
    open(f,'w').write('\n'.join(t)+'\n')
    return dict(all=len(E),joe=n('J'),approved=n('A'),reader=n('M'),**{s:n(None,s) for s,_ in HEAD})
