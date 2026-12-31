#!/usr/bin/env python3
"""Open one move of a sealed run:  python3 door.py RUN.json N   (N counts turns from 1)"""
import json, sys, os, glob, qc
_w = [f"{os.path.basename(os.path.dirname(f))} -> move {k}" for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "ripple", "move_*", "_open.json")) for k, t in json.load(open(f)).items() if not t.get("sent")]
if _w: sys.exit("BLOCKED: a move was changed and these agents have not been informed yet: " + "; ".join(sorted(_w)) + ". Run ripple.py.")
_b = qc.gate(sys.argv[1], int(sys.argv[2]))
if _b: sys.exit(f"BLOCKED: quality control has not cleared move(s) {_b}. Rate them first (qc.py).")
d = json.load(open(sys.argv[1])); e = d["log"][int(sys.argv[2]) - 1]
lv = lambda o: "VERY HIGH" if o >= 8 else "VERY LOW" if o <= -8 else "high" if o > 0 else "low" if o < 0 else "even"
print(f"turn {sys.argv[2]}: {e['tag']} {e['san']} | {e['side']} {e['piece']} | value {e['value']} | owner {e['owner']} | with {e['others']} | held {e['held']} | skill from {e['skill_from']} | chemistry {e['chemistry']}")
for x in e["results"]:
    print(f"  {'*' if x['notable'] else ' '} {x['factor']:8} {('with '+x['with_']) if 'with_' in x else '':22} dice {x['dice']:2} push {x['mod']:+d} -> {x['off']:+d} {lv(x['off'])}")
print("  read:", e["read"]); print("  changes:", e["changes"])
