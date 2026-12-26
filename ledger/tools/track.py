#!/usr/bin/env python3
"""track.py — props, plot threads and themes, each tied to a line on the page.

Reads ledger/ITEMS.jsonl, ledger/THREADS.jsonl, ledger/THEMES.jsonl. Each file has
definition rows {code, title} and event rows {id, code, book, chapter, line, beat,
note, quote, source, verified}. Item events also carry "holder".

Usage:
  track.py items                 every prop: appearances, first and last place, last holder
  track.py item HEART            one prop's life in story order
  track.py item HEART --at 1:22  ... up to Book 1 ch22
  track.py threads               every thread: where it opens, last beat, whether it resolved
  track.py open                  threads whose last beat is not "resolves"
  track.py thread JERICHO        one thread's beats in story order
  track.py themes                every theme: status, how many quotable moments, where
  track.py theme WORTHY          one theme's moments in story order
  track.py check                 validate rows; re-find every page quote in the prose

A missing row means nobody logged it. Notes are readers' summaries until a row is
marked verified. Themes are candidates until Joe confirms them.
"""
import io, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _suite as S
import knows as K

FILES = {"item": "ITEMS.jsonl", "thread": "THREADS.jsonl", "theme": "THEMES.jsonl"}
PREFIX = {"item": "ITM-", "thread": "THR-", "theme": "THM-"}
BEATS = {"item": {"introduced", "used", "moves", "changes", "described"},
         "thread": {"opens", "advances", "turns", "resolves", "dangling"},
         "theme": {"stated", "dramatized", "challenged"}}
REQUIRED = {"id", "code", "book", "chapter", "line", "beat", "source"}


def load(kind):
    defs, events, problems = {}, [], []
    path = S.P("ledger", FILES[kind])
    for n, raw in enumerate(io.open(path, encoding="utf-8").read().splitlines(), 1):
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except ValueError as e:
            problems.append(f"{FILES[kind]} line {n}: invalid JSON ({e})")
            continue
        if "_schema" in rec:
            continue
        if "id" not in rec:
            defs[rec["code"]] = rec
            continue
        missing = REQUIRED - rec.keys()
        if missing:
            problems.append(f"{rec.get('id', '?')}: missing {sorted(missing)}")
            continue
        if rec["beat"] not in BEATS[kind]:
            problems.append(f"{rec['id']}: unknown beat '{rec['beat']}'")
        if rec["code"] not in defs:
            problems.append(f"{rec['id']}: {rec['code']} has no definition row")
        events.append(rec)
    events.sort(key=K.pos)
    return defs, events, problems


def where(e):
    if e["source"] != "page" and str(e["chapter"]) == "0":
        return f"B{e['book']} (not placed)"
    return f"{e['chapter']}:{e['line']}" if int(e["book"]) == 1 else f"B{e['book']} {e['chapter']}:{e['line']}"


def one(kind, args):
    defs, events, _ = load(kind)
    code = K.match(args[0], set(defs), PREFIX[kind])
    at = K.parse_at(args[args.index("--at") + 1]) if "--at" in args else None
    d = defs[code]
    print(f"{code} — {d.get('title', '')}" + (f"  [{d['status']}]" if d.get("status") else ""))
    for e in events:
        if e["code"] != code or (at and K.pos(e) > at):
            continue
        extra = f"  → {e['holder']}" if e.get("holder") else ""
        print(f"\n  {where(e):<9} {e['beat']:<11}{extra}")
        if e.get("note"):
            print(f"            {e['note']}")
        print(f"            “{e['quote']}”")
        print(f"            [{e['id']} · {'page' if e['source'] == 'page' else e['source'].upper()}]")


def listing(kind, only_open=False):
    defs, events, _ = load(kind)
    by = {}
    for e in events:
        by.setdefault(e["code"], []).append(e)
    rows = sorted(by.items(), key=lambda kv: K.pos(kv[1][0]))
    for code, evs in rows:
        first, last = evs[0], evs[-1]
        title = defs.get(code, {}).get("title", code)
        if kind == "item":
            holder = next((e["holder"] for e in reversed(evs) if e.get("holder")), "")
            print(f"  {title:<44.44} {len(evs):>3}  {where(first):>7} → {where(last):<7}  last: {holder[:60]}")
        elif kind == "thread":
            done = any(e["beat"] == "resolves" for e in evs) and last["beat"] in ("resolves",)
            if only_open and done:
                continue
            state = "resolved" if done else ("resolves earlier, touched again" if any(
                e["beat"] == "resolves" for e in evs) else "open")
            print(f"  {title:<46.46} {len(evs):>3}  {where(first):>7} → {where(last):<7}  {last['beat']:<9} {state}")
        else:
            st = defs.get(code, {}).get("status", "")
            chs = sorted({e["chapter"] for e in evs}, key=K.ch_key)
            print(f"  {title:<44.44} {len(evs):>3}  [{st}]  ch {', '.join(chs)}")
    print(f"\n{len(rows)} {kind}s, {len(events)} rows. No row is not proof of absence.")


def check():
    bad = 0
    for kind in FILES:
        defs, events, problems = load(kind)
        files = K.book_files(1)
        cache, ok, moved = {}, 0, []
        for e in events:
            if e["source"] != "page":
                continue
            f = files.get(str(e["chapter"]))
            if not f:
                problems.append(f"{e['id']}: no chapter file for ch {e['chapter']}")
                continue
            lines = cache.setdefault(f, S.read_prose(f).splitlines())
            q = K.norm(e["quote"])
            hits = [i for i, l in enumerate(lines, 1) if q in K.norm(l)]
            if e["line"] in hits:
                ok += 1
            elif hits:
                moved.append(f"{e['id']}: quote now at {e['chapter']}:{hits[0]} (filed as line {e['line']})")
            else:
                problems.append(f"{e['id']}: quote no longer in ch {e['chapter']}: “{e['quote'][:60]}”")
        print(f"{FILES[kind]:<14} {len(defs):>4} codes  {len(events):>4} rows  quotes found where filed: {ok}")
        for m in moved:
            print(f"  ~ {m}")
        for p in problems:
            print(f"  ✗ {p}")
        bad += len(problems)
    return 1 if bad else 0


def reline():
    """After a prose edit: move rows whose quote shifted to its new line. Rows whose quote is gone stay flagged."""
    files = K.book_files(1)
    for kind in FILES:
        path = S.P("ledger", FILES[kind])
        out, n = [], 0
        for raw in io.open(path, encoding="utf-8").read().splitlines():
            rec = json.loads(raw) if raw.strip() else None
            if rec and "id" in rec and rec.get("source") == "page" and files.get(str(rec["chapter"])):
                lines = S.read_prose(files[str(rec["chapter"])]).splitlines()
                q = K.norm(rec["quote"])
                hits = [i for i, l in enumerate(lines, 1) if q in K.norm(l)]
                if hits and rec["line"] not in hits:
                    rec["line"] = min(hits, key=lambda h: abs(h - rec["line"]))
                    raw = json.dumps(rec, ensure_ascii=False)
                    n += 1
            out.append(raw)
        io.open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
        print(f"{FILES[kind]}: re-lined {n}")


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest = a[0], a[1:]
    if cmd == "check":
        return check()
    if cmd == "reline":
        reline()
        return 0
    if cmd in ("items", "threads", "themes"):
        listing(cmd[:-1])
    elif cmd == "open":
        listing("thread", only_open=True)
    elif cmd in ("item", "thread", "theme") and rest:
        one(cmd, rest)
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
