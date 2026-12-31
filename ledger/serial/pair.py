#!/usr/bin/env python3
"""What is on record between any two people, as of the end of Book 2, with the source of every fact.
  pair.py RUTH EIDOLON            everything between the two
  pair.py RUTH EIDOLON --plan     the old planning files' lines too (shown only as a count otherwise)
  pair.py --all                   rebuild out_pairs/: one page a pair for the Book 3 cast, and PAIRS.md
Strongest first: Book 1's pages, Joe's rulings, Book 2 (a first draft), then old files. Joe's rulings come from tags/pairs.txt, read by hand.
A new ruling that names two of the cast must be read into tags/pairs.txt (or into tags/pairs_read.txt if it puts nothing between them); --all stops until it is.
It says what is filed. It sets no dice weights, and an empty answer means nothing is filed, not that nothing is true."""
import re,sys,os,json,glob,itertools,collections
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
CAST='RUTH AHDIA TESS LEAH VICTOR BEN RYU DIANA LETA KOREDE BOURN KAIN WHITFORD SECDEF EIDOLON BELLATRIX JERICHO'.split()
SQ='RUTH AHDIA TESS LEAH VICTOR BEN'.split()
LED='CHARACTER_ARCS CHARACTER_FACTS KNOWLEDGE THREADS TIMELINES MECHANICS ORGANIZATIONS LOCATIONS POWERS HEALTH RELATIONSHIPS CHRONOLOGY BOOKS CHARACTER_STATES KNOWLEDGE_STATES'.split()
NUM={};NAME={}
for f in('out/NAMED_CODES.md','out_book2/NAMED_CODES_B2.md'):
    for l in open(f):
        m=re.match(r'\| CHR-(\S+) \| (\S+) \| (.+?) \|',l)
        if m:NUM[m[1]]=m[2];NAME[m[2]]=m[3]
NUM['SECDEF']=next(('100-'+l.split('\t')[1]) for l in open('numbers.tsv') if l.startswith('100\t') and l.split('\t')[2]=='secdef');NAME[NUM['SECDEF']]='The Secretary of Defense'
ALIAS={'100-55':('Bourn','Overseer'),'195-8':('Bellatrix',),'100-P9':('Diana','Prime'),'100-76':('Secretary of Defense','SecDef')}
J=lambda f:[r for r in map(json.loads,filter(str.strip,open(f'../{f}.jsonl'))) if '_schema' not in r]
Q={}
for f in LED:
    if os.path.exists(f'../{f}.jsonl'):
        for r in J(f):Q.setdefault(r.get('id'),r)
RL=J('RELATIONSHIPS')
R={}   # ruling id -> [label, text, cast in it]
for b in range(2,8):
    for f in glob.glob(f'out_book{b}/BOOK_{b}_*S.tsv'):
        for l in open(f):
            c=l.rstrip('\n').split('\t')
            if c[2]!='Ruled':continue
            id,_,lab=c[3].partition(', ');R.setdefault(id,[lab,c[4],set()])[2].add(c[0].split('.')[0])
for r in J('BOOKS'):   # rulings about Book 1 are not in the numbered books' files, so they are read from the ledger
    if r.get('code')=='BK-1' and r.get('source')=='ruling' and not r.get('superseded_by') and r['id'] not in R:R[r['id']]=['about Book 1'+(', holding idea' if 'olding for now' in r['value'] else '')+(f", changed in part by {r['amended_by']}" if r.get('amended_by') else ''),r['value'],None]
def n(w):
    w=w.upper().replace('CHR-','')
    if w in NUM:return NUM[w]
    g=[k for k,v in NAME.items() if w.lower() in v.lower().split()]
    if len(g)==1:return g[0]
    sys.exit(f'{w}: '+(', '.join(NAME[k] for k in g) or 'no such person'))
T=[];bad=[]
for i,l in enumerate(open('tags/pairs.txt'),1):
    if not l.strip() or l[0]=='#':continue
    m=re.match(r'(\S+) (\S+) (\S+)(?: >(\d))? \| (.+)$',l)
    if not m:bad.append(f'pairs.txt line {i} not understood');continue
    if m[1] not in R:bad.append(f'pairs.txt line {i}: {m[1]} is replaced, or not a ruling in force');continue
    T.append((m[1],[x if x=='SQUAD' else n(x) for x in(m[2],m[3])],m[4],m[5]))
