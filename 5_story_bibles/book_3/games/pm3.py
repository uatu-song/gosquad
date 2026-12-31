import json,chess,chess.pgn,collections,sys,math
n=sys.argv[1]
R=json.load(open(f'r{n}.json'))['rows']
g=chess.pgn.read_game(open(f'g{n}.pgn')); b=g.board()
NM={1:'pawn',2:'knight',3:'bishop',4:'rook',5:'queen',6:'king'};VAL={1:1,2:3,3:3,4:5,5:9,6:0}
ident={sq:('White' if p.color else 'Black')+' '+chess.square_name(sq)+' '+NM[p.piece_type] for sq,p in b.piece_map().items()}
val={v:VAL[b.piece_at(sq).piece_type] for sq,v in ident.items()}
allp=sorted(ident.values())
def wp(v): return 100/(1+math.exp(-0.368208*v))   # standard win-chance curve, v in pawns, White's side
mvs=list(g.mainline_moves())
# A: win chance, game scored only on positions that are not a forced mate; B: same but through the end
ev=[]
for r in R:
    v=r['postnum']; 
    ev.append(None if v is None or abs(v)>=90 else v)
def run(mode):
    S=collections.defaultdict(lambda:dict(moves=0,pm=0.0,mat=0)); idn=dict(ident); bd=g.board()
    last={0:wp(0.2),1:wp(0.2)}
    for i,mv in enumerate(mvs):
        k=idn.pop(mv.from_square); s=S[k]; s['moves']+=1; side=i%2
        v=ev[i]
        if v is None:
            if mode=='A': cur=None
            else:
                pn=R[i]['postnum']; cur=100.0 if (pn is None and side==0) or (pn is not None and pn>0) else 0.0
        else: cur=wp(v)
        if cur is not None:
            d=(cur-last[side])*(1 if side==0 else -1); s['pm']+=d; last[side]=cur
        if bd.is_capture(mv):
            c=idn.pop(mv.to_square); s['mat']+=val[c]; S[c]['mat']-=val[c]
        if bd.is_castling(mv):
            r=chess.square_rank(mv.from_square); kf=chess.square_file(mv.to_square)
            rf,rt=(7,5) if kf==6 else (0,3); idn[chess.square(rt,r)]=idn.pop(chess.square(rf,r))
        idn[mv.to_square]=k; bd.push(mv)
    return S
A=run('A'); Bm=run('B')
out={k:(A[k]['moves'],round(A[k]['pm'],1),round(Bm[k]['pm'],1),A[k]['mat']) for k in allp}
json.dump(out,open(f'pm3_{n}.json','w'))
for col in ('White','Black'):
    print(col,'totals A %.1f B %.1f mat %d'%(sum(out[k][1] for k in allp if k.startswith(col)),sum(out[k][2] for k in allp if k.startswith(col)),sum(out[k][3] for k in allp if k.startswith(col))))
    for k in sorted([k for k in allp if k.startswith(col)],key=lambda k:-out[k][1]): print(f"  {k:18} moves {out[k][0]} A {out[k][1]:+6.1f}  B {out[k][2]:+6.1f}  material {out[k][3]:+d}")
