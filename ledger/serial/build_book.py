#!/usr/bin/env python3
"""A later book so far. Usage: build_book.py [N], N = 2 (default) to 7. Ratified shots, if the book has any, and every ruling in the
ledgers filed under it, numbered. Rulings are read live from ../*.jsonl, so running this again takes in new ones. Not page counts.
Item numbers are permanent (numreg.py). books.txt has the book list and the rows that were filed under an older book number.
Codes: thing.2.b01.600.001 = a ratified shot in chapter 1 (b00 = ratified, chapter not set); thing.2.r00.900.001 = a ruling (r00 = not
tied to a chapter); thing.2.p03.600.001 = a PROPOSED beat, numbered apart, written to its own file and left out of every total.
thing.2.v00.600.001 = a beat ratified PROVISIONALLY (holds the place, expected to change), counted apart in the same way.
Whether a section is ratified, provisional or proposed is read from its heading in the beats file, so ratifying one moves its rows by itself.
A thing that first came in through a beat or ruling has a P number, for good. Things names from every register_b*.txt."""
import re,sys,json,glob,os,io,csv,collections,contextlib,subprocess
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
buf=io.StringIO()
with contextlib.redirect_stdout(buf):
    try: exec(open('build.py').read())
    except SystemExit as e:
        if e.code: sys.stderr.write(buf.getvalue());raise
N=int(sys.argv[1]) if len(sys.argv)>1 else 2;CN[900]='Ruled';CN[880]='Holds piece'
old1={k for k in per if reg[k]['shelf']!=920 and not reg[k]['name'].startswith('Scene: ')}   # everything Book 1's pages have
bad=[];new=[];extra={}
import pieces,setups2
SB=f'setups_b{N}.txt';SE={}
for f in sorted(glob.glob('setups_b*.txt')):setups2.register(f,reg,bad,new)
for l in (l for f in sorted(glob.glob('register_b*.txt')) for l in open(f)):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    a=(l.split('|')+['']*5)[:5]
    if a[0][0]=='+':
        if a[0][1:] not in reg:bad.append('no Book 1 key '+a[0])
        extra[a[0][1:]]=a[4].split('/');continue
    if a[0] in reg:bad.append('key already in Book 1: '+a[0]);continue
    reg[a[0]]=dict(shelf=int(a[1]),name=a[2],old=a[3],al=[x for x in a[4].split('/') if x]);new.append(a[0])
EX={'c_police':['riotpolice','puller','riotshields','riotbatons','webb','ball','regcops','detective','sorecop','cordoncops','squintcop','ballcops','roundupcops','downcop','arenacops','punchcop','soundcannon','teargas','pepperballs','policevans','policebuses'],'c_patrol':['riotpolice','puller','webb','regcops','detective','sorecop','cordoncops','squintcop','ballcops','roundupcops','downcop','arenacops','punchcop'],'c_clones':['kainclones'],'c_triomf':['secoutfit','secjacket','rallyguards']}
CLS=[(k,m+EX.get(k,[])) for k,m in CLS]
D2,E2,M2=timeline.load(H+'/timeline/b2.txt',reg,bad,old=EV);D3,E3=timeline.load(H+'/timeline/ruled.txt',reg,bad)   # events, in story order
BY=collections.defaultdict(list)
for e in E2+E3:
    for i in e['by']:BY[i].append(e)
AT2={};TELL2=collections.defaultdict(list)
NOMATCH={k for k,_ in CLS}-{'c_police','c_triomf','c_tank','c_swat'}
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
BOOK={};MOVED={}
for l in open('books.txt'):
    l=l.strip()
    if not l or l[0]=='#':continue
    a=l.lstrip('= ').split('|')
    if l[0]=='=':MOVED[a[0]]=(a[1],a[2],a[3])
    else:BOOK[int(a[0])]=a[1:]
def bookof(id,b):
    b=str(b)
    if id in MOVED:
        if MOVED[id][0]==b:return MOVED[id][1],', '+MOVED[id][2]
        print(f'note: {id} was refiled in the ledger as {b}; its line in books.txt is not used')
    return b,''
# Book-wide first draft (tags/bN_draft.txt): Joe set the laid-out moves back to a draft. Labels only; codes and rows stay as they are.
ATT={}   # rulings whose words name nobody, tied by hand to whom they are about
for l in open(f'{H}/tags/attach.txt'):
    if l.strip() and l[0]!='#':ATT.setdefault(l.split()[0],[]).extend(l.split()[1:])
