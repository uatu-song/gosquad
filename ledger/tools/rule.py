#!/usr/bin/env python3
"""rule.py — the one way a ruling enters the codex, and the check that nothing skipped it.

    python3 ledger/tools/rule.py add --book 2 --field "move map" \\
        --value "The ball sits at move 15." --said "I think 15" \\
        --to ARCS:CHR-TESS --to CHAPTERS:CH-2-07 [--replaces B-0161] [--amends B-0163]
    python3 ledger/tools/rule.py add --book series --field method --value "..." --said "..." --scope book
    python3 ledger/tools/rule.py now CHR-LEAH [--book 2]     what is CURRENTLY ruled for a code (replaced rulings hidden)
    python3 ledger/tools/rule.py history CHR-LEAH            the same, with replaced rulings shown
    python3 ledger/tools/rule.py supersede B-0161 --by B-0222 [--amend]
    python3 ledger/tools/rule.py check                       exit 1 if any ruling is filed nowhere but BOOKS
    python3 ledger/tools/rule.py categories                  the --to names

`add` does everything in one step, or nothing:
  1. writes Joe's words to the decisions log of that book (ledger/decisions/BOOK_<n>.md or SERIES.md)
  2. writes the ruling row in BOOKS.jsonl (next B- id)
  3. writes one row per --to in that category ledger, under an EXISTING code, carrying `from: B-id`
  4. marks anything it replaces (`superseded_by`) or changes in part (`amended_by`), in BOOKS and
     in every category row that came from it.
A ruling about the book as a whole (method, game, tone, title) takes `--scope book` instead of --to.
--said is Joe's message verbatim. --quote (optional) is the part of it the rows cite; default: all of it.

Book label, everywhere: an integer for one book, or the word "series". Nothing else.
"""
import argparse, datetime, glob, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
LEDGER = os.path.join(ROOT, "ledger")
FIRST_ENFORCED = 67   # B-0067: first ruling of the Book 2 rebuild (2026-12-29). Earlier rows were coded by hand under T-/K-/PW- ids.

CATS = {  # name: (file, id prefix, default field)
    "ARCS": ("CHARACTER_ARCS.jsonl", "AR", "Book {book} (Joe)"),
    "FACTS": ("CHARACTER_FACTS.jsonl", "CF", "other"),
    "CHAPTERS": ("CHAPTERS.jsonl", "C", "{field} (Joe)"),
    "MECHANICS": ("MECHANICS.jsonl", "MC", "rule"),
    "ORGS": ("ORGANIZATIONS.jsonl", "OG", "rule"),
    "LOCATIONS": ("LOCATIONS.jsonl", "LC", "use"),
    "POWERS": ("POWERS.jsonl", "PW", "rule"),
    "REL": ("RELATIONSHIPS.jsonl", "RL", None),
    "HEALTH": ("HEALTH.jsonl", "H", "state"),
    "TIMELINES": ("TIMELINES.jsonl", "TL", "event"),
}
PREFIX_OK = {"ARCS": ("CHR-",), "FACTS": ("CHR-",), "CHAPTERS": ("CH-",), "MECHANICS": ("MEC-",), "ORGS": ("ORG-",),
             "LOCATIONS": ("LOC-",), "POWERS": ("CHR-", "ORG-"), "REL": ("CHR-",), "HEALTH": ("CHR-",), "TIMELINES": ("TL-", "CHR-")}


def die(msg):
    sys.stderr.write("REFUSED: " + msg + "\n")
    sys.exit(2)


def read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def rows(path):
    for ln in read(path):
        if ln.strip():
            try:
                yield json.loads(ln)
            except ValueError:
                pass


def ledger_files():
    return sorted(glob.glob(os.path.join(LEDGER, "*.jsonl")))


SKIP = ("BIBLE_INDEX.jsonl", "PAGE_INDEX.jsonl", "DIALOGUE_BANK.jsonl", "NUMBERS.jsonl")