al=lambda p:ALIAS.get(p) or (NAME[p].split()[-1] if NAME[p].split()[0] in('Dr.','Chief','Officer','Director') else NAME[p].split()[0],)
says=lambda p,t:any(re.search(rf'\b{a}\b',t) for a in al(p))
cn={NUM[c] for c in CAST}
for r in R.values():
    if r[2] is None:r[2]={p for p in cn if says(p,r[1])}
rd=set(open('tags/pairs_read.txt').read().split()) if os.path.exists('tags/pairs_read.txt') else set()
new=[i for i,(l,t,p) in R.items() if len(p&cn)>1 and i not in rd and i not in{t[0] for t in T}]
B1=[l.rstrip('\n').split('\t') for l in open('out/BOOK_1_OCCURRENCES.tsv')];B1=[c for c in B1 if c[2]=='Relationship']
B2=[l.rstrip('\n').split('\t') for f in glob.glob('out_book2/BOOK_2_*.tsv') for l in open(f)];B2=[c for c in B2 if c[2]=='Relationship']
EV=json.load(open('out_timeline/EVENTS.json'))['events']
SQN={NUM[c] for c in SQ}
sq=lambda s:re.sub(r'\s+',' ',str(s or '')).strip()
PG={}
def pageline(p):
    c,k=p.split(':')
    if c not in PG:
        d='../../6_manuscript/book_1/'
        PG[c]=open(d+(f'first_edition_clean/chapter_{int(c):02d}.txt' if c.isdigit() and int(c)<=11 else f"rewrite_pilot/chapter_{c}_metric_v{3 if c=='18' else 1}.txt")).read().split('\n')
    t=sq(PG[c][int(re.match(r'\d+',k)[0])-1]);return t[:200]+('...' if len(t)>200 else '')
