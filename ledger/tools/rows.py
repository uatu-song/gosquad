#!/usr/bin/env python3
"""rows.py — one way into every ledger, and one check for all of them.

    python3 ledger/tools/rows.py lookup CHR-TESS          every row filed under a code, in every ledger
    python3 ledger/tools/rows.py lookup CHR-TESS --at 2:05   only rows at or before Book 2 chapter 5
    python3 ledger/tools/rows.py lookup CHR-TESS --in HEALTH,POWERS   only those ledgers (the code types a question needs)
    python3 ledger/tools/rows.py find "phrase"            where a phrase sits in the prose (book, chapter, line)
    python3 ledger/tools/rows.py check                    verify every quoted row against the file it cites
    python3 ledger/tools/rows.py stats                    what is filed, by ledger, source and book

SOURCES, strongest first:
    page    approved manuscript (Book 1 v1.2 sources)
    ruling  Joe's own words, logged in a DECISIONS_LOG
    draft   written prose not yet approved (Book 2 draft); true of the draft, not yet of the book
    plan    a planning file; always "per the files"
A row is only proof if its quote is found where it says. `check` proves that; nothing else does.
"""
import glob, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import _suite  # noqa: E402

ROOT = _suite.ROOT
LEDGER = os.path.join(ROOT, "ledger")
ORDER = {"page": 0, "ruling": 1, "draft": 2, "plan": 3, "index": 4}
CODE_KEYS = ("code", "codes", "secret", "who", "a", "b", "speaker", "to", "chapter_code", "timeline", "see", "theme", "links")


def n(s):
    s = _suite.norm(str(s)).replace("\u00a0", " ").replace("…", "...")
    s = s.replace("**", "").replace("*", "")
    return re.sub(r"\s+", " ", s).strip().lower()


_FILES = {}


def lines_of(path):
    full = path if os.path.isabs(path) else os.path.join(ROOT, path)
    if full not in _FILES:
        try:
            with io.open(full, encoding="utf-8") as f:
                _FILES[full] = f.read().split("\n")
        except (IOError, OSError, UnicodeDecodeError):
            _FILES[full] = None
    return _FILES[full]


_B1 = None


def chapter_file(book, chapter):
    """The prose file for a book and chapter id, or None."""
    global _B1
    book, chapter = str(book), str(chapter)
    if book == "1":
        if _B1 is None:
            _B1 = {str(_suite.chapter_id(f)): f for f in _suite.prose_files()}
        return _B1.get(chapter) or _B1.get(chapter.zfill(2))
    if book == "2":
        m = re.match(r"(\d+)", chapter)
        if m:
            p = os.path.join(ROOT, "6_manuscript", "book_2", "chapter_%02d.md" % int(m.group(1)))
            return p if os.path.exists(p) else None
    return None


def prose_books():
    out = [(1, str(_suite.chapter_id(f)), f) for f in _suite.prose_files()]
    for p in sorted(glob.glob(os.path.join(ROOT, "6_manuscript", "book_2", "chapter_[0-9][0-9].md"))):
        out.append((2, re.search(r"chapter_(\d+)", p).group(1), p))
    return out


def locate(quote, book=None):
    """Every (book, chapter, line) whose line contains the quote."""
    q = n(quote)
    hits = []
    if not q:
        return hits
    for b, ch, f in prose_books():
        if book and str(b) != str(book):
            continue
        for i, ln in enumerate(lines_of(f) or [], 1):
            if q in n(ln):
                hits.append((b, ch, i))
    return hits


def on_line(path, line, quote, slack=0):
    ls = lines_of(path)
    if ls is None:
        return False
    q = n(quote)
    for i in range(max(1, line - slack), min(len(ls), line + slack) + 1):
        if q in n(ls[i - 1]):
            return True
    return False


def in_file(path, quote):
    ls = lines_of(path)
    if ls is None:
        return False
    return n(quote) in n(" ".join(ls))


def ledgers():
    return sorted(glob.glob(os.path.join(LEDGER, "*.jsonl")))


def load(path):
    out = []
    for i, ln in enumerate(io.open(path, encoding="utf-8"), 1):
        ln = ln.strip()
        if not ln:
            continue
        try:
            r = json.loads(ln)
        except ValueError:
            out.append((i, None))
            continue
        out.append((i, r))
    return out


_RULINGS = None