TESTR=set(re.findall(r'B-\d+',next(l for l in open(f'{H}/tags/b3_test.txt') if l.startswith('rulings '))))   # Joe's rulings for the test run alone
DF=f'{H}/tags/b{N}_draft.txt';DRAFT=os.path.exists(DF);DRID=set(re.findall(r'B-\d+',re.sub(r'(?m)^#.*','',open(DF).read()))) if DRAFT else set()
def dl(s):
    "ratified wording to first-draft wording, on lines the build writes itself"
    if not DRAFT:return s
    for a,z in (('Ratified shots coded','First-draft shots coded'),('In the ratified shots','In the first draft (not ratified)'),('In ratified shots','In first-draft shots'),('Beats ratified PROVISIONALLY','First-draft beats that were only holding a place'),('Ratified PROVISIONALLY, expected to change, counted apart','First draft, only holding a place, counted apart'),('Joe ratified these to hold the place and they are expected to change (B-0354).','Moves 8 to 11.'),('Provisional, counted apart','Placeholder, counted apart'),('Every beat laid out so far is ratified or ratified provisionally.','Nothing in the first draft is ratified.')):s=s.replace(a,z)
    return s
dsrc=lambda o:'first draft, ' if DRAFT and o[0]!=1 else ''
rows=[]   # order, slot, ref, key, concept, text, with. order[0]: 0 ratified shot, 1 ruling, 2 proposed beat, 3 provisionally ratified beat
PO={'':0,'PROPOSED':2,'PROVISIONAL':3};PS2={0:'',1:'',2:'PROPOSED',3:'PROVISIONAL'}
# sections of the beats file: words in the heading, tag letter, name, chapter it is filed under (0 = not set)
SECT=[('The debate (MOVE 2','D','debate',3),('The treatment','R','treatment',4),('Leah bails Victor out','S','station',0),('Move 3 and move 4','C','convention',0),('Move 5: Geneva','N','backstage scene',0),('Move 6: the speech','H','speech and shot',0),('Move 7: Ahdia','W','rewind',0),('Move 6 and 7, the rest','A','hall afterward',0),('Move 8:','M8','move 8',0),('Move 9:','M9','move 9',0),('Move 10:','M10','move 10',0),('Move 11:','M11','move 11',0),('Ruth confronts Tess','RT','Ruth and Tess confrontation',0),('Tess goes home','DN','dinner at Tess\'s',0),('The dress-up','DR','dress-up',0),('Moves 23 and 24, ONE CHAPTER','M23','moves 23 and 24',0),('Late night: Leah','LA','late night with Leah and Ahdia',0),*[(f'Move {i}:',f'M{i}',f'move {i}',0) for i in range(12,37)],('The tearing','T','tearing',0)]
ORD=[str(i) for i in range(1,4)]+['D','R','S','C','N','H','W','A','M8','M9','M10','M11','M12','M13','M14','RT','DN','DR','LA',*(f'M{i}' for i in range(15,37))]+[str(i) for i in range(4,90)]+['T']
BEATS={2:'../../5_story_bibles/book_2/structure/BEATS_FEAR_RESPONSE.md'}   # a later book: add its beats file here, its headings to SECT, tags/bN_beats.txt and tags/craft_bN/
MAYBE=set()   # beats Joe offered as a maybe inside a ratified section: kept with the PROPOSED ones, in no ratified total
stat=lambda c,n:'PROPOSED' if (c,n) in MAYBE and not INFO[c][0] else INFO[c][0]
want=[];ST={};INFO={};seen=set();nb=npr=npv=0
if N in BEATS:
    sec=None;head='';NOTE=collections.defaultdict(str)   # NOTE = text of a section outside its numbered beats
    for l in open(BEATS[N]):
        if l[0]=='#':
            head=l.strip();sec=None;m=re.match(r'## Chapter (\d+)',l);prop='PROVISIONAL' if 'RATIFIED PROVISIONALLY' in l else 'PROPOSED' if 'PROPOSED' in l or 'NOT ratified' in l else ''
            if m:sec=m[1];INFO[sec]=(prop,'shot',int(m[1]))
            for w,k,n,c in SECT:
                if re.match('#+ '+re.escape(w),l):sec=k;INFO[k]=(prop,n,c)
        m=re.match(r'(\d+[a-z]?(?:-[ivx]+)?)\. ',l)
        if m:
            if not sec:bad.append('numbered beats under a heading with no code: '+head[:80]);continue
            want.append((sec,craft.bn(m[1])));ST[want[-1]]=norm(l)
            if 'placed here as a maybe' in l:MAYBE.add(want[-1])
        elif l.startswith('   ') and want and want[-1][0]==sec:ST[want[-1]]+=norm(l)
        elif sec and l[0]!='#' and l.strip():NOTE[sec]+=norm(l)
    # proposed moves still being changed (tags/bN_wait.txt, one section letter per line): not coded yet, and named on the counts page. A ratified one is never skipped.
    W=f'tags/b{N}_wait.txt';WAIT=[c for c in (open(W).read().split() if os.path.exists(W) else []) if INFO.get(c,('',))[0]=='PROPOSED']
    want=[w for w in want if w[0] not in WAIT];ST={k:v for k,v in ST.items() if k[0] not in WAIT};NOTE={k:v for k,v in NOTE.items() if k not in WAIT}
    def place(c,n):
        _,nm,ch=INFO[c];p=stat(c,n)
        return (PO[p],ORD.index(c),n),{'':'b','PROPOSED':'p','PROVISIONAL':'v'}[p]+f'{ch:02d}',(p+' ' if p else '')+(f'shot {c}.{n}' if c.isdigit() else f'{nm} {n}')
    # the wording each beat had when its tags were last read; a beat reworded since then stops the build until it is reread (--reread SECTION.N ... or all)
    import hashlib
    F=f'tags/b{N}_wording.tsv';was=dict(l.split() for l in open(F)) if os.path.exists(F) else {};rr=sys.argv[sys.argv.index('--reread')+1:] if '--reread' in sys.argv else []
    for k,v in [*ST.items(),*(((c,'note'),x) for c,x in NOTE.items())]:
        i=f'{k[0]}.{k[1]}';h=hashlib.sha1(re.sub(r'\s+',' ',v).strip().encode()).hexdigest()[:12]
        if i in rr or 'all' in rr:was[i]=h
        elif was.get(i)!=h:bad.append(f'beat {i} is '+('reworded' if i in was else 'new')+f': reread its tags, craft tags and story time, then run with --reread {i}')
    was={i:h for i,h in was.items() if i.endswith('.note') and i[:-5] in NOTE or not i.endswith('.note') and (i.rsplit('.',1)[0],craft.bn(i.rsplit('.',1)[1])) in ST}
    open(F,'w').write(''.join(f'{i} {h}\n' for i,h in was.items()))
    seen=set()
    for l in open(f'tags/b{N}_beats.txt'):
        l=l.strip()
        if not l or l[0]=='#':continue
        n,r=l.split(' ',1);c,sh=n.split('.');sh=craft.bn(sh)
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
    # humor, devices, point of view, action in the shots (tags/craft_b2/). Point of view is not asked of PROPOSED beats.
    for c in dict.fromkeys(c for c,_ in ST):
        f=f'tags/craft_b{N}/{c}'
        if not os.path.exists(f):bad.append(f'{c} has no craft file');continue
        i=ORD.index(c)
        who=lambda a,b:list(dict.fromkeys(r[3] for r in rows if r[0][0]!=1 and r[0][1]==i and a<=r[0][2]<=b and CN[r[4]] in(CN[CON['act']],CN[CON['able']],CN[CON['say']],CN[CON['body']]) and reg[r[3]]['shelf'] in(100,190,195,510)))
        cr,_=craft.read(f,reg,lambda n:ST.get((c,n),''),[] if INFO[c][0]=='PROPOSED' else [s for d,s in ST if d==c and (d,s) not in MAYBE],bad,c,who)
        rows+=[(*place(c,n),k,co,t,list(w)) for n,k,co,t,w in cr]
    if N==2:timeline.attach_shots(E2+M2,want,rows,reg,place,CN,CON,bad,AT2,TELL2)
    nb,npr,npv=(sum(stat(c,n)==x for c,n in seen) for x in ('','PROPOSED','PROVISIONAL'))
