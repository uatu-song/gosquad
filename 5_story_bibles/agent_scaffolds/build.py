"""Builds the agent scaffolds. Board facts come from the PGN; everything else is in cast.py.
Needs python-chess. Run: python3 build.py"""
import chess, chess.pgn, collections, os, sys
from cast import BOOKS
HERE=os.path.dirname(os.path.abspath(__file__))
NAME={'P':'pawn','N':'knight','B':'bishop','R':'rook','Q':'queen','K':'king'}
def track(path):
    b=chess.pgn.read_game(open(path)).board(); g=chess.pgn.read_game(open(path))
    assert not g.errors
    at={s:('W' if p.color else 'B')+chess.square_name(s) for s,p in b.piece_map().items()}
    kind={v:NAME[b.piece_at(s).symbol().upper()] for s,v in at.items()}
    log=collections.defaultdict(list); fate={}; caps=[]
    for m in g.mainline_moves():
        n=b.fullmove_number; san=b.san(m); me=at.pop(m.from_square)
        assert not b.is_en_passant(m) and not m.promotion
        x=at.pop(m.to_square,None)
        if b.is_castling(m):
            r=chess.square_rank(m.to_square); k=chess.square_file(m.to_square)==6
            f,t=(7,5) if k else (0,3)
            rk=at.pop(chess.square(f,r)); at[chess.square(t,r)]=rk; log[rk].append((n,'castles',None))
        at[m.to_square]=me; log[me].append((n,san,x))
        if x: fate[x]=(n,me); caps.append((n,me,x))
        b.push(m)
    return kind,log,fate,caps,b.fullmove_number if b.turn==chess.BLACK else b.fullmove_number-1
for bk in BOOKS:
    kind,log,fate,caps,last=track(os.path.join(HERE,bk['pgn']))
    side=lambda p:'White' if p[0]=='W' else 'Black'
    label=lambda p:f"{side(p)}'s {p[1:]} {kind[p]}" if kind[p] not in('king','queen') else f"{side(p)}'s {kind[p]}"
    owners=collections.defaultdict(list)
    for c in bk['cast']:
        for p in c['pieces']: assert p in kind,(c['name'],p); owners[p].append(c['name'])
    out=[f"# {bk['title']}: character scaffolds\n",bk['intro'],"\n## The board in plain words\n","| Moves | What happens | Pressure on the story |\n|---|---|---|"]
    out+=[f"| {a} | {b} | {c} |" for a,b,c in bk['phases']]
    out+=["\n## Fixed for everyone\n"]+[f"- {x}" for x in bk['fixed']]
    out+=["\n## Meeting points\n","Everyone listed proposes separately, then builds one shared event. The lead speaks first.\n","| Moves | On the board | Lead | Also there | What must be agreed |\n|---|---|---|---|---|"]
    names={c['name'] for c in bk['cast']}
    for mv,bd,lead,also,q in bk['meet']:
        assert lead in names and set(also)<=names,(lead,also)
        out.append(f"| {mv} | {bd} | {lead} | {', '.join(also)} | {q} |")
    for c in bk['cast']:
        out+=[f"\n---\n\n## {c['name']}\n",f"**Shape:** {c['shape']}\n","**Your pieces**\n"]
        for p,why in c['pieces'].items():
            l=[e for e in log[p] ]; ms=sorted({e[0] for e in l}); took=[f"{label(e[2])} at {e[0]}" for e in l if e[2]]
            s="never moves" if not l else f"moves at {', '.join(map(str,ms))}"
            if took: s+="; takes "+", ".join(took)
            s+=f"; taken at {fate[p][0]} by {label(fate[p][1])}" if p in fate else "; still there at the end"
            cross="" if side(p)==c['side'] else " *(the other side's piece: read it, never steer it)*"
            sh=[o for o in owners[p] if o!=c['name']]
            out.append(f"- **{label(p)}**, {why}{cross}. On the board: {s}."+(f" Shared with {', '.join(sh)}." if sh else ""))
        for h,k in (("Fixed for you",'fixed'),("You know at the start",'knows')):
            out+=[f"\n**{h}**\n"]+[f"- {x}" for x in c[k]]
        out+=[f"\n**Want:** {c['want']}  \n**Blind spot:** {c['blind']}\n","**Openings to fill**\n","| Moves | Pressure | Question to answer with a plot point |\n|---|---|---|"]
        mine={n for p in c['pieces'] for n,_,_ in log[p]}|{fate[p][0] for p in c['pieces'] if p in fate}
        for mv,pr,q in c['open']:
            a,_,z=mv.partition('-'); rng=set(range(int(a),int(z or a)+1))
            assert max(rng)<=last,(c['name'],mv)
            if not rng&mine and 'quiet' not in pr.lower(): sys.exit(f"{bk['title']} {c['name']} {mv}: no piece acts")
            out.append(f"| {mv} | {pr} | {q} |")
        talk=collections.defaultdict(list)
        for n,a,x in caps:
            for p,o,verb in ((a,x,'you take'),(x,a,'you lose')):
                if p in c['pieces']:
                    for w in owners[o]:
                        if w!=c['name']:
                            talk[w].append(f"{n} ({verb} {label(o) if verb=='you take' else label(p)})")
        out+=["\n**Talk to**\n"]
        for w in sorted(talk,key=lambda w:-len(talk[w])): out.append(f"- {w}: move {'; '.join(dict.fromkeys(talk[w]))}")
        if not talk: out.append("- No captures touch you. Go to the meeting points that list you.")
        out+=[f"\n**Leave for Joe:** {c['joe']}"]
    txt="\n".join(out)+"\n"
    open(os.path.join(HERE,bk['out']),'w').write(txt)
    print(bk['out'],len(bk['cast']),'scaffolds',len(txt.split()),'words','unowned:',[p for p in kind if p not in owners])
