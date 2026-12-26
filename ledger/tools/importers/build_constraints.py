#!/usr/bin/env python3
"""Write the constraints (CON- codes) into ledger/codex/CORE.yaml from Joe's rulings (category 13).

    python3 ledger/tools/importers/build_constraints.py

A constraint is a story-level rule Joe has ruled. Each one here is his own words, checked against
the decisions logs before it is written (a quote that is not in a log is refused), with the date
and the ledger rows that code it. One group, 'ruled': severity is Joe's to assign, so none is.
Planning-file "canon warnings" are NOT constraints; they stay in the planning index as plan rows.
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import rows as R  # noqa: E402

# (name, book, date, quote, rows)
CONS = [
    ("Book 2 ends on the Exile Island reveal", 2, "2026-12-20", "exile island reveal is how book 2 ends", "T-0597, K-0493"),
    ("The reader is fooled along with the team", 2, "2026-12-25", "tricking the Go Squad (and the reader) into thinking she was just down and out after the assassination of Geneva Windrow early in book 2", "T-0591, K-0490, K-0491"),
    ("Ruth finds out before Ahdia wakes", 2, "2026-12-25", "End of book 2, even before Ahdia wakes up.", "T-0596"),
    ("Ahdia does not collapse", 2, "2026-12-20", "Ahdia doesn't collapse. She's just exhausted from overworking, not in medical peril.", "T-0598, HL-0001"),
    ("Grief is her cover", 2, "2026-09-07", "Grief as the cover.", "T-0593"),
    ("No vanished dictators early", 2, "2026-12-20", "Instead of this early on, start smaller, like a regime army succumbing to a protest despite superior numbers.", "T-0599, MC-0035"),
    ("The Seed is never dormant", 2, "2026-09-07", "Never dormant but I think this could be more clearly illustrated; the secret from CADENS but not the team.", "T-0600, MC-0005, K-0494"),
    ("Ahdia does not translocate herself", 0, "2026-09-07", "Ahdia doesn't translocate herself--it's a FAERIS function, standard since book 1.", "MC-0001"),
    ("Baseline falls in proportion", 2, "2026-09-07", "Proportional, as Book 1 has it.", "MC-0026"),
    ("The team learns about the clones; the world does not", 2, "2026-09-07", "The team learns; the world doesn't.", "T-0602, K-0496, K-0497"),
    ("Kain's handler stays unnamed", 2, "2026-09-07", "Kain's handler recurs, unnamed.", "T-0603, K-0498"),
    ("Ahdia works from the MCC", 2, "2026-12-26", "book 2 should reveal in this scene, that Ahdia has been smartly using the FAERIS system to teleport from the MCC to the Go Squad whomever she observes needs her time abilities", "T-0604"),
    ("Only Tess works alone", 2, "2026-12-26", "Only Tess is left to her own devices with her own personal FAERIS.", "T-0605, T-0607"),
    ("Tess and Webb come later", 3, "2026-12-20", "Tess brutalizing Webb happens later.", "ledger/DECISIONS_LOG.md"),
    ("The FAERIS broadcast is a late save", 3, "2026-12-20", "This is supposed to be a late arriving unexpected save.", "ledger/DECISIONS_LOG.md"),
    ("AR-Ryu and Ryu never meet", 0, "2026-12-25", "AR-Ryu and Ryu never meet. That exchange would have never happened.", "CF-0768"),
    ("After the rift we stay away from Ahdia", 4, "2026-12-20", "After ahdia is lost to the dimensional rift, she's presumed dead again, and we don't return to her until it's time, when it's least expected.", "ledger/DECISIONS_LOG.md"),
    ("One Ahdia, one timeline", 0, "2026-12-26", "every timeline she jumps from immediately gets \"erased\" because Ahdia can only exist in one timeline, so doesn't exist in a multiverse", "T-0655"),
    ("Bellatrix never goes back before the recall", 0, "2026-12-26", "I did say that Bellatrix won't go further back in time than when Naima was recalled. So everything after that is fair game.", "T-0673"),
    ("Geneva is shot because Faraz makes it happen", 0, "2026-12-26", "Geneva always being shot is not a given--it only happens everytime because Faraz/Raz makes it happen", "T-0695, K-0513"),
    ("Jericho is the shooter", 0, "2026-12-26", "It think Raz Jericho has to be the shooter--he becomes the chief science officer of CADENS so he'd have access to the FAERIS drone teleportation tech.", "T-0684, K-0512"),
    ("Jericho is Faraz, revealed late", 0, "2026-12-26", "so rule it, Jericho is Faraz, late arc reveal", "K-0514"),
    ("The reader learns Geneva is Bellatrix in the last utopia", 0, "2026-12-26", "in the last world, that's our (the reader's) reveal that Geneva was Bellatrix all along.", "K-0510"),
    ("Diana does not know Bellatrix was Naima", 0, "2026-12-26", "What Diana doesn't know, what Bellatrix does not reveal is that she was once Naima, too, Diana's mother.", "K-0511"),
    ("The Helminth is one creature", 0, "2026-12-26", "The Helminth IS a giant tardigrade, not the thing that deploys tardigrade agents.", "T-0689, CF-0766"),
    ("Never say nexus", 0, "2026-12-26", "Ahdia being imbued with the hyper seed is also a nexus event (but don't call it that because I think Marvel uses that in their movies).", "T-0694, WRD-NEXUS"),
    ("Keep the plan simple", 0, "2026-12-26", "It just needs to track, and the less convoluted the better.", "ledger/DECISIONS_LOG.md"),
]


def q(s):
    return "'" + s.replace("'", "''") + "'"


def main():
    text = R.ruling_text()
    out = ["# CORE.yaml — the book's constraints (CON- codes in codex.py). Constraints are",
           "# story-level rules the author has ruled (\"no character explains the theme\").",
           "# Each needs an id, a name and the rule in the author's words.",
           "#",
           "# Written by ledger/tools/importers/build_constraints.py. Every rule below is Joe's wording, checked",
           "# against the decisions logs before it was written. One group, 'ruled': severity is Joe's to assign.",
           "# book 0 = the series. 'rows' are the ledger rows that code the same ruling.",
           "",
           "constraints:",
           "  ruled:"]
    n = refused = 0
    for name, book, date, quote, rows in CONS:
        if R.n(quote) not in text:
            refused += 1
            print("REFUSED (not in a decisions log):", quote[:80])
            continue
        n += 1
        out += ["  - id: CON_%03d" % n, "    name: %s" % q(name), "    book: %d" % book, "    ruled: '%s'" % date,
                "    rule: %s" % q("\"%s\" (Joe, %s)" % (quote, date)), "    rows: %s" % q(rows)]
    io.open(os.path.join(R.LEDGER, "codex", "CORE.yaml"), "w", encoding="utf-8").write("\n".join(out) + "\n")
    print("CORE.yaml  %d constraints written, %d refused" % (n, refused))


if __name__ == "__main__":
    main()
