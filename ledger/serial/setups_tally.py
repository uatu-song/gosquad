#!/usr/bin/env python3
"""Write SETUPS_PASS_B1.md: setups, reminders and payoffs per chapter, before the pass (commit f7d911d) and now."""
import subprocess,collections,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def load(t):
    d=collections.defaultdict(collections.Counter)
    for l in t.split('\n')[1:]:
        r=l.split('\t')
        if len(r)>3:
            p=r[0].split('.')
            if p[3] in('630','635','640'):d[r[3].split(':')[0]][p[3]]+=1
    return d
old=load(subprocess.run(['git','show','f7d911d:./out/BOOK_1_OCCURRENCES.tsv'],capture_output=True,text=True).stdout);new=load(open('out/BOOK_1_OCCURRENCES.tsv').read())
t=['# Setups and payoffs pass, Book 1','','Every chapter was read start to finish for setups, reminders and payoffs. After that, earlier plants were looked for by searching the book for the words and objects in the payoffs; that part was a word search, not a second full read. Before this pass a setup or payoff could sit on a person instead of a named thread, and reminders were not coded at all.','','The page with every setup is SETUPS_AND_PAYOFFS.md.','','| Chapter | Before: setups | Before: payoffs | Now: plants | Now: reminders | Now: payoffs | Net added |','|---|---|---|---|---|---|---|']
T=[0]*6
for c in sorted(new,key=lambda c:(int(c.rstrip('ab')),c)):
    a,b=old[c],new[c];v=[a['630'],a['640'],b['630'],b['635'],b['640']];v.append(sum(v[2:])-sum(v[:2]));t.append(f'| {c} | '+' | '.join(map(str,v))+' |');T=[x+y for x,y in zip(T,v)]
t.append('| **Book 1** | '+' | '.join(map(str,T))+' |');open('SETUPS_PASS_B1.md','w').write('\n'.join(t)+'\n');print('\n'.join(t[8:]))
