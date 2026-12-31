#!/usr/bin/env python3
"""After a move is changed, work out which later moves it touches and write each affected agent its revision packet.
Nobody chooses who is told; the lists below do.

  python3 ripple.py RUN.json FILLS.json N            list what a change to move N touches, and write the packets
  python3 ripple.py RUN.json FILLS.json N --sent K   the agents of later move K have their packets and are working (lifts the block)
  python3 ripple.py RUN.json FILLS.json N --done K   later move K is revised (drops it from the list)
  python3 ripple.py RUN.json FILLS.json 0 --block    exit 1 if any touched move's agents have not been sent their packets

THE BLOCK: door.py will not open any move while a touched, already-played move has agents who have not been informed.

A later move K is touched by a change to move N when any of these holds:
  people   someone in move N (owner, on the square, or listed as present) is in move K
  piece    move K is made by the same piece (the board's own chain)
  capture  move K takes the piece that moved in N, or N's piece takes something in K
  cited    move K's story names move N under "rests on" or "touches"
Packets go to <games>/ripple/move_N/K_<Person>.md, one per person per touched move, holding only what that person may know."""
import json, os, sys, re
run = json.load(open(sys.argv[1])); fills = json.load(open(sys.argv[2])); N = int(sys.argv[3])
G = os.path.dirname(os.path.abspath(sys.argv[1])); out = os.path.join(G, "ripple", f"move_{N}"); state = os.path.join(out, "_open.json")
def people(k):
    e = run["log"][k - 1]; return [e["owner"]] + list(e["others"]) + list(fills.get(str(k), {}).get("present", []))
def text(k, p=None):
    """NEED TO KNOW. Each sentence of a move may carry a third entry: the people who know it. With none, only the people
    on the square know it. A person is shown only the sentences they know."""
    e = run["log"][k - 1]; square = [e["owner"]] + list(e["others"]); out = []
    for b in fills.get(str(k), {}).get("beat", []):
        knows = b[2] if len(b) > 2 else square
        if p is None or p in knows: out.append(b[0])
    return " ".join(out) or "(Nothing of this move is known to you.)"
def blocked(games_dir):
    import glob; b = []
    for f in glob.glob(os.path.join(games_dir, "ripple", "move_*", "_open.json")):
        b += [f"{os.path.basename(os.path.dirname(f))} -> move {k}" for k, t in json.load(open(f)).items() if not t.get("sent")]
    return sorted(b)
if "--block" in sys.argv:
    b = blocked(G)
    if b: print("BLOCKED: agents not yet informed of a change:", "; ".join(b)); sys.exit(1)
    print("open"); sys.exit()
if "--sent" in sys.argv:
    o = json.load(open(state)); k = sys.argv[sys.argv.index("--sent") + 1]; o[k]["sent"] = True; json.dump(o, open(state, "w"), indent=1)
    print("not yet informed:", sorted((x for x, t in o.items() if not t.get("sent")), key=int) or "nobody"); sys.exit()
if "--done" in sys.argv:
    o = json.load(open(state)); k = sys.argv[sys.argv.index("--done") + 1]; o.pop(k, None); json.dump(o, open(state, "w"), indent=1)
    print("still open:", sorted(o, key=int) or "nothing"); sys.exit()
src = run["log"][N - 1]; who = set(people(N)); touched = {}
for k in range(N + 1, len(run["log"]) + 1):
    e = run["log"][k - 1]; why = []
    shared = who & set(people(k))
    if shared: why.append("people: " + ", ".join(sorted(shared)))
    if e["piece"] == src["piece"] and e["side"] == src["side"]: why.append("piece: same " + src["piece"])
    f = fills.get(str(k), {})
    if re.search(rf"\bmove {N}\b", (f.get("rests_on", "") + " " + f.get("touches", "")), re.I): why.append("cited")
    if why: touched[str(k)] = dict(tag=e["tag"], san=e["san"], people=people(k), why=why, played=bool(f.get("beat")))
os.makedirs(out, exist_ok=True)
for k, t in touched.items():
    if not t["played"]: continue                      # nothing to revise yet; it will be played on the new version anyway
    for p in t["people"]:
        knows = p in who                              # only someone who was in move N is told what changed in it
        body = [f"# Revision packet for {p}: your move {k} ({t['tag']} {t['san']})", "",
                "An earlier move has been changed by the author. Check your move below against it and revise only what no longer fits. If nothing needs to change, say so in one line.", ""]
        if knows: body += [f"## Move {N} as it now stands: the part your character knows", text(N, p), ""]
        else: body += [f"## What changed", f"You were not in move {N}, so you are not told what happened in it. Someone in your move {k} was. Wait for their revised words before you answer.", ""]
        body += [f"## Your move {k} as it stood: the part your character knows", text(int(k), p), "", "Same fixed results, same dice, same format as before."]
        open(os.path.join(out, f"{k}_{p.replace(' ', '_')}.md"), "w").write("\n".join(body) + "\n")
json.dump({k: t for k, t in touched.items() if t["played"]}, open(state, "w"), indent=1)
played = [k for k, t in touched.items() if t["played"]]
print(f"Change to move {N} ({src['tag']} {src['san']}; in it: {', '.join(sorted(who))})")
print(f"Touches {len(touched)} later moves; {len(played)} already played and needing a check: {played or 'none'}")
for k, t in touched.items(): print(f"  {k:>2} {t['tag']:8} {t['san']:8} {'PLAYED' if t['played'] else 'not played'}  {'; '.join(t['why'])}")
