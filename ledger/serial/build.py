#!/usr/bin/env python3
"""Build the serial codex from register.txt + tags/. Usage: build.py [--quiet]
Tag lines:  '@5-78 key,key'  on the page;   'say 19 ruth[,x]'  speaker override (replaces the bank);
            'not 24 key'  the machine matched a name that is not this thing;
            '37 key[,key] concept text; key concept text'."""
import re,sys,json,glob,os,collections
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H);import craft,setups,numreg,timeline;R=os.path.dirname(os.path.dirname(H))
CON=dict(on=100,named=110,fact=200,look=210,wear=220,body=230,feel=240,able=300,limit=310,say=400,bond=500,act=600,use=610,know=620,when=700,theme=800)
CN={100:'On the page',110:'Named',200:'Fact',210:'Looks',220:'Wears',230:'Body',240:'Mind',300:'Uses ability',310:'Ability limit',400:'Speaks',500:'Relationship',600:'Acts',610:'Used',620:'Knows',630:'Setup planted',635:'Setup returns',640:'Pays off',700:'Time',800:'Theme'}
CN.update(craft.CON2);CN.update(timeline.CON3)
PIN=['firas','ruth']+craft.PIN2
SH={int(a):b.strip() for a,b in re.findall(r'^\| (\d{3}) \| (.+?) \|$',open(H+'/CONVENTIONS.md').read().split('## Concepts')[0],re.M)}
def path(c):
    if c.isdigit() and int(c)<=11: return f'{R}/6_manuscript/book_1/first_edition_clean/chapter_{int(c):02d}.txt'
    return f'{R}/6_manuscript/book_1/rewrite_pilot/chapter_{c}_metric_v{3 if c=="18" else 1}.txt'
CH=[str(i) for i in range(1,14)]+['14a','14b']+[str(i) for i in range(15,31)]
lab=lambda c: c.zfill(2) if c.isdigit() else c
norm=lambda s:s.replace('’',"'").replace('‘',"'").replace('\u00a0',' ')
# a name that starts lower-case also matches at the start of a sentence
def alt(a):
    a=re.escape(norm(a));return f'[{a[0]}{a[0].upper()}]{a[1:]}' if a[0].islower() else a
bad=[]
reg={}
for l in open(H+'/register.txt'):
    if not l.strip() or l[0]=='#':continue
    k,s,n,old,al=(l.rstrip('\n').split('|')+['',''])[:5]
    if k in reg:bad.append('DUP KEY '+k)
    if int(s) not in SH:bad.append('SHELF? '+l)
    reg[k]=dict(shelf=int(s),name=n,old=old,al=[a for a in al.split('/') if a])
setups.register(H,reg,bad)
CLS=craft.load(H,reg)
by_old={c:k for k,v in reg.items() for c in v['old'].split()}
for k,v in reg.items():
    v['re']=re.compile(r"(?<![\w-])(?:"+'|'.join(alt(a) for a in v['al'])+r")(?![\w])") if v['al'] else None
bank=collections.defaultdict(list)
for l in open(R+'/ledger/DIALOGUE_BANK.jsonl'):
    r=json.loads(l)
    if r.get('book')==1 and r['kind']=='speech': bank[r['chapter'].lstrip('0'),r['line']].append(r)
TXT={}
def line(c,n):
    if c not in TXT:TXT[c]=open(path(c)).read().split('\n')
    return TXT[c][n-1]
