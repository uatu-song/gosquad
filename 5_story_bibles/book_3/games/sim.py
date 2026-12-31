import random,collections,itertools,statistics,json
pm={}; side='White'
for l in open('PLUS_MINUS_28.md'):
    if l.startswith('## Black'): side='Black'
    if l.startswith('| ') and 'Piece' not in l and '---' not in l:
        c=[x.strip() for x in l.strip('|\n').split('|')]
        if '(flag)' in c[0]: continue
        pm[(side,c[0])]=float(c[2])
W={k[1]:v for k,v in pm.items() if k[0]=='White'}; B={k[1]:v for k,v in pm.items() if k[0]=='Black'}
# exact distribution of one person's score: all 455 triplets
def dist(D):
    return sorted(round(sum(D[x] for x in t),1) for t in itertools.combinations(D,3))
dw=dist(W); db=dist(B)
def bands(d,edges):
    out=collections.Counter()
    for v in d:
        for lab,lo,hi in edges:
            if lo<=v<hi: out[lab]+=1
    return {k:round(100*v/len(d),1) for k,v in out.items()}
print('W',len(dw),bands(dw,[('<=-19',-99,-19),('-7..-2',-19,-2),('-2..2',-2,2),('2..5',2,5),('>5',5,99)]),statistics.median(dw),min(dw),max(dw))
print('B',bands(db,[('>30',30,99),('0..2',0,30),('-3..0',-3,0),('<-3',-99,-3)]),statistics.median(db),min(db),max(db))
rng=random.SystemRandom(); N=100000
hold=collections.Counter(); qh=collections.Counter(); unused=[]; pos=collections.Counter(); spread=[]
wk=list(W); bk=list(B)
for _ in range(N):
    sq=[rng.sample(wk,3) for _ in range(11)]; en=[rng.sample(bk,3) for _ in range(5)]
    hold[sum('e2 pawn' in t for t in sq)]+=1; qh[sum('d8 queen' in t for t in en)]+=1
    unused.append(15-len(set(x for t in sq for x in t)))
    sc=[sum(W[x] for x in t) for t in sq]; pos[sum(s>0 for s in sc)]+=1
    # does the pawn-holder also hold the rook (hero and goat)?
print({k:round(100*v/N,1) for k,v in sorted(hold.items())}); print({k:round(100*v/N,1) for k,v in sorted(qh.items())})
print(statistics.mean(unused), {k:round(100*v/N,1) for k,v in sorted(pos.items())})
# among pawn holders: partner pieces effect: P(also a1 rook)= 
print('pawn+rook', 13/ (14*13/2), )
