#!/usr/bin/env python3
"""Book 2 draft: one STRUCTURE_MAP row per chapter, and its style numbers (categories 9, 10 and style).

    python3 ledger/tools/importers/book2_structure.py

POV and tense come from the POV rows filed while reading each chapter (CHAPTERS.jsonl, field pov).
Where and when come from the same reading. Words and style numbers are measured with the suite's own
style_metrics.metrics(), so they are comparable with Book 1's. Descriptive only.
The suite's POV authority (codex/CHAPTER_INDEX.yaml) stays Book 1 only, because the suite is
pointed at Book 1; Book 2's POV lives in these rows until the suite is pointed at Book 2.
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import rows as R  # noqa: E402
import style_metrics as SM  # noqa: E402

READ = {  # chapter: (where, when) as read on the draft pages
    "01": ("Community center plaza (Isaiah Bennett memorial); CADENS medical; the parkour academy; team base", "Day of the memorial riot and the morning after; the debate is three days out"),
    "02": ("Debate hall, downtown Caledonia; the penthouse; Tess's apartment; Kain's office; between dimensions", "Three days after the riot; the night Geneva is shot"),
    "03": ("The penthouse; CADENS; Ruth's kitchen", "The days after the assassination"),
    "04": ("CADENS hologram room; Fifth and Morrison; CADENS satellite facility", "A Thursday night some days after Geneva's death; Kain up eight points"),
    "05": ("Command center; downtown patrol route; CADENS medical bay; Ahdia's penthouse; the safe house", "The mob night and the morning after; title card: nine months until Leta's death"),
    "06": ("Tess and Leta's apartment; Ben's apartment", "The day after the mob attack, 7 PM to past 11 PM"),
    "07": ("Ahdia's penthouse; the rooftops home", "Three days after the mob attack, afternoon and that night"),
    "08": ("Ahdia's penthouse; Moldova", "A 9 AM treatment, then forty-eight hours later, then that evening"),
    "09": ("Ben's apartment; the Caledonia FBI field office", "Six months after the Tank Kain massacre; spans more than a week"),
    "10": ("The penthouse", "Month 2, an afternoon"),
    "11": ("First protest site rooftop; university plaza, community center and riverside park by comms", "One evening"),
    "12": ("Overwatch rooftop; riverside park; the community center; the academy back room", "The same night, to its end"),
}


def main():
    p = os.path.join(R.LEDGER, "STRUCTURE_MAP.jsonl")
    rows = [json.loads(l) for l in io.open(p, encoding="utf-8").read().splitlines() if l.strip()]
    rows = [r for r in rows if not str(r.get("id", "")).startswith("b2-")]
    pov = {}
    for _, r in R.load(os.path.join(R.LEDGER, "CHAPTERS.jsonl")):
        if r and r.get("book") == 2 and r.get("source") == "draft" and r.get("field") == "pov":
            pov[str(r["chapter"])] = r
    table = []
    for book, ch, path in R.prose_books():
        if int(book) != 2:
            continue
        ls = R.lines_of(path)
        title = next((re.sub(r"^.*?#\s*Chapter\s+\d+\s*:?\s*", "", l).strip() for l in ls if "# Chapter" in l), "")
        text = "\n".join(l for l in ls if l.strip() and not l.lstrip().startswith("#") and not l.lstrip().startswith("d#")
                         and not re.match(r"^\s*(\*End Chapter|\*\*Continues in|---)", l))
        m = SM.metrics(text)
        pr = pov.get(str(ch), {})
        where, when = READ[str(ch)]
        row = {"id": "b2-ch-%s" % ch, "book": 2, "chapter": str(ch), "title": title, "pov": pr.get("value", "not read"), "tense": pr.get("tense", ""),
               "location": where, "elapsed": when, "words": m["words"],
               "notes": ((pr.get("note") or "") + " [Book 2 draft, read in full 2026-12-26]").strip(),
               "style": {k: m[k] for k in ("sents", "mean", "median", "frag", "dial", "em", "ell", "semi", "ly", "said")}, "source": "draft"}
        if pr:
            row.update(line=pr["line"], quote=pr["quote"])
        rows.append(row)
        table.append((ch, title, pr.get("value", ""), m))
    with io.open(p, "w", encoding="utf-8") as fh:
        fh.write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
    sp = os.path.join(R.LEDGER, "STYLE_PROFILE.md")
    s = io.open(sp, encoding="utf-8").read()
    mark = "## Book 2 draft (measured 2026-12-26, descriptive only)"
    if mark in s:
        s = s[:s.index(mark)].rstrip() + "\n"
    s += "\n" + mark + "\n\nSame measures as the Book 1 table (rates per 10k words). These are draft pages, not approved prose.\n\n"
    s += "| ch | title | words | sents | mean | med | frag% | dial% | em | ell | semi | -ly | said% | pov |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|\n"
    for ch, title, pv, m in table:
        s += "| %s | %s | %d | %d | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |\n" % (
            ch, title, m["words"], m["sents"], m["mean"], m["median"], m["frag"], m["dial"], m["em"], m["ell"], m["semi"], m["ly"],
            m["said"] if m["said"] is not None else "-", pv)
    io.open(sp, "w", encoding="utf-8").write(s)
    print("STRUCTURE_MAP.jsonl  +%d Book 2 rows; STYLE_PROFILE.md Book 2 section written" % len(table))
    for ch, title, pv, m in table:
        print("  %s  %-34s %5d words  dial %s%%  frag %s%%" % (ch, title[:34], m["words"], m["dial"], m["frag"]))


if __name__ == "__main__":
    main()
