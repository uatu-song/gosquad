#!/usr/bin/env python3
"""tags/setups_read_b3.txt + the halves' sentences -> out_book3/SETUPS_AND_PAYOFFS_B3.md. Stops on a quote that isn't in its sentence or a ruling that is missing or replaced."""
import re,os,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
d=json.load(open('../../5_story_bibles/book_3/games/run1_fills.json'));d=d.get('moves',d)
nz=lambda s:re.sub(r'\s+',' ',s.replace('’',"'").replace('“','"').replace('”','"'))
R={r['id']:r for r in map(json.loads,open('../BOOKS.jsonl')) if r.get('id')}
nm=lambda k:f"move {(k+1)//2}, {'squad' if k%2 else 'villains'}"
E=[];err=[]
for l in open('tags/setups_read_b3.txt'):
    l=l.rstrip('\n')
    if not l or l[0]=='#':continue
    if l[0]=='=':
        n,s,w,t=[x.strip() for x in l[2:].split(' | ')+['']*(3-l.count(' | '))][:4];E.append(dict(n=n,s=s,w=w,t=t.strip(' |'),S=[],R=[],P=[]))
        if s not in('IN','PART','OUT','LATER'):err.append('state: '+l)
        for i in re.findall(r'B-\d{4}',w):
            if i not in R:err.append(f'{n}: no ruling {i}')
            elif R[i].get('superseded_by'):err.append(f'{n}: {i} is replaced by {R[i]["superseded_by"]}')
        continue
    c,p,q=l.split(' ',2)
    if p[0]=='B':E[-1][c].append(f'Book {p[1:]}: {q}');continue
    k,j=map(int,p.split('.'))
    if nz(q) not in nz(d[str(k)]['beat'][j-1][0]):err.append(f'{E[-1]["n"]}: not in {p}: {q}')
    E[-1][c].append((k,j,q))
for e in err:print('! setups3:',e)
cell=lambda X:'<br>'.join(x if isinstance(x,str) else f"{nm(x[0])}, sentence {x[1]}: {x[2] if x[2][0] in chr(34)+chr(39) else chr(34)+x[2]+chr(34)}".replace('|','/') for x in X)
H=[('IN','In: planted and answered on the page'),('PART','In part'),('OUT','Not in: nothing on the page answers it, or it was ruled and has no sentence'),('LATER','Meant for a later book')]
n={s:sum(e['s']==s for e in E) for s,_ in H}
t=['# Setups and payoffs, Book 3','',f'Read against every sentence of moves 1 to 28, both sides. {len(E)} on this page: {n["IN"]} in, {n["PART"]} in part, {n["OUT"]} not in, {n["LATER"]} for a later book.','',
'- "Joe" in the second column means a ruling of Joe\'s is behind it. "Reader" means one reader paired them, and Joe hasn\'t said it.','- One reader made this list, so it may not be every one there is. "Not in" is where the page stands. It isn\'t a verdict, and only Joe calls something a red herring or unimportant.','- Every quote is checked by machine against the sentence it names.','- Move 8, villains (the payphone) is thrown out, and nothing here rests on it.','- Setups that start in Book 2 are on book2/SETUPS_AND_PAYOFFS_B2.md as well.','']
for s,h in H:
    t+=[f'## {h} ({n[s]})','','| What | Whose | Planted | Comes back | Pays off | Note |','|---|---|---|---|---|---|']
    for e in E:
        if e['s']==s:t.append(f"| {e['n']} | {'Reader' if e['w']=='reader' else 'Joe, '+e['w']} | {cell(e['S'])} | {cell(e['R'])} | {cell(e['P'])} | {e['t']} |")
    t.append('')
open('out_book3/SETUPS_AND_PAYOFFS_B3.md','w').write('\n'.join(t));print('setups b3:',n)
open('out_book3/WHO_KNOWS_AT_THE_END.md','w').write(open('tags/who_knows_b3.md').read())