if os.path.exists(SB):   # setups, returns and payoffs of the beats, and of rulings that have no beat yet
    SE=setups2.read(SB,N,reg,ST,craft,CH,line,stat,bad)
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
    t=norm(t)
    # the story treatments (the documents, and the threads that write them) are not Ahdia's CR-7 treatment
    t=re.sub(r"(?i)\b(?:the |this )?(?:(?:book \d|story) treatments?|treatment(?= polish| threads?\b)|treatments?'s|(?<=both )treatments|(?<=sheets and )treatments|(?<=in )the treatment(?= only|\.))",' ',t)
    u=re.sub(r'Ahdia[- ]Prime',' ',t)
    return [k for k,p in pat.items() if p.search(u if k=='ahdia' else '' if k=='parkstruct' and 'arena' in t.lower() or k=='pajamas' and 'joke' in t.lower() or k=='seed' and re.search('Seed the',t) and 'Hyper' not in t else t)]   # the arena's parking structure is not Book 1's
def evs(id):return [e['key'] for e in BY[id]]
def gather(N):
    """rulings of book N. Rulings for the whole series are numbered once, with Book 2, where they were first coded."""
    gone=[];pend=[];rul=[];other=0;ids=set();mov=0
    for r in J('BOOKS'):
        if r.get('source')!='ruling':continue
        b=re.match(r'BK-(\d+)',r['code']);bk,lb=bookof(r['id'],b[1]) if b else ('','')
        if bk=='series':b=None;bk=''   # a whole-series ruling filed under one book (books.txt)
        if bk!=str(N) and (bk or N!=2):other+=1;continue
        ids.add(r['id'])
        if r.get('superseded_by'):gone.append(r);continue
        if 'Nothing in them is canon' in str(r['value']):pend.append(r);continue   # only records that beats were proposed
        scope=f'Book {N}' if b or f'Book {N}' in str(r['field']) else 'series'
        m=re.match(r'chapter (\d+)',str(r['field']))
        ch=int(m[1]) if m else 0
        if not ch:
            c=[int(x['chapter']) for x in cat[r['id']] if str(x.get('code','')).startswith(f'CH-{N}-') and str(x.get('chapter')).isdigit()]
            ch=c[0] if c else 0
        ks=[key(c) for x in cat[r['id']] for c in codes(x)]+([key(r['code'])] if r['code'].startswith('CHR-') else [])+match(f"{r['value']} {r['field']}")+evs(r['id'])+[k for k in ATT.get(r['id'],[]) if k[0]!='-'];ks=[k for k in ks if '-'+k not in ATT.get(r['id'],[])]
        rul.append((r['id'],ch,scope,str(r['value']),ks,r.get('amended_by'),lb))
    for r in own:
        b,lb=bookof(r['id'],r.get('book'))
        if b not in((str(N),'0','series') if N==2 else (str(N),)):other+=1;continue
        ids.add(r['id'])
        v=str(r.get('value') or r.get('note') or r.get('how') or r.get('title') or '')
        if r.get('superseded_by'):gone.append(dict(r,value=v));continue
        if r.get('secret'):v=f"{r.get('who')}: {r.get('state','')}. {v}"
        rul.append((r['id'],0,f'Book {N}' if b==str(N) else 'series',v,[key(c) for c in codes(r)]+match(v)+evs(r['id']),r.get('amended_by'),lb))
    return rul,gone,pend,other,ids
