import json,chess,chess.pgn,collections,sys
n=sys.argv[1]
R=json.load(open(f'r{n}.json'))['rows']
g=chess.pgn.read_game(open(f'g{n}.pgn')); b=g.board()
NM={1:'pawn',2:'knight',3:'bishop',4:'rook',5:'queen',6:'king'};VAL={1:1,2:3,3:3,4:5,5:9,6:0}
ident={sq:('White' if p.color else 'Black')+' '+chess.square_name(sq)+' '+NM[p.piece_type] for sq,p in b.piece_map().items()}
val={v:VAL[b.piece_at(sq).piece_type] for sq,v in ident.items()}
S=collections.defaultdict(lambda:dict(moves=0,gave=0.0,took=0,lost=0,big=[]))
for i,mv in enumerate(g.mainline_moves()):
    k=ident.pop(mv.from_square); s=S[k]; s['moves']+=1
    l=max(0,min(float(R[i]['loss'] or 0),10.0)); s['gave']+=l
    if l>=1.5: s['big'].append(R[i]['tag'])
    if b.is_capture(mv):
        c=ident.pop(mv.to_square); s['took']+=val[c]; S[c]['lost']=val[c]
    if b.is_castling(mv):
        r=chess.square_rank(mv.from_square); kf=chess.square_file(mv.to_square)
        rf,rt=(7,5) if kf==6 else (0,3)
        ident[chess.square(rt,r)]=ident.pop(chess.square(rf,r))
    ident[mv.to_square]=k; b.push(mv)
out=[]
for k in sorted(val, key=lambda k:(k[0]!='W', -(S[k]['took']-S[k]['lost']-S[k]['gave']))):
    s=S[k]; out.append((k,s['moves'],s['took'],s['lost'],round(s['gave'],1),round(s['took']-s['lost']-s['gave'],1),s['big']))
    print(f"{k:18} moves {s['moves']:2} took {s['took']:2} lost {s['lost']} gave {s['gave']:5.1f} net {s['took']-s['lost']-s['gave']:6.1f} {s['big']}")
json.dump(out,open(f'pm{n}.json','w'))
