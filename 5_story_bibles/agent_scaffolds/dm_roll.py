"""Dice for the DM. Rolls once, prints the ruling, and adds it to a log.

  python3 dm_roll.py --log LOG.md dispute "Ruth: event" 2 "Bourn: event" -1
  python3 dm_roll.py --log LOG.md outcome "Tess gets into the records room" 1
"""
import argparse, secrets

CAP = 4          # keeps every roll able to succeed or fail
CLOSE = 2        # a dispute this close is blended

def d20(): return secrets.randbelow(20) + 1

def band(roll, mod):
    """The five results from 3_ttrpg/DICE_MECHANICS.md."""
    t = roll + mod
    if roll == 20: return "BEST: it works, with something extra"
    if roll == 1 or t <= 4: return "WORST: it fails and makes things worse"
    if t <= 9: return "FAILS: they need another way"
    if t <= 14: return "PARTLY: it works, with a complication"
    return "WORKS: it goes as intended"

def cost(roll):
    return "heavy, and it lasts" if roll <= 5 else "real, felt in their next scene" if roll <= 14 else "light"

def flaw(roll):
    return "takes over" if roll <= 5 else "shows, and someone notices" if roll <= 14 else "held in check, this time"

def dispute(a, ma, b, mb, roll=d20):
    while True:
        ra, rb = roll(), roll()
        if ra + ma != rb + mb: break
    win, lose = (a, b) if ra + ma > rb + mb else (b, a)
    gap = abs(ra + ma - rb - mb)
    how = "Close, so keep the loser's FIRM part." if gap <= CLOSE else "Clear, so it stands as proposed."
    return [f"- A: {a} | rolled {ra} {ma:+d} = {ra+ma}", f"- B: {b} | rolled {rb} {mb:+d} = {rb+mb}",
            f"- **Ruling: {win}.** {how}", f"- +2 on their next dispute: whoever proposed \"{lose}\""]

def outcome(event, m, roll=d20):
    r, c, f = roll(), roll(), roll()
    return [f"- Did it work? rolled {r} {m:+d} = {r+m} | **{band(r, m)}**",
            f"- What did it cost? rolled {c} | **{cost(c)}**", f"- How did their flaw show? rolled {f} | **{flaw(f)}**"]

def modifier(s):
    n = int(s)
    if abs(n) > CAP: raise argparse.ArgumentTypeError(f"must be between -{CAP} and +{CAP}")
    return n

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--log", required=True)
    s = p.add_subparsers(dest="kind", required=True)
    q = s.add_parser("dispute")
    for n, t in (("a", str), ("mod_a", modifier), ("b", str), ("mod_b", modifier)): q.add_argument(n, type=t)
    q = s.add_parser("outcome"); q.add_argument("event"); q.add_argument("mod", type=modifier)
    x = p.parse_args()
    head, lines = ("Dispute", dispute(x.a, x.mod_a, x.b, x.mod_b)) if x.kind == "dispute" else (f"Outcome: {x.event}", outcome(x.event, x.mod))
    text = f"### {head}\n\n" + "\n".join(lines) + "\n"
    print(text)
    with open(x.log, "a") as fh: fh.write(text + "\n")