rul,gone,pend,other,ids=gather(N)
# rulings filed elsewhere that name this book, or have a category row under it. Listed, never numbered here.
near=[]
if N>2:
    pt=re.compile(rf'Books? (?:\d+, )*(?:\d+,? and )?{N}\b')
    for r in J('BOOKS')+own:
        if r.get('source')!='ruling' or r['id'] in ids or r.get('superseded_by'):continue
        v=str(r.get('value') or r.get('note') or r.get('how') or r.get('title') or '')
        sib=[x for x in cat.get(r['id'],[]) if str(x.get('book'))==str(N)]
        lab=MOVED.get(r['id'],('','',''))[2]
        if pt.search(v+' '+str(r.get('field') or '')) or sib or f'or {N}' in lab:
            AR=ATT.get(r['id'],[]);near.append((r['id'],v,[k for k in dict.fromkeys([key(c) for x in cat.get(r['id'],[]) for c in codes(x)]+[key(c) for c in codes(r)]+match(v)+[k for k in AR if k[0]!='-']) if '-'+k not in AR],lab))
sercount=collections.Counter(k for x in gather(2)[0] if x[2]=='series' for k in set(x[4])) if N>2 else {}
nothing=[];nh=0
for i,(id,ch,scope,v,ks,am,lb) in enumerate(rul):
    ks=list(dict.fromkeys(ks))
    if not ks:nothing.append((id+(f' (changed in part by {am})' if am else '')+(' (Book 3 test run only)' if id in TESTR else ''),v))
    hold=', holding idea' if re.match('HOLDING|MAYBE \\(Joe|Holding idea|Holding: |Holding place:|Joe.s idea \\(|Alternate idea|Under the Ahdia-Prime idea|Holding \\(|Maybe \\(|Offered as a maybe|Joe thinks|Leaning',v) or re.search(r'so holding\.?$|\(holding\)',v) else ', open, not chosen' if re.match('OPEN[,: ]',v) else ', part of it a maybe' if 'MAYBE (not settled)' in v or re.search(r'as a maybe:|: holding\)|\bHolding; ',v) or re.search(r'(?<![\w\'])Maybe:|Offered as (?:maybes|questions)',v) else ''
    if id in('B-0532','B-0533'):hold=', chosen by Joe in B-0535'
    if id in('B-0530',):hold=', set aside by B-0535'
    if id in('B-0644','B-0817','B-0853','B-0885','B-0886','B-0907') or v.startswith(('An idea of Joe\'s, not yet a decision','A maybe of Joe\'s')):hold=', holding idea'
    if id=='B-1060':hold=', Joe\'s working assumption'
    if id in('B-1061','B-1065'):hold=', holding idea'
    if id=='B-0959':hold=', its maybe taken by Joe in B-0960'
    if id=='B-0967':hold=', its maybe taken by Joe in B-0968'
    if id=='B-0980':hold=', whose idea it is a maybe'
    if id=='B-0988':hold=', Joe suggests it, subject to change'
    if id=='B-0994':hold=', who says the first speech a maybe'
    if id=='B-0996':hold=', Diana doing the swap was an idea, replaced by B-1033'
    if id=='B-0998':hold=', a maybe'
    if id=='B-0989':hold=', the epilogue woman a maybe'
    if id=='B-0981':hold=', for now'
    if id=='B-0977':hold=', part of it a maybe'
    if id=='B-0978':hold=', still being workshopped'
    if id=='B-0976':hold=', for the treatment polish, not now'
    if id=='B-0501':hold=', locked with the rest of the journey by B-0504, some details still a maybe'
    if id in TESTR:hold+=', for the Book 3 test run only, not the book'
    if id in DRID:hold+=', about the first draft, no longer standing'
    nh+=hold==', holding idea'
    for k in ks:rows.append(((1,i),f'r{ch:02d}',id+('' if scope==f'Book {N}' else ', series')+lb+(f', changed in part by {am}' if am else '')+hold,k,900,v,[x for x in ks if x!=k]))
