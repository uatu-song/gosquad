import chess, chess.engine, chess.pgn, io, sys, json
N={chess.PAWN:"pawn",chess.KNIGHT:"knight",chess.BISHOP:"bishop",chess.ROOK:"rook",chess.QUEEN:"queen",chess.KING:"king"}
V={chess.PAWN:1,chess.KNIGHT:3,chess.BISHOP:3,chess.ROOK:5,chess.QUEEN:9,chess.KING:0}
def run(pgn,out):
    g=chess.pgn.read_game(io.StringIO(pgn)); b=g.board()
    eng=chess.engine.SimpleEngine.popen_uci("/usr/games/stockfish"); eng.configure({"Threads":4,"Hash":256})
    def ev(b):
        if b.is_checkmate(): return {"mate":0,"cp":None,"best":None}
        i=eng.analyse(b,chess.engine.Limit(depth=22)); s=i["score"].white(); pv=i.get("pv",[])
        return {"mate":s.mate(),"cp":s.score(),"best":b.san(pv[0]) if pv else None}
    def num(e):  # white pov pawns, mate clipped
        if e["mate"] is not None:
            if e["mate"]==0: return None
            return 99.0 if e["mate"]>0 else -99.0
        return e["cp"]/100
    def fmt(e):
        if e["mate"] is not None:
            if e["mate"]==0: return "checkmate"
            return ("White" if e["mate"]>0 else "Black")+f" mates in {abs(e['mate'])}"
        return f"{e['cp']/100:+.1f}"
    tr={}; at={}
    for sq,p in b.piece_map().items():
        k=("White" if p.color else "Black")+" "+chess.square_name(sq)+" "+N[p.piece_type]; tr[k]=[]; at[sq]=k
    rows=[]; pre=ev(b)
    for n,m in enumerate(g.mainline_moves()):
        side="White" if b.turn else "Black"; mvn=n//2+1; san=b.san(m); k=at.pop(m.from_square)
        tag=f"{mvn}{'' if b.turn else '...'}"
        first=len([t for t in tr[k] if 'TAKEN' not in t])==0
        desc=[]
        if b.is_castling(m):
            ks=m.to_square in (chess.G1,chess.G8)
            rf,rt={chess.G1:(chess.H1,chess.F1),chess.C1:(chess.A1,chess.D1),chess.G8:(chess.H8,chess.F8),chess.C8:(chess.A8,chess.D8)}[m.to_square]
            rk=at.pop(rf); tr[rk].append(f"{tag} castles to {chess.square_name(rt)}"); at[rt]=rk
            desc.append(f"{side} castles {'kingside' if ks else 'queenside'}: the king goes to {chess.square_name(m.to_square)} and the {rk.split(' ',1)[1]} comes to {chess.square_name(rt)}")
        else:
            d=f"{k} goes {chess.square_name(m.from_square)} to {chess.square_name(m.to_square)}"
            if first: d+=" (its first move)"
            desc.append(d)
        cap=None
        if m.to_square in at:
            cap=at.pop(m.to_square); tr[cap].append(f"{tag} TAKEN on {chess.square_name(m.to_square)} by {k}")
            desc.append(f"takes the {cap}")
        tr[k].append(f"{tag} {san}"); at[m.to_square]=k
        legal=b.legal_moves.count()
        b.push(m)
        if b.is_checkmate(): desc.append("checkmate")
        elif b.is_check(): desc.append("gives check")
        post=ev(b)
        w=sum(V[p.piece_type] for p in b.piece_map().values() if p.color); bl=sum(V[p.piece_type] for p in b.piece_map().values() if not p.color)
        a,c=num(pre),num(post)
        loss=None
        if a is not None and c is not None:
            loss=(a-c) if side=="White" else (c-a)
            # clip mate transitions
        verdict="best move" if pre["best"]==san else None
        if verdict is None and loss is not None:
            if pre["mate"] is not None and ((pre["mate"]>0)==(side=="White")) and not (post["mate"] is not None and ((post["mate"]>0)==(side=="White"))):
                verdict=f"MISSED A FORCED MATE (in {abs(pre['mate'])}, starting {pre['best']})"
            elif post["mate"] is not None and post["mate"]!=0 and ((post["mate"]>0)!=(side=="White")) and not (pre["mate"] is not None and ((pre["mate"]>0)!=(side=="White"))):
                verdict=f"BLUNDER: allows a forced mate in {abs(post['mate'])} (engine wanted {pre['best']})"
            elif loss>=3: verdict=f"BLUNDER, costs about {min(loss,30):.1f} (engine wanted {pre['best']})"
            elif loss>=1.5: verdict=f"serious mistake, costs about {loss:.1f} (engine wanted {pre['best']})"
            elif loss>=0.7: verdict=f"mistake, costs about {loss:.1f} (engine wanted {pre['best']})"
            elif loss>=0.3: verdict=f"small slip, {loss:.1f} (engine wanted {pre['best']})"
            else: verdict=f"fine (engine's first choice was {pre['best']})"
        rows.append(dict(tag=tag,side=side,san=san,desc=", ".join(desc),pre=fmt(pre),post=fmt(post),verdict=verdict or "",w=w,b=bl,cap=cap,check=b.is_check(),loss=loss,legal=legal,postnum=c))
        pre=post
    eng.quit()
    alive={v:chess.square_name(s) for s,v in at.items()}
    json.dump(dict(rows=rows,tracks=tr,alive=alive),open(out,"w"),indent=1)
if __name__=="__main__":
    run(open(sys.argv[1]).read(),sys.argv[2])
