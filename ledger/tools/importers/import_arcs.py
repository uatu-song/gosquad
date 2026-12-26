"""Character arcs from the arc trackers (7_characters/arcs/*_Arc_Tracker.md), as plan rows.

One row per tracker section (### heading), under the tracker's part (## heading), in file order:
where the character starts, each turn, where they end. `value` is the section heading plus its
"Emotional:" line where the tracker gives one. Every row quotes the heading line at its file:line.

The trackers were written under the OLD book numbers (old Book 2 = today's Books 2 and 3, old Book 3 =
today's Book 4, old Book 4 = today's Book 5). `book_as_written` keeps what the file says; `book` is
today's number where it can be told, and `numbering` says so. These are plan rows ("per the files");
Joe's own statements about an arc are ruling rows and outrank them.

Rebuilt on each run: rows with via "tracker" are replaced; hand rows are left alone.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codify as C

WHO = {"Ahdia": "CHR-AHDIA", "Ben": "CHR-BEN", "Bentley_Mack": "CHR-MACK", "Diana": "CHR-DIANA", "Eidolon": "CHR-EIDOLON",
       "FAERIS": "CHR-MOTHER-FAERIS", "Harding_Kain": "CHR-KAIN", "Harriet_Bourn": "CHR-BOURN", "Korede": "CHR-KOREDE",
       "Leah": "CHR-LEAH", "Leta": "CHR-LETA", "Rahs_Jericho": "CHR-JERICHO", "Ruth": "CHR-RUTH", "Ryu": "CHR-RYU",
       "Suzie_Rivets": "CHR-RIVETS", "Tess": "CHR-TESS", "The_Collector": "CHR-COLLECTOR",
       "The_Predecessor": "CHR-PREDECESSOR", "Victor": "CHR-VICTOR"}
TODAY = {"1": 1, "2": "2-3", "3": 4, "4": 5}


def clean(s):
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()


def main():
    rows = C._load("CHARACTER_ARCS")
    keep = [r for r in rows if r.get("via") != "tracker"]
    n = max([int(r["id"].split("-")[1]) for r in keep if "id" in r] or [0])
    out, per = [], {}
    for path in sorted(glob.glob("7_characters/arcs/*_Arc_Tracker.md")):
        who = WHO.get(os.path.basename(path)[:-len("_Arc_Tracker.md")])
        if not who:
            print("no code for", path)
            continue
        lines = open(path, encoding="utf-8").read().split("\n")
        part, order = None, 0
        for i, ln in enumerate(lines):
            if ln.startswith("## "):
                part = clean(ln[3:])
            elif ln.startswith("### ") and part:
                head = clean(ln[4:])
                emo = ""
                for nx in lines[i + 1:i + 14]:
                    if nx.startswith("#"):
                        break
                    m = re.match(r"\s*-\s*\*\*(Emotional|Emotional State|State|Arc)[^:]*:\*\*\s*(.+)", nx)
                    if m:
                        emo = clean(m.group(2))
                        break
                m = re.search(r"\bBooks? (\d)(?:\s*-\s*(\d))?", part) or re.search(r"\bBooks? (\d)(?:\s*-\s*(\d))?", head)
                order += 1
                n += 1
                row = {"id": "AR-%04d" % n, "code": who, "field": part, "value": head + (". " + emo if emo else ""),
                       "order": order, "file": "%s:%d" % (path, i + 1), "quote": ln.strip(), "source": "plan", "via": "tracker"}
                if m and m.group(2):
                    row.update(book_as_written=m.group(0), book="%s-%s" % (m.group(1), m.group(2)), numbering="old (tracker), as written")
                elif m:
                    if m.group(1) in TODAY:
                        row.update(book_as_written=m.group(0), book=TODAY[m.group(1)], numbering="old (tracker); book is today's number")
                    else:
                        row.update(book_as_written=m.group(0), book=int(m.group(1)), numbering="as written; later books are not mapped to today's numbers")
                else:
                    row["book"] = "series"
                out.append(row)
                per[who] = per.get(who, 0) + 1
    p = C._path("CHARACTER_ARCS")
    with open(p, "w", encoding="utf-8") as f:
        for r in keep + out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("CHARACTER_ARCS: kept %d, tracker rows %d" % (len(keep), len(out)))
    for k in sorted(per):
        print("  %-20s %d" % (k, per[k]))


if __name__ == "__main__":
    main()
