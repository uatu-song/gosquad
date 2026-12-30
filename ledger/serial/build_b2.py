#!/usr/bin/env python3
"""Book 2 so far: the ratified shots (tags/b2_beats.txt) and every ruling in the ledgers, numbered.
Rulings are read live from ../*.jsonl, so running this again takes in new ones. Not page counts.
Codes: thing.2.b01.600.001 = a shot in chapter 1; thing.2.r00.900.001 = a ruling (r00 = not tied to a chapter).
A thing with no Book 1 number gets P (provisional) until Book 2's pages exist."""
import re,sys,json,glob,os,io,csv,collections,contextlib,subprocess
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    try: exec(open('build.py').read())
    except SystemExit as e:
        if e.code: sys.stderr.write(buf.getvalue());raise
CN[900]='Ruled'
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
rows=[]   # order, slot, ref, key, concept, text, with
# shots
nb=0;seen=set()
for l in open('tags/b2_beats.txt'):
    l=l.strip()
    if not l or l[0]=='#':continue
    n,r=l.split(' ',1);ch,sh=map(int,n.split('.'));nb+=1
    if n in seen:bad.append('shot twice '+n)
    seen.add(n)
    for p in re.split(r'; (?=[\w,-]+ (?:'+'|'.join(CON)+r')\b)',r):
        m=re.match(r'([\w,-]+) (\w+)(?: (.*))?$',p)
        if not m or m[2] not in CON:bad.append(f'{n} cannot read {p}');continue
        ks=m[1].split(',')
        for k in ks:
            if k not in reg:bad.append(f'{n} key {k}');continue
            rows.append(((0,ch,sh),f'b{ch:02d}',f'shot {n}',k,CON[m[2]],m[3] or '',[x for x in ks if x!=k]))
want=set();ST={}
sec=None
for l in open('../../5_story_bibles/book_2/structure/BEATS_FEAR_RESPONSE.md'):
    m=re.match(r'## Chapter (\d+)',l)
    if l.startswith('## '):sec=m and m[1]
    m=re.match(r'(\d+)\. ',l)
    if sec and m:want.add(f'{sec}.{m[1]}');ST[int(sec),int(m[1])]=norm(l)
for n in sorted(want-seen):bad.append(f'shot {n} is in the beats file and not coded')
for n in sorted(seen-want):bad.append(f'shot {n} is coded and not in the beats file')
# humor, devices, point of view, action in the shots (tags/craft_b2/)
for ch in sorted({c for c,_ in ST}):
    f=f'tags/craft_b2/{ch}'
    if not os.path.exists(f):bad.append(f'chapter {ch} has no craft file');continue
    who=lambda a,b:list(dict.fromkeys(r[3] for r in rows if r[0][1]==ch and a<=r[0][2]<=b and CN[r[4]] in(CN[CON['act']],CN[CON['able']],CN[CON['say']],CN[CON['body']]) and reg[r[3]]['shelf'] in(100,190,195,510)))
    cr,_=craft.read(f,reg,lambda n:ST[ch,n],[s for c,s in ST if c==ch],bad,f'b{ch:02d}',who)
    rows+=[((0,ch,n),f'b{ch:02d}',f'shot {ch}.{n}',k,co,t,list(w)) for n,k,co,t,w in cr]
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
gone=[];rul=[];other=0
for r in J('BOOKS'):
    if r.get('source')!='ruling':continue
    b=re.match(r'BK-(\d+)',r['code'])
    if (b and b[1]!='2') : other+=1;continue
    if r.get('superseded_by'):gone.append(r);continue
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
nothing=[]
for i,(id,ch,scope,v,ks,am) in enumerate(rul):
    ks=list(dict.fromkeys(ks))
    if not ks:nothing.append((id,v))
    for k in ks:rows.append(((1,i),f'r{ch:02d}',id+('' if scope=='Book 2' else ', series')+(f', changed in part by {am}' if am else ''),k,900,v,[x for x in ks if x!=k]))
