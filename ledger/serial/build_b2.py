#!/usr/bin/env python3
"""Book 2 so far: the ratified shots (tags/b2_beats.txt) and every ruling in the ledgers, numbered.
Rulings are read live from ../*.jsonl, so running this again takes in new ones. Not page counts.
Codes: thing.2.b01.600.001 = a ratified shot in chapter 1 (b00 = ratified, chapter not set); thing.2.r00.900.001 = a ruling (r00 = not
tied to a chapter); thing.2.p03.600.001 = a PROPOSED beat, numbered apart, written to its own file and left out of every total.
Whether a section is ratified or proposed is read from its heading in the beats file, so ratifying one moves its rows by itself.
A thing with no Book 1 number gets P (provisional) until Book 2's pages exist."""
import re,sys,json,glob,os,io,csv,collections,contextlib,subprocess
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    try: exec(open('build.py').read())
    except SystemExit as e:
        if e.code: sys.stderr.write(buf.getvalue());raise
CN[900]='Ruled'
CON.update(setup=630,ret=635,pay=640)   # beats only; Book 1 pages use setups.txt
bad=[];new=[];extra={}
for l in open('register_b2.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    a=(l.split('|')+['']*5)[:5]
    if a[0][0]=='+':
        if a[0][1:] not in reg:bad.append('no Book 1 key '+a[0])
        extra[a[0][1:]]=a[4].split('/');continue
    if a[0] in reg:bad.append('key already in Book 1: '+a[0]);continue
    reg[a[0]]=dict(shelf=int(a[1]),name=a[2],old=a[3],al=[x for x in a[4].split('/') if x]);new.append(a[0])
EX={'c_police':['riotpolice','puller','riotshields','riotbatons','webb','ball'],'c_patrol':['riotpolice','puller','webb'],'c_clones':['kainclones']}
CLS=[(k,m+EX.get(k,[])) for k,m in CLS]
NOMATCH={k for k,_ in CLS}-{'c_police','c_triomf','c_brute','c_tank','c_swat'}
pat={k:re.compile(r"(?<![\w-])(?:"+'|'.join(alt(x) for x in v['al']+extra.get(k,[]))+r")(?!\w)") for k,v in reg.items() if (v['al'] or k in extra) and k not in NOMATCH}
by={c:k for k,v in reg.items() for c in v['old'].split()}
PS=dict(CHR=100,LOC=410,ORG=530,ITM=350,MEC=730,SEC=720,THR=710,THM=810,EVT=910,TL=910)
import yaml
names={}
def walk(x):
    if isinstance(x,dict):
        for k,v in x.items():
            if re.match(r'[A-Z]{2,3}-',str(k)):names[k]=(v or {}).get('name') or k
            else:walk(v)
walk(yaml.safe_load(open('../codex/INDEX.yaml')))
def nice(c):
    w=c.split('-',1)[1].replace('GENEVA-S-','GENEVA’S-').split('-')
    P={x.upper():x for x in 'Ahdia Geneva Bellatrix Jericho Kain Naima Faraz Ryu Ruth Tess Firas Bacchus Helminth Earth Conclave MCC'.split()}
    s=' '.join(P.get(x,P.get(x[:-2],'')+'’s' if x.endswith('’S') else x.lower()) for x in w)
    return s[0].upper()+s[1:]
def key(c):
    if c not in by:
        by[c]=c;new.append(c);reg[c]=dict(shelf=PS[c.split('-')[0]],name=names.get(c) or nice(c),old=c,al=[])
    return by[c]
rows=[]   # order, slot, ref, key, concept, text, with. order[0]: 0 ratified shot, 1 ruling, 2 proposed beat
# sections of the beats file: words in the heading, tag letter, name, chapter it is filed under (0 = not set)
SECT=[('The debate (MOVE 2','D','debate',3),('The treatment','R','treatment',4),('Leah bails Victor out','S','station',0),('Move 3 and move 4','C','convention',0),('Move 5: Geneva','N','backstage scene',0),('Move 6: the speech','H','speech and shot',0),('Move 7: Ahdia','W','rewind',0),('Move 6 and 7, the rest','A','hall afterward',0),('Move 8:','M8','move 8',0),('Move 9:','M9','move 9',0),('Move 10:','M10','move 10',0),('Move 11:','M11','move 11',0),('The tearing','T','tearing',0)]
ORD=[str(i) for i in range(1,4)]+['D','R','S','C','N','H','W','A','M8','M9','M10','M11']+[str(i) for i in range(4,90)]+['T']
want=[];ST={};INFO={};sec=None;head=''
for l in open('../../5_story_bibles/book_2/structure/BEATS_FEAR_RESPONSE.md'):
    if l[0]=='#':
        head=l.strip();sec=None;m=re.match(r'## Chapter (\d+)',l);prop='PROPOSED' in l or 'NOT ratified' in l
        if m:sec=m[1];INFO[sec]=(prop,'shot',int(m[1]))
        for w,k,n,c in SECT:
            if re.match('#+ '+re.escape(w),l):sec=k;INFO[k]=(prop,n,c)
    m=re.match(r'(\d+)\. ',l)
    if m:
        if not sec:bad.append('numbered beats under a heading with no code: '+head[:80]);continue
        want.append((sec,int(m[1])));ST[want[-1]]=norm(l)
    elif l.startswith('   ') and want and want[-1][0]==sec:ST[want[-1]]+=norm(l)
def place(c,n):
    p,nm,ch=INFO[c]
    return (2 if p else 0,ORD.index(c),n),('p' if p else 'b')+f'{ch:02d}',('PROPOSED ' if p else '')+(f'shot {c}.{n}' if c.isdigit() else f'{nm} {n}')
seen=set()
for l in open('tags/b2_beats.txt'):
    l=l.strip()
    if not l or l[0]=='#':continue
    n,r=l.split(' ',1);c,sh=n.split('.');sh=int(sh)
    if (c,sh) in seen:bad.append('shot twice '+n)
    seen.add((c,sh))
    if (c,sh) not in ST:bad.append(f'shot {n} is coded and not in the beats file');continue
    o,slot,ref=place(c,sh)
    for p in re.split(r'; (?=[\w,-]+ (?:'+'|'.join(CON)+r')\b)',r):
        m=re.match(r'([\w,-]+) (\w+)(?: (.*))?$',p)
        if not m or m[2] not in CON or '; ' in p:bad.append(f'{n} cannot read {p}');continue
        ks=m[1].split(',')
        for k in ks:
            if k not in reg:bad.append(f'{n} key {k}');continue
            rows.append((o,slot,ref,k,CON[m[2]],m[3] or '',[x for x in ks if x!=k]))
        if m[3]:
            for q in re.findall(r'"([^"]+)"',m[3]):
                if craft.Z(q) not in craft.Z(ST[c,sh]):bad.append(f'{n} words not in the beat: {q}')
for c,n in want:
    if (c,n) not in seen:bad.append(f'shot {c}.{n} is in the beats file and not coded')
# humor, devices, point of view, action in the shots (tags/craft_b2/). Point of view is not asked of proposed beats.
for c in dict.fromkeys(c for c,_ in ST):
    f=f'tags/craft_b2/{c}'
    if not os.path.exists(f):bad.append(f'{c} has no craft file');continue
    i=ORD.index(c)
    who=lambda a,b:list(dict.fromkeys(r[3] for r in rows if r[0][0]!=1 and r[0][1]==i and a<=r[0][2]<=b and CN[r[4]] in(CN[CON['act']],CN[CON['able']],CN[CON['say']],CN[CON['body']]) and reg[r[3]]['shelf'] in(100,190,195,510)))
    cr,_=craft.read(f,reg,lambda n:ST[c,n],[] if INFO[c][0] else [s for d,s in ST if d==c],bad,c,who)
    rows+=[(*place(c,n),k,co,t,list(w)) for n,k,co,t,w in cr]
nb=sum(not INFO[c][0] for c,_ in seen);npr=len(seen)-nb
# rulings
J=lambda f:[json.loads(l) for l in open('../'+f+'.jsonl') if l.strip()]
cat=collections.defaultdict(list);own=[]
for f in 'CHARACTER_ARCS CHARACTER_FACTS CHAPTERS MECHANICS ORGANIZATIONS LOCATIONS POWERS RELATIONSHIPS HEALTH TIMELINES ITEMS KNOWLEDGE THREADS THEMES CHRONOLOGY'.split():
    for r in J(f):
        if r.get('source')!='ruling':continue
        if r.get('from'):cat[r['from']].append(r)
        else:own.append(r)
def codes(r):
    return [c for f in ('code','a','b','who','secret','mec','holder') for c in re.findall(r'\b(?:CHR|LOC|ORG|ITM|MEC|SEC|THR|THM)-[A-Z0-9-]*[A-Z0-9]',str(r.get(f) or ''))]
def match(t):
    t=norm(t);u=re.sub(r'Ahdia[- ]Prime',' ',t)
    return [k for k,p in pat.items() if p.search(u if k=='ahdia' else t)]
gone=[];pend=[];rul=[];other=0
for r in J('BOOKS'):
    if r.get('source')!='ruling':continue
    b=re.match(r'BK-(\d+)',r['code'])
    if (b and b[1]!='2') : other+=1;continue
    if r.get('superseded_by'):gone.append(r);continue
    if 'Nothing in them is canon' in str(r['value']):pend.append(r);continue   # only records that beats were proposed
    scope='Book 2' if b or 'Book 2' in str(r['field']) else 'series'
    m=re.match(r'chapter (\d+)',str(r['field']))
    ch=int(m[1]) if m else 0
    if not ch:
        c=[int(x['chapter']) for x in cat[r['id']] if str(x.get('code','')).startswith('CH-2-') and str(x.get('chapter')).isdigit()]
        ch=c[0] if c else 0
    ks=[key(c) for x in cat[r['id']] for c in codes(x)]+([key(r['code'])] if r['code'].startswith('CHR-') else [])+match(f"{r['value']} {r['field']}")
    rul.append((r['id'],ch,scope,str(r['value']),ks,r.get('amended_by')))
for r in own:
    b=str(r.get('book'))
    if b not in('2','0','series'):other+=1;continue
    v=str(r.get('value') or r.get('note') or r.get('how') or r.get('title') or '')
    if r.get('superseded_by'):gone.append(dict(r,value=v));continue
    if r.get('secret'):v=f"{r.get('who')}: {r.get('state','')}. {v}"
    rul.append((r['id'],0,'Book 2' if b=='2' else 'series',v,[key(c) for c in codes(r)]+match(v),r.get('amended_by')))
nothing=[];nh=0
for i,(id,ch,scope,v,ks,am) in enumerate(rul):
    ks=list(dict.fromkeys(ks))
    if not ks:nothing.append((id,v))
    hold=', holding idea' if re.match('Holding idea|Joe thinks|Leaning',v) else ''
    nh+=bool(hold)
    for k in ks:rows.append(((1,i),f'r{ch:02d}',id+('' if scope=='Book 2' else ', series')+(f', changed in part by {am}' if am else '')+hold,k,900,v,[x for x in ks if x!=k]))
for k,mem in CLS:
    mem={m for m in mem if '@' not in m};at={}   # a chapter range is Book 1 only
    for r in rows:
        if r[3] in mem:at.setdefault(r[0],(r,[]))[1].append(r[3])
    have={r[0] for r in rows if r[3]==k and r[4]==900}
    rows+=[(o,r[1],r[2],k,900 if o[0]==1 else 120,r[5] if o[0]==1 else '',list(dict.fromkeys(m))) for o,(r,m) in at.items() if o not in have]
rows.sort(key=lambda r:(r[0],r[4]))
pn=collections.Counter()
for r in rows:
    v=reg[r[3]]
    if 'num' not in v:pn[v['shelf']]+=1;v['num']=f"P{pn[v['shelf']]}"
O=H+'/out_book2';os.makedirs(O+'/things',exist_ok=True)
for f in glob.glob(O+'/things/*'):os.remove(f)
sr=collections.Counter();per=collections.defaultdict(list)
HD='code\tthing\tconcept\tsource\twhat\twith\n'
nr=[0,0]
with open(O+'/BOOK_2_BEATS_AND_RULINGS.tsv','w') as f,open(O+'/BOOK_2_PROPOSED.tsv','w') as g:
    f.write(HD);g.write(HD)
    for o,slot,ref,k,co,t,w in rows:
        p=o[0]==2;sr[k,co,p]+=1;c=f'{code(k)}.2.{slot}.{co}.{sr[k,co,p]:03d}';nr[p]+=1
        t=re.sub(r'\s+',' ',t);ws=', '.join(reg[x]['name'] for x in w)
        (g if p else f).write('\t'.join([c,reg[k]['name'],CN[co],ref,t,ws])+'\n');per[k].append((c,co,ref,t,ws,p))
S=sorted(per,key=lambda k:(reg[k]['shelf'],str(reg[k]['num'])[0]=='P',int(str(reg[k]['num']).strip('P'))))
for k in S:
    t=[f"# {code(k)} {reg[k]['name']}: Book 2 so far",'','Beats and rulings, not finished pages.','']
    for nm,sel in (('In the ratified shots',lambda o:o[1]!=900 and not o[5]),('Rulings',lambda o:o[1]==900),('PROPOSED beats, not ratified, not in any total',lambda o:o[5])):
        g=[o for o in per[k] if sel(o)]
        if g:t+=[f'## {nm} ({len(g)})','','| Code | Source | Concept | What | With |','|---|---|---|---|---|']+[f"| {o[0]} | {o[2]} | {CN[o[1]]} | {o[3].replace('|','/')} | {o[4]} |" for o in g]+['']
    open(f"{O}/things/{code(k)}_"+re.sub(r'[^A-Za-z0-9]+','_',reg[k]['name']).strip('_')[:50]+'.md','w').write('\n'.join(t))
firm=[k for k in S if any(not o[5] for o in per[k])]
sect=lambda p:', '.join((f'chapter {c}' if c.isdigit() else ('' if INFO[c][1][:4]=='move' else 'the ')+INFO[c][1]+('' if INFO[c][2] else ' (chapter not set)'))+f' = {sum(x==c for x,_ in seen)}' for c in INFO if INFO[c][0]==p and any(x==c for x,_ in seen))
t=['# Book 2 so far: beats and rulings, NOT finished pages','',f'- Ratified shots coded: {nb}: {sect(False)}.',f'- PROPOSED beats coded: {npr}: {sect(True)}. Joe has not ratified these. They have their own column and their own file (BOOK_2_PROPOSED.tsv) and are in no other number here.',f'- Rulings coded: {len(rul)} in force ({sum(x[2]=="Book 2" for x in rul)} for Book 2, {sum(x[2]!="Book 2" for x in rul)} for the series). {len(gone)} replaced rulings are left out of the counts and listed at the end. {nh} in force are holding ideas, marked so in the source column. {len(pend)} entry only records that beats were proposed and is not counted.',f'- Not here: {other} rulings filed under another book.','- Not here: page counts. No Book 2 page is coded. The older 19-chapter draft is not coded.','- P numbers are provisional. Real numbers follow the order things appear on the finished pages.','- Theme, humor, device, point-of-view and action tags on the shots are readings, not rulings.','']
cur=None
for k in S:
    if reg[k]['shelf']!=cur:
        cur=reg[k]['shelf'];t+=['',f'## {cur} {SH[cur]}','','| Code | Name | In ratified shots | Rulings | Proposed, not counted |','|---|---|---|---|---|']
    a=len({o[2] for o in per[k] if o[1]!=900 and not o[5]});q=len({o[2] for o in per[k] if o[5]});b=sum(o[1]==900 for o in per[k])
    t.append(f"| {code(k)} | {reg[k]['name']} | {a or ''} | {b or ''} | {q or ''} |")
t+=['','## Rulings that name no one thing','','About method, tone or the book as a whole.','']+[f'- {i}: {v}' for i,v in nothing]+['','## Entries that only record beats being proposed, not counted','']+[f"- {r['id']}: {r['value']}" for r in pend]+['','## Replaced rulings, not counted','']+[f"- {r['id']}: {r['value']} (replaced by {r['superseded_by']})" for r in gone]
open(O+'/BOOK_2_COUNTS.md','w').write('\n'.join(t)+'\n')
print('ratified shots',nb,'proposed beats',npr,'holding',nh,'proposed rows',nr[1],'proposed-only things',len(S)-len(firm),'rulings in force',len(rul),'replaced',len(gone),'proposal notes',len(pend),'other books',other,'rows',nr[0],'things',len(firm),'no thing',len(nothing))
for b in bad:print('!',b)
sys.exit(1 if bad else 0)
