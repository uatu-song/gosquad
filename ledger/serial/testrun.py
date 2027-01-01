#!/usr/bin/env python3
"""Book 3's played moves: the test run, and the actual run (add the word run). Each is coded apart from the book's totals. Test run source of what is coded: tags/b3_test.txt. Source of who knows what: the lists on each sentence in the played-moves file, read live.
  testrun.py                    rebuild out_book3/test_run/ ; stops if a cleared move's words changed since it was coded (--read records them after you reread)
  testrun.py run ...            the same for the actual run: tags/b3_run.txt, out_book3/run/. "cleared" = passed the quality board, Joe has not ratified it (slot pNN); "ratified" = Joe said yes (slot bNN)
  testrun.py who TESS --at 1    what Tess has been shown by the end of test move 1, both sides (add the word squad to stop at the squad's half): Books 1 and 2 (when.py), then the test moves
Codes are the usual ones with slot tNN (test move NN) where a chapter would be. Moves that have not cleared are listed and not coded."""
import re,os,sys,json,subprocess,collections
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H)
CON=dict(on=(100,'On the page'),feel=(240,'Mind'),bond=(500,'Relationship'),act=(600,'Acts'),use=(610,'Used'),know=(620,'Knows'),setup=(630,'Setup planted'),pay=(640,'Pays off'),fact=(200,'Fact'),body=(230,'Body'))
RUN='run' in sys.argv
TF,TAG,DIR,OUT,LAB=('tags/b3_run.txt','RUN','run','RUN','BOOK 3 RUN') if RUN else ('tags/b3_test.txt','TEST','test_run','TEST_RUN','TEST RUN')
T=[l.rstrip('\n') for l in open(TF) if l.strip() and l[0]!='#']
F=json.load(open(next(l[5:] for l in T if l.startswith('file '))))
# a thing that first comes in through a played move gets its permanent number here, once it has a line in register_b2.txt
have={l.split('\t')[2] for l in open('numbers.tsv') if l.count('\t')>3}
used={k for l in T for m in [re.match(r'\d+\.\d+ (\S+) \S+ \| .+?(?: \| (\S+))?$',l)] if m for k in m.groups() if k}-have
if used:
    import numreg
    rg={p[0]:dict(shelf=int(p[1]),name=p[2],old=p[3]) for p in(l.rstrip('\n').split('|') for l in open('register_b2.txt') if l.count('|')>3 and l[0] not in '#+')}
    no=[k for k in used if k not in rg];er=[]
    if no:sys.exit('! not in register_b2.txt: '+', '.join(no))
    numreg.assign({k:rg[k] for k in sorted(used)},sorted(used),er,P=True)
    if er:sys.exit('! '+'; '.join(er))
NO={}
for l in open('numbers.tsv'):
    s,i,k,*r=l.rstrip('\n').split('\t');NO[k]=(f'{s}-{i}',r[-1])
PEO={}   # names as the played-moves file writes them
for f in('out/NAMED_CODES.md','out_book2/NAMED_CODES_B2.md'):
    for m in re.finditer(r'\| CHR-(\S+) \| (\S+) \| (.+?) \|',open(f).read()):PEO[m[1].title()]=(m[2],m[3])
PEO['Secretary of Defense']=NO['secdef']
for k,ns in(('lieutenant',('Lieutenant','The lieutenant')),('sealstaffer',('Staffer','The staffer')),('dryowner',('Shop owner',)),('drycustomers',('Customers',)),('secdefaide',('The aide',)),('milkgirl',('The girl',)),('milkmother',('Her mother',)),('courtguards',('Two guards',)),('marchers3',('People in the square',)),('kainscientists',('Two scientists',)),('roofgunman',('The man on the roof',))):
    if k in NO:PEO.update({x:NO[k] for x in ns})   # people with no named code, as the played-moves file writes them
clr=collections.OrderedDict();SL={};held=[];rows=[];n=collections.Counter();bad=[]
def half(k):   # B-0801: a move is both sides' turns. Keys in the played-moves file count halves: 1 = move 1, squad; 2 = move 1, villains
    return f"{(int(k)+1)//2}, {'squad' if int(k)%2 else 'villains'}"