if SE:
    rn={x[0]:i for i,x in enumerate(rul)};rs={x[0]:x for x in rul}
    for k,e in SE.items():
        for x,co in setups2.T.items():
            G=collections.OrderedDict()
            for p in e[x]:
                if p['kind']!='page':G.setdefault(p['p'],[]).append(p)
            for q,g in G.items():
                t=' / '.join(f'"{p["q"]}"' for p in g)+(' (Joe: maybe)' if g[0]['maybe'] else '')+('' if not e['J']+e['A'] else ' (named by Joe)' if g[0]['joe'] else " (reader's pick)")+(f' (happens in {"a later book" if g[0]["at"]=="later" else "Book "+g[0]["at"]})' if g[0]['at'] else '')
                if isinstance(q,tuple):rows.append((*place(*q),k,co,t,[]))
                elif q in rn:rows.append(((1,rn[q]),f'r{rs[q][1]:02d}','ruling '+q,k,co,t,[]))
    # a ruling nobody has read for setups yet stops the build; --setups-read records that they were read
    F=f'tags/b{N}_rulings_read.txt';was=set(open(F).read().split()) if os.path.exists(F) else set()
    if '--setups-read' in sys.argv:was=set(rs);open(F,'w').write('\n'.join(sorted(was))+'\n')
    miss=[i for i in rs if i not in was]
    if miss:bad.append(f'rulings not yet read for setups and payoffs: {", ".join(miss)}. Read them, update {SB}, then run with --setups-read')
if N in pieces.DOC:
    HO,TR=pieces.load(N,H,reg,bad);rn={x[0]:i for i,x in enumerate(rul)};rs={x[0]:x for x in rul}
    def pr(i,k,co,t,w):
        if i not in rn:bad.append(f'pieces: {i} is not in force');return
        rows.append(((1,rn[i]),f'r{rs[i][1]:02d}','ruling '+i,k,co,t,w))
    for k,s,p,r,why,i in HO:
        q=pieces.key(s,p);o=('first','second','third')[r-1]
        pr(i,k,880,f'{o} piece'+(f': {why}' if why else ''),[q]);pr(i,q,880,f"{o} piece of {reg[k]['name']}",[k])
    for q,t in TR.items():pr(pieces.WORK[N],q,200,'its moves: '+t,[])
for k,mem in CLS:
    mem={m for m in mem if '@' not in m};at={}   # a chapter range is Book 1 only
    for r in rows:
        if r[3] in mem:at.setdefault(r[0],(r,[]))[1].append(r[3])
    have={r[0] for r in rows if r[3]==k and r[4]==900}
    rows+=[(o,r[1],r[2],k,900 if o[0]==1 else 120,r[5] if o[0]==1 else '',list(dict.fromkeys(m))) for o,(r,m) in at.items() if o not in have]
rows.sort(key=lambda r:(r[0],r[4]))
numreg.assign(reg,list(dict.fromkeys([r[3] for r in rows]+[k for x in near for k in x[2]]+list(SE))),bad,P=True)
O=f'{H}/out_book{N}';os.makedirs(O+'/things',exist_ok=True)
for f in glob.glob(O+'/things/*'):os.remove(f)
sr=collections.Counter();per=collections.defaultdict(list)
HD='code\tthing\tconcept\tsource\twhat\twith\tstory time\ttells of\n'
at2=lambda o,ref:', '.join(dict.fromkeys(e['at'] for e in BY[ref.split(',')[0].replace('ruling ','')])) if o[0]==1 else AT2[ORD[o[1]],o[2]]['at'] if o[0]!=1 and (ORD[o[1]],o[2]) in AT2 else ''
tl2=lambda o:'' if o[0]==1 else ', '.join(f"{e['at']} ({code(e['key'])})" for e in TELL2.get((ORD[o[1]],o[2]),[]))
nr={'':0,'PROPOSED':0,'PROVISIONAL':0}
with open(O+(f'/BOOK_{N}_BEATS_AND_RULINGS.tsv' if N in BEATS else f'/BOOK_{N}_RULINGS.tsv'),'w') as f,(open(O+f'/BOOK_{N}_PROPOSED.tsv','w') if N in BEATS else io.StringIO()) as g,(open(O+f'/BOOK_{N}_PROVISIONAL.tsv','w') if N in BEATS else io.StringIO()) as h:
    for x in (f,g,h):x.write(HD)
    for o,slot,ref,k,co,t,w in rows:
        p=PS2[o[0]];sr[k,co,p]+=1;c=f'{code(k)}.{N}.{slot}.{co}.{sr[k,co,p]:03d}';nr[p]+=1
        t=re.sub(r'\s+',' ',t);ws=', '.join(reg[x]['name'] for x in w)
        {'':f,'PROPOSED':g,'PROVISIONAL':h}[p].write('\t'.join([c,reg[k]['name'],CN[co],dsrc(o)+ref,t,ws,at2(o,ref),tl2(o)])+'\n');per[k].append((c,co,ref,t,ws,p,at2(o,ref)))
