#!/usr/bin/env python3
"""The values spreadsheet. One workbook holds every number the game uses, and the game reads it.

  python3 sheet.py init  BOOK.xlsx                 build the workbook from the dossier values (start-of-book numbers)
  python3 sheet.py sync  BOOK.xlsx RUN.json N      rewrite the Current, Changes and Board tabs after N opened turns

Tabs:  Start (per person: stats, meters, weights)   Start standing (one row per pair)   Pieces
       Current   Current standing   Changes   Board states (every turn of the game)
Edit the two Start tabs or Pieces by hand and the next roll uses what you typed."""
import json, os, sys, itertools, chess, chess.pgn, openpyxl
from openpyxl.styles import Font
HERE = os.path.dirname(os.path.abspath(__file__))
SQUAD = "Ruth Tess Leah Victor Ben Ryu Ahdia Diana Leta Korede Bourn".split()
ENEMY = ["Kain","Whitford","Eidolon","Bellatrix","Secretary of Defense"]
STATS = "Strength Speed Agility Durability Fighting Intelligence Wisdom Charisma Nerve Confidence Power".split()
FACTORS = "Skill Nerve Insight Charisma Luck Timing Notice Cost Regard Trust".split()
def pk(a, b): return "|".join(sorted((a, b)))
def header(ws, cols):
    ws.append(cols)
    for c in ws[1]: c.font = Font(bold=True)
    ws.freeze_panes = "B2"
def init(path, pieces=None):
    D = {k.replace("_", " "): v for k, v in json.load(open(os.path.join(HERE, "dossier_values.json"))).items()}
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "Start"
    header(ws, ["Who", "Side"] + STATS + ["Health", "Morale", "Power meter", "Weight 1", "Weight 1 size", "Weight 2", "Weight 2 size", "Power is", "Stats with low confidence"])
    for p in SQUAD + ENEMY:
        d = D[p]; w = list(d["weights"].items()) + [("", ""), ("", "")]
        low = ", ".join(k for k, v in d.get("confidence_in_stats", {}).items() if v == "low")
        ws.append([p, "Squad" if p in SQUAD else "Other side"] + [d["stats"][s] for s in STATS] + [d["meters"]["Health"], d["meters"]["Morale"], d["meters"]["Power"], w[0][0], w[0][1], w[1][0], w[1][1], d.get("power_is", ""), low])
    ws2 = wb.create_sheet("Start standing")
    header(ws2, ["A", "B", "Regard, averaged (not used)", "Trust, averaged (not used)", "Status", "A toward B: regard", "A toward B: trust", "B toward A: regard", "B toward A: trust", "On record"])
    def side(a, b):
        s = D[a]["standing"]; k = b if b in s else b.replace(" ", "_") if b.replace(" ", "_") in s else next((x for x in s if x.lower().startswith(b.split()[0].lower())), None)
        return s.get(k, {}) if k else {}
    for a, b in itertools.combinations(SQUAD + ENEMY, 2):
        x, y = side(a, b), side(b, a)
        r = int((x.get("Regard", 0) + y.get("Regard", 0)) / 2); t = int((x.get("Trust", 0) + y.get("Trust", 0)) / 2)
        st = [str(x.get("status") or "").lower(), str(y.get("status") or "").lower()]
        status = "couple" if all("couple" in s for s in st) else "possible" if any(("couple" in s or "possib" in s) for s in st) else ""
        ws2.append([a, b, r, t, status, x.get("Regard", 0), x.get("Trust", 0), y.get("Regard", 0), y.get("Trust", 0), "yes" if (x.get("on_record") or y.get("on_record")) else "no"])
    ws3 = wb.create_sheet("Pieces"); header(ws3, ["Who", "Piece 1", "Piece 2", "Piece 3", "Note"])
    for p in SQUAD + ENEMY:
        pc = (pieces or {}).get(p, ["", "", ""])
        ws3.append([p] + pc + ["first piece set by Joe for the beta" if p in ("Tess", "Whitford") else "drawn at random"])
    wb.save(path)
def load(path):
    """The cast the game plays, read from the workbook's Start tabs."""
    wb = openpyxl.load_workbook(path, data_only=True); cards, meters, weights, unseen = {}, {}, {}, ["Diana"]
    rows = list(wb["Start"].iter_rows(values_only=True)); h = rows[0]
    for r in rows[1:]:
        if not r[0]: continue
        d = dict(zip(h, r)); p = d["Who"]
        cards[p] = {s: int(d[s]) for s in STATS}; meters[p] = dict(Health=int(d["Health"]), Morale=int(d["Morale"]), Power=int(d["Power meter"]))
        weights[p] = {d[k]: int(d[k + " size"]) for k in ("Weight 1", "Weight 2") if d.get(k)}
    standing = {}
    for r in list(wb["Start standing"].iter_rows(values_only=True))[1:]:
        if not r[0]: continue
        a, b = r[0], r[1]                      # one way each: A toward B (columns F, G) and B toward A (columns H, I)
        if r[5] or r[6]: standing[f"{a}>{b}"] = dict(Regard=int(r[5] or 0), Trust=int(r[6] or 0))
        if r[7] or r[8]: standing[f"{b}>{a}"] = dict(Regard=int(r[7] or 0), Trust=int(r[8] or 0))
        if r[4]: standing[pk(a, b)] = dict(status=r[4])
    prow = list(wb["Pieces"].iter_rows(values_only=True)); ph = prow[0]; pieces, extra = {}, dict(only={}, until={}, apart=[])
    for r in prow[1:]:
        if not r[0]: continue
        d = dict(zip(ph, r)); pieces[r[0]] = [x for x in r[1:4] if x] + [x.strip() for x in (d.get("Also holds") or "").split(",") if x.strip()]
        if d.get("Acts only on"): extra["only"][r[0]] = [x.strip() for x in str(d["Acts only on"]).split(",")]
        if d.get("In the game until"): extra["until"][r[0]] = str(d["In the game until"])
        if d.get("Not part of the whole side"): extra["apart"].append(r[0])
    who = [(r[0], r[1]) for r in rows[1:] if r[0]]          # "Both" (Jericho) is on each side
    return dict(sides={"White": [p for p, s in who if s in ("Squad", "Both")], "Black": [p for p, s in who if s in ("Other side", "Both")]}, **extra, pieces=pieces, cards=cards, weights=weights, standing=standing, meters=meters, unseen=unseen)
