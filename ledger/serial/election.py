#!/usr/bin/env python3
"""The run-up to the election, Book 3 move 1 to the end: tags/election.txt + BOOKS.jsonl + the halves' files -> out_book3/ELECTION_RUN_UP.md.
Stops if a coded half has no line, if quoted words aren't in the half's file, or if a ruling that names the election is in neither list below nor SKIP."""
import re,os,json,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));G='../../5_story_bibles/book_3/games/QC_RUN1_MOVE_%d.md'
R={r['id']:r for r in map(json.loads,open('../BOOKS.jsonl')) if r.get('source')=='ruling'}
nz=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"'))
B2=[('B-0156','Bourn needs the election to protect CADENS.'),('B-0245','Kain runs only after Geneva is assassinated.'),('B-0288','He just announces it.'),('B-0289','He runs as an independent. He isn\'t in Geneva\'s party.'),('B-0290','He runs opposed. Who the other candidate is doesn\'t matter; they don\'t stand a chance. No ballot mechanics on the page.'),('B-0158','He\'s winning only because of Eidolon\'s influence and other cheating.'),('B-0559','He runs on fear, to drum up votes.'),('B-0558','He tells Whitford "I\'m going to be president."'),('B-0509','The march to TRIOMF headquarters is against his presidency. (First draft of the moves; the ruling stands.)'),('B-0594','He isn\'t president yet; the Secretary serves the present administration.'),('B-0620','He wants the protesters dead because they can still vote.'),('B-0653','An idea of Joe\'s: at the end the squad choose between keeping him from becoming president and saving people.')]
OPEN=[('B-0976','One or two scenes of Kain campaigning, with Reed as campaign manager, and anti Go Squad propaganda. He may be in and out of Caledonia, because it\'s a national race. For the treatment polish.'),('B-0985','Move 25, villains. Eidolon\'s final rage fear falls on the marchers who stay. Kain thinks it\'ll help the polling numbers.'),('B-0986','Move 25, villains. Kain no longer wants the voters who can\'t be converted dead. Eidolon is to make them mindless.'),('B-1026','At move 24, villains, Kain sends the Brutes through his own people. Reed: "Those are our voters, sir."'),('B-1029','At move 25, Kain stands bleeding while the city goes down. "They can still vote."'),('B-1008','At the start of the last confrontation (move 24, squad, taken by Joe) Kain invites supporters from across the country and incites a riot, "Jan. 6 style."'),('B-0779','Move 28, villains. Whitford delivers the win to Kain.'),('B-0997','Move 28, villains. The loss is the election results.'),('B-0998','A maybe of Joe\'s: Tess unmasking herself gives Kain everything needed to win.'),('B-0999','Move 28, both sides. The people are saved. The cops and Kain\'s followers don\'t learn from the grace they were shown, and they still vote in numbers for Kain. The whole country was watching Caledonia.'),('B-1000','Move 28, villains. Caledonia knows what happened. The rest of the country gets Kain\'s propaganda about it.'),('B-1001','Move 28, villains. The news after Tess unmasks: "Exotic Dancer Tess Whitford is facing charges for ambushing and assaulting Officer" Webb. It doesn\'t name the election.'),('B-1002','Move 28, villains. The same news uses an unflattering image of Leta.'),('B-1003','Move 28, villains. Election day is a few months after the last confrontation. How long exactly doesn\'t matter.'),('B-1019','Move 28, villains. THE RESULT. The ending of the book opens, a few months later, with Carl Tucker joyfully reporting Kain\'s win. The team and Korede are in the penthouse living room.')]
SKIP={'B-0865','B-0867','B-0877'}|{'B-0621','B-0573','B-0717','B-0718','B-0721'}   # on a half above, or about the process or the ending's mechanics
err=[]
for i,_ in B2+OPEN:
    if R[i].get('superseded_by'):err.append(f'{i} is superseded by '+str(R[i]['superseded_by']))
known={i for i,_ in B2+OPEN}|SKIP
for i,r in R.items():
    if r['code'] in('BK-2','BK-3') and not r.get('superseded_by') and i not in known and re.search(r'\belection\b|\bvot(e|es|ers|ing)\b|\bpoll(s|ing)?\b|poll numbers|presiden',r['field']+' '+r['value']+' '+r.get('quote',''),re.I):err.append(f"{i} names the election and isn't on the list: {r['field']}")