S=sorted(set(per)|{k for x in near for k in x[2]},key=NK)
for k in S:
    t=[f"# {code(k)} {reg[k]['name']}: Book {N} so far",'','Beats and rulings, not finished pages.' if N in BEATS else 'Rulings only, not pages. The moves Joe has ratified are counted in run/RATIFIED_COUNTS.md.' if N==3 else 'Rulings only. No pages and no beats of this book exist, so nothing here is a page count.','']
    for nm,sel in (('In the ratified shots',lambda o:o[1]!=900 and not o[5] and o[2][:7]!='ruling '),('Setups, payoffs and chess pieces that are ruled and sit in no beat',lambda o:o[2][:7]=='ruling '),('Rulings',lambda o:o[1]==900),('Ratified PROVISIONALLY, expected to change, counted apart',lambda o:o[5]=='PROVISIONAL'),('PROPOSED beats, not ratified, not in any total',lambda o:o[5]=='PROPOSED')):
        g=[o for o in per[k] if sel(o)]
        if g:t+=[f'## {dl(nm)} ({len(g)})','','| Code | Source | Concept | What | With |','|---|---|---|---|---|']+[f"| {o[0]} | {o[2]} | {CN[o[1]]} | {o[3].replace('|','/')} | {o[4]} |" for o in g]+['']
    g=[x for x in near if k in x[2]]
    if g:t+=[f'## Filed elsewhere and naming Book {N} ({len(g)}, not counted here)','']+[f"- {x[0]}{' ('+x[3]+')' if x[3] else ''}: {x[1]}" for x in g]+['']
    if N>2 and sercount.get(k):t+=[f'{sercount[k]} rulings for the whole series also name this. They are numbered once, on its page in book2/things.','']
    open(f"{O}/things/{code(k)}_"+re.sub(r'[^A-Za-z0-9]+','_',reg[k]['name']).strip('_')[:50]+'.md','w').write('\n'.join(t))
if SE:print('setups and payoffs',setups2.page(O+f'/SETUPS_AND_PAYOFFS_B{N}.md',N,SE,reg,code,INFO,len(rul),DRAFT))
if N in pieces.DOC:pieces.page(O+f'/PIECES_B{N}.md',N,HO,TR,reg,code)
if N==2:numreg.pointers(O+'/things',reg,code)
firm=[k for k in S if any(not o[5] for o in per[k])]
sect=lambda p:', '.join((f'chapter {c}' if c.isdigit() else ('' if INFO[c][1][:4]=='move' else 'the ')+INFO[c][1]+('' if INFO[c][2] else ' (chapter not set)'))+f' = {sum(x==c and stat(x,n)==p for x,n in seen)}' for c in INFO if any(x==c and stat(x,n)==p for x,n in seen))
t=['# Book 2 so far: '+('FIRST DRAFT of the beats, and the rulings' if DRAFT else 'beats and rulings, NOT finished pages'),'',*(['- Joe set the laid-out moves back to a draft on 2026-12-30 and started over from which character holds which chess pieces. Every shot counted here belongs to that first draft and none is ratified. Joe\'s own rulings, lines, setups and motives are still in force. Nothing was deleted. On the second pass, whatever in the draft still fits the new pieces is being kept (B-0572); the check against the pieces is in BEATS_FEAR_RESPONSE_PASS2.md, and none of it has been ratified again.'] if DRAFT else []),f'- Ratified shots coded: {nb}: {sect('')}.',f'- Beats ratified PROVISIONALLY: {npv}: '+(sect('PROVISIONAL') or 'none')+'. Joe ratified these to hold the place and they are expected to change (B-0354). They have their own column and their own file (BOOK_2_PROVISIONAL.tsv) and are in no other number here.',f'- PROPOSED beats coded: {npr}'+(f': {sect("PROPOSED")}. Joe has not ratified these. They have their own column and their own file (BOOK_2_PROPOSED.tsv) and are in no other number here.' if npr else '. Every beat laid out so far is ratified or ratified provisionally.'),f'- Rulings coded: {len(rul)} in force ({sum(x[2]=="Book 2" for x in rul)} for Book 2, {sum(x[2]!="Book 2" for x in rul)} for the series). {len(gone)} replaced rulings are left out of the counts and listed at the end. {nh} in force are holding ideas, marked so in the source column. {len(pend)} entry only records that beats were proposed and is not counted.',f'- Not here: {other} rulings filed under another book.','- Not here: page counts. No Book 2 page is coded. The older 19-chapter draft is not coded.','- Item numbers are permanent. A P number means the thing first came in through a beat or a ruling, not a page.',*([f'- Setups and payoffs, side by side: SETUPS_AND_PAYOFFS_B{N}.md.'] if SE else []),*([f'- Who holds which chess pieces: PIECES_B{N}.md.'] if N in pieces.DOC else []),'- Theme, humor, device, point-of-view and action tags on the shots are readings, not rulings.','']
if N not in BEATS:
    t=[f'# Book {N} so far: rulings only','',('- No pages of Book 3 exist. The moves Joe has ratified are counted in run/RATIFIED_COUNTS.md; what is counted here is rulings.' if N==3 else f'- No pages and no beats of Book {N} exist, so nothing here is a page count or a shot count.'),f'- Rulings coded: {len(rul)} in force, filed under Book {N}. {len(gone)} replaced.',f'- Filed elsewhere and naming Book {N}: {len(near)}, listed below and not counted.',f'- Rulings for the whole series apply here too. They are numbered once, in Book 2\'s files; the last column says how many name each thing.','- Planning files and chess games are not coded.','- Item numbers are the same in every book and permanent. A P number means the thing first came in through a beat or a ruling, not a page.',f'- About this book: {BOOK[N][2]}.'+(f' Game: {BOOK[N][1]}, a reading that Joe has not ruled in words.' if BOOK[N][1] else ''),'']
