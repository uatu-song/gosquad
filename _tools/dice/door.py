#!/usr/bin/env python3
"""Open one move of a sealed run:  python3 door.py RUN.json N   (N counts turns from 1)"""
import json, sys, os, glob, qc
# CODEX BLOCK: no move opens until every earlier move has been sent to the codex thread.
#   python3 door.py RUN.json N --codex-sent     record that move N went to the codex thread
_cf = os.path.splitext(sys.argv[1])[0] + "_CODEX.json"; _cs = json.load(open(_cf)) if os.path.exists(_cf) else []
if "--codex-sent" in sys.argv:
    _cs = sorted(set(_cs + [int(sys.argv[2])])); json.dump(_cs, open(_cf, "w")); sys.exit(f"codex has moves {_cs}")
_m = [k for k in range(1, int(sys.argv[2])) if k not in _cs]
if "--ahead" in sys.argv: _m = [k for k in _m if k != int(sys.argv[2]) - 1]      # a move still being worked on goes to the codex when it clears
if _m: sys.exit(f"BLOCKED: the codex thread has not been sent move(s) {_m}.")
_w = [f"{os.path.basename(os.path.dirname(f))} -> move {k}" for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "ripple", "move_*", "_open.json")) for k, t in json.load(open(f)).items() if not t.get("sent")]
if _w: sys.exit("BLOCKED: a move was changed and these agents have not been informed yet: " + "; ".join(sorted(_w)) + ". Run ripple.py.")
_b = []      # Joe, Dec 31 2026 (B-0879): "Just kill the rater phase". No rater gate. Was: qc.gate(sys.argv[1], int(sys.argv[2]))
# Joe, Dec 31 2026: "If move 1 was written already initiate move two while we work on move 1." So a move may open ONE ahead of a move that is written and still being worked on.
_n = int(sys.argv[2])
if "--ahead" in sys.argv: _b = [k for k in _b if k != _n - 1]
if _b: sys.exit(f"BLOCKED: quality control has not cleared move(s) {_b}. Rate them first (qc.py).")
d = json.load(open(sys.argv[1])); e = d["log"][int(sys.argv[2]) - 1]
from play_game import level as lv
print(f"turn {sys.argv[2]}: {e['tag']} {e['san']} | {e['side']} {e['piece']} | value {e['value']} | owner {e['owner']} | with {e['others']} | held {e['held']} | skill from {e['skill_from']} | chemistry {e['chemistry']}")
for x in e["results"]:
    print(f"  {x['factor']:8} {('with '+x['with_']) if 'with_' in x else '':22} dice {x['dice']:2} push {x['mod']:+d} -> {x['off']:+d} {lv(x['off'])}")
print("  read:", e["read"]); print("  changes:", e["changes"])
