#!/usr/bin/env python3
"""Quality control board. Each move is rated by separate raters, one aspect each, 0 to 10.
The next move stays shut until the board's average for the move before it is 7 or more.

  python3 qc.py record RUN.json N ASPECT SCORE "reasons"     one rater's score for move N (a new round replaces the old)
  python3 qc.py status RUN.json N                            scores, average, CLEARED or BLOCKED
  python3 qc.py gate   RUN.json N                            exit 1 unless every move before N has cleared"""
import json, os, sys
ASPECTS = ["Theme", "Originality", "Character consistency", "Continuity"]      # the four Joe named; add here when he names more
BAR = 7.0
def path(run): return os.path.splitext(run)[0] + "_QC.json"
def load(run): return json.load(open(path(run))) if os.path.exists(path(run)) else {}
def average(d, n):
    s = d.get(str(n), {})
    return (sum(s[a][-1]["score"] for a in ASPECTS) / len(ASPECTS)) if all(a in s for a in ASPECTS) else None
def cleared(d, n): a = average(d, n); return a is not None and a >= BAR
def gate(run, n):
    d = load(run); return [k for k in range(1, n) if not cleared(d, k)]
if __name__ == "__main__":
    cmd, run, n = sys.argv[1], sys.argv[2], int(sys.argv[3]); d = load(run)
    if cmd == "record":
        a = sys.argv[4]; assert a in ASPECTS, f"aspect must be one of {ASPECTS}"; sc = float(sys.argv[5]); assert 0 <= sc <= 10
        d.setdefault(str(n), {}).setdefault(a, []).append(dict(score=sc, reasons=sys.argv[6]))
        json.dump(d, open(path(run), "w"), indent=1)
    if cmd in ("record", "status"):
        for a in ASPECTS:
            r = d.get(str(n), {}).get(a); print(f"  {a:24}", f"{r[-1]['score']:g} (round {len(r)})" if r else "not rated")
        av = average(d, n); print("  average:", "incomplete" if av is None else f"{av:.1f}", "->", "CLEARED" if cleared(d, n) else "BLOCKED")
    if cmd == "gate":
        b = gate(run, n)
        if b: print("BLOCKED: quality control has not cleared move(s)", b); sys.exit(1)
        print("open")