def look(a,b):
    o=collections.OrderedDict((k,[]) for k in('page','know','rule','squad','draft','later','run','test','old','plan'))
    P={a,b};one=lambda x,y:{x,y}==P;team=lambda x,g:x in P and g=='510-1' and (P-{x})<=SQN
    for src,k in((B1,'page'),(B2,'draft')):
        seen={}
        for c in src:
            i=c[0].split('.')[0]
            for w in re.split(r', (?=\d{3}-)',c[5]) if src is B1 else c[5].split(', '):
                w=w.split(' ')[0] if src is B1 else next((k2 for k2,v in NAME.items() if v==w),'510-1' if w=='The Go Squad' else '')
                if one(i,w):seen.setdefault((c[3],c[4]),k)
                elif team(i,w) or team(w,i):seen.setdefault((c[3],c[4]),'squad')
        if src is B1:   # two entries on one line, one line shown
            M={}
            for (p,t),kk in seen.items():M.setdefault((p,kk),[]).append(t)
            seen={(p,max(ts,key=len) if all(t in max(ts,key=len) for t in ts) else ' / '.join(ts)):kk for (p,kk),ts in M.items()}
        for (p,t),kk in seen.items():
            o[kk].append(('Book 1, ' if src is B1 else 'Book 2, ')+p+(': '+t if t else ': between them, no note')+(f' | page: {pageline(p)}' if src is B1 else ''))
    for r in Q.values():
        if r.get('who') and r.get('source') in(None,'page') and str(r.get('book','1'))=='1' and r.get('quote') and r['who'].startswith('CHR-') and NUM.get(r['who'][4:]) in P:
            x=NUM[r['who'][4:]];y=(P-{x} or P).pop()
            if says(y,sq(r.get('how'))):o['know'].append(f"Book 1, {r.get('chapter')}:{r.get('line')}: {NAME[x]} {r.get('state','').replace('-',' ')}: {sq(r.get('how'))} \"{sq(r['quote'])}\"")
    for f,k in(('out_book3/test_run/TEST_RUN.tsv','test'),('out_book3/run/RUN.tsv','run')):   # what passes between two people in the played moves
        for l in open(f) if os.path.exists(f) else ():
            c=l.rstrip('\n').split('\t')
            if c[2] in('Relationship','Acts') and one(c[0].split('.')[0],c[5].split(' ')[0]):o[k].append(('(not ratified) ' if '.p' in c[0] else '')+f'{c[3]}: {c[1]} {c[4]}')
    done=set()
    for id,w,later,t in T:
        q=sq(Q.get(id,{}).get('quote'));z=f"{id}{' ('+R[id][0]+')' if R[id][0] else ''}: {t}"+('' if not q else f' Joe answered "{q}" to wording put to him.' if len(q)<16 else f' Joe: "{q[:220]}{"..." if len(q)>220 else ""}"')
        hit=set(w)==P;tm='SQUAD' in w and (set(w)-{'SQUAD'})<=P and (P-set(w))<=SQN and len(P-set(w))==1
        if hit or tm:o['test' if 'test run only' in R[id][0] else 'later' if later else 'rule' if hit else 'squad'].append((f'[Book {later}] ' if later else '')+('[the squad] ' if later and tm else '')+z);done.add(id)
    for r in RL:
        x,y=(NUM.get(str(r.get(k)).replace('CHR-','')) for k in 'ab')
        if not x or not y or not one(x,y) or r.get('superseded_by'):continue
        z=f"{r['id']}, {NAME[x]}'s side: {sq(r['value'])}"
        if r['source']=='page':o['page'].append(f"Book 1, {r.get('chapter')}:{r.get('line')}: {z} \"{sq(r.get('quote'))}\"")
        elif r['source']=='ruling':
            if r.get('from') in done or r['id'] in done:continue
            bk=str(r.get('book'));o['later' if bk.isdigit() and int(bk)>2 else 'rule'].append(('[filed under Book '+bk+'] ' if bk.isdigit() and int(bk)>2 else '')+f"{r.get('from') or 'ruled '+str(r.get('ruled'))}, {z}"+(f' Joe: "{sq(r.get("quote"))[:220]}"' if r.get('quote') else ''))
        elif r['source']=='draft':o['old'].append(f"{r.get('chapter')}:{r.get('line')}: {z}")
        else:o['plan'].append(f"{r.get('file')}: {z}")
    s={1:[],2:[]}
    for e in EV:
        for bk in s:
            g=[x for x in e['seen'] if x['k']=='s' and x['b']==bk and P<=set(x['who'])]
            if g:s[bk].append(f"{e['at']} {e['title']} ({'Book 1, ' if bk==1 else 'Book 2, '}{g[0]['c']}:{g[0]['a']}{'-'+str(g[0]['z']) if g[0]['z']!=g[0]['a'] else ''})")
    o['s1'],o['s2']=s[1],s[2]
    return o
HD=(('page',"Between them on Book 1's pages"),('know',"What one learns of the other on Book 1's pages (a reader's summary, the quote is from the page)"),('rule',"Joe's rulings between the two (summary by a reader, then Joe's words or the words Joe approved)"),('squad','Said of the whole squad, so true of these two only as part of it'),('draft','Book 2, first draft shots'),('s1','Scenes they are both in, Book 1'),('s2','Scenes they are both in, Book 2 first draft'),('later','Later books, NOT yet true at the end of Book 2'),('run','Book 3, the actual run so far. Not counted until Book 3 is laid out'),('test','The Book 3 test run only. NOT the book, not counted'),('old','The old 19-chapter Book 2 draft, since set aside'),('plan','Old planning files. Many are out of date; no ruling of Joe\'s stands behind them'))
lines=lambda o:len({re.sub(r'^Book 1, 0?(\w+):(\d+).*',r'\1:\2',x,flags=re.S) for x in o['page']+o['know']})   # one page line counts once, however many entries sit on it
solid=lambda o:lines(o)+len({x.split(' ')[0].strip(':,') for x in o['rule']})
def page(a,b,plan=True):
    o=look(a,b);t=[f'# {NAME[a]} and {NAME[b]}','',f"On record between the two themselves: {lines(o)} lines from Book 1's pages, {len(o['rule'])} from Joe's rulings, {len(o['draft'])} from Book 2's first draft. Scenes together: {len(o['s1'])} in Book 1, {len(o['s2'])} in Book 2's first draft. Old files: {len(o['plan'])+len(o['old'])}.",'']
    for k,h in HD:
        if not o[k]:continue
        t+=['## '+h,'']
        if k in('plan','old') and not plan:t+=[f'{len(o[k])} lines. Add --plan to see them.','']
        else:t+=['- '+x for x in o[k]]+['']
    return '\n'.join(t),o