def ruling_text():
    global _RULINGS
    if _RULINGS is None:
        t = ""
        for p in ([os.path.join(LEDGER, "DECISIONS_LOG.md")] + sorted(glob.glob(os.path.join(LEDGER, "decisions", "*.md")))
                  + glob.glob(os.path.join(ROOT, "canon", "*", "DECISIONS_LOG.md"))):
            if os.path.exists(p):
                t += " " + n(io.open(p, encoding="utf-8").read())
        _RULINGS = t
    return _RULINGS


def verify(r):
    """(status, detail). status: ok | miss | unchecked."""
    q = r.get("quote")
    src = r.get("source")
    if not q or not isinstance(q, str):
        return "unchecked", "no quote"
    if src == "ruling":
        return ("ok", "") if n(q) in ruling_text() else ("miss", "quote not in any DECISIONS_LOG")
    f = r.get("file") or ""
    m = re.match(r"^(.*?):(\d+)(?:-\d+)?$", f)
    if m and os.path.exists(os.path.join(ROOT, m.group(1))):
        return ("ok", "") if on_line(m.group(1), int(m.group(2)), q, slack=1) else ("miss", "not at " + f)
    if src in ("page", "draft") and r.get("book") not in (None, 0, "0") and r.get("line"):
        cf = chapter_file(r.get("book"), r.get("chapter"))
        if cf:
            ok = on_line(cf, int(r["line"]), q)
            return ("ok", "") if ok else ("miss", "not at %s:%s:%s" % (r.get("book"), r.get("chapter"), r.get("line")))
    if f and os.path.exists(os.path.join(ROOT, f)) and os.path.isfile(os.path.join(ROOT, f)):
        return ("ok", "") if in_file(f, q) else ("miss", "not in " + f)
    return "unchecked", "nowhere to look"


def cmd_check():
    bad = 0
    for path in ledgers():
        name = os.path.basename(path)
        tally = {}
        misses = []
        for i, r in load(path):
            if r is None:
                misses.append((i, "?", "line does not parse"))
                continue
            if "id" not in r:
                continue
            st, why = verify(r)
            key = (r.get("source", "?"), st)
            tally[key] = tally.get(key, 0) + 1
            if st == "miss":
                misses.append((i, r.get("id"), why))
        parts = []
        for src in sorted({k[0] for k in tally}, key=lambda s: ORDER.get(s, 9)):
            ok = tally.get((src, "ok"), 0)
            ms = tally.get((src, "miss"), 0)
            un = tally.get((src, "unchecked"), 0)
            parts.append("%s %d found%s%s" % (src, ok, (", %d MISSING" % ms) if ms else "", (", %d no quote to check" % un) if un else ""))
        print("%-22s %s" % (name, " · ".join(parts) or "empty"))
        for i, rid, why in misses[:12]:
            print("      line %d  %s  %s" % (i, rid, why))
        if len(misses) > 12:
            print("      ... and %d more" % (len(misses) - 12))
        bad += len(misses)
    print("\n%s" % ("CLEAN: every quoted row was found where it says." if not bad else "%d row(s) not found where they say." % bad))
    return 1 if bad else 0


def at_or_before(r, at):
    if not at:
        return True
    b, ch = at.split(":")
    rb = r.get("book")
    if rb in (None, 0, "0", "series"):
        return True
    try:
        if int(rb) != int(b):
            return int(rb) < int(b)
        m = re.match(r"(\d+)", str(r.get("chapter", "0")))
        return (int(m.group(1)) if m else 0) <= int(re.match(r"(\d+)", ch).group(1))
    except (TypeError, ValueError):
        return True


BIG = ("BIBLE_INDEX.jsonl", "DIALOGUE_BANK.jsonl", "PAGE_INDEX.jsonl", "NUMBERS.jsonl")