RAT=lambda k:[o for o in per[k] if o[1]!=900 and not o[5] and o[2][:7]!='ruling ']   # its rows in ratified shots
US=lambda sh:sorted({o[1] for k in S if reg[k]['shelf']==sh for o in RAT(k)})
FI=lambda k:next((o[2].replace('shot ','') for o in RAT(k)),'')
WARN=lambda sh:["**These totals are one reader's picks, not exact counts.** Which shots carry a "+{810:'theme',820:'joke',830:'device'}[sh]+' is a judgment.',''] if sh in(810,820,830) else []
if N in BEATS:
    sc=[c for c in INFO if any(x==c for x,_ in seen)];SR=collections.defaultdict(list)
    for k in per:
        for o in per[k]:
            if o[1]==900 or o[2][:7]=='ruling ':continue
            r=o[2][len(o[5])+1:] if o[5] else o[2]
            c=r[5:].rsplit('.',1)[0] if r[:5]=='shot ' else next((c for c in sc if r.rsplit(' ',1)[0]==INFO[c][1]),None)
            if c:SR[c].append((k,o))
            elif len(bad)<40:bad.append('section table: cannot place '+o[2])
    isc=lambda k,o:reg[k]['shelf'] in(630,640,820,830,840,850) or o[1] in(320,330,850,860,870)
    t+=['','## By section, in story-file order','','Every shot in a coded section has rows; the build stops if one has none. "Rows" are coded facts, "craft rows" are humor, device, point-of-view and action rows.','','| Section | Status | Shots | Rows | Craft rows | Point of view |','|---|---|---|---|---|---|']
    for c in sc:
        z=[(k,o) for k,o in SR[c]];pvw=list(dict.fromkeys('the narrator' if k=='narr' else reg[k]['name'] for k,o in z if o[1]==850))
        t.append(f"| {'chapter '+c if c.isdigit() else INFO[c][1]} | {'first draft'+(', placeholder' if INFO[c][0]=='PROVISIONAL' else ', proposed' if INFO[c][0] else '') if DRAFT else INFO[c][0].lower() or 'ratified'} | {sum(x==c for x,_ in seen)} | {sum(not isc(k,o) for k,o in z)} | {sum(isc(k,o) for k,o in z)} | {', '.join(pvw)} |")
    if WAIT:t+=['','Laid out and not coded yet, because the shots were still changing: '+', '.join(INFO[c][1] for c in WAIT)+'.']
cur=None
for k in S:
    if reg[k]['shelf']!=cur:
        cur=reg[k]['shelf'];t+=['',f'## {cur} {SH[cur]}','']+([*WARN(cur),'| Code | Name | First | In ratified shots | Rulings | Provisional, counted apart | Proposed, not counted | '+' | '.join(CN[u] for u in US(cur))+' |','|'+'---|'*(7+len(US(cur)))] if N in BEATS else ['| Code | Name | Rulings | Filed elsewhere, naming this book | Series rulings |','|---|---|---|---|---|'])
    a=len({o[2] for o in per[k] if o[1]!=900 and not o[5] and o[2][:7]!='ruling '});q=len({o[2] for o in per[k] if o[5]=='PROPOSED'});pv=len({o[2] for o in per[k] if o[5]=='PROVISIONAL'});b=sum(o[1]==900 for o in per[k])
    t.append(f"| {code(k)} | {reg[k]['name']} | {FI(k)} | {a or ''} | {b or ''} | {pv or ''} | {q or ''} | "+' | '.join(str(sum(o[1]==u for o in RAT(k)) or '') for u in US(cur))+' |' if N in BEATS else f"| {code(k)} | {reg[k]['name']} | {b or ''} | {sum(k in x[2] for x in near) or ''} | {sercount.get(k,'') or ''} |")