def sync(path, runfile, n):
    run = json.load(open(runfile)); wb = openpyxl.load_workbook(path); c = load(path)
    for name in ("Current", "Current standing", "Changes", "Board states"):
        if name in wb.sheetnames: del wb[name]
    cards, meters, weights, standing = c["cards"], c["meters"], c["weights"], c["standing"]
    ch = wb.create_sheet("Changes"); header(ch, ["Turn", "Game move", "Kind", "Who", "What", "Change", "New value"])
    for i in range(n):
        e = run["log"][i]
        for k in e["changes"]:
            if k[0] == "meter": meters[k[1]][k[2]] = max(0, min(10, meters[k[1]][k[2]] + k[3])); new = meters[k[1]][k[2]]
            elif k[0] == "card": cards[k[1]][k[2]] += k[3]; new = cards[k[1]][k[2]]
            elif k[0] == "standing": s = standing.setdefault(k[1], dict(Regard=0, Trust=0)); s[k[2]] += k[3]; new = s[k[2]]
            elif k[0] == "weight": weights.setdefault(k[1], {}); weights[k[1]][k[2]] = weights[k[1]].get(k[2], 1) + k[3]; new = weights[k[1]][k[2]]
            elif k[0] == "status": s = standing.setdefault(k[1], dict(status=None)); s["status"] = None if k[2] == "apart" else k[2]; new = k[2]
            ch.append([i + 1, e["tag"], k[0], k[1].replace("|", " and ").replace(">", " toward "), k[2], k[3], new])
    mvs = json.load(open(os.path.join(HERE, "game28_moves.json")))
    from play_game import acts
    W, B = c["sides"]["White"], [p for p in c["sides"]["Black"] if p not in c["sides"]["White"]]
    team_of = lambda m: [p for p in c["sides"][m["side"]] if m["piece"] in c["pieces"].get(p, []) and acts(c, p, m["tag"])]
    count = {p: sum(1 for m in mvs if p in team_of(m)) for p in W + B}
    sd = lambda p: "Both" if p in W and p in c["sides"]["Black"] else "Squad" if p in W else "Other side"
    cur = wb.create_sheet("Current"); header(cur, ["Who", "Side", "Moves in the game"] + STATS + ["Health", "Morale", "Power meter", "Weights", "After turn"])
    for p in sorted(W, key=lambda x: -count[x]) + sorted(B, key=lambda x: -count[x]):
        cur.append([p, sd(p), count[p]] + [cards[p][s] for s in STATS] + [meters[p]["Health"], meters[p]["Morale"], meters[p]["Power"], ", ".join(f"{k} {v}" for k, v in weights.get(p, {}).items() if v > 1), n])
    cs = wb.create_sheet("Current standing"); header(cs, ["Who", "Toward", "Regard", "Trust", "Returned regard", "Returned trust", "One way or mutual", "Status"])
    for k, s in sorted(standing.items()):
        if ">" not in k: continue
        a, b = k.split(">"); o = standing.get(f"{b}>{a}", dict(Regard=0, Trust=0)); mine = s["Regard"] + s["Trust"]; theirs = o["Regard"] + o["Trust"]
        kind = "mutual" if (mine > 0 and theirs > 0) or (mine < 0 and theirs < 0) else "nothing either way" if mine == 0 and theirs == 0 else "one way" if theirs == 0 or mine == 0 else "opposed"
        cs.append([a, b, s["Regard"], s["Trust"], o["Regard"], o["Trust"], kind, (standing.get(pk(a, b)) or {}).get("status") or ""])
    bs = wb.create_sheet("Board states"); header(bs, ["Turn", "Game move", "Side", "Move", "Piece (by starting square)", "Held by", "Value for the mover", "Position (FEN)", "8", "7", "6", "5", "4", "3", "2", "1"])
    g = chess.pgn.read_game(open(os.path.join(os.path.dirname(os.path.abspath(runfile)), "g28.pgn"))); b = g.board()
    moves = json.load(open(os.path.join(HERE, "game28_moves.json")))
    bs.append([0, "start", "", "", "", "", "", b.fen()] + str(b).split("\n"))
    for i, mv in enumerate(g.mainline_moves()):
        b.push(mv); m = moves[i]
        held = ", ".join(team_of(m)) or "nobody (the whole side)"
        bs.append([i + 1, m["tag"], "Squad" if m["side"] == "White" else "Other side", m["san"], m["piece"], held, m["value"], b.fen()] + str(b).split("\n"))
    for ws in wb.worksheets:
        for col in ws.columns: ws.column_dimensions[col[0].column_letter].width = min(46, max(8, max(len(str(x.value or "")) for x in col) + 2))
    wb.save(path)
if __name__ == "__main__":
    if sys.argv[1] == "init": init(sys.argv[2], json.load(open(sys.argv[3]))["pieces"] if len(sys.argv) > 3 else None)
    elif sys.argv[1] == "sync": sync(sys.argv[2], sys.argv[3], int(sys.argv[4]))