def add(who,mv,co,s,t,w=''):
    c,nm=CON[co];n[who[0],c]+=1;rows.append((f"{who[0]}.3.{SL.get(mv,'t')}{(int(mv)+1)//2:02d}.{c}.{n[who[0],c]:03d}",who[1],nm,f'{TAG} move {half(mv)}, sentence {s}',t,w))
for l in T:
    m=re.match(r'(cleared|ratified) (\d+) \| (\S+) \| (.+)',l)
    if m:
        clr[m[2]]=(m[3],m[4])
        if RUN:SL[m[2]]='p' if m[1]=='cleared' else 'b'
WD={(m[1],int(m[2])):m[3] for l in T for m in [re.match(r'withdrawn (\d+)\.(\d+) \| (.+)',l)] if m}   # sentences Joe took out, until the wording is corrected: shown struck, nothing coded from them
for mv in clr:
    B=F[mv]['beat']
    for l in T:
        m=re.match(rf'{mv}\.(\d+) (\S+) (\S+) \| (.+?)(?: \| (\S+))?$',l)
        if not m:continue
        if (mv,int(m[1])) in WD:continue
        if int(m[1])>len(B):bad.append(l+': no such sentence');continue
        add(NO[m[2]],mv,m[3],m[1],m[4],' '.join(NO[m[5]]) if m[5] else '')
    for i,b in enumerate(B,1):
        if (mv,i) in WD:continue
        if len(b)<3 and RUN:held.append((mv,i));continue
        if len(b)<3:bad.append(f'move {half(mv)}: sentence {i} has no list of who knows it');continue
        for p in b[2]:
            if p.startswith('everyone'):continue   # public: no row a person, and `who` counts it for all
            if p not in PEO:bad.append(f'move {half(mv)}: sentence {i}: {p} is not a name in the codex');continue
            add(PEO[p],mv,'know',i,b[0])
W=TF[:-4]+'_wording.json';now={mv:F[mv]['beat'] and [b[0] for b in F[mv]['beat']] for mv in clr};was=json.load(open(W)) if os.path.exists(W) else {}
if '--read' in sys.argv:json.dump(now,open(W,'w'),indent=1,ensure_ascii=False);was=now
for mv in now:
    if was.get(mv)!=now[mv]:bad.append(f'move {half(mv)}: is new or reworded since it was coded: reread it, fix {TF}, then --read')
if 'who' in sys.argv:
    w=sys.argv[sys.argv.index('who')+1];at=sys.argv[sys.argv.index('--at')+1];mv=int(at)*2-(1 if 'squad' in sys.argv else 0);g=next((v for k,v in PEO.items() if k.upper()==w.upper()),None) or sys.exit(w+': no such name')
    print(subprocess.run([sys.executable,'when.py','who',w,'--at','T5.2900.012'],capture_output=True,text=True).stdout)
    print(f'THEN, in the {LAB} through move {half(mv) if 'squad' in sys.argv else at+', both sides'}:')
    for k,b in F.items():
        if k.isdigit() and int(k)<=mv:
            for i,x in enumerate(b['beat'],1):
                if len(x)>2 and (k,i) not in WD and any(PEO.get(p)==g or p.startswith('everyone') for p in x[2]):print(f"  move {half(k)}, sentence {i}{'' if k in clr else ' (NOT CLEARED)'}: {x[0]}")
    sys.exit()
