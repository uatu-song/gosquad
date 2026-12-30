#!/usr/bin/env python3
"""Every line of the written pages, under the codes it names: ledger/PAGE_INDEX.jsonl.

    python3 ledger/tools/importers/import_pages.py

The page-side twin of BIBLE_INDEX.jsonl. One row per prose line of Book 1 (v1.2 sources, source: page)
and the Book 2 draft (source: draft): book, chapter, line, the line itself (capped at 300 characters on a
word break), the codes its own words name (characters, places, organizations, mechanics, items, watched
words), the codes named in the three lines before it (near: who a bare "she" most likely is), the kind
of statement it looks like (cats: age, health, relationship, knowledge, arc, power, when, where, setup,
theme, rule, number, speech, item) and the ids of every hand-filed ledger row that cites that line
(filed). This is how any code is found on the page, and how a line is seen to be still unfiled.

Found by rule and rebuilt on every run. A row proves only that the page says this here.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import rows as R  # noqa: E402
import tagger as T  # noqa: E402
import import_bible as IB  # noqa: E402

OUT = os.path.join(R.LEDGER, "PAGE_INDEX.jsonl")
SKIP = ("PAGE_INDEX.jsonl", "BIBLE_INDEX.jsonl", "NUMBERS.jsonl", "DIALOGUE_BANK.jsonl")


def filed():
    """(book, chapter, line) -> [row ids] from every hand ledger."""
    idx = {}
    for p in R.ledgers():
        if os.path.basename(p) in SKIP:
            continue
        for _, r in R.load(p):
            if r and r.get("id") and r.get("line") and r.get("source") in ("page", "draft") and r.get("chapter") is not None:
                try:
                    k = (int(r.get("book", 1)), str(r["chapter"]).lstrip("0") or "0", int(r["line"]))
                except (TypeError, ValueError):
                    continue
                idx.setdefault(k, []).append(r["id"])
    return idx


def cut(s):
    s = s.strip()
    if len(s) > 300:
        s = s[:300].rsplit(" ", 1)[0]
    return s


def build():
    cites = filed()
    n = n_code = n_filed = 0
    per = {}
    with io.open(OUT, "w", encoding="utf-8") as out:
        out.write(json.dumps({"_schema": "PAGE_INDEX", "what": "Every prose line of Book 1 (page) and the Book 2 draft (draft), under the codes it names.",
                              "fields": {"codes": "codes named by the line's own words", "near": "codes named in the three lines before it",
                                         "cats": "kind of statement, by rule", "filed": "ids of hand-filed rows that cite this line"},
                              "query": "rows.py lookup LOC-DOCKS --book 1 | --cat health | --grep word"}, ensure_ascii=False) + "\n")
        for book, ch, path in R.prose_books():
            src = "page" if int(book) == 1 else "draft"
            recent = []
            for i, raw in enumerate(R.lines_of(path) or [], 1):
                text = raw.strip()
                if not text or text.startswith("#") or text.startswith("<!--") or text.startswith("---") or text.startswith("*End Chapter"):
                    continue
                q = cut(text)
                if len(q) < 2 or not R.on_line(path, i, q):
                    continue
                own = T.tags(text)
                near = sorted({c for prev in recent for c in prev} - set(own))
                recent = (recent + [own])[-3:]
                n += 1
                row = {"id": "P-%05d" % n, "book": int(book), "chapter": str(ch), "line": i, "quote": q, "codes": own, "source": src}
                if near:
                    row["near"] = near
                cats = [k for k, rx in IB.CATS if rx.search(text)]
                if cats:
                    row["cats"] = cats
                f = cites.get((int(book), str(ch).lstrip("0") or "0", i))
                if f:
                    row["filed"] = f
                    n_filed += 1
                if own:
                    n_code += 1
                st = per.setdefault(int(book), [0, 0, 0])
                st[0] += 1
                st[1] += 1 if own else 0
                st[2] += 1 if f else 0
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("PAGE_INDEX.jsonl  %d lines (%d name a code, %d are cited by a hand-filed row)" % (n, n_code, n_filed))
    for b in sorted(per):
        print("  Book %d: %d lines · %d name a code · %d cited by a hand-filed row" % (b, per[b][0], per[b][1], per[b][2]))


if __name__ == "__main__":
    build()
