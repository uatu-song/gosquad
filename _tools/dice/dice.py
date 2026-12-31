#!/usr/bin/env python3
"""Every die roll goes through here. Each roll is written to a log the moment it is made,
and the checker reads the whole log back after every roll.

  python3 dice.py roll 20 "move 1, Skill"     roll one die and log it
  python3 dice.py check                       check every roll ever logged

In code:  from dice import roll;  roll(20, "move 1, Skill")
"""
import json, os, sys, time, hashlib, secrets, collections, math
HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.environ.get("DICE_LOG", os.path.join(HERE, "rolls.jsonl"))
_rng = secrets.SystemRandom()

def _rows():
    if not os.path.exists(LOG): return []
    return [json.loads(l) for l in open(LOG) if l.strip()]

def _seal(prev, row):
    return hashlib.sha256((prev + json.dumps(row, sort_keys=True)).encode()).hexdigest()[:16]

_last = None
def roll(sides, what, hidden=False):
    global _last
    if _last is None or not os.path.exists(LOG):
        rows = _rows(); _last = (len(rows), rows[-1]["seal"] if rows else "start")
    n, prev = _last
    row = {"n": n + 1, "when": time.strftime("%Y-%m-%d %H:%M:%S"), "sides": sides,
           "what": what, "result": _rng.randint(1, sides), "hidden": hidden}
    row["seal"] = _seal(prev, row)
    with open(LOG, "a") as f: f.write(json.dumps(row) + "\n")
    _last = (row["n"], row["seal"])
    return row["result"]

def check(verbose=True):
    rows = _rows(); out = []; ok = True
    # 1. nothing altered, removed or inserted after the fact
    prev = "start"
    for i, r in enumerate(rows, 1):
        body = {k: v for k, v in r.items() if k != "seal"}
        if r["n"] != i or r["seal"] != _seal(prev, body):
            out.append(f"LOG BROKEN at roll {i}: a roll was changed, removed or added after it was made."); ok = False; break
        prev = r["seal"]
    else:
        out.append(f"Log intact: {len(rows)} rolls, in order, none changed.")
    # 2. balance, per kind of die
    by = collections.defaultdict(list)
    for r in rows: by[r["sides"]].append(r["result"])
    for s, v in sorted(by.items()):
        n = len(v); c = collections.Counter(v)
        low = sum(1 for x in v if x <= s // 2); odd = sum(1 for x in v if x % 2)
        rep = sum(1 for a, b in zip(v, v[1:]) if a == b)
        line = (f"d{s}: {n} rolls. Low half {low}, high half {n-low}. Odd {odd}, even {n-odd}. "
                f"Same number twice running: {rep} (about {round((n-1)/s,1)} expected). "
                f"Average {round(sum(v)/n,2)} (a fair die averages {(s+1)/2}).")
        flags = []
        if n >= 30:
            lim = 3 * math.sqrt(n * 0.25)           # three standard deviations on a 50/50 split
            if abs(low - n/2) > lim: flags.append("low/high split is further off than chance should allow")
            if abs(odd - n/2) > lim: flags.append("odd/even split is further off than chance should allow")
            exp = n / s
            if n >= 10 * s:
                chi = sum((c.get(f, 0) - exp) ** 2 / exp for f in range(1, s + 1))
                if chi > 2.2 * (s - 1) + 10: flags.append("some faces come up far more than others")
                most = max(range(1, s + 1), key=lambda f: c.get(f, 0)); least = min(range(1, s + 1), key=lambda f: c.get(f, 0))
                line += f" Most common face {most} ({c.get(most,0)} times), least common {least} ({c.get(least,0)}); each should be near {round(exp,1)}."
        else:
            line += " Too few rolls to judge balance yet (needs 30)."
        if flags: ok = False; line += " FLAG: " + "; ".join(flags) + "."
        out.append(line)
    out.append("RESULT: " + ("nothing wrong found." if ok else "SOMETHING IS OFF. Stop and look before using these rolls."))
    if verbose: print("\n".join(out))
    return ok, out

if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "roll":
        r = roll(int(a[1]), a[2] if len(a) > 2 else ""); print(r); check()
    else:
        check()
