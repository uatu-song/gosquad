#!/usr/bin/env python3
"""knows.py — who knows what, and when, across the whole series.

Reads ledger/KNOWLEDGE.jsonl. Two kinds of row:

  secret   {"secret": "SEC-FAERIS", "title": "...", "truth": "..."}
  event    {"id": "K-0001", "secret": "SEC-FAERIS", "who": "CHR-TESS",
            "book": 1, "chapter": "23", "line": 31, "state": "learns",
            "how": "...", "quote": "...", "source": "page", "verified": true}

state    learns | knows | suspects | believes-false | does-not-know | forgets
who      a CHR- code, TEAM (the Go Squad as a group), or READER
source   page   = read on the manuscript page; quote + line are checked live
         ruling = Joe said so (his words go in "how"); not yet on a page
         plan   = from a beat sheet, bible or outline
         index  = imported from 7_characters/arcs/CHARACTER_STATE_INDEX.yaml
Only "page" rows are proof of what the book says. Everything else is a claim.

Usage:
  knows.py who TESS --at 1:21        what Tess knows by Book 1 ch21 (end of chapter)
  knows.py who TESS --at 1:21:7      ... by line 7 of that chapter
  knows.py secret FAERIS             the life of one secret, in story order
  knows.py at 2:13                   every secret: who is in, who is out, at that point
  knows.py --list                    every secret and every knower on file
  knows.py check                     validate rows; re-find every page quote in the prose
"""
import glob, io, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _suite as S

LEDGER = S.P("ledger", "KNOWLEDGE.jsonl")
STATES = {"learns", "knows", "suspects", "believes-false", "does-not-know", "forgets"}
SOURCES = {"page", "ruling", "draft", "plan", "index"}  # draft = Book 2 draft pages (checked by rows.py)
IN_STATES = {"learns", "knows"}
REQUIRED = {"id", "secret", "who", "book", "chapter", "state", "source"}


def ch_key(ch):
    m = re.match(r"(\d+)([a-z]?)", str(ch).lower())
    return (int(m.group(1)), m.group(2)) if m else (9999, str(ch))


def pos(rec):
    return (int(rec["book"]),) + ch_key(rec["chapter"]) + (int(rec.get("line") or 0),)


def parse_at(s):
    parts = s.split(":")
    if len(parts) < 2:
        sys.exit("--at wants BOOK:CHAPTER or BOOK:CHAPTER:LINE, e.g. 1:21 or 1:21:7")
    line = int(parts[2]) if len(parts) > 2 else 10 ** 9
    return (int(parts[0]),) + ch_key(parts[1]) + (line,)


def load():
    secrets, events, problems = {}, [], []
    if not os.path.exists(LEDGER):
        sys.exit(f"{LEDGER} not found")
    for n, raw in enumerate(io.open(LEDGER, encoding="utf-8").read().splitlines(), 1):
        raw = raw.strip()
        if not raw:
            continue
        try:
            rec = json.loads(raw)
        except ValueError as e:
            problems.append(f"line {n}: invalid JSON ({e})")
            continue
        if "_schema" in rec:
            continue
        if "id" not in rec and "secret" in rec:
            secrets[rec["secret"]] = rec
            continue
        missing = REQUIRED - rec.keys()
        if missing:
            problems.append(f"line {n} ({rec.get('id', '?')}): missing {sorted(missing)}")
            continue
        if rec["state"] not in STATES:
            problems.append(f"line {n} ({rec['id']}): unknown state '{rec['state']}'")
        if rec["source"] not in SOURCES:
            problems.append(f"line {n} ({rec['id']}): unknown source '{rec['source']}'")
        events.append(rec)
    for e in events:
        if e["secret"] not in secrets:
            problems.append(f"{e['id']}: secret {e['secret']} has no definition row")
    ids = [e["id"] for e in events]
    for i in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"duplicate id {i}")
    events.sort(key=pos)
    return secrets, events, problems


def match(token, pool, prefix):
    t = token.upper()
    if t in pool:
        return t
    if prefix + t in pool:
        return prefix + t
    hits = [p for p in pool if t in p]
    if len(hits) == 1:
        return hits[0]
    sys.exit(f"'{token}' matches {len(hits)} entries: {', '.join(sorted(hits)) or 'none'}")


def where(e):
    line = f":{e['line']}" if e.get("line") else ""
    return f"B{e['book']} {e['chapter']}{line}"


def tag(e):
    return "page" if e["source"] == "page" else e["source"].upper() + ", not checked on the page"


def show(e, secrets, with_who=False, with_secret=True):
    bits = [f"  {where(e):<12}"]
    if with_who:
        bits.append(f"{e['who']:<12}")
    bits.append(f"{e['state']:<14}")
    if with_secret:
        bits.append(secrets.get(e["secret"], {}).get("title", e["secret"]))
    print(" ".join(bits))
    if e.get("how"):
        print(f"{'':15}how: {e['how']}")
    if e.get("quote"):
        print(f"{'':15}“{e['quote']}”")
    print(f"{'':15}[{e['id']} · {tag(e)}]")


def latest(events, limit):
    """Last state on file per (who, secret) at or before the limit."""
    out = {}
    for e in events:
        if pos(e) <= limit:
            out[(e["who"], e["secret"])] = e
    return out