for k,mem in CLS:
    mem={m for m in mem if '@' not in m};at={}   # a chapter range is Book 1 only
    for r in rows:
        if r[3] in mem:at.setdefault(r[0],(r,[]))[1].append(r[3])
    have={r[0] for r in rows if r[3]==k and r[4]==900}
    rows+=[(o,r[1],r[2],k,900 if o[0] else 120,r[5] if o[0] else '',list(dict.fromkeys(m))) for o,(r,m) in at.items() if o not in have]
rows.sort(key=lambda r:(r[0],r[4]))
pn=collections.Counter()
for r in rows:
    v=reg[r[3]]
    if 'num' not in v:pn[v['shelf']]+=1;v['num']=f"P{pn[v['shelf']]}"
O=H+'/out_book2';os.makedirs(O+'/things',exist_ok=True)
for f in glob.glob(O+'/things/*'):os.remove(f)
sr=collections.Counter();per=collections.defaultdict(list)
with open(O+'/BOOK_2_BEATS_AND_RULINGS.tsv','w') as f:
    f.write('code\tthing\tconcept\tsource\twhat\twith\n')
    for _,slot,ref,k,co,t,w in rows:
        sr[k,co]+=1;c=f'{code(k)}.2.{slot}.{co}.{sr[k,co]:03d}'
        t=re.sub(r'\s+',' ',t);ws=', '.join(reg[x]['name'] for x in w)
        f.write('\t'.join([c,reg[k]['name'],CN[co],ref,t,ws])+'\n');per[k].append((c,co,ref,t,ws))
S=sorted(per,key=lambda k:(reg[k]['shelf'],str(reg[k]['num'])[0]=='P',int(str(reg[k]['num']).strip('P'))))
for k in S:
    t=[f"# {code(k)} {reg[k]['name']}: Book 2 so far",'','Beats and rulings, not finished pages.','']
    for nm,sel in (('In the ratified shots',lambda c:c!=900),('Rulings',lambda c:c==900)):
        g=[o for o in per[k] if sel(o[1])]
        if g:t+=[f'## {nm} ({len(g)})','','| Code | Source | Concept | What | With |','|---|---|---|---|---|']+[f"| {o[0]} | {o[2]} | {CN[o[1]]} | {o[3].replace('|','/')} | {o[4]} |" for o in g]+['']
    open(f"{O}/things/{code(k)}_"+re.sub(r'[^A-Za-z0-9]+','_',reg[k]['name']).strip('_')[:50]+'.md','w').write('\n'.join(t))
t=['# Book 2 so far: beats and rulings, NOT finished pages','',f'- Shots coded: {nb}, in chapters '+', '.join(sorted({n.split(".")[0] for n in seen}))+'.',f'- Rulings coded: {len(rul)} in force ({sum(x[2]=="Book 2" for x in rul)} for Book 2, {sum(x[2]!="Book 2" for x in rul)} for the series). {len(gone)} replaced rulings are left out of the counts and listed at the end.',f'- Not here: {other} rulings filed under another book.','- Not here: page counts. No Book 2 page is coded. The older 19-chapter draft is not coded.','- P numbers are provisional. Real numbers follow the order things appear on the finished pages.','- Theme, humor, device, point-of-view and action tags on the shots are readings, not rulings.','']
cur=None
for k in S:
    if reg[k]['shelf']!=cur:
        cur=reg[k]['shelf'];t+=['',f'## {cur} {SH[cur]}','','| Code | Name | In shots | Rulings |','|---|---|---|---|']
    a=len({o[2] for o in per[k] if o[1]!=900});b=sum(o[1]==900 for o in per[k])
    t.append(f"| {code(k)} | {reg[k]['name']} | {a or ''} | {b or ''} |")
t+=['','## Rulings that name no one thing','','About method, tone or the book as a whole.','']+[f'- {i}: {v}' for i,v in nothing]+['','## Replaced rulings, not counted','']+[f"- {r['id']}: {r['value']} (replaced by {r['superseded_by']})" for r in gone]
open(O+'/BOOK_2_COUNTS.md','w').write('\n'.join(t)+'\n')
print('shots',nb,'rulings in force',len(rul),'replaced',len(gone),'other books',other,'rows',len(rows),'things',len(S),'no thing',len(nothing))
for b in bad:print('!',b)
sys.exit(1 if bad else 0)
