"""Relationships from the arc trackers (the "Relationships" part of each 7_characters/arcs/*_Arc_Tracker.md), as plan rows.

One row per bullet: a = the tracker's character, b = the person the sub-heading names (a CHR- code where the
registry knows them, else the name as written), value = the bullet. Sub-headings that say Romance, Romantic
or Love get kind "romantic". Plan rows ("per the files"), old book numbers as written.
The same is done for the "Relationships" parts of the profiles in 7_characters/profiles/ (via "profile").
Rebuilt on each run: rows with via "tracker" or "profile" are replaced; every other row is left alone.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codify as C
from import_arcs import WHO, clean

NAMES = [("Ahdia-Prime", "CHR-DIANA"), ("Ahdia Prime", "CHR-DIANA"), ("Diana", "CHR-DIANA"), ("AR-Ryu", "CHR-AR-RYU"),
         ("Mother FAERIS", "CHR-MOTHER-FAERIS"), ("FAERIS", "CHR-MOTHER-FAERIS"), ("Ahdia", "CHR-AHDIA"), ("Ruth", "CHR-RUTH"),
         ("Ben", "CHR-BEN"), ("Tess", "CHR-TESS"), ("Leah", "CHR-LEAH"), ("Victor", "CHR-VICTOR"), ("Ryu", "CHR-RYU"),
         ("Korede", "CHR-KOREDE"), ("Leta", "CHR-LETA"), ("Bellatrix", "CHR-BELLATRIX"), ("Geneva", "CHR-GENEVA"),
         ("Kain", "CHR-KAIN"), ("Bourn", "CHR-BOURN"), ("Mack", "CHR-MACK"), ("Jericho", "CHR-JERICHO"), ("Firas", "CHR-FIRAS"),
         ("Eidolon", "CHR-EIDOLON"), ("Rivets", "CHR-RIVETS"), ("Suzie", "CHR-RIVETS"), ("Whitford", "CHR-WHITFORD"),
         ("Webb", "CHR-WEBB"), ("Helminth", "CHR-HELMINTH"), ("Collector", "CHR-COLLECTOR"), ("Predecessor", "CHR-PREDECESSOR"),
         ("Intermediary", "CHR-INTERMEDIARY"), ("Naima", "CHR-NAIMA"), ("Faraz", "CHR-FARAZ"), ("Conclave", "ORG-CONCLAVE"),
         ("Go Squad", "ORG-GO-SQUAD"), ("CADENS", "ORG-CADENS"), ("TRIOMF", "ORG-TRIOMF")]


def code_in(text, known, skip=None):
    low = text.lower()
    return next((c for nme, c in NAMES if re.search(r"\b" + re.escape(nme.lower()) + r"\b", low) and c in known and c != skip), None)


def read(path, who, via, known, n, out, per, unnamed):
    lines = open(path, encoding="utf-8").read().split("\n")
    level, head, other, sec, under = 0, None, None, (None, None), None
    for i, ln in enumerate(lines):
        m = re.match(r"(#{2,4}) (.+)", ln)
        if m:
            lv, title = len(m.group(1)), clean(m.group(2))
            if level and lv > level:
                head, other = title, code_in(title, known, who)
                sec, under = (head, other), None
                if not other:
                    unnamed[head] = unnamed.get(head, 0) + 1
            elif "Relationship" in title:
                level = lv
                t = re.match(r"Relationship (?:to|with) (.+)", title)
                head = t.group(1) if t else None
                other = code_in(head, known, who) if head else None
                sec, under = (head, other), None
            else:
                level, head, other = 0, None, None
            continue
        if not level:
            continue
        label = re.match(r"\s*[-*]?\s*\*\*([^*]{2,60}?):?\*\*:?\s*$", ln)
        if label:  # a bold label on its own line names who the lines under it are about
            lab = clean(label.group(1)).rstrip(":")
            if code_in(lab, known, who) or not sec[1]:
                head, other, under = lab, code_in(lab, known, who), None
                if not other:
                    unnamed[head] = unnamed.get(head, 0) + 1
            else:  # a label such as "Their Dynamic" under a person's heading stays with that person
                head, other, under = sec[0], sec[1], lab
            continue
        text = clean(re.sub(r"^\s*[-*]\s+", "", ln))
        if len(text) < 12 or text.startswith("|") or text.startswith("---"):
            continue
        h, o = head, other
        nm = re.match(r"\s*[-*]?\s*\*\*([^*:]{2,50}):?\*\*:?\s*(.+)", ln)
        if nm and code_in(nm.group(1), known, who):
            h, o = clean(nm.group(1)), code_in(nm.group(1), known, who)
        if not h:
            continue
        n += 1
        row = {"id": "RL-%04d" % n, "a": who, "b": o or h, "b_as_written": h, "value": text, "book": "series",
               "file": "%s:%d" % (path, i + 1), "quote": text, "source": "plan", "via": via}
        if under:
            row["under"] = under
        if re.search(r"Romance|Romantic|\bLove", " ".join(x for x in (h, under, sec[0]) if x)):
            row["kind"] = "romantic"
        out.append(row)
        per[who] = per.get(who, 0) + 1
    return n


def main():
    known = set(re.findall(r"^  ((?:CHR|ORG)-[A-Z0-9-]+):", open("ledger/codex/INDEX.yaml", encoding="utf-8").read(), re.M))
    rows = C._load("RELATIONSHIPS")
    keep = [r for r in rows if r.get("via") not in ("tracker", "profile")]
    n = max([int(r["id"].split("-")[1]) for r in keep if "id" in r] or [0])
    out, per, unnamed, nocode = [], {}, {}, []
    for path in sorted(glob.glob("7_characters/arcs/*_Arc_Tracker.md")):
        n = read(path, WHO.get(os.path.basename(path)[:-len("_Arc_Tracker.md")]), "tracker", known, n, out, per, unnamed)
    for path in sorted(glob.glob("7_characters/profiles/*.md")):
        base = os.path.basename(path)[:-3].replace("_", " ")
        who = code_in(base, known)
        if not who:
            nocode.append(os.path.basename(path))
            continue
        n = read(path, who, "profile", known, n, out, per, unnamed)
    with open(C._path("RELATIONSHIPS"), "w", encoding="utf-8") as f:
        for r in keep + out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("RELATIONSHIPS: kept %d, tracker rows %d, profile rows %d (romantic %d)" % (
        len(keep), sum(1 for r in out if r["via"] == "tracker"), sum(1 for r in out if r["via"] == "profile"), sum(1 for r in out if r.get("kind"))))
    print("  per character:", ", ".join("%s %d" % (k[4:], per[k]) for k in sorted(per)))
    if unnamed:
        print("  named as written (no code):", "; ".join(sorted(unnamed)))
    if nocode:
        print("  profiles with no character code (not read):", ", ".join(nocode))


if __name__ == "__main__":
    main()