def cmd_who(args, secrets, events):
    at = parse_at(args[args.index("--at") + 1]) if "--at" in args else (10 ** 6, 0, "", 0)
    who = match(args[0], {e["who"] for e in events}, "CHR-")
    state = {k[1]: e for k, e in latest(events, at).items() if k[0] == who}
    team = {k[1]: e for k, e in latest(events, at).items() if k[0] == "TEAM"} if who != "TEAM" else {}
    print(f"{who} — on file" + (f" as of {args[args.index('--at') + 1]}" if "--at" in args else " (whole series)"))
    groups = [("KNOWS", IN_STATES), ("SUSPECTS", {"suspects"}), ("BELIEVES (false)", {"believes-false"}),
              ("DOES NOT KNOW", {"does-not-know", "forgets"})]
    for label, sts in groups:
        rows = sorted((e for e in state.values() if e["state"] in sts), key=pos)
        if rows:
            print(f"\n{label}")
            for e in rows:
                show(e, secrets)
    if team:
        print("\nFILED UNDER 'TEAM' (applies only if this character is in the group at that point)")
        for e in sorted(team.values(), key=pos):
            show(e, secrets)
    filed = set(state) | set(team)
    silent = sorted(s for s in secrets if s not in filed)
    if silent:
        print(f"\nNOTHING ON FILE for {who} about: " + ", ".join(silent))
        print("  (no row is not proof of ignorance; it means nobody has logged it)")


def cmd_secret(args, secrets, events):
    sid = match(args[0], set(secrets), "SEC-")
    s = secrets[sid]
    print(f"{sid} — {s.get('title', '')}")
    if s.get("truth"):
        print(f"  truth: {s['truth']}")
    print()
    for e in (e for e in events if e["secret"] == sid):
        show(e, secrets, with_who=True, with_secret=False)


def cmd_at(args, secrets, events):
    at = parse_at(args[0])
    now = latest(events, at)
    print(f"State of every secret as of {args[0]}")
    for sid in sorted(secrets):
        rows = [e for (w, s), e in now.items() if s == sid]
        if not rows:
            continue
        print(f"\n{sid} — {secrets[sid].get('title', '')}")
        ins = sorted(f"{e['who']} ({where(e)})" for e in rows if e["state"] in IN_STATES)
        sus = sorted(f"{e['who']} ({where(e)})" for e in rows if e["state"] == "suspects")
        out = sorted(f"{e['who']} ({where(e)})" for e in rows if e["state"] in {"does-not-know", "forgets", "believes-false"})
        print("  in:       " + (", ".join(ins) or "-"))
        if sus:
            print("  suspects: " + ", ".join(sus))
        print("  out:      " + (", ".join(out) or "-"))


def book_files(book):
    k = (S.CFG["_raw"].get("knowledge") or {}).get("books", {}).get(str(book))
    if not k:
        return None
    if k.get("globs") == "@suite":
        return {S.chapter_id(f): f for f in S.prose_files()}
    rx = re.compile(k.get("chapter_id_regex", r"chapter_(\d+[a-z]?)"))
    out = {}
    for g in k["globs"]:
        for f in glob.glob(S.P(g)):
            m = rx.search(os.path.basename(f))
            if m:
                out[m.group(1)] = f
    return out


def norm(s):
    return re.sub(r"\s+", " ", s.replace("\u2019", "'").replace("\u2018", "'")
                  .replace("\u201c", '"').replace("\u201d", '"').replace("\u00a0", " ")).strip()


def cmd_check(secrets, events, problems):
    cache, moved, ok = {}, [], 0
    for e in events:
        if e["source"] != "page":
            continue
        if not e.get("quote") or not e.get("line"):
            problems.append(f"{e['id']}: a page row needs both a quote and a line")
            continue
        files = cache.setdefault(e["book"], book_files(e["book"]))
        if files is None:
            problems.append(f"{e['id']}: Book {e['book']} has no prose location in config.json → knowledge.books")
            continue
        f = files.get(str(e["chapter"])) or files.get(str(e["chapter"]).zfill(2))
        if not f:
            problems.append(f"{e['id']}: no chapter file for B{e['book']} ch {e['chapter']}")
            continue
        lines = S.read_prose(f).splitlines()
        q = norm(e["quote"])
        hits = [i for i, l in enumerate(lines, 1) if q in norm(l)]
        if e["line"] in hits:
            ok += 1
        elif hits:
            moved.append(f"{e['id']}: quote now at {where(e).rsplit(':', 1)[0]}:{hits[0]} (filed as line {e['line']})")
        else:
            problems.append(f"{e['id']}: quote no longer in B{e['book']} ch {e['chapter']}: “{e['quote'][:60]}”")
    by = {}
    for e in events:
        by[e["source"]] = by.get(e["source"], 0) + 1
    print(f"KNOWLEDGE CHECK — {len(secrets)} secrets, {len(events)} events "
          f"({', '.join(f'{v} {k}' for k, v in sorted(by.items()))})")
    print(f"  page quotes found where filed: {ok}")
    for m in moved:
        print(f"  ~ {m}")
    for p in problems:
        print(f"  ✗ {p}")
    if not problems and not moved:
        print("  clean (clean means the rows are well-formed and the page quotes are still there;")
        print("         it says nothing about secrets nobody has logged)")
    return 1 if problems else 0


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    secrets, events, problems = load()
    cmd, rest = args[0], args[1:]
    if cmd == "check":
        return cmd_check(secrets, events, problems)
    if problems:
        print(f"({len(problems)} ledger problems; run 'knows.py check')\n")
    if cmd == "--list":
        print("SECRETS")
        for sid in sorted(secrets):
            n = sum(1 for e in events if e["secret"] == sid)
            print(f"  {sid:<34} {n:>3} events  {secrets[sid].get('title', '')}")
        print("\nKNOWERS")
        for w in sorted({e["who"] for e in events}):
            print(f"  {w:<16} {sum(1 for e in events if e['who'] == w):>3} events")
    elif cmd == "who" and rest:
        cmd_who(rest, secrets, events)
    elif cmd == "secret" and rest:
        cmd_secret(rest, secrets, events)
    elif cmd == "at" and rest:
        cmd_at(rest, secrets, events)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
