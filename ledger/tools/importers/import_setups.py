#!/usr/bin/env python3
"""Setups and payoffs for the written pages, derived from rows that are already proved.

    python3 ledger/tools/importers/import_setups.py

Category 7. PROMISES.jsonl already holds the setups someone named by hand. This adds, for every
book with pages (Book 1 pages, Book 2 draft):

  thread rows   one per thread code: planted where the thread first opens on the page, paid where a
                'resolves' row sits, otherwise open, with its last touch.            id  b1t-… / b2t-…
  reveal rows   one per (secret, person kept from it): planted where the page first shows them not
                knowing (does-not-know, believes-false, suspects), paid where they learn it,
                otherwise open at the end of the book.                              id  b1k-… / b2k-…

Every derived row quotes the page line it was planted on, so `rows.py check` proves it. Rows carry
via: derived and are rebuilt on every run; hand rows are never touched. 'open' means only that no
payoff row is filed in that book. Only Joe labels a setup red-herring or unimportant.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import rows as R  # noqa: E402

OUT = os.path.join(R.LEDGER, "PROMISES.jsonl")
ORDER = {}
for _i, (_b, _c, _p) in enumerate(R.prose_books()):
    ORDER[(int(_b), str(_c).lstrip("0") or "0")] = _i
KEPT = ("does-not-know", "believes-false", "suspects")


def pos(r):
    return (ORDER.get((int(r["book"]), str(r["chapter"]).lstrip("0") or "0"), 9999), int(r.get("line") or 0))


def load(name):
    p = os.path.join(R.LEDGER, name)
    return [json.loads(l) for l in io.open(p, encoding="utf-8").read().splitlines() if l.strip()]


def loc(r):
    return "B%d %s:%s" % (r["book"], r["chapter"], r["line"])


def titles(rows, key):
    return {r[key]: r.get("title", "") for r in rows if "id" not in r and key in r}


def threads(book, src):
    rows = load("THREADS.jsonl")
    tt = titles(rows, "code")
    by = {}
    for r in rows:
        if r.get("book") == book and r.get("source") == src and r.get("line") and "id" in r:
            by.setdefault(r["code"], []).append(r)
    for code in sorted(by):
        evs = sorted(by[code], key=pos)
        first = next((e for e in evs if e.get("beat") == "opens"), evs[0])
        res = [e for e in evs if e.get("beat") == "resolves"]
        last = evs[-1]
        row = {"id": "b%dt-%s" % (book, code[4:].lower()), "type": "setup-awaiting-payoff", "kind": "thread", "thread": code,
               "promise": tt.get(code) or code, "planted": loc(first), "book": book, "chapter": first["chapter"], "line": first["line"],
               "quote": first["quote"], "source": src, "via": "derived", "touches": len(evs), "last_touch": loc(last)}
        if res:
            row.update(status="paid", payoff="%s — %s" % (loc(res[-1]), res[-1].get("note", "")), payoff_quote=res[-1]["quote"])
        else:
            row.update(status="open", payoff="", notes="No 'resolves' row in Book %d; last touch %s (%s)." % (book, loc(last), last.get("beat")))
        yield row


def reveals(book, src):
    rows = load("KNOWLEDGE.jsonl")
    tt = titles(rows, "secret")
    by = {}
    for r in rows:
        if r.get("book") == book and r.get("source") == src and r.get("line") and "id" in r and not r.get("superseded_by"):
            by.setdefault((r["secret"], r["who"]), []).append(r)
    for (sec, who) in sorted(by):
        evs = sorted(by[(sec, who)], key=pos)
        kept = next((e for e in evs if e.get("state") in KEPT), None)
        if not kept:
            continue
        learn = next((e for e in evs if e.get("state") in ("learns", "knows") and pos(e) > pos(kept)), None)
        w = who.replace("CHR-", "").lower()
        row = {"id": "b%dk-%s-%s" % (book, sec[4:].lower(), w), "type": "setup-awaiting-payoff", "kind": "reveal", "secret": sec, "who": who,
               "promise": "%s: kept from %s (%s)" % (tt.get(sec) or sec, who.replace("CHR-", "").title(), kept["state"]),
               "planted": loc(kept), "book": book, "chapter": kept["chapter"], "line": kept["line"], "quote": kept["quote"], "source": src, "via": "derived"}
        if learn:
            row.update(status="paid", payoff="%s — %s" % (loc(learn), learn.get("how", "")), payoff_quote=learn["quote"])
        else:
            row.update(status="open", payoff="", notes="No later 'learns' row for %s in Book %d." % (who, book))
        yield row


def build():
    keep = [r for r in load("PROMISES.jsonl") if r.get("via") != "derived"]
    hand = {r.get("id") for r in keep}
    add = []
    counts = {}
    for book, src in ((1, "page"), (2, "draft")):
        for gen, k in ((threads, "threads"), (reveals, "reveals")):
            for row in gen(book, src):
                if row["id"] in hand:
                    continue
                st, why = R.verify(row)
                if st != "ok":
                    print("refused", row["id"], why)
                    continue
                add.append(row)
                key = (book, k, row["status"])
                counts[key] = counts.get(key, 0) + 1
    with io.open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(json.dumps(r, ensure_ascii=False) for r in keep + add) + "\n")
    print("PROMISES.jsonl  %d hand rows kept, %d derived" % (len(keep) - 1, len(add)))
    for (b, k, s), n in sorted(counts.items()):
        print("  Book %d %-8s %-5s %d" % (b, k, s, n))


if __name__ == "__main__":
    build()