if bad:print('\n'.join('! '+b for b in bad));sys.exit(1)
O='out_book3/'+DIR;os.makedirs(O,exist_ok=True);open(O+f'/{OUT}.tsv','w').write('code\tthing\tconcept\tsource\twhat\twith\n'+''.join('\t'.join(r)+'\n' for r in rows))
t=['# Book 3, the actual run','','Moves as they clear. Slot `pNN` = cleared to go on (moves 1 to 10 by the quality board; from move 11, with no board score) and Joe has not ratified it, so it may change; `bNN` = ratified by Joe, counted in RATIFIED_COUNTS.md and on the timeline. Cleared moves are in no total and not on the timeline. Built by testrun.py run.',''] if RUN else ['# Book 3 test run','','A TEST, not the book. In no total, not canon. Built by testrun.py. Joe chose the test scene for move 1 for the actual run too (B-0797); that version is coded on the page for the actual run once it clears.','']
for mv,(at,how) in clr.items():
    t+=[f'## Move {half(mv)}: '+('thrown out by Joe, to be rewritten' if all((mv,i) in WD for i in range(1,len(F[mv]['beat'])+1)) else 'ratified' if SL[mv]=='b' else 'cleared, not ratified') if RUN else f'## Test move {half(mv)}','',f"Story time {at} (on the timeline). Ratified {how}." if SL.get(mv)=='b' else f"Story time {at} ({'provisional' if RUN else 'test only'}, not on the timeline). Cleared: {how}.",'']
    for i,b in enumerate(F[mv]['beat'],1):t+=[f"{i}. ~~{b[0]}~~",f"   WITHDRAWN: {WD[mv,i]}"] if (mv,i) in WD else [f"{i}. {b[0]}",f"   Known by: {', '.join(b[2])}." if len(b)>2 else '   Known by: not listed yet.']
    t+=['','| Code | Who | What kind | What | With |','|---|---|---|---|---|']+[f'| {r[0]} | {r[1]} | {r[2]} | {r[4]} | {r[5]} |' for r in rows if f'{TAG} move {half(mv)},' in r[3] and not(r[2]=='Knows' and r[4] in was.get(mv,[]))]+['']
t+=['## Not coded','']+[f'- Move {half(k)}: '+('written, not coded yet (coded when the Book 3 thread sends it).' if RUN else 'not cleared by the quality board.') for k in F if k.isdigit() and k not in clr]
open(O+f'/{OUT}.md','w').write('\n'.join(t)+'\n');print('actual run' if RUN else 'test run',': moves coded',[half(k) for k in clr],'rows',len(rows),*([f'no list of who knows: {[(half(a),b) for a,b in held]}'] if held else []))
if RUN:   # one document to count from, ratified halves only
    R=[r for r in rows if re.match(r'\S+\.3\.b',r[0])];C=collections.defaultdict(collections.Counter);NM={r[0].split('.')[0]:r[1] for r in R};US=[c for c in dict.fromkeys(v[1] for v in CON.values()) if any(r[2]==c for r in R)]
    for r in R:C[r[0].split('.')[0]][r[2]]+=1
    key=lambda c:(int(c.split('-')[0]),c.split('-')[1][0]=='P',int(re.sub(r'\D','',c.split('-')[1]) or 0))
    done=[half(k) for k in clr if SL[k]=='b'];tt=['# Book 3: counts from the moves Joe has ratified','','- Ratified: '+('; '.join('move '+d for d in done) or 'none')+'.','- Counted from the sentences of those halves, not from finished pages. Every other half is in no total here.',*(['- Counted here but in wording Joe has not seen yet (the heading of each in RUN.md says which sentences): '+'; '.join('move '+half(k) for k in clr if SL[k]=='b' and any('NOT YET SEEN BY JOE' in l for l in open('tags/b3_run.txt') if l.startswith(f'ratified {k} ')))+'.'] if any(l.startswith('ratified') and 'NOT YET SEEN BY JOE' in l for l in open('tags/b3_run.txt')) else []),'- "Knows" counts the sentences a person has been shown, plus what they are tagged as learning.','- The rows behind each number are in RUN.tsv: search the code and `.3.b`.']
    sh=None
    for c in sorted(C,key=key):
        if c.split('-')[0]!=sh:sh=c.split('-')[0];tt+=['',f'## {sh}','','| Code | Name | Total | '+' | '.join(US)+' |','|'+'---|'*(3+len(US))]
        tt.append(f'| {c} | {NM[c]} | {sum(C[c].values())} | '+' | '.join(str(C[c][u] or '') for u in US)+' |')
    open(O+'/RATIFIED_COUNTS.md','w').write('\n'.join(tt)+'\n');print('ratified:',done,'rows',len(R),'things',len(C));subprocess.run([sys.executable,'election.py'])
if not RUN and 'who' not in sys.argv:sys.exit(subprocess.run([sys.executable,'testrun.py','run']+[a for a in sys.argv[1:] if a=='--read']).returncode)
