#!/usr/bin/env python3
"""Tag a piece of text with the codes it names.

The alias table comes from ledger/codex/INDEX.yaml (characters, mechanics, words,
locations, organizations, timelines). An alias that starts with a capital is matched
with its case; a lower-case alias is matched in any case. Aliases too common to be a
useful tag in planning notes are listed in LOOSE and skipped here (the prose tools in
codex.py still use them).
"""
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import rows as R  # noqa: E402

LOOSE = {"trigger", "constant", "campaign", "ER", "the island", "timeline", "Tank", "temporal", "freeze", "tanks",
         "avatar", "avatars", "clone", "clones", "hospital", "museum", "bonded", "Daniel", "Farah", "Bennett",
         "Suzie", "PAC", "docks", "Harbor", "mansion", "campsite", "campground", "reactor", "derby", "Tucker",
         "Harding", "Reed", "teleport", "baseline", "Prime", "Diana", "police department", "Bodega", "the Heart",
         "the Seed", "Academy", "penthouse", "medical bay", "Montclair", "Overlook", "Gale", "Lea", "Sable"}
# Planning notes use these freely; they are safe as tags there even though they are short.
KEEP = {"penthouse", "baseline", "Academy", "teleport", "mansion", "docks", "reactor", "the Seed", "the Heart", "clone", "clones",
        "Diana", "Reed", "avatar", "avatars"}
EXTRA = {
    "CHR-DIANA": ["Prime Ahdia", "Ahdia 1", "Ahdia-Prime", "Ahdia Prime"],
    "CHR-AHDIA": ["Ahdia-5", "Ahdia 5", "Temporalist"],
    "CHR-TESS": ["Tess Whitford"],
    "CHR-WHITFORD": ["Chief Whitford", "John Whitford", "Chief John Whitford"],
    "CHR-JERICHO": ["Rahs", "Raz Jericho", "Dr. Jericho"],
    "CHR-WEBB": ["Marcus Webb", "Officer Webb"],
    "CHR-KOREDE": ["Korede"],
    "CHR-BELLATRIX": ["Geneva-Bellatrix"],
    "MEC-EXILE-ISLAND": ["dictators", "despots", "reality TV", "reality show"],
    "MEC-CLONE-AVATARS": ["clone avatar", "clone avatars", "Kain Prime", "clone army", "decoy"],
    "MEC-TIME-TRAVEL": ["iteration", "iterations", "time loop", "utopia", "utopias"],
    "MEC-BASELINE": ["0.7%", "53.1%", "cellular"],
    "ORG-CADENS": ["C.A.D.E.N.S."],
    "LOC-CADENS-HQ": ["CADENS HQ"],
    "TL-5": ["Iteration 5", "fifth Ahdia"],
}
SECTIONS = ("characters", "mechanics", "words", "locations", "organizations", "timelines")

_TABLE = None


def table():
    """[(compiled regex, code)]"""
    global _TABLE
    if _TABLE is not None:
        return _TABLE
    idx = yaml.safe_load(open(os.path.join(R.LEDGER, "codex", "INDEX.yaml"), encoding="utf-8")) or {}
    out = []
    for sec in SECTIONS:
        for code, v in (idx.get(sec) or {}).items():
            names = list((v or {}).get("aliases") or []) + EXTRA.get(code, [])
            for a in names:
                if a.startswith("re:") or (a in LOOSE and a not in KEEP):
                    continue
                a2 = a.replace("’", "'")
                pat = r"(?<![A-Za-z0-9])" + re.escape(a2).replace(r"\ ", r"[\s_-]+") + r"(?:'s)?(?![A-Za-z0-9])"
                flags = 0 if a2[:1].isupper() else re.I
                out.append((re.compile(pat, flags), code))
    _TABLE = out
    return out


def tags(text):
    """Sorted list of codes named in the text."""
    t = (text or "").replace("’", "'")
    found = set()
    for rx, code in table():
        if code not in found and rx.search(t):
            found.add(code)
    # Tess is a Whitford; "Whitford" alone next to "Tess" means her, not the chief.
    if "CHR-WHITFORD" in found and "CHR-TESS" in found and not re.search(r"Chief|John|father|her dad", t):
        found.discard("CHR-WHITFORD")
    return sorted(found)


if __name__ == "__main__":
    print(tags(" ".join(sys.argv[1:])))