def known_codes():
    out = set()
    for p in ledger_files():
        if os.path.basename(p) in SKIP:
            continue
        for r in rows(p):
            for k in ("code", "a", "b", "who", "secret"):
                v = r.get(k)
                if isinstance(v, str):
                    out.add(v)
    for p in glob.glob(os.path.join(LEDGER, "codex", "*.yaml")):
        out.update(re.findall(r"\b[A-Z]{2,4}-[A-Z0-9][A-Z0-9-]+\b", io.open(p, encoding="utf-8").read()))
    return out


def next_id(path, pre):
    m = 0
    for ln in read(path):
        g = re.search(r'"id": "%s-(\d+)"' % re.escape(pre), ln)
        if g:
            m = max(m, int(g.group(1)))
    return m + 1


def book_label(b):
    b = str(b).strip().lower()
    if b == "series":
        return "series"
    if b.isdigit():
        return int(b)
    die('book must be a number or "series", got %r' % b)


def bnum(i):
    m = re.match(r"B-(\d+)$", i or "")
    return int(m.group(1)) if m else None


def mark(old, new, key):
    """Set key=new on BOOKS row `old` and on every category row that came from it."""
    hit = 0
    for p in ledger_files():
        if os.path.basename(p) in SKIP:
            continue
        lines, changed = read(p), False
        for i, ln in enumerate(lines):
            if ('"%s"' % old) not in ln:
                continue
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if r.get("id") == old or r.get("from") == old:
                r[key] = new
                lines[i] = json.dumps(r, ensure_ascii=False)
                changed, hit = True, hit + 1
        if changed:
            with io.open(p, "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
    return hit


def cmd_add(a):
    book = book_label(a.book)
    said = a.said.strip()
    quote = (a.quote or said).strip()
    if quote not in said:
        die("--quote must be an exact part of --said")
    if not a.to and a.scope != "book":
        die("give at least one --to CATEGORY:CODE, or --scope book for a ruling about the book as a whole")
    codes = known_codes()
    targets = []
    for t in a.to or []:
        if ":" not in t:
            die("--to wants CATEGORY:CODE, got %r" % t)
        cat, code = t.split(":", 1)
        cat = cat.upper()
        if cat not in CATS:
            die("unknown category %r. One of: %s" % (cat, ", ".join(sorted(CATS))))
        mec = None
        if "@" in code:
            code, mec = code.split("@", 1)
        parts = code.split("+")
        if cat == "REL" and len(parts) != 2:
            die("REL wants two characters: REL:CHR-A+CHR-B")
        for c in parts + ([mec] if mec else []):
            if c not in codes:
                die("code %s is not in the codex. Use an existing code (codex.py --list); a new one needs Joe's word and a definition row first." % c)
        if not any(p.startswith(PREFIX_OK[cat]) for p in parts):
            die("%s does not belong in %s" % (code, cat))
        targets.append((cat, parts, mec))
    for old in (a.replaces or []) + (a.amends or []):
        if bnum(old) is None:
            die("--replaces/--amends want a B- id, got %r" % old)
    date = a.date or datetime.date.today().isoformat()
    bid = "B-%04d" % next_id(os.path.join(LEDGER, "BOOKS.jsonl"), "B")
    logname = "SERIES.md" if book == "series" else "BOOK_%d.md" % book
    logrel = "ledger/decisions/" + logname
    logpath = os.path.join(ROOT, logrel)
    os.makedirs(os.path.dirname(logpath), exist_ok=True)
    new = not os.path.exists(logpath)
    filed = ["%s:%s" % (c, "+".join(p)) for c, p, _ in targets] or ["book-level"]
    with io.open(logpath, "a", encoding="utf-8") as f:
        if new:
            f.write("# Decisions: %s\n\nJoe's rulings, verbatim, newest last. Written by `ledger/tools/rule.py add`; earlier rulings are in `ledger/DECISIONS_LOG.md`.\n" % ("the series" if book == "series" else "Book %d" % book))
        f.write("\n## %s: %s (%s)\n\n" % (date, a.heading or a.field, bid))
        if a.context:
            f.write(a.context.strip() + "\n\n")
        f.write('**Joe, verbatim:** "%s"\n\n' % said)
        f.write("**Ruled:** %s\n\n**Filed:** %s%s%s\n" % (
            a.value, ", ".join(filed),
            ("; replaces " + ", ".join(a.replaces)) if a.replaces else "",
            ("; amends " + ", ".join(a.amends)) if a.amends else ""))
    base = {"value": a.value, "quote": quote, "source": "ruling", "file": logrel, "date": date}
    b = {"id": bid, "code": "BK-SERIES" if book == "series" else "BK-%d" % book, "field": a.field}
    b.update(base)
    if a.scope == "book" and not targets:
        b["scope"] = "book"
    if a.replaces:
        b["replaces"] = a.replaces
    if a.amends:
        b["amends"] = a.amends
    with io.open(os.path.join(LEDGER, "BOOKS.jsonl"), "a", encoding="utf-8") as f:
        f.write(json.dumps(b, ensure_ascii=False) + "\n")
    made = [bid]
    for cat, parts, mec in targets:
        fn, pre, deff = CATS[cat]
        path = os.path.join(LEDGER, fn)
        r = {"id": "%s-%04d" % (pre, next_id(path, pre))}
        if cat == "REL":
            r.update({"a": parts[0], "b": parts[1]})
        else:
            r["code"] = parts[0]
            r["field"] = deff.format(book=book, field=a.field)
            if mec:
                r["mec"] = mec
            if cat == "CHAPTERS":
                m = re.match(r"CH-\d+-0*(\d+\w*)$", parts[0])
                r["chapter"], r["line"] = (m.group(1) if m else "0"), 0
        r.update({"value": a.value, "book": book, "ruled": date, "file": logrel, "quote": quote,
                  "source": "ruling", "via": "rule.py", "from": bid})
        with io.open(path, "a", encoding="utf-8") as f:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
        made.append(r["id"])
    for old in a.replaces or []:
        mark(old, bid, "superseded_by")
    for old in a.amends or []:
        mark(old, bid, "amended_by")
    print("filed %s -> %s   log: %s" % (bid, ", ".join(made[1:]) or "book-level", logrel))


def cmd_supersede(a):
    n = mark(a.old, a.by, "amended_by" if a.amend else "superseded_by")
    if not n:
        die("no row has id or from = " + a.old)
    print("%s %s by %s on %d row(s)" % (a.old, "amended" if a.amend else "superseded", a.by, n))


def cmd_check(_):
    bad, books, froms, labels = [], {}, {}, {}
    for r in rows(os.path.join(LEDGER, "BOOKS.jsonl")):
        if bnum(r.get("id")) is not None:
            books[r["id"]] = r
    for p in ledger_files():
        name = os.path.basename(p)
        if name in SKIP or name == "BOOKS.jsonl":
            continue
        for r in rows(p):
            if bnum(r.get("from")) is not None:
                froms.setdefault(r["from"], []).append((name, r))
            if r.get("source") == "ruling":
                b = r.get("book")
                if not (isinstance(b, int) or b == "series"):
                    labels[name] = labels.get(name, 0) + 1
    for i, r in sorted(books.items()):
        if r.get("source") != "ruling" or bnum(i) < FIRST_ENFORCED:
            continue
        if r.get("scope") == "book" or i in froms:
            continue
        bad.append("%s is in BOOKS only: %s" % (i, (r.get("value") or "")[:80]))
    for i, lst in sorted(froms.items()):
        if i not in books:
            bad.append("%s rows cite %s, which is not in BOOKS" % (lst[0][0], i))
            continue
        for key in ("superseded_by", "amended_by"):
            v = books[i].get(key)
            for name, r in lst:
                if v and r.get(key) != v:
                    bad.append("%s %s came from %s (%s %s) but is not marked" % (name, r.get("id"), i, key, v))
    for name, c in sorted(labels.items()):
        bad.append("%s: %d ruling row(s) with a book label that is not a number or \"series\"" % (name, c))
    if bad:
        print("\n".join(bad))
        print("\n%d problem(s). File each with rule.py add / supersede." % len(bad))
        sys.exit(1)
    n = sum(1 for i, r in books.items() if r.get("source") == "ruling" and bnum(i) >= FIRST_ENFORCED)
    print("CLEAN: %d rulings since B-%04d, each filed under a category or marked book-level; replacements marked." % (n, FIRST_ENFORCED))


def cmd_now(a, history=False):
    code = a.code
    want = None if a.book is None else book_label(a.book)
    by_book, other = {}, {}
    for p in ledger_files():
        name = os.path.basename(p)
        if name in SKIP:
            continue
        for r in rows(p):
            if code not in (r.get("code"), r.get("a"), r.get("b"), r.get("who")):
                continue
            b = r.get("book")
            b = int(b) if isinstance(b, str) and b.isdigit() else b
            if want is not None and b != want and not (b == "series"):
                continue
            src = r.get("source")
            if src == "ruling" or (name == "BOOKS.jsonl" and src == "ruling"):
                if r.get("superseded_by") and not history:
                    continue
                by_book.setdefault(b, []).append((name[:-6], r))
            else:
                k = (b, src)
                other[k] = other.get(k, 0) + 1
    if not by_book and not other:
        print("nothing filed under " + code)
        return
    def key(b):
        return (1, 0) if b == "series" else (0, b) if isinstance(b, int) else (2, 0)
    print("%s — what is ruled%s\n" % (code, "" if not history else " (with replaced rulings)"))
    for b in sorted(by_book, key=key):
        print("  %s" % ("SERIES" if b == "series" else "BOOK %s" % b))
        lst = by_book[b]
        lst.sort(key=lambda t: (t[0], str(t[1].get("ruled") or t[1].get("date") or ""), t[1].get("id", "")))
        cat = None
        for name, r in lst:
            if name != cat:
                cat = name
                print("    %s" % name.replace("_", " ").title())
            v = r.get("value") or r.get("note") or ""
            flag = ""
            if r.get("superseded_by"):
                flag = "  [REPLACED by %s]" % r["superseded_by"]
            elif r.get("amended_by"):
                flag = "  [changed in part by %s]" % r["amended_by"]
            print("      - %s%s" % (v if a.full else (v[:150] + ("…" if len(v) > 150 else "")), flag))
        print()
    if other:
        print("  also filed (not rulings): " + ", ".join("%s %s×%d" % ("book %s" % k[0] if k[0] not in (None, "series") else (k[0] or "undated"), k[1], c)
                                                       for k, c in sorted(other.items(), key=lambda t: str(t[0]))))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    s = sub.add_parser("add")
    s.add_argument("--book", required=True)
    s.add_argument("--field", required=True)
    s.add_argument("--value", required=True)
    s.add_argument("--said", required=True)
    s.add_argument("--quote")
    s.add_argument("--to", action="append")
    s.add_argument("--scope", choices=["book"])
    s.add_argument("--replaces", action="append")
    s.add_argument("--amends", action="append")
    s.add_argument("--heading")
    s.add_argument("--context")
    s.add_argument("--date")
    s = sub.add_parser("supersede")
    s.add_argument("old")
    s.add_argument("--by", required=True)
    s.add_argument("--amend", action="store_true")
    sub.add_parser("check")
    sub.add_parser("categories")
    for nm in ("now", "history"):
        s = sub.add_parser(nm)
        s.add_argument("code")
        s.add_argument("--book")
        s.add_argument("--full", action="store_true")
    a = ap.parse_args()
    if a.cmd == "add":
        cmd_add(a)
    elif a.cmd == "supersede":
        cmd_supersede(a)
    elif a.cmd == "check":
        cmd_check(a)
    elif a.cmd == "now":
        cmd_now(a)
    elif a.cmd == "history":
        cmd_now(a, history=True)
    elif a.cmd == "categories":
        for k, (fn, pre, _) in sorted(CATS.items()):
            print("%-10s %s  (codes: %s)" % (k, fn, " ".join(PREFIX_OK[k])))
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
