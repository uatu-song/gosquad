import os, sys, tempfile, collections, statistics as st_
N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
os.environ["DICE_LOG"] = os.path.join(tempfile.mkdtemp(), "sim_rolls.jsonl")
import dice, play_game, standin_cast
C = collections.Counter(); notes = collections.defaultdict(list)
start = standin_cast.STANDING
for g in range(N):
    st, log = play_game.play(standin_cast.cast(0))
    for e in log:
        C["moves"] += 1; C[f"read{len(e['read'])}"] += 1
        C[f"size{min(3, 1 + len([o for o in e['others'] if o in st['sides'][e['side']]]))}"] += 1
        for x in e["results"]:
            if x["mod"] >= 2: C["mod+2"] += 1; C["mod+2 high"] += x["notable"] and x["off"] > 0; C["mod+2 low"] += x["notable"] and x["off"] < 0
            if x["mod"] <= -2: C["mod-2"] += 1; C["mod-2 high"] += x["notable"] and x["off"] > 0; C["mod-2 low"] += x["notable"] and x["off"] < 0
    for ev in st["events"]:
        C[f"{ev[1]} {'up' if ev[4] > 0 else 'down' if ev[4] < 0 else ev[3]}"] += 1
    for k, s in st["standing"].items():
        s0 = start.get(k, dict(Regard=0, Trust=0))
        for f in ("Regard", "Trust"):
            C["pairs"] += 1; d = s[f] - s0[f]
            C["pair moved"] += d != 0; C["pair at limit"] += abs(s[f]) == 5
            if s0[f] > 0: C["began warm"] += 1; C["warm went cold"] += s[f] <= 0; C["warm rose"] += d > 0; C["warm fell"] += d < 0
            if s0[f] < 0: C["began cold"] += 1; C["cold mended"] += s[f] >= 0; C["cold rose"] += d > 0; C["cold fell"] += d < 0
    for p, m in st["meters"].items():
        C["people"] += 1
        for k, v in m.items():
            C[f"{k} <=5"] += v <= 5; C[f"{k} <=2"] += v <= 2; C[f"{k} 0"] += v == 0; notes[k].append(v)
    for side in ("White", "Black"): notes["chem " + side].append(play_game.team_chemistry(st, side))
    for p, c in st["cards"].items(): notes["conf"].append(c["Confidence"])
    notes["groups"].append(len(st["groups"]))
ok, out = dice.check(verbose=False)
print("games", N, "moves", C["moves"]); print("checker:", out[-1], "|", out[0])
print("notable results per move:", {i: f"{100*C[f'read{i}']/C['moves']:.0f}%" for i in range(4)})
print("people on the mover's side in a move:", {i: f"{100*C[f'size{i}']/C['moves']:.0f}%" for i in (1, 2, 3)})
for s in ("+2", "-2"):
    n = C["mod" + s]; print(f"rolls pushed {s}: {n}; read high {100*C[f'mod{s} high']/max(1,n):.0f}%, read low {100*C[f'mod{s} low']/max(1,n):.0f}%")
print("per game:", {k: round(v / N, 1) for k, v in sorted(C.items()) if k.split()[0] in ("meter", "standing", "weight", "card", "status")})
print(f"pair numbers that moved in a game: {100*C['pair moved']/C['pairs']:.0f}%; at a limit: {100*C['pair at limit']/C['pairs']:.1f}%")
print(f"began warm {C['began warm']}: rose {100*C['warm rose']/C['began warm']:.0f}%, fell {100*C['warm fell']/C['began warm']:.0f}%, went to zero or below {100*C['warm went cold']/C['began warm']:.0f}%")
print(f"began cold {C['began cold']}: rose {100*C['cold rose']/C['began cold']:.0f}%, fell {100*C['cold fell']/C['began cold']:.0f}%, mended to zero or above {100*C['cold mended']/C['began cold']:.0f}%")
for k in ("Health", "Morale", "Power"):
    print(f"{k}: average end {st_.mean(notes[k]):.1f}; at 5 or below {100*C[k+' <=5']/C['people']:.0f}%, 2 or below {100*C[k+' <=2']/C['people']:.0f}%, zero {100*C[k+' 0']/C['people']:.1f}%")
for k in ("chem White", "chem Black"): print(k, "end avg %.2f min %.2f max %.2f" % (st_.mean(notes[k]), min(notes[k]), max(notes[k])))
print("confidence end:", dict(sorted(collections.Counter(notes["conf"]).items())), "groupings per game", st_.mean(notes["groups"]))