def go():
    if '--read' in sys.argv and not bad:open('tags/pairs_read.txt','w').write('\n'.join(sorted(rd|set(new)))+'\n');new.clear()
    if bad or new:
        print('\n'.join('! '+x for x in bad+([f'rulings naming two of the cast, not yet read for pairs (add a line to tags/pairs.txt, or run --all --read if none is about two people): {", ".join(new)}'] if new else [])));sys.exit(1)
    os.makedirs('out_pairs',exist_ok=True)
    for f in glob.glob('out_pairs/*.md'):os.remove(f)
    X={}
    for x,y in itertools.combinations(CAST,2):
        t,o=page(NUM[x],NUM[y]);open(f'out_pairs/{x}_{y}.md','w').write(t+'\n');X[x,y]=o
    none=[k for k,o in X.items() if not solid(o)];thin=[k for k,o in X.items() if 0<solid(o)<3]
    nm=lambda k:f"{k[0].title()} and {k[1].title()}".replace('Secdef','SecDef')
    def why(k):
        o=X[k];g=[]
        if o['squad']:g.append(f"{len(o['squad'])} said of the whole squad")
        if o['s1']:g.append(f"{len(o['s1'])} Book 1 scenes together")
        if o['s2'] or o['draft']:g.append(f"{len(o['s2'])} Book 2 draft scenes together")
        if o['later']:g.append(f"{len(o['later'])} for later books")
        if o['old'] or o['plan']:g.append(f"{len(o['old'])+len(o['plan'])} old-file lines")
        return ', '.join(g) or 'nothing anywhere'
    t=['# Any two of the Book 3 cast','','What is on record between each two people as of the end of Book 2, with where each fact comes from. One page a pair, named FIRST_SECOND.md in the order below. For anyone else in the codex: `python3 ledger/serial/pair.py NAME NAME`.','',
     f"{len(CAST)} people, {len(X)} pairs: {len(X)-len(none)-len(thin)} with three or more facts, {len(thin)} thin (one or two), {len(none)} with none. A fact here is a Book 1 page line or a ruling of Joe's about those two. Scenes together, things said of the whole squad, Book 2's draft shots, later books and old files are shown on each page and are not counted.",'',
     'A pair with none may be right: some never meet. Counts are how much is filed, not how close they are. Setting weights is not done here. The Book 1 lines and the one-line summaries of rulings are one reader\'s picks. Two notes on names: the cast list is the one in BOOK3_PAIR_SHEET.md plus the Secretary of Defense; Geneva Windrow and Naima were avatars of Bellatrix and have their own entries, not folded into this one.','','## None','']+[f'- {nm(k)}: {why(k)}' for k in none]+['','## Thin','']+[f"- {nm(k)}: {solid(X[k])} on record; {why(k)}" for k in thin]+['','## All pairs','','| Pair | Book 1 pages | Joe\'s rulings | Whole squad | Book 2 draft shots | Scenes, Book 1 | Scenes, Book 2 draft | Later books | Old files |','|---|---|---|---|---|---|---|---|---|']
    for k,o in X.items():t.append(f"| [{nm(k)}]({k[0]}_{k[1]}.md) | {lines(o)} | {len(o['rule'])} | {len(o['squad'])} | {len(o['draft'])} | {len(o['s1'])} | {len(o['s2'])} | {len(o['later'])} | {len(o['old'])+len(o['plan'])} |")
    open('out_pairs/PAIRS.md','w').write('\n'.join(t)+'\n');print('pairs',len(X),'full',len(X)-len(none)-len(thin),'thin',len(thin),'none',len(none))
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[:2]!='--']
    if '--all' in sys.argv:go()
    elif len(a)==2:
        for x in bad:print('!',x)
        print(page(n(a[0]),n(a[1]),'--plan' in sys.argv)[0])
    else:print(__doc__)