SU=setups.read(H,reg,CH,line,bad)
DAYS,EV=timeline.load(H+'/timeline/b1.txt',reg,bad,line,CH)
rows=[];cov=[];POV={};CR=[];BODY={}
for ci,c in enumerate(CH):
    f=f'{H}/tags/b1_ch{lab(c)}.txt'
    if not os.path.exists(f):continue
    L=[norm(x.rstrip('\n')) for x in open(path(c))]
    body=[i+1 for i,x in enumerate(L) if x.strip() and not x.startswith('<!--') and not re.match(r'(#( |$)|---+$)',x.strip())]
    BODY[c]=body
    seen={x[1] for x in SU if x[0]==ci};over={};mine=[];no=set()
    for t in open(f):
        t=norm(t.strip())
        if not t or t[0]=='#':continue
        if t[0]=='@':
            for part in t[1:].split(';'):
                rg,ks=part.split();a,b=(rg.split('-')+[rg])[:2]
                for k in ks.split(','):
                    mine.append((k,'on',int(a),f'lines {a} to {b}' if a!=b else f'line {a}',()))
            continue
        if t.startswith('say '):
            _,n,ks=t.split();over[int(n)]=[] if ks=='-' else ks.split(',');continue
        if t.startswith('not '):
            _,n,k=t.split();no.add((int(n),k));continue
        n,r=t.split(' ',1);n=int(n);seen.add(n)
        if n not in body:bad.append(f'{c}:{n} not a prose line')
        for p in re.split(r'; (?=[\w,-]+ (?:'+'|'.join(CON)+r')\b)',r):
            m=re.match(r'([\w,-]+) (\w+)(?: (.*))?$',p)
            if not m or m[2] not in CON: bad.append(f'{c}:{n} cannot read: {p}');continue
            ks=m[1].split(',')
            for q in re.findall(r'"([^"]+)"',m[3] or ''):
                z=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
                if z(q) not in z(L[n-1]):bad.append(f'{c}:{n} quote not on line: {q}')
            for k in ks:mine.append((k,m[2],n,m[3] or '',tuple(x for x in ks if x!=k)))
    for (cc,n),rs in bank.items():
        if cc!=c or n in over:continue
        ks=[]
        for r in rs:
            k=by_old.get(r['speaker'])
            if not k:bad.append(f'{c}:{n} speaker {r["speaker"]} needs say');continue
            if k not in ks:ks.append(k)
        over[n]=ks
    said=set()
    for n,ks in over.items():
        qs=re.findall(r'“([^”]+)”?',L[n-1])
        for k in ks:mine.append((k,'say',n,(qs[0][:70] if len(ks)==1 and qs else 'see line'),()));said.add(n)
    for k,v in reg.items():
        if v['re']:
            for n in body:
                if (n,k) not in no and v['re'].search(L[n-1]):mine.append((k,'named',n,'',()))
    for k,*_ in mine:
        if k not in reg:bad.append(f'{c}: key {k} not in register')
    mine=[m for m in mine if m[0] in reg]
    mine=list(dict.fromkeys(mine))
    # one row per thing, concept, paragraph
    mg=collections.OrderedDict()
    for k,co,n,d,w in mine:
        e=mg.setdefault((n,k,co),[[],[]]);d and e[0].append(d);e[1]+=[x for x in w if x not in e[1]]
    for (n,k,co),(d,w) in mg.items():rows.append((ci,n,k,CON[co],'; '.join(d),w))
    inn=lambda a,b:list(dict.fromkeys(m[0] for m in sorted(mine,key=lambda m:m[2]) if a<=m[2]<=b and m[1] in('act','able','say','body') and reg[m[0]]['shelf'] in(100,190,195)))
    cr,pv=craft.read(f'{H}/tags/craft/{lab(c)}',reg,lambda n:L[n-1],body,bad,c,inn);POV[c]=[pv[n] for n in body if n in pv]
    rows+=[(ci,)+x for x in cr];CR+=[(ci,)+x for x in cr]
    miss=[n for n in body if n not in seen and not (n in said and not re.sub(r'“[^”]*”?','',L[n-1]).strip(' .,'))]
    cov.append((c,len(body),len(seen),len(miss),len(mg),len(cr)))
    if miss:bad.append(f'{c}: no hand code on lines {miss}')
def pos(x):
    a,b=x.split(':');return CH.index(a),int(b)
rows+=SU
AT,TELLS,x=timeline.attach(EV,CH,BODY,rows,bad);rows+=x
rows+=craft.classes(CLS,rows,pos)
rows.sort(key=lambda r:(r[0],r[1],r[3]))
first={}
for i,r in enumerate(rows):
    if r[2] not in first and r[3]!=0 and (r[3] not in(320,330,850,860,870) or reg[r[2]]['shelf']==840):first[r[2]]=i
order=sorted(first,key=lambda k:(k not in PIN,PIN.index(k) if k in PIN else 0,first[k]))
numreg.assign(reg,order,bad)
code=lambda k:f"{reg[k]['shelf']}-{reg[k]['num']}"
ser=collections.Counter();out=[]
for ci,n,k,co,d,w in rows:
    ser[k,co]+=1
    out.append((f"{code(k)}.1.{lab(CH[ci])}.{co}.{ser[k,co]:03d}",k,co,CH[ci],n,d,w))
when=lambda o:AT[o[3],o[4]]['at'] if (o[3],o[4]) in AT else '';tells=lambda o:', '.join(f"{e['at']} ({code(e['key'])})" for e in TELLS.get((o[3],o[4]),[]))
os.makedirs(H+'/out/things',exist_ok=True)
for f in glob.glob(H+'/out/things/*'):os.remove(f)
NK=lambda k:(reg[k]['shelf'],str(reg[k]['num'])[0]=='P',int(str(reg[k]['num']).strip('P')))
S=sorted(order,key=NK)
with open(H+'/out/BOOK_1_OCCURRENCES.tsv','w') as f:
    f.write('code\tthing\tconcept\tchapter:line\twhat\twith\tstory time\ttells of\n')
    for o in out:f.write('\t'.join([o[0],reg[o[1]]['name'],CN[o[2]],f'{o[3]}:{o[4]}',o[5],', '.join(f'{code(x)} {reg[x]["name"]}' for x in o[6] if x in reg),when(o),tells(o)])+'\n')
