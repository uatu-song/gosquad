import json,chess,chess.pgn,collections,sys
n=sys.argv[1]; CAP=20
R=json.load(open(f'r{n}.json'))['rows']
g=chess.pgn.read_game(open(f'g{n}.pgn')); b=g.board()
NM={1:'pawn',2:'knight',3:'bishop',4:'rook',5:'queen',6:'king'}
ident={sq:('White' if p.color else 'Black')+' '+chess.square_name(sq)+' '+NM[p.piece_type] for sq,p in b.piece_map().items()}
allp=sorted(ident.values())
ev=[]
mvs=list(g.mainline_moves())
for i,r in enumerate(R):
    v=r['postnum']
    if v is None: v=(CAP if r['side']=='White' else -CAP)  # mate delivered
    ev.append(max(-CAP,min(CAP,v)))
start=0.0
S=collections.defaultdict(lambda:dict(moves=0,pm=0.0,best=None,worst=None))
for i,mv in enumerate(mvs):
    k=ident.pop(mv.from_square); s=S[k]; s['moves']+=1
    prev=ev[i-2] if i>=2 else start
    d=(ev[i]-prev)*(1 if i%2==0 else -1)
    s['pm']+=d
    if s['best'] is None or d>s['best'][0]: s['best']=(d,R[i]['tag']+' '+R[i]['san'])
    if s['worst'] is None or d<s['worst'][0]: s['worst']=(d,R[i]['tag']+' '+R[i]['san'])
    if b.is_capture(mv): ident.pop(mv.to_square,None)
    if b.is_castling(mv):
        r=chess.square_rank(mv.from_square); kf=chess.square_file(mv.to_square)
        rf,rt=(7,5) if kf==6 else (0,3); ident[chess.square(rt,r)]=ident.pop(chess.square(rf,r))
    ident[mv.to_square]=k; b.push(mv)
L=[f"# {n}-move game: plus/minus by piece","",
"Per piece until people are assigned; a person's line is the sum of their pieces.","",
"**How it is counted.** For each move: the engine's score for that piece's side after the move, minus the score after that side's previous move. So if the other side errs and you play the right answer, you bank the gain. If you err, you bank the loss. A good move from behind that brings the score back toward level is a plus. Checkmate counts as 20; scores are capped at 20 either way.","",
"Stockfish 16, depth 22, same run as the game report.",""]
for col in ("White","Black"):
    tot=sum(S[k]['pm'] for k in allp if k.startswith(col))
    L+=[f"## {col} (side total {tot:+.1f})","","| Piece | Moves | Plus/minus | Best move | Worst move |","|---|---|---|---|---|"]
    for k in sorted([k for k in allp if k.startswith(col)],key=lambda k:-S[k]['pm']):
        s=S[k]
        if not s['moves']: L.append(f"| {k.split(' ',1)[1]} | 0 | 0.0 | | |"); continue
        L.append(f"| {k.split(' ',1)[1]}{' (flag)' if 'king' in k else ''} | {s['moves']} | {s['pm']:+.1f} | {s['best'][1]} ({s['best'][0]:+.1f}) | {s['worst'][1]} ({s['worst'][0]:+.1f}) |")
    L.append("")
open(f'PLUS_MINUS_{n}.md','w').write("\n".join(L)); print("\n".join(L[8:]))
