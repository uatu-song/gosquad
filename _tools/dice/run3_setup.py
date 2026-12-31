#!/usr/bin/env python3
"""Build the workbook for Book 3's actual run: the test run's start numbers, the pieces in book3_run_pieces_proposed.json, plus Webb and Jericho.
   python3 run3_setup.py      (rolls nothing)
Every number for Webb and Jericho is Claude's."""
import json, os, openpyxl
from openpyxl.styles import Font
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../5_story_bibles/book_3/games")
wb = openpyxl.load_workbook(f"{G}/BOOK3_VALUES.xlsx")
for n in ("Current", "Current standing", "Changes", "Board states"):
    if n in wb.sheetnames: del wb[n]
D = {k.replace("_", " "): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dossier_values.json"))).items()}
pieces = json.load(open(f"{G}/book3_run_pieces_proposed.json"))
S = "Strength Speed Agility Durability Fighting Intelligence Wisdom Charisma Nerve Confidence Power".split()
#             side        stats                              H   M  P   weights
NEW = {"Webb": ("Other side", [5,3,3,4,5,3,2,2,3,5,1], 10, 8, 0, ["Nerve",2,"Cost",2], "None. A police officer: badge, gun, and nobody holding him to account."),
       "Jericho": ("Both", [2,2,2,2,1,7,5,5,7,6,1], 10, 9, 0, ["Insight",3,"Notice",2], "None of his own yet. He knows more than anyone about the Seed and Eidolon.")}
ws = wb["Start"]
for p, (side, st, h, m, pw, w, note) in NEW.items(): ws.append([p, side] + st + [h, m, pw] + w + [note, "all"])
# Webb. (toward him, back from him), regard and trust. On record: he killed Isaiah Bennett, was not indicted, and kills Leta; Whitford is his chief.
WEBB = {"Leta":(-4,-4,-3,-2),"Korede":(-4,-4,-2,-2),"Tess":(-4,-4,-1,-1),"Leah":(-4,-4,-2,-2),"Victor":(-3,-3,-2,-2),"Ruth":(-3,-3,-1,-1),"Ben":(-3,-3,-1,-1),"Ahdia":(-3,-3,0,-1),
        "Ryu":(-2,-2,0,0),"Bourn":(-2,-2,0,-1),"Whitford":(1,1,3,3)}
ss = wb["Start standing"]
for a, (r, t, r2, t2) in WEBB.items(): ss.append([a, "Webb", None, None, None, r, t, r2, t2, "direction only"])
for a, d in D.items():
    j = d["standing"].get("Jericho") or {}; ss.append([a, "Jericho", None, None, None, j.get("Regard", 0), j.get("Trust", 0), 0, 0, "yes" if j.get("on_record") else "no"])
del wb["Pieces"]; wp = wb.create_sheet("Pieces")
wp.append(["Who", "Piece 1", "Piece 2", "Piece 3", "Also holds", "Acts only on", "In the game until", "Not part of the whole side", "Note"])
for c in wp[1]: c.font = Font(bold=True)
held = {q for v in pieces.values() for q in v}
back = dict(a="rook", b="knight", c="bishop", d="queen", f="bishop", g="knight", h="rook")
allp = [f"{f}{n} pawn" for n in (2, 7) for f in "abcdefgh"] + [f"{f}{n} {k}" for n in (1, 8) for f, k in back.items()]
X = {"Jericho": (", ".join(q for q in allp if q not in held), "", "", "yes", "Joe: a set of three plus every piece nobody else has. Left out of the kings' moves and side-wide spirits."),
     "Diana": ("", "6, 8, 11, 26", "", "", "Joe: four moments nobody sees."),
     "Leah": ("", "", "18...", "", "Joe: off the board after 18, in a coma."), "Leta": ("", "", "18...", "", "Joe: she dies. That it is on 18 is Claude's reading."),
     "Webb": ("", "", "", "yes", "Joe: one piece only. Left out of the kings' moves and side-wide spirits.")}
for p in [r[0].value for r in ws.iter_rows(min_row=2) if r[0].value]:
    v = pieces[p]; wp.append([p] + v + [""] * (3 - len(v)) + list(X.get(p, ("", "", "", "", ""))))
wb.save(f"{G}/BOOK3_RUN_VALUES.xlsx"); print("built; nothing rolled")
