import json,re,secrets,collections
rows=[l for l in open('PLUS_MINUS_28.md') if l.startswith('| ') and 'Piece' not in l]
pm={}; side='White'
for l in open('PLUS_MINUS_28.md'):
    if l.startswith('## Black'): side='Black'
    if l.startswith('| ') and 'Piece' not in l and '---' not in l:
        c=[x.strip() for x in l.strip('|\n').split('|')]
        if '(flag)' in c[0]: continue
        pm[(side,c[0])]=float(c[2])
W=[k[1] for k in pm if k[0]=='White']; B=[k[1] for k in pm if k[0]=='Black']
assert len(W)==15 and len(B)==15
squad="Ruth Tess Leah Victor Ben Ryu Ahdia Diana Leta Korede Bourn".split()
enemy=["Kain","Whitford","Eidolon","Bellatrix","Secretary of Defense"]
rng=secrets.SystemRandom()
sets=[]
for n in range(5):
    s={}
    for p in squad: s[p]=sorted(rng.sample(W,3))
    for p in enemy: s[p]=sorted(rng.sample(B,3))
    sets.append(s)
json.dump(sets,open('triplet_sets.json','w'),indent=1)
L=["# Book 3: five random triplet sets and where each person lands","",
"Real random draws, logged in `engine/triplet_sets.json`, not rerolled. Nothing here is an assignment.","",
"Rules used for the draw: each person gets three different pieces from their own side. Pieces can be shared between people, as in the triplet method. The two kings are left out because they are flags. A person's plus/minus is the sum of their three pieces from PLUS_MINUS_28.md.","",
"Who I put on which side is my assumption, not a ruling. Squad's side: Ruth, Tess, Leah, Victor, Ben, Ryu, Ahdia, Diana, Leta, Korede, Bourn. Enemy side: Kain, Whitford, Eidolon, Bellatrix, the Secretary of Defense. Jericho is left out.",""]
for n,s in enumerate(sets,1):
    L+=[f"## Set {n}","","| Person | Pieces | Plus/minus |","|---|---|---|"]
    for grp,col in ((squad,'White'),(enemy,'Black')):
        for p in sorted(grp,key=lambda p:-sum(pm[(col,x)] for x in s[p])):
            L.append(f"| {p} | {', '.join(s[p])} | {sum(pm[(col,x)] for x in s[p]):+.1f} |")
        L.append("| | | |")
    L.append("")
    hold=[p for p in squad if 'e2 pawn' in s[p]]; q=[p for p in enemy if 'd8 queen' in s[p]]
    L+=[f"Holds the squad's first pawn: {', '.join(hold) or 'nobody'}. Holds the enemy queen: {', '.join(q) or 'nobody'}.",""]
    print(n,'pawn:',hold,'queen:',q)
L+=["## The arithmetic behind any draw","",
"- Squad side: 15 pieces. One of them is worth minus 26.7; the other fourteen run from plus 3.6 to minus 2.6. Anyone holding the first pawn lands between about minus 31 and minus 20. Anyone without it lands between about plus 9 and minus 6.",
"- Enemy side: 15 pieces. The queen is worth plus 38.8; the rest run from plus 1.3 to minus 3.6. Anyone holding the queen lands near plus 35 to plus 40. Anyone without lands between about plus 2 and minus 8.",
"- With three pieces each, any one person has a 1 in 5 chance of holding a given piece. With eleven people on the squad's side, the chance nobody draws the first pawn is about 9 in 100. With five on the enemy side, the chance nobody draws the queen is about 1 in 3."]
open('BOOK3_RANDOM_TRIPLETS.md','w').write("\n".join(L))
# check ranges
ws=sorted(v for (c,k),v in pm.items() if c=='White' and k!='e2 pawn'); bs=sorted(v for (c,k),v in pm.items() if c=='Black' and k!='d8 queen')
print(sum(ws[-3:]),sum(ws[:3]),-26.7+sum(ws[-2:]),-26.7+sum(ws[:2]),sum(bs[-3:]),sum(bs[:3]),38.8+sum(bs[-2:]),38.8+sum(bs[:2]),0.8**11,0.8**5)
