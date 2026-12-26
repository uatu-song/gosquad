#!/usr/bin/env python3
"""
ruling.py — code a ruling or a ratified plot point the moment Joe makes it.

    python3 ledger/tools/ruling.py thread THR-CODE --book 2 --beat advances --quote "Joe's words" --note "what it settles"
    python3 ledger/tools/ruling.py know SEC-CODE --who CHR-RUTH --state learns --book 2 --quote "..." --how "..."
    python3 ledger/tools/ruling.py item ITM-CODE --book 2 --beat introduced --holder "..." --quote "..."
    python3 ledger/tools/ruling.py theme THM-CODE --book 2 --beat stated --quote "..."

Add --title "plain name" the first time a code is used; the definition row is written for you.
--chapter defaults to "0", which means "ruled for the book, not yet placed in a chapter".
--date is the day Joe said it (default today). Every row is source: ruling, and --quote must be
Joe's own words. A ruling row is never checked against the prose, because it may not be written yet.
Then log the same words in ledger/DECISIONS_LOG.md. See ledger/CODIFY_AS_WE_GO.md.
"""
import argparse, datetime, io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _suite as S

KINDS = {  # file, id prefix, code key, code prefix, allowed beats/states
    "thread": ("THREADS.jsonl", "T", "code", "THR-", {"opens", "advances", "turns", "resolves", "dangling"}),
    "item": ("ITEMS.jsonl", "I", "code", "ITM-", {"introduced", "used", "moves", "changes", "described"}),
    "theme": ("THEMES.jsonl", "H", "code", "THM-", {"stated", "dramatized", "challenged"}),
    "know": ("KNOWLEDGE.jsonl", "K", "secret", "SEC-", {"learns", "knows", "suspects", "believes-false", "does-not-know", "forgets"}),
}


def add(kind, code, book, quote, beat=None, state=None, who=None, chapter="0", line=0, note="", how="",
        holder="", title=None, date=None):
    fname, pre, key, cpre, allowed = KINDS[kind]
    path = S.P("ledger", fname)
    rows = [json.loads(l) for l in io.open(path, encoding="utf-8").read().splitlines() if l.strip()]
    if not code.startswith(cpre):
        sys.exit(f"{code}: a {kind} code starts with {cpre}")
    what = state if kind == "know" else beat
    if what not in allowed:
        sys.exit(f"{code}: '{what}' is not one of {sorted(allowed)}")
    if not quote.strip():
        sys.exit("a ruling row needs Joe's own words in --quote")
    out = []
    if not any(r.get(key) == code and "id" not in r for r in rows):
        if not title:
            sys.exit(f"{code} is new: pass --title. Check the existing codes first so one thing has one code.")
        d = {key: code, "title": title}
        if kind == "theme":
            d["status"] = "candidate"
        out.append(d)
    n = max([int(r["id"].split("-")[1]) for r in rows if "id" in r] or [0]) + 1
    rec = {"id": f"{pre}-{n:04d}", key: code}
    if kind == "know":
        if not who:
            sys.exit("know rows need --who (a CHR- code, TEAM, READER, or a plain label)")
        rec.update(who=who, book=book, chapter=str(chapter), line=line, state=state, how=how or note)
    else:
        rec.update(book=book, chapter=str(chapter), line=line, beat=beat)
        if kind == "item":
            rec["holder"] = holder
        rec["note"] = note
    rec.update(quote=quote, source="ruling", ruled=date or datetime.date.today().isoformat(), verified=True)
    out.append(rec)
    with io.open(path, "a", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    return rec["id"]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("kind", choices=KINDS); p.add_argument("code")
    p.add_argument("--book", type=int, required=True); p.add_argument("--quote", required=True)
    for a in ("beat", "state", "who", "note", "how", "holder", "title", "date"):
        p.add_argument("--" + a, default=None)
    p.add_argument("--chapter", default="0"); p.add_argument("--line", type=int, default=0)
    a = p.parse_args()
    print(add(a.kind, a.code, a.book, a.quote, beat=a.beat, state=a.state, who=a.who, chapter=a.chapter, line=a.line,
              note=a.note or "", how=a.how or "", holder=a.holder or "", title=a.title, date=a.date))
