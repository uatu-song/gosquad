#!/usr/bin/env python3
"""Play a whole game, move by move, version 0.3 of the chess and dice rules.
Every die goes through dice.roll (logged and checked).

Order inside a move: everything is rolled against a SNAPSHOT of the state as the move began;
changes are applied afterwards in a fixed order (meters, standing, weights, card, status).

What changed from version 0.2:
  * no roll can be pushed by more than CAP (2) in total, so either direction stays possible
  * how two people stand biases what is READ between them, but a change to their standing is
    judged on the bare dice, so a broken pair can mend and a close pair can sour
  * Cost, Morale and card changes fire more easily; low Cost restores
  * Confidence feeds Nerve; a captured piece costs its holders 2 Morale and 2 Health
"""
import json, os, copy, collections, dice
HERE = os.path.dirname(os.path.abspath(__file__))
F = ["Skill","Nerve","Insight","Charisma","Luck","Timing","Notice","Cost"]
PAIRF = ["Regard","Trust"]
STATFOR = {"Timing":"Speed","Insight":"Wisdom","Charisma":"Charisma","Nerve":"Nerve"}
BAR = {1:7, 2:6, 3:5}
CAP = 2
TOP = 10                       # card stats: 1 to 7 is the human scale, 8 to 10 is beyond it
clamp = lambda v, lo, hi: max(lo, min(hi, v))
def two_d10(what): return dice.roll(10, what) + dice.roll(10, what)
def level(d):
    """Every roll is read (B-0766). 0 even, 1 to 3 from the middle a little, 4 to 7 plain, 8 or more very."""
    if d == 0: return "even"
    return ("very " if abs(d) >= 8 else "a little " if abs(d) <= 3 else "") + ("high" if d > 0 else "low")
def read_of(res, hidden=False):
    """Every result, furthest from the middle first. The only one left out is Notice for someone who cannot be seen."""
    return sorted([x for x in res if not (x["factor"] == "Notice" and hidden)], key=lambda x: -abs(x["off"]))
def toward_zero(x): return int(x)            # 0.5 -> 0, -0.5 -> 0, 1.5 -> 1
def step(v): return -2 if v <= 2 else -1 if v <= 5 else 0
def skill_stat(mv, card=None):
    """A capture uses fighting, a pawn step thinking, a knight move agility. Any other move uses the person's
    power if they have one (Power 3 or more on the card), otherwise thinking."""
    if mv["taken"]: return "Fighting"
    kind = mv["piece"].split()[1]
    if kind in ("pawn", "knight"): return {"pawn":"Intelligence","knight":"Agility"}[kind]
    return "Power" if (card or {}).get("Power", 0) >= 3 else "Intelligence"
def pk(a, b): return "|".join(sorted((a, b)))

def acts(st, p, tag):
    """Can this person act on this move? cast["only"][p] = the only moves they act on; cast["until"][p] = the last move they are in the game."""
    only = st.get("only", {}).get(p); last = st.get("until", {}).get(p); t = lambda x: (int(x.rstrip(".")), x.endswith("."))
    return (only is None or tag in only) and (last is None or t(tag) <= t(last))
def new_state(cast):
    """cast: {"sides": {"White":[names], "Black":[names]}, "pieces": {name:[3 pieces]}, "cards": {name:{stat:1..7}},
    "weights": {name:{factor:2|3}}, "standing": {"A|B": {"Regard":n, "Trust":n, "status": "couple"|"possible"|None}}}"""
    st = copy.deepcopy(cast)
    st["meters"] = {p: dict(dict(Health=10, Morale=10, Power=10), **cast.get("meters", {}).get(p, {})) for p in st["cards"]}
    st.setdefault("unseen", [])
    for p in st["cards"]: st["cards"][p].setdefault("Confidence", 4)
    st["clears"] = collections.defaultdict(list)      # (person, factor) -> owned-move numbers where it cleared the bar
    st["quiet"] = collections.Counter()               # (person, factor) -> owned moves in a row it stayed quiet
    st["owned"] = collections.Counter(); st["groups"] = collections.defaultdict(list); st["benched"] = set()
    st["events"] = []; st["streak"] = {}; st["start_cards"] = copy.deepcopy(cast["cards"])
    return st