def cmd_lookup(term, at=None, wide=False, book=None, cat=None, grep=None, only=None):
    """Every row under a code. The two big ledgers (planning-file index, dialogue) print a
    count per file or chapter unless --all is given; --book, --cat and --grep narrow them."""
    t = term.upper()
    total = 0
    only = [x.strip().upper() for x in only.split(",")] if only else None
    for path in ledgers():
        if only and os.path.basename(path).split(".")[0].upper() not in only:
            continue
        big = os.path.basename(path) in BIG
        hits, title = [], None
        for _, r in load(path):
            if not r:
                continue
            vals = []
            for k in CODE_KEYS:
                v = r.get(k)
                vals += v if isinstance(v, list) else [v]
            vals = [str(v).upper() for v in vals if v]
            if not any(v == t or (len(t) > 5 and t in v) for v in vals):
                continue
            if "id" not in r:
                title = r.get("title") or title
                continue
            if book and str(r.get("book")) != str(book):
                continue
            if cat and cat not in (r.get("cats") or []) and cat != r.get("field") and cat != r.get("mood"):
                continue
            if grep and grep.lower() not in json.dumps(r, ensure_ascii=False).lower():
                continue
            if at_or_before(r, at):
                hits.append(r)
        if not hits and not title:
            continue
        print("\n%s%s" % (os.path.basename(path), ("  —  " + title) if title else ""))
        if big and not (wide or cat or grep):
            tally = {}
            for r in hits:
                k = (r.get("file") or "").rsplit(":", 1)[0] or "Book %s ch %s" % (r.get("book"), r.get("chapter"))
                tally[k] = tally.get(k, 0) + 1
            for k, v in sorted(tally.items(), key=lambda kv: -kv[1])[:25]:
                print("  %5d  %s" % (v, k))
            if len(tally) > 25:
                print("  ... and %d more files" % (len(tally) - 25))
            print("  (%d rows; add --all, --book N, --cat KIND or --grep WORD to print them)" % len(hits))
            total += len(hits)
            continue
        hits.sort(key=lambda r: (ORDER.get(r.get("source"), 9), str(r.get("book", "")), str(r.get("chapter", "")), int(r.get("line") or 0)))
        for r in hits:
            where = r.get("file") or ("B%s %s:%s" % (r.get("book"), r.get("chapter"), r.get("line")) if r.get("chapter") not in (None, "0") else "B%s" % r.get("book", "?"))
            what = r.get("field") or r.get("beat") or r.get("state") or ""
            val = r.get("value") if r.get("value") not in (None, "") else (r.get("note") or r.get("how") or "")
            sup = "  [OVERRULED by %s]" % r["superseded_by"] if r.get("superseded_by") else ""
            print("  [%s %s] %s%s: %s%s" % (r.get("source", "?").upper(), r["id"], (r.get("code") or r.get("secret") or (("%s → %s" % (r.get("a"), r.get("b"))) if r.get("a") else "")) + " ", what, val, sup))
            if r.get("quote"):
                print("        \"%s\"  (%s)" % (str(r["quote"])[:220], where))
        total += len(hits)
    print("\n%d row(s) for %s%s" % (total, term, (" at or before " + at) if at else ""))


def cmd_find(phrase):
    hits = locate(phrase)
    for b, ch, i in hits[:60]:
        print("  B%s %s:%s  %s" % (b, ch, i, (lines_of(chapter_file(b, ch)) or [""] * i)[i - 1][:200]))
    print("%d line(s)" % len(hits))


def cmd_stats():
    for path in ledgers():
        c, codes = {}, set()
        for _, r in load(path):
            if not r:
                continue
            if "id" not in r:
                if r.get("code") or r.get("secret"):
                    codes.add(r.get("code") or r.get("secret"))
                continue
            k = (r.get("source", "?"), str(r.get("book", "-")))
            c[k] = c.get(k, 0) + 1
            if r.get("code") or r.get("secret"):
                codes.add(r.get("code") or r.get("secret"))
        by = {}
        for (s, b), v in c.items():
            by.setdefault(s, {})[b] = v
        txt = " · ".join("%s %d" % (s, sum(by[s].values())) for s in sorted(by, key=lambda s: ORDER.get(s, 9)))
        print("%-22s %4d codes  %5d rows   %s" % (os.path.basename(path), len(codes), sum(c.values()), txt))


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(__doc__)
    elif a[0] == "check":
        sys.exit(cmd_check())
    elif a[0] == "lookup" and len(a) > 1:
        opt = lambda k: a[a.index(k) + 1] if k in a and a.index(k) + 1 < len(a) else None  # noqa: E731
        cmd_lookup(a[1], opt("--at"), "--all" in a, opt("--book"), opt("--cat"), opt("--grep"), opt("--in"))
    elif a[0] == "find" and len(a) > 1:
        cmd_find(" ".join(a[1:]))
    elif a[0] == "stats":
        cmd_stats()
    else:
        print(__doc__)
