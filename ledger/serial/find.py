#!/usr/bin/env python3
# One list of every thing in the codex, the other words people use for it, and the page it's on. Writes out_find/START_HERE.md and out_find/FIND.md.
# Other words come from the match words in the registers and from tags/also_called.txt. Run after the books are built.
import os,glob,json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
al={}
for f in('register.txt','register_b2.txt','register_craft.txt','classes.txt'):
    if os.path.exists(f):
        for l in open(f):
            p=l.rstrip('\n').split('|')
            if len(p)>3 and l[0]!='#':
                w=p[3] if f=='classes.txt' else p[4] if len(p)>4 else ''
                al.setdefault(p[0],[]).extend(x.strip() for x in w.split('/') if x.strip())
num=[l.rstrip('\n').split('\t') for l in open('numbers.tsv') if l[0]!='#'];keys={n[2] for n in num}
for l in open('tags/also_called.txt'):
    if l[0]=='#' or '|' not in l:continue
    k,w=[x.strip() for x in l.split('|',1)]
    if k not in keys:print('! also_called:',k,'is not a thing with a number');continue
    al.setdefault(k,[]).extend(x.strip() for x in w.split(','))
pg={}
for n,d in [(1,'out')]+[(i,f'out_book{i}') for i in range(2,8)]:
    for f in glob.glob(d+'/things/*.md'):
        pg.setdefault(os.path.basename(f).split('_')[0],[]).append((n,f'book{n}/things/'+os.path.basename(f)))
os.makedirs('out_find',exist_ok=True);rows=[];miss=0;run=set(__import__('re').findall(r'\b(\d{3}-P?\d+)\.3\.',open('out_book3/run/RUN.tsv').read()))
for s,n,k,_,name in [x[:5] for x in num]:
    c=f'{s}-{n}';p=sorted(pg.get(c,[]))
    if c in run:p.append((3,'book3/run/RUN.md'))
    if not p:miss+=1;continue
    aka=', '.join(dict.fromkeys(x for x in al.get(k,[]) if x.lower()!=name.lower()))
    rows.append((name.lower(),f"| {name.replace('|','/')} | {aka} | {c} | "+'; '.join(x[1] for x in p)+' |'))
rows.sort()
open('out_find/FIND.md','w').write(f'''# Find: every thing in the codex, and the other words for it

Search this page for your word, in any case. {len(rows)} things. The last column is where its pages are, one for each book it's in, under /mnt/project-files/codex/.
If your word isn't here, tell the thread "Build the Go Squad codex" the word, and it gets added.

| Thing | Also called | Number | Pages |
|---|---|---|---|
'''+'\n'.join(r[1] for r in rows)+'\n')
R=[json.loads(l) for l in open('../BOOKS.jsonl') if '"B-' in l[:12]]
R=[r for r in R if r['code']=='BK-1' and r.get('source')=='ruling']
cl=lambda x:str(x or '').replace('|','/').replace('\n',' ')
tb=lambda q:'| Ruling | Date | About | What | Joe\'s words |\n|---|---|---|---|---|\n'+'\n'.join(f"| {r['id']}{', replaced by '+r['superseded_by'] if r.get('superseded_by') else ', changed in part by '+cl(r['amended_by']) if r.get('amended_by') else ''} | {r.get('date','')} | {cl(r.get('field'))} | {cl(r.get('value'))} | {cl(r.get('quote'))} |" for r in q)+'\n'
on=[r for r in R if not r.get('superseded_by')];off=[r for r in R if r.get('superseded_by')]
open('out/RULINGS_B1.md','w').write(f'''# Rulings filed for Book 1, plot and writing style

{len(on)} in force, {len(off)} replaced, newest first. From ledger/BOOKS.jsonl, rows filed for Book 1 only. Rulings filed for the whole series are with Book 2's. A ruling here doesn't mean the pages have been changed; the row says so where that's known.

## In force

{tb(on[::-1])}'''+(f'''
## Replaced

{tb(off[::-1])}''' if off else ''))
last=max(json.loads(l)['id'] for l in open('../BOOKS.jsonl') if '"B-' in l[:12])
open('out_find/START_HERE.md','w').write(f'''# Look here first

Joe, Jan 1: "Anytime you have to look something up, make it a rule that you check the codex first. And if it's not there, then you look at raw text or source material." (B-1028)

Rulings are in through {last}.

1. Search FIND.md for your word: `grep -i "teleport" /mnt/project-files/codex/FIND.md`. It lists every thing, the other words for it, and its pages.
2. Nothing there? Search all the pages: `grep -ril "your word" /mnt/project-files/codex/book*`
3. Still nothing? Then read the source, and tell "Build the Go Squad codex" the word you searched for, so it's added.

| You want | Look in |
|---|---|
| What Joe ruled | book1/RULINGS_B1.md (writing style too), book2/BOOK_2_BEATS_AND_RULINGS.tsv, book3/BOOK_3_RULINGS.tsv |
| How Joe wants it written | search FIND.md for "writing style" (two entries, dialogue and narration); Book 1's are in book1/RULINGS_B1.md |
| Setups and payoffs | book1/SETUPS_AND_PAYOFFS.md, book2/SETUPS_AND_PAYOFFS_B2.md, book3/SETUPS_AND_PAYOFFS_B3.md (what's in and what isn't) |
| Book 3's moves, sentence by sentence, with who knows each one | book3/run/RUN.md |
| Who knows which secret when Book 3 ends | book3/WHO_KNOWS_AT_THE_END.md |
| Kain's election | book3/ELECTION_RUN_UP.md |
| What's between two people | pairs/PAIRS.md |
| When something happens | timeline/ |
| Limits on clones, translocating and Ahdia's time powers | /mnt/project-files/book3/notes/POWER_LIMITS_WORKING.md |

Book 1 is coded from its pages. Books 2 to 7 have no finished pages, so they're coded from Joe's rulings and the moves.
''')
print('find:',len(rows),'things; numbers with no page:',miss,'; rulings through',last)