def dk(a, b): return f"{a}>{b}"
def stand(st, a, b):
    """ONE WAY: a's regard for b and a's trust in b. b's toward a is kept separately."""
    return st["standing"].setdefault(dk(a, b), dict(Regard=0, Trust=0))
def status(st, a, b):
    """Couple / possible belongs to the pair, since it takes two."""
    return st["standing"].setdefault(pk(a, b), dict(status=None))
def both(st, people):
    people = list(people); return [stand(st, a, b) for a in people for b in people if a != b]
def chemistry(st, people):
    """Worked out, never rolled. Average of (Regard+Trust)/2 over every pair among them, toward zero;
    one more if every pair is positive, one less if any pair is broken."""
    people = list(people)
    if len(people) < 2: return 0
    prs = both(st, people)
    c = toward_zero(sum((p["Regard"] + p["Trust"]) / 2 for p in prs) / len(prs))
    if len(people) >= 3:
        if all(p["Regard"] + p["Trust"] > 0 for p in prs): c += 1
        if any(p["Trust"] <= -3 for p in prs): c -= 1
    return c
def team_chemistry(st, side):
    ppl = st["sides"][side]; prs = both(st, ppl)
    return sum((p["Regard"] + p["Trust"]) / 2 for p in prs) / len(prs)

