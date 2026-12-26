#!/usr/bin/env python3
"""Add hand-filed rows to any ledger, each one proven before it is written.

    import codify as C
    C.page("CHARACTER_FACTS", "CF", 1, "twenty-seven years old", code="CHR-AHDIA", field="age", value="27")
    C.draft("CHARACTER_FACTS", "CF", "seventeen years old and learning", code="CHR-KOREDE", field="age", value="17")
    C.ruling("MECHANICS", "MC", "every timeline she jumps from", code="MEC-TIME-TRAVEL", value="...")
    C.plan("LOCATIONS", "LC", "canon/book_1_ed1/CH01-30_TOPOGRAPHY.md", "third-biggest US city", code="LOC-CALEDONIA")
    C.done()

page  = Book 1 v1.2 page line.  draft = Book 2 draft page line.
ruling = Joe's own words, found in a DECISIONS_LOG.  plan = a planning file's line ("per the files").
A row that cannot be proven is refused and reported; nothing is written for it.
Rows are appended once: the same code, field and quote is never filed twice. They carry via: hand
so the bulk importers leave them in place when they rebuild a ledger.
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import rows as R  # noqa: E402

_CACHE = {}
_REFUSED = []
_ADDED = {}


def _path(name):
    return os.path.join(R.LEDGER, name if name.endswith(".jsonl") else name + ".jsonl")


def _load(name, schema=None):
    p = _path(name)
    if p not in _CACHE:
        rows = []
        if os.path.exists(p):
            rows = [json.loads(l) for l in io.open(p, encoding="utf-8").read().splitlines() if l.strip()]
        elif schema:
            rows = [{"_schema": schema}]
        _CACHE[p] = rows
    return _CACHE[p]


def schema(name, text):
    """Create the ledger with a schema line if it does not exist yet."""
    rows = _load(name, text)
    if not rows:
        rows.append({"_schema": text})


def _key(r):
    return (r.get("code") or r.get("secret") or r.get("a"), r.get("b"), r.get("who"), r.get("field") or r.get("beat") or r.get("state"),
            R.n(r.get("quote") or ""), r.get("source"), str(r.get("book")), str(r.get("chapter")))


def _next(rows, prefix):
    hi = 0
    for r in rows:
        i = str(r.get("id", ""))
        if i.startswith(prefix + "-"):
            try:
                hi = max(hi, int(i.split("-")[-1]))
            except ValueError:
                pass
    return hi + 1


def add(name, prefix, row):
    rows = _load(name)
    k = _key(row)
    for r in rows:
        if "id" in r and _key(r) == k:
            return r["id"]
    width = 4
    for r in rows:
        if str(r.get("id", "")).startswith(prefix + "-"):
            width = len(str(r["id"]).split("-")[-1])
            break
    rid = "%s-%0*d" % (prefix, width, _next(rows, prefix))
    out = {"id": rid}
    out.update(row)
    out["via"] = "hand"
    st, why = R.verify(out)
    if st != "ok":
        _REFUSED.append((name, row.get("code") or row.get("secret") or row.get("a"), (row.get("quote") or "")[:70], why))
        return None
    rows.append(out)
    name = os.path.basename(_path(name))
    _ADDED[name] = _ADDED.get(name, 0) + 1
    return rid


def _prose(name, prefix, book, quote, source, chapter=None, **f):
    hits = R.locate(quote, book)
    if chapter is not None:
        want = str(chapter).lstrip("0") or "0"
        hits = [h for h in hits if str(h[1]).lstrip("0") == want]
    if not hits:
        _REFUSED.append((name, f.get("code") or f.get("secret") or f.get("a"), quote[:70], "not on a Book %s page" % book))
        return None
    b, ch, ln = hits[0]
    row = dict(f)
    row.update(book=int(b), chapter=str(ch), line=ln, quote=quote, source=source)
    if len(hits) > 1:
        row["also_at"] = ["%s:%s" % (h[1], h[2]) for h in hits[1:6]]
    return add(name, prefix, row)


def page(name, prefix, book, quote, chapter=None, **f):
    return _prose(name, prefix, book, quote, "page" if int(book) == 1 else "draft", chapter, **f)


def draft(name, prefix, quote, chapter=None, **f):
    return _prose(name, prefix, 2, quote, "draft", chapter, **f)


def ruling(name, prefix, quote, **f):
    row = dict(f)
    row.setdefault("book", "series")
    row.update(quote=quote, source="ruling")
    return add(name, prefix, row)


def plan(name, prefix, path, quote, **f):
    ls = R.lines_of(path) or []
    q = R.n(quote)
    for i, ln in enumerate(ls, 1):
        if q in R.n(ln):
            row = dict(f)
            row.update(file="%s:%d" % (path, i), quote=quote, source="plan")
            return add(name, prefix, row)
    _REFUSED.append((name, f.get("code") or f.get("secret") or f.get("a"), quote[:70], "not in " + path))
    return None


_DIRTY = set()


def done():
    for p, rows in _CACHE.items():
        if os.path.basename(p) in _ADDED or p in _DIRTY or not os.path.exists(p):
            with io.open(p, "w", encoding="utf-8") as fh:
                fh.write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
    for name in sorted(_ADDED):
        print("%-24s +%d rows" % (name, _ADDED[name]))
    if _REFUSED:
        print("\nREFUSED (not proven, not written): %d" % len(_REFUSED))
        for name, code, q, why in _REFUSED:
            print("  %-18s %-24s %s  <- %s" % (name, code, q, why))
    return len(_REFUSED)
