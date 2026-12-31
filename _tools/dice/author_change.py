#!/usr/bin/env python3
"""Put a change the author ruled into a sealed run without rolling again.
  python3 author_change.py BOOK.xlsx RUN.json TURN "Ruth>Ahdia" Trust -1 ["Tess>Ahdia" Trust -1 ...]
Every die stays as it was rolled; only what is added to the dice on later turns is worked out again.
Prints no results. Refuses if the run can't be rebuilt exactly first, or if any new die would be needed."""
import collections, json, sys, dice, play_game, sheet
book, runf, turn, rest = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
run = json.load(open(runf)); norm = lambda x: json.loads(json.dumps(x))
a, b = run["rolls"]; logged = collections.defaultdict(list)
for r in dice._rows()[a - 1:b]: logged[r["what"]].append(r["result"])      # a factor is two dice with one label, kept in order
class NewDie(Exception): pass
def rebuild(author):
    q = {k: list(v) for k, v in logged.items()}
    def replay(sides, what, hidden=False):
        if not q.get(what): raise NewDie(what)
        return q[what].pop(0)
    dice.roll = replay
    st, log = play_game.play(cast, author=author); return st, norm(log)
cast = sheet.load(book); author = run.get("author_changes", {})
if rebuild(author)[1] != run["log"]: sys.exit("STOPPED: the run does not rebuild exactly from the sheet and the roll log. Nothing written.")
new = json.loads(json.dumps(author)); add = new.setdefault(turn, [])
for i in range(0, len(rest), 3):
    x, y = rest[i].split(">"); add.append([x, y, rest[i + 1], int(rest[i + 2])])
try: st, log = rebuild(new)
except NewDie: sys.exit("STOPPED: this change would need a die that was never rolled. Nothing written.")
n = int(turn)
same = all([(x["factor"], x.get("with_"), x["dice"]) for x in o["results"]] == [(x["factor"], x.get("with_"), x["dice"]) for x in w["results"]] for o, w in zip(run["log"], log))
early = run["log"][:n - 1] == log[:n - 1] and all(run["log"][n - 1][k] == log[n - 1][k] for k in ("results", "read", "owner"))
if not (same and early): sys.exit("STOPPED: a die or an earlier turn would change. Nothing written.")
run.update(log=log, author_changes=new, end=norm({k: st[k] for k in ("cards", "meters", "standing", "weights")}))
json.dump(run, open(runf, "w")); print("done: every die kept, turns before", turn, "unchanged")