per=collections.defaultdict(list)
for o in out:per[o[1]].append(o)
for k in S:
    v=reg[k];g=collections.defaultdict(list)
    for o in per[k]:g[o[2]].append(o)
    fn=re.sub(r'[^A-Za-z0-9]+','_',v['name']).strip('_')[:50]
    t=[f"# {code(k)} {v['name']}",'',f"{SH[v['shelf']]}."+(f" Named code in the ledgers: {v['old'].replace(' ',', ')}." if v['old'] else ''),'','| Concept | Book 1 count |','|---|---|']+[f'| {co} {CN[co]} | {len(g[co])} |' for co in sorted(g)]
    for co in sorted(g):
        t+=['',f'## {co} {CN[co]}','']
        if co==110:   # by story time
            tm=collections.OrderedDict()
            for o in sorted(g[co],key=lambda o:when(o)[3:]):tm.setdefault(when(o),[]).append(f'{o[3]}:{o[4]}')
            t+=['| Story time | Lines |','|---|---|']+[f"| {a} | {', '.join(b)} |" for a,b in tm.items()]
        else:t+=['| Code | Line | What | With | Story time |','|---|---|---|---|---|']+[f"| {o[0]} | {o[3]}:{o[4]} | {o[5].replace('|','/')} | {', '.join(reg[x]['name'] for x in o[6] if x in reg)} | {when(o)} |" for o in g[co]]
    open(f'{H}/out/things/{code(k)}_{fn}.md','w').write('\n'.join(t)+'\n')
numreg.pointers(H+'/out/things',reg,code)
t=['# Book 1 counts','',f'Chapters coded: {len(cov)} of {len(CH)}'+(' (**NOT COMPLETE**, missing '+', '.join(c for c in CH if c not in [x[0] for x in cov])+')' if len(cov)<len(CH) else ' (all)')+f'. Rows: {len(out)}. Things: {len(S)}.','','## By chapter','','| Chapter | Paragraphs | Coded by hand | Uncoded | Rows | Humor, device, point-of-view and action rows |','|---|---|---|---|---|---|']
t+=[f'| {a} | {b} | {c} | {d} | {e} | {g} |' for a,b,c,d,e,g in cov]
t+=['','## Whose point of view, by chapter','','Paragraphs, not lines. The narrator column is narration outside any one person, or moving between people.','','| Chapter | Point of view |','|---|---|']
for c in CH:
    if c in POV:t.append(f'| {c} | '+', '.join(f"{'the narrator' if k=='narr' else reg[k]['name']} {n}" for k,n in collections.Counter(POV[c]).most_common())+' |')
tt=collections.Counter(k for v in POV.values() for k in v);t+=['| **Book 1** | '+', '.join(f"{'the narrator' if k=='narr' else reg[k]['name']} {n}" for k,n in tt.most_common())+' |']
ZERO=[k for k in reg if k not in first]
cur=None
for k in S:
    v=reg[k]
    if v['shelf']!=cur:
        cur=v['shelf'];us=sorted({o[2] for x in S if reg[x]['shelf']==cur for o in per[x]})
        t+=['',f'## {cur} {SH[cur]}','']+(['**These totals are one reader\'s picks, not exact counts.** Which lines are a '+{810:'theme',820:'joke',830:'device'}[cur]+' is a judgment, and a second careful reader picks many different ones. Every row listed is a real quote on a real line; the list is not every one there is.',''] if cur in(810,820,830) else [])+['| Code | Name | First | '+' | '.join(f'{u} {CN[u]}' for u in us)+' |','|---'*(3+len(us))+'|']
    c=collections.Counter(o[2] for o in per[k]);o=per[k][0]
    t.append(f"| {code(k)} | {v['name']} | {o[3]}:{o[4]} | "+' | '.join(str(c[u] or '') for u in us)+' |')
t+=['','Concepts 630, 635 and 640 (setups, reminders, payoffs) are one reader\'s picks too; every setup is on one page in SETUPS_AND_PAYOFFS.md.']
if ZERO:t+=['','## Checked for and not in Book 1','']+[f"- {reg[k]['name']}: 0" for k in ZERO]
open(H+'/out/BOOK_1_COUNTS.md','w').write('\n'.join(t)+'\n')
x=[(c,k) for k in S for c in reg[k]['old'].split()]
open(H+'/out/NAMED_CODES.md','w').write('# Named code to number\n\nThe other ledgers use named codes (CHR-, ITM-, SEC-...). Same thing, same row here.\n\n| Named code | Number | Thing |\n|---|---|---|\n'+''.join(f"| {c} | {code(k)} | {reg[k]['name']} |\n" for c,k in sorted(x)))
un=[k for k in reg if k not in first]
print('setups, paid, open, plants, reminders, payoffs:',setups.page(H,out,reg,code,SH))
print('craft rows',len(CR));print('chapters',len(cov),'rows',len(out),'things',len(S),'| last chapters',cov[-4:])
if un:print('never appear yet:',un)
for b in bad:print('!',b)
sys.exit(1 if bad else 0)