def play_move(st, mv, n, old=None):
    """old = the same move from an earlier run. Its dice are kept (the dice are the numbers, whoever holds the piece);
    only what is added to them is worked out again. A die that was never rolled before is rolled now."""
    oldown = {x["factor"]: x["dice"] for x in (old or {}).get("results", []) if "with_" not in x}
    oldpair = collections.defaultdict(dict)
    for x in (old or {}).get("results", []):
        if "with_" in x: oldpair[x["with_"]][x["factor"]] = x["dice"]
    oldpair = list(oldpair.values())
    snap = copy.deepcopy({k: st[k] for k in ("cards","meters","standing","weights")})   # 2. snapshot
    side = mv["side"]; other_side = "Black" if side == "White" else "White"; tag = mv["tag"]
    team = st["sides"][side]
    holders = [p for p in team if mv["piece"] in st["pieces"][p] and acts(st, p, tag)]
    whole = [p for p in team if p not in st.get("apart", []) and acts(st, p, tag)]      # who "the whole side" is on this move
    pool = holders or whole                                   # a king, or a piece nobody holds, belongs to the side
    able = [p for p in pool if p not in st["benched"]] or pool
    st["benched"] -= set(team)
    keep = old and old["owner"] in able and set(old.get("holders", [old["owner"]] + old.get("others", []))) >= set(holders or [old["owner"]])
    while True:                                              # 3. who owns it
        if keep: owner = old["owner"]; orolls = {p: (-old["others"].index(p) if p in old["others"] else -9) for p in pool}; break
        orolls = {p: dice.roll(20, f"{tag} own {p}") for p in able}
        top = max(orolls.values()); best = [p for p in able if orolls[p] == top]
        if len(best) == 1: owner = best[0]; break
        able = best
    mates = sorted([p for p in holders if p != owner], key=lambda p: -orolls.get(p, 0))
    spent = [p for p in st["sides"][other_side] if mv["taken"] and mv["taken"] in st["pieces"][p]]      # everyone holding the captured piece pays for it
    foes = [p for p in spent if acts(st, p, tag) and p not in [owner] + mates]                             # and these are there for it
    others = (mates[:2] + foes[:1] + mates[2:] + foes[1:])[:3]
    hidden = set(st["unseen"]); paired = [] if owner in hidden else [o for o in others if o not in hidden]
    scene_mates = [p for p in others if p in team]
    chem_mates = [p for p in scene_mates if p not in hidden and owner not in hidden]
    snapst = dict(st, **snap)
    chem = chemistry(snapst, [owner] + chem_mates)          # 4. chemistry from the snapshot
    card = snap["cards"][owner]; m = snap["meters"][owner]; w_own = snap["weights"].get(owner, {})
    sstat = skill_stat(mv, card); res = []
    for f in F:                                              # 5. roll every factor from the snapshot
        stat = sstat if f == "Skill" else STATFOR.get(f)
        sv = card.get(stat, 4) if stat else 4
        if stat == "Power" and m["Power"] <= 5: sv = min(sv, 4)
        mod = sv - 4
        if f == "Nerve": mod = toward_zero(((card["Nerve"] - 4) + (card["Confidence"] - 4)) / 2 + (0.5 if card["Nerve"] + card["Confidence"] > 8 else -0.5 if card["Nerve"] + card["Confidence"] < 8 else 0))
        if f in ("Skill","Timing"): mod += step(m["Health"]) + chem
        if f == "Nerve": mod += step(m["Morale"])
        mod = clamp(mod, -CAP, CAP)
        r = oldown[f] if f in oldown else two_d10(f"{tag} {owner} {f}"); w = min(3, w_own.get(f, 1))
        res.append(dict(factor=f, dice=r, mod=mod, off=r + mod - 11, raw=r - 11, bar=BAR[w], stat=stat))
    for i, o in enumerate(paired):
        s = snap["standing"].get(dk(owner, o), dict(Regard=0, Trust=0)); stt = snap["standing"].get(pk(owner, o), {}).get("status")
        for f in PAIRF:
            mod = toward_zero(s[f] / 2) + (step(m["Morale"]) if f == "Trust" else 0)
            mod = clamp(mod, -CAP, CAP)
            w = min(3, max(w_own.get(f, 1), snap["weights"].get(o, {}).get(f, 1), 3 if stt == "couple" and f == "Regard" else 1))
            r = oldpair[i][f] if i < len(oldpair) and f in oldpair[i] else two_d10(f"{tag} {owner}+{o} {f}")
            res.append(dict(factor=f, with_=o, dice=r, mod=mod, off=r + mod - 11, raw=r - 11, bar=BAR[w]))
    for x in res: x["notable"] = abs(x["off"]) >= x["bar"] and not (x["factor"] == "Notice" and owner in hidden)
    read = read_of(res, owner in hidden)    # 6. the read: every roll. "notable" (the bar) now only decides what changes afterward
    v = mv["value"]; ev = []; M = st["meters"]; scene_side = [owner] + scene_mates
    # 7a. meters
    cost = next(x for x in res if x["factor"] == "Cost")["off"]
    which = "Health" if sstat in ("Fighting","Agility") else "Power" if sstat == "Power" else "Morale"
    if cost >= 4:
        d = (3 if cost >= 7 else 2) + (1 if M[owner][which] <= 5 else 0); M[owner][which] = max(0, M[owner][which] - d); ev.append(("meter", owner, which, -d))
    elif cost <= -6:
        low = min(("Health","Power"), key=lambda k: M[owner][k])
        if M[owner][low] < 10: M[owner][low] += 1; ev.append(("meter", owner, low, +1))
    if abs(v) >= 10:
        d = 1 if v > 0 else -1
        for p in (whole if abs(v) >= 25 else scene_side):
            M[p]["Morale"] = clamp(M[p]["Morale"] + d, 0, 10); ev.append(("meter", p, "Morale", d))
        if abs(v) >= 25:
            for p in [q for q in st["sides"][other_side] if q not in st.get("apart", []) and acts(st, q, tag)]:
                M[p]["Morale"] = clamp(M[p]["Morale"] - d, 0, 10); ev.append(("meter", p, "Morale", -d))
    for p in spent:                                          # a captured piece is a part of its holders spent
        for k in ("Morale", "Health"): M[p][k] = max(0, M[p][k] - 2); ev.append(("meter", p, k, -2))
    # 7b. standing: judged on the bare dice, so standing never feeds its own change
    for x in res:
        if "with_" in x and abs(x["raw"]) >= x["bar"]:
            s = stand(st, owner, x["with_"]); d = (2 if abs(x["raw"]) >= 8 else 1) * (1 if x["raw"] > 0 else -1)
            was = s[x["factor"]]; s[x["factor"]] = clamp(was + d, -5, 5); ev.append(("standing", dk(owner, x["with_"]), x["factor"], s[x["factor"]] - was))
            if x["factor"] == "Regard" and x["raw"] >= 8 and status(st, owner, x["with_"]).get("status") is None and dice.roll(20, f"{tag} spark {owner}+{x['with_']}") == 20:
                status(st, owner, x["with_"])["status"] = "possible"; ev.append(("status", pk(owner, x["with_"]), "possible", 0))
    # 7c. weights
    st["owned"][owner] += 1; k = st["owned"][owner]; W = st["weights"].setdefault(owner, {})
    cleared = {x["factor"] for x in res if x["notable"]}
    for f in F + PAIRF:
        key = (owner, f)
        if f in cleared:
            st["quiet"][key] = 0; st["clears"][key] = [c for c in st["clears"][key] if k - c < 8] + [k]
            if len(st["clears"][key]) >= 3 and W.get(f, 1) < 3:
                W[f] = W.get(f, 1) + 1; st["clears"][key] = []; ev.append(("weight", owner, f, +1))
        else:
            st["quiet"][key] += 1
            if st["quiet"][key] >= 5 and W.get(f, 1) > 1:
                W[f] -= 1; st["quiet"][key] = 0; ev.append(("weight", owner, f, -1))
    # 7d. the card. Gains and losses by the same rule. A stat can pass 7 (the top of the ordinary human scale) up to TOP.
    # Momentum: a third change in a row in the same direction, and each one after, counts double.
    C = st["cards"][owner]; big = abs(v) >= 10
    def change(stat, d):
        run = st["streak"].get(owner, 0)
        run = (run + d) if run * d > 0 else d
        st["streak"][owner] = run
        d2 = d * (2 if abs(run) >= 3 else 1)
        new = clamp(C[stat] + d2, 1, TOP)
        if new != C[stat]: ev.append(("card", owner, stat, new - C[stat])); C[stat] = new
    for x in res:
        if x.get("stat") and x["notable"] and (big or abs(x["off"]) >= 8):
            change(x["stat"], 1 if x["off"] > 0 else -1)
    if big: change("Confidence", 1 if v > 0 else -1)
    # 7e. status
    for o in paired:
        s = status(st, owner, o); lo = min(stand(st, owner, o)["Regard"], stand(st, o, owner)["Regard"])     # it takes both of them
        if s.get("status") == "possible" and lo >= 3: s["status"] = "couple"; ev.append(("status", pk(owner, o), "couple", 0))
        if s.get("status") == "couple" and lo <= -1: s["status"] = "possible"; ev.append(("status", pk(owner, o), "apart", 0))
    for p in team + st["sides"][other_side]:
        if M[p]["Health"] == 0 or M[p]["Morale"] == 0: st["benched"].add(p)      # an empty Power meter does not bench anyone
    if scene_mates: st["groups"]["+".join(sorted(scene_side))].append((tag, v, [(x["factor"], level(x["off"])) for x in read]))
    out = dict(tag=tag, san=mv["san"], side=side, piece=mv["piece"], value=v, owner=owner, others=others, holders=holders, held=bool(holders),
               skill_from=sstat, chemistry=chem, results=res,
               read=[(x["factor"] + (" with " + x["with_"] if "with_" in x else ""), level(x["off"])) for x in read], changes=ev)
    st["events"] += [(tag,) + e for e in ev]
    return out

def play(cast, moves=None, old=None, author=None):
    """author = {turn: [[a, b, "Trust", -1], ...]}: changes the author ruled after a turn, a toward b."""
    moves = moves or json.load(open(os.path.join(HERE, "game28_moves.json")))
    st = new_state(cast); log = []
    for i, mv in enumerate(moves):
        log.append(play_move(st, mv, i, old[i] if old else None))
        for a, b, f, d in (author or {}).get(str(i + 1), []):
            s = stand(st, a, b); was = s[f]; s[f] = clamp(was + d, -5, 5)
            log[-1]["changes"].append(("standing", dk(a, b), f, s[f] - was))
    return st, log
