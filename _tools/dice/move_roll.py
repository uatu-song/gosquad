#!/usr/bin/env python3
"""Scoring for one move, version 2 (after the outside read).
Every die goes through dice.roll, so it is logged and checked.

A factor's result = two d10 added (2 to 20, middle 11) + card modifier + meter modifier.
It is NOTABLE only if it lands at least BAR away from 11.
Values bias results in proportion: each card point above or below 4 moves the result one point,
and each pair carries a signed standing for Regard and Trust (for example +3 for a couple,
-2 for a broken trust) that moves the result by that much. A weight is separate: it says how much
a factor matters to someone and lowers the bar, so it is noticed more easily in either direction.
High always means more of the named thing: high Cost = heavy price, high Notice = widely seen,
high Timing = early or on time, low Timing = late.
The move's value (the board's plus or minus) is not added to any roll; it moves Morale only.
"""
import dice
F = ["Skill","Nerve","Insight","Charisma","Luck","Timing","Notice","Cost"]      # owner's own factors
PAIRF = ["Regard","Trust"]                                                       # rolled once per other person in the scene
STATFOR = {"Timing":"Speed","Cost":None,"Insight":"Wisdom","Charisma":"Charisma","Nerve":"Nerve"}
BAR = {1:7, 2:6, 3:5}          # how far from 11 a result must land to be read, by weight
def two_d10(what): return dice.roll(10, what) + dice.roll(10, what)
def meter_mod(m, factor):
    def step(v): return -2 if v <= 2 else -1 if v <= 5 else 0
    if factor in ("Skill","Timing"): return step(m["Health"])
    if factor in ("Nerve","Trust"): return step(m["Morale"])
    return 0
def level(d): return "very high" if d >= 8 else "high" if d > 0 else "very low" if d <= -8 else "low"
def roll_move(tag, owner, others, card, meters, own_w, pair_w, skill_stat, standing=None):
    """others: up to three people in the scene. own_w: {factor: 1..3}. pair_w: {other: {factor: 1..3}}.
    standing: {other: {"Regard": signed points, "Trust": signed points}}."""
    standing = standing or {}
    out = []
    for f in F:
        stat = skill_stat if f == "Skill" else STATFOR.get(f)
        sv = card.get(stat, 4) if stat else 4
        if stat == "Power" and meters["Power"] <= 3: sv = (sv + 1) // 2
        r = two_d10(f"{tag} {owner} {f}"); total = r + (sv - 4) + meter_mod(meters, f)
        w = min(3, own_w.get(f, 1)); d = total - 11
        out.append(dict(factor=f, dice=r, total=total, off=d, notable=abs(d) >= BAR[w]))
    for o in others[:3]:
        for f in PAIRF:
            r = two_d10(f"{tag} {owner}+{o} {f}"); total = r + meter_mod(meters, f) + standing.get(o, {}).get(f, 0)
            w = min(3, max(own_w.get(f, 1), pair_w.get(o, {}).get(f, 1))); d = total - 11
            out.append(dict(factor=f, with_=o, dice=r, total=total, off=d, notable=abs(d) >= BAR[w]))
    read = sorted([x for x in out if x["notable"]], key=lambda x: -abs(x["off"]))[:3]
    return out, [(x["factor"] + (" with " + x["with_"] if "with_" in x else ""), level(x["off"])) for x in read]