if N not in BEATS:t+=['',f'## Every ruling filed under Book {N}','']+[f"- {x[0]}{x[6]}{f' (changed in part by {x[5]})' if x[5] else ''}{' (Book 3 test run only)' if x[0] in TESTR else ''}: {x[3]}" for x in rul]+['',f'## Filed elsewhere and naming Book {N}, not counted','']+[f"- {x[0]}{' ('+x[3]+')' if x[3] else ''}: {x[1]}" for x in near]
if N in BEATS:
    gz=[k for k in reg if k not in per and k in old1]
    t+=['','## In Book 1 and not in Book 2 so far','',f'{len(gz)} of the {len(old1)} things coded in Book 1 are in no Book 2 shot or ruling yet, events and Book 1 action scenes left out. That says only that nobody has put them there.','']
    t+=['| Shelf | Things in Book 1 not here yet |','|---|---|']+[f"| {sh} {SH[sh]} | {sum(reg[k]['shelf']==sh for k in gz)} |" for sh in sorted({reg[k]['shelf'] for k in gz})]
    nm=sorted((c,k) for k in per for c in reg[k].get('old','').split() if re.match(r'[A-Z]+-',c))
    open(O+f'/NAMED_CODES_B{N}.md','w').write(f'# Named code to number, for everything in Book {N} so far\n\nThe other ledgers use named codes (CHR-, ITM-, SEC-...). Same thing, same number here.\n\n| Named code | Number | Thing |\n|---|---|---|\n'+''.join(f"| {c} | {code(k)} | {reg[k]['name']} |\n" for c,k in nm))
t+=['','## Rulings that name no one thing','','About method, tone or the book as a whole.','']+[f'- {i}: {v}' for i,v in nothing]+['','## Entries that only record beats being proposed, not counted','']+[f"- {r['id']}: {r['value']}" for r in pend]+['','## Replaced rulings, not counted','']+[f"- {r['id']}: {r['value']} (replaced by {r['superseded_by']})" for r in gone]
open(O+f'/BOOK_{N}_COUNTS.md','w').write('\n'.join(dl(x) if x[:4]!='- B-' else x for x in t)+'\n')
if N in BEATS:
    q=[l[2:].strip() for l in open(BEATS[N]) if l.startswith('> TO REVISIT')]
    if q:
        f=O+f'/BOOK_{N}_COUNTS.md';s=open(f).read().split('\n- ',1);open(f,'w').write(s[0]+''.join('\n- '+x for x in q)+'\n- '+s[1])
print('book',N,'named elsewhere',len(near),'| ratified shots',nb,'provisional',npv,'proposed beats',npr,'holding',nh,'provisional rows',nr['PROVISIONAL'],'proposed rows',nr['PROPOSED'],'proposed-only things',sum(1 for k in per if k not in firm),'rulings in force',len(rul),'replaced',len(gone),'proposal notes',len(pend),'other books',other,'rows',nr[''],'things',len(firm),'no thing',len(nothing))
if N==2:
    B1=collections.OrderedDict((e['key'],dict(e,all=[(k,1,c,a,z,w,'') for k,c,a,z,w in e['say']])) for e in EV)
    for e in M2:B1[e['key']]['all']+=[(k,2,c,a,z,w,stat(c,a)) for k,c,a,z,w in e['say'] if c in INFO]
    ev=[(e,1,DAYS) for e in B1.values()]+[(dict(e,all=[(k,2,c,a,z,w,stat(c,a)) for k,c,a,z,w in e['say']]),2,D2) for e in E2]+[(dict(e,all=[]),2,D2) for e in E3]
    numreg.assign(reg,[e['key'] for e in E3],bad,P=True)
    n,J=timeline.series(H+'/out_timeline',[x[0] for x in ev] and ev,reg,code,CN,lambda c:'chapter '+c+' shot' if c.isdigit() else INFO[c][1])
    print('events placed',len(J),dict(n))
if '--nouns' in sys.argv:   # second check: a name in a beat with no row for it there; and quoted lines with no speaks row
    hv=collections.defaultdict(set);sp=collections.defaultdict(str)
    for r in rows:
        if r[0][0]!=1:
            hv[r[0][1],r[0][2]].add(r[3])
            if r[4]==CON['say']:sp[r[0][1],r[0][2]]+=craft.Z(r[5])
    for (c,n),s in ST.items():
        i=(ORD.index(c),n)
        for k,p in pat.items():
            m=p.search(s)
            if m and k not in hv[i] and reg[k]['shelf']!=920:print('noun',f'{c}.{n}',k,'|',s[max(0,m.start()-45):m.end()+35].replace('\n',' '))
        for q in re.findall(r'"([^"]{3,})"',s.replace('“','"').replace('”','"')):
            if craft.Z(q)[:25] not in sp[i]:print('line',f'{c}.{n}','|',q[:150])
for b in bad:print('!',b)
sys.exit(1 if bad else 0)
