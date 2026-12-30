"""Lists every dice roll point for each book, from cast.py and the games. Run: python3 roll_points.py"""
import chess, chess.pgn, collections, os
from cast import BOOKS
HERE = os.path.dirname(os.path.abspath(__file__))

# Openings whose outcome Joe or canon already decided. (book, character, moves): note
SET = {
 ("Book 2","Ahdia","1-2"): "Geneva dies",
 ("Book 2","Ahdia","4-9"): "nobody works out what she's doing",
 ("Book 2","Ahdia","28-30"): "she ends the night exhausted, not in danger, and is found",
 ("Book 2","Ruth","30"): "she visits and finds out",
 ("Book 2","Ryu","28-30"): "he can't stop the discovery",
 ("Book 2","Leta and Korede","23-24"): "Leta survives",
 ("Book 2","Kain","26-27"): "he comes back, and the team learns he can",
 ("Book 2","Bellatrix","1-2"): "Geneva dies and no one learns who she was",
 ("Book 2","Bellatrix","13"): "nothing about her comes out",
 ("Book 4","Ahdia","22-26"): "she is lost to the rift",
 ("Book 4","Prime","25-26"): "Ahdia is lost to the rift",
 ("Book 4","Ryu and AR-Ryu","30"): "AR-Ryu's battery dies with nothing uploaded",
 ("Book 4","Ryu and AR-Ryu","34"): "Ryu and AR-Ryu never meet",
}
# Openings on the game's last moves, where the result itself is the board's.
END = {("Book 4","Ruth","35"), ("Book 4","Kain","35-36"), ("Book 4","Ahdia","36")}
# Openings that ask for an image or a feeling, so nobody is attempting anything.
NONE = {("Book 2","Ahdia","31"), ("Book 2","Ruth","25-28"), ("Book 2","Ruth","33"), ("Book 4","Prime","1"), ("Book 4","Victor","1")}

def captures(path):
    g = chess.pgn.read_game(open(path)); b = g.board()
    at = {s: ('W' if p.color else 'B') + chess.square_name(s) for s, p in b.piece_map().items()}
    out = []
    for m in g.mainline_moves():
        n = b.fullmove_number; me = at.pop(m.from_square); x = at.pop(m.to_square, None)
        if b.is_castling(m):
            r = chess.square_rank(m.to_square); f, t = (7, 5) if chess.square_file(m.to_square) == 6 else (0, 3)
            at[chess.square(t, r)] = at.pop(chess.square(f, r))
        at[m.to_square] = me
        if x: out.append((n, me, x))
        b.push(m)
    return out

doc = ["# Dice roll points\n",
 "Every place in the two books where the DM rolls. Built from the scaffolds and the games by `roll_points.py`.\n",
 "- **Full roll:** a character tries something and nothing says how it goes. Roll all three: did it work, what did it cost, how did the flaw show.",
 "- **Cost and flaw:** the chess game already shows who comes out ahead. Roll only what it cost and how the flaw showed.",
 "- **Cost only:** Joe or canon already decided what happens. The dice only say how hard it lands.\n",
 "Quiet stretches have no roll. Disputes between agents can't be listed ahead of time. Expect them at the meeting points.\n"]
for bk in BOOKS:
    caps = captures(os.path.join(HERE, bk['pgn'])); own = collections.defaultdict(list)
    for c in bk['cast']:
        for p in c['pieces']: own[p].append(c['name'])
    rows = []; n = collections.Counter()
    for c in bk['cast']:
        for mv, pr, _ in c['open']:
            key = (bk['title'], c['name'], mv)
            if 'quiet' in pr.lower() or key in NONE: continue
            a, _, z = mv.partition('-'); rng = range(int(a), int(z or a) + 1)
            foes = sorted({o for k, me, x in caps if k in rng for mine, other in ((me, x), (x, me))
                           if mine in c['pieces'] for o in own[other] if o != c['name']})
            hit = any(k in rng and (me in c['pieces'] or x in c['pieces']) for k, me, x in caps)
            if key in SET: kind, why = "Cost only", "Set: " + SET[key]
            elif hit: kind, why = "Cost and flaw", "The board decides" + (", against " + ", ".join(foes) if foes else "")
            elif key in END: kind, why = "Cost and flaw", "The board decides: the game ends here"
            else: kind, why = "Full roll", ""
            n[kind] += 1; rows.append((int(a), mv, c['name'], pr, kind, why))
    assert not [k for k in SET if k[0] == bk['title'] and not any(r[2] == k[1] and r[1] == k[2] for r in rows)]
    doc += [f"## {bk['title']}: {len(rows)} roll points\n", ", ".join(f"{v} {k.lower()}" for k, v in n.items()) + ".\n",
            "| Moves | Who | What they're doing | Roll | Note |\n|---|---|---|---|---|"]
    doc += [f"| {mv} | {who} | {pr} | {kind} | {why} |" for _, mv, who, pr, kind, why in sorted(rows)]
    doc += ["\n**Likely disputes (the meeting points):** " + "; ".join(f"moves {m[0]} ({m[2]} with {', '.join(m[3])})" for m in bk['meet']) + ".\n"]
    print(bk['title'], len(rows), dict(n))
open(os.path.join(HERE, "ROLL_POINTS.md"), "w").write("\n".join(doc))