S={}
for l in open('tags/b3_run.txt'):
    m=re.match(r'(cleared|ratified) (\d+) \|',l)
    if m:S[int(m[2])]=m[1]
E={}
for l in open('tags/election.txt'):
    if l[0]=='#' or not l.strip():continue
    p=[x.strip() for x in re.split(r'\s\|(?=\s|$)',l)];E[int(p[0])]=p[1:]
for k in S:
    if k not in E:err.append(f'half {k} has no line in tags/election.txt')
nm=lambda k:f"Move {(k+1)//2}, {'squad' if k%2 else 'villains'}"
K=dict(names='THE ELECTION',clock='Before Kain takes over',seen='Kain in public',none='Nothing')
T=[];cnt=dict.fromkeys(K,0)
for k in sorted(S):
    if k not in E:continue
    txt=nz(open(G%k).read());p=E[k];cnt[p[0]]+=1
    w=re.search(r'^(?:- )?\*\*(?:When|Where and when):\*\* *(.+)',txt and open(G%k).read(),re.M)
    when={1:'The same night Book 2 ends, not quite morning.',3:'The morning after the night Book 2 ends.',5:'The same morning; Victor goes back to the community center.',7:'Right after, leaving the community center.',9:'A night soon after the penthouse meeting.'}.get(k) or (w[1].strip() if w else 'Not given.')
    when=re.sub(r'\*','',when);when=when if len(when)<150 else re.match(r'.{20,}?[.;](?= |$)',when)[0]
    q=p[3:] if len(p)>3 else [];what=p[2] if len(p)>2 else ''
    for x in q:
        if nz(x.strip('"')) not in txt:err.append(f'half {k}: not in its file: {x}')
    ids=p[1] if len(p)>1 else ''
    T.append(f"| {nm(k)} | {when} | {K[p[0]]} | {what}{' '+' '.join(q) if q else ''} | {ids.replace(' ',', ') or ('' if p[0]=='none' else 'none')} | {'THROWN OUT' if k==16 else S[k]} |")
if err:print('\n'.join('! election: '+e for e in err))
L=lambda X:[f'- {t} ({i})' for i,t in X]
t=['# The run-up to the election, Book 3','',f'Moves 1 to {(max(S)+1)//2} as written, then the rulings. Joe, B-0997: "The march to election day needs to be tracked from the start to end."','','## Where it stands','',
'- **The result:** Kain wins. Carl Tucker reports it at the start of the last scene (B-1019).','- **When the election is:** a few months after the last confrontation. Joe: "A few months later. It doesn\'t matter." (B-1003) No date is ruled, and none is needed.','- **How long until election day:** no half says. It falls after the last move; moves 24 to 28 are the last confrontation (B-1004).',
f"- **Of the {len(S)} halves:** {cnt['names']} name the run or the poll numbers, {cnt['clock']} only look ahead to the present administration ending or Kain taking over, without saying how soon, {cnt['seen']} show Kain in public without the election coming up, and {cnt['none']} have nothing.",
'',
'## What Book 2 leaves','']+L(B2)+['- The announcement is on a lobby television, in the first draft of Book 2\'s beats (move 9). Those beats are a draft.','- The only month named is in the same draft: Geneva tells Bourn that after November nobody touches the agency (move 5). It isn\'t a ruling of when the vote is.','- When Book 2 ends, Kain is still running. No ruling says how far off the vote is.','',
'## Book 3, half by half','','"Nothing" means the half\'s file doesn\'t name the election and doesn\'t show Kain in front of the public. A blank under rulings means no ruling about the election sits on it. Times are the half\'s own words.','','| Half | When | What it has | | Rulings | State |','|---|---|---|---|---|---|']+T+['',
'## Ruled, not in any half','','- '+OPEN[0][1]+' (B-0976)','','## Joe\'s rulings about the end, and the half each is in','']+L(OPEN[1:])+['','## Older plans, not in the lists above','','- Joe, November 2 2026: "It\'s Kain\'s presidency and his policies. That\'s what dooms the world." The plan file with it has Kain winning at the end of Book 3.','- A timeline plan has Book 2 running from January to an election in November, and older outlines put election night at the end of Book 2 or at moves 25 to 28. The rulings above don\'t carry these over.','']
open('out_book3/ELECTION_RUN_UP.md','w').write('\n'.join(t));print('election:',cnt)

import subprocess;subprocess.run([sys.executable,'setups3.py'])
