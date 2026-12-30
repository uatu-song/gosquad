#!/usr/bin/env python3
"""Index every line of the planning files under the codes it names.

Writes ledger/BIBLE_INDEX.jsonl: one row per bullet, table row, paragraph line or YAML
value in the planning folders, tagged with every code it names (its own words, its
headings, and the file it sits in). Every row is source "plan" ("per the files"): it
points at file:line and carries the line's text, which rows.py check finds again.

Nothing here is canon by being here. A row says "this file says this, on this line".
Rulings and pages outrank it.

    python3 ledger/tools/importers/import_bible.py           rebuild the index
    python3 ledger/tools/importers/import_bible.py --report  coverage by folder
"""
import io
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tagger as T  # noqa: E402

R = T.R
OUT = os.path.join(R.LEDGER, "BIBLE_INDEX.jsonl")

FOLDERS = ["5_story_bibles", "7_characters", "2_method_actor", "canon", "4_constraints", "1_writing_guides", "3_ttrpg"]
ROOT_FILES = ["GO_SQUAD_SESSION_HANDOFF.md", "GO_SQUAD_MANIFEST.yaml"]
SKIP_DIRS = ("5_story_bibles/agent_scaffolds", "canon/characters", "/eval/", "/__pycache__/")
SKIP_NAMES = ("DECISIONS_LOG.md",)
EXT = (".md", ".yaml", ".yml", ".txt", ".jsonl")  # .jsonl: the older per-book record files under canon/

# The folder name is the book's CURRENT number (see LEGACY_NUMBERING.md).
BOOK = re.compile(r"(?:^|/)book_(\d)(?:_ed1)?(?:/|$)")

FILE_CODE = [
    (r"Ahdia", "CHR-AHDIA"), (r"Firas", "CHR-FIRAS"), (r"Ruth", "CHR-RUTH"), (r"Tess", "CHR-TESS"), (r"Leah", "CHR-LEAH"),
    (r"Ben_|Ben\b|Bukowski", "CHR-BEN"), (r"Victor", "CHR-VICTOR"), (r"Kain", "CHR-KAIN"), (r"Bourn", "CHR-BOURN"),
    (r"Ryu", "CHR-RYU"), (r"Chief|John_Whitford", "CHR-WHITFORD"), (r"Mack", "CHR-MACK"), (r"Jericho", "CHR-JERICHO"),
    (r"Bellatrix", "CHR-BELLATRIX"), (r"Geneva", "CHR-GENEVA"), (r"Leta", "CHR-LETA"), (r"Korede", "CHR-KOREDE"),
    (r"Eidolon|EIDOLON", "CHR-EIDOLON"), (r"Isaiah", "CHR-ISAIAH"), (r"Intermediary", "CHR-INTERMEDIARY"),
    (r"Helminth", "CHR-HELMINTH"), (r"Conclave", "ORG-CONCLAVE"), (r"CADENS", "ORG-CADENS"), (r"Titan", "ORG-TITAN-STRATEGIC"),
    (r"TROUBLEMAKER|Rivets", "CHR-RIVETS"), (r"Prime|Diana", "CHR-DIANA"), (r"Webb", "CHR-WEBB"),
]

CATS = [
    ("age", r"\b(?:age[ds]?\b|\d{1,2}[- ]years?[- ]old|years old|born in|birthday|early \d0s|mid[- ]\d0s|late \d0s|teen)"),
    ("health", r"\b(?:baseline|cellular|injur|wound|exhaust|CR-7|coma|bleed|concuss|broken|fractur|scar|dying|terminal|recover|treatment|depress|PTSD|sertraline|insomnia|panic attack|trauma)"),
    ("relationship", r"\b(?:love[sd]?|in love|girlfriend|boyfriend|partner|romance|romantic|kiss|married|wife|husband|sister|brother|father|mother|daughter|son\b|friend|trust|betray|mentor|rival|roommate|estranged)"),
    ("knowledge", r"\b(?:knows?\b|doesn't know|does not know|don't know|unaware|discover|learns?\b|finds out|secret|reveal|suspects?\b|hides?\b|hidden|lie[sd]?\b|cover\b|dramatic irony)"),
    ("arc", r"\b(?:arc\b|becomes?\b|transform|journey|turning point|collapse|redemption|radicaliz|awakening|grows?\b|start[s]? as|ends? as|by the end)"),
    ("power", r"\b(?:powers?\b|abilit|freeze|dilation|accelerat|translocat|teleport|temporal|time travel|amplif|trigger|Seed)"),
    ("when", r"\b(?:Month \d+|month \d+|Week \d+|Day \d+|January|February|March|April|May\b|June|July|August|September|October|November|December|Election Night|\d+ (?:days|weeks|months|years) (?:later|ago|before|after))"),
    ("where", r"\b(?:penthouse|Academy|warehouse|rooftop|hospital|apartment|office|precinct|island|reactor|street|bridge|museum|lab\b|facility|headquarters|HQ\b)"),
    ("setup", r"\b(?:set[- ]?up|pay[- ]?off|plant(?:s|ed)?\b|foreshadow|callback|seed(?:s|ed)? for|Chekhov|promise)"),
    ("theme", r"\b(?:theme|thematic|Both/And|both/and|metaphor|symbol|motif|worthy|enough)"),
    ("rule", r"\b(?:NEVER|never\b|must\b|MUST|do not|DO NOT|always\b|ALWAYS|canon\b|CANON|locked|LOCKED|ruled|RULED)"),
    ("number", r"\d"),
    ("speech", r"[\"“][^\"”]{12,}[\"”]"),
    ("item", r"\b(?:suit|mask|drone|phone|badge|gun|knife|injector|dose|vial|laptop|camera|file\b|drive[s]?\b|armor|visor|HUD|radio)"),
]
CATS = [(k, re.compile(p)) for k, p in CATS]
HEAD = re.compile(r"^(#{1,6})\s+(.*)$")
JUNK = re.compile(r"^\s*(?:[-=*_|:\s`>]+|```.*|<!--.*|\|[\s:|-]+\|?)\s*$")


def files():
    for folder in FOLDERS:
        for base, dirs, names in os.walk(os.path.join(R.ROOT, folder)):
            for nm in sorted(names):
                p = os.path.relpath(os.path.join(base, nm), R.ROOT)
                if not nm.endswith(EXT) or nm in SKIP_NAMES or any(s in p + "/" for s in SKIP_DIRS):
                    continue
                yield p
    for p in ROOT_FILES:
        if os.path.exists(os.path.join(R.ROOT, p)):
            yield p


_DATES = None


def dates():
    """path -> date of the last commit that touched it (one git call)."""
    global _DATES
    if _DATES is None:
        _DATES = {}
        try:
            out = subprocess.run(["git", "-C", R.ROOT, "log", "--format=@%cs", "--name-only"], capture_output=True, text=True).stdout
        except OSError:
            out = ""
        d = None
        for ln in out.split("\n"):
            if ln.startswith("@"):
                d = ln[1:]
            elif ln.strip() and ln not in _DATES:
                _DATES[ln.strip()] = d
    return _DATES


def strip_md(s):
    s = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", s.strip())
    s = re.sub(r"^\s*\[[ xX]\]\s*", "", s)
    s = s.strip().strip("|").strip()
    return s


def text_of(line):
    """The checkable text of a line: trimmed, capped at 300 characters on a word break."""
    s = strip_md(line)
    if len(s) > 300:
        s = s[:300].rsplit(" ", 1)[0]
    return s.strip()


DENY = re.compile(r"\b(?:not|never|no longer|drift|overruled|superseded|struck|corrected|was wrong|old|formerly|instead of|rather than|"
                  r"retired|cut|removed|ruled|RULED|wrong|vs|versus|stale|conflict|rewrite|unresolved|reconcil\w+|no_\w+)\b|~~|✗|❌|→|->|\?", re.I)
_OVER = None


def overruled():
    """(regex, ruling, what) rows from overruled.tsv."""
    global _OVER
    if _OVER is None:
        _OVER = []
        p = os.path.join(HERE, "overruled.tsv")
        if os.path.exists(p):
            for ln in io.open(p, encoding="utf-8").read().splitlines():
                if not ln.strip() or ln.startswith("#"):
                    continue
                parts = ln.split("\t")
                if len(parts) >= 3:
                    bare = parts[0].startswith("!")
                    _OVER.append((re.compile(parts[0][1:] if bare else parts[0], re.I), bare, parts[1].strip(), parts[2].strip(),
                                  re.compile(parts[3].strip()) if len(parts) > 3 and parts[3].strip() else None))
    return _OVER


def mark_overruled(row):
    q = row["quote"]
    for rx, bare, by, what, where in overruled():
        if where is not None and not where.search(row["file"]):
            continue
        if rx.search(q) and (bare or not DENY.search(q)):
            row["superseded_by"] = by
            row["superseded_how"] = "pattern"
            row["ruling_says"] = what
            return True
    return False


def jsonl_rows(path, ls, book):
    """The older per-book record files: one row per record, quoting the longest plain stretch of its main text."""
    for i, raw in enumerate(ls, 1):
        try:
            rec = json.loads(raw)
        except ValueError:
            continue
        if not isinstance(rec, dict) or "_schema" in rec:
            continue
        text = rec.get("fact") or rec.get("setup") or rec.get("promise") or rec.get("event") or ""
        best = max(re.split(r"[^\x20-\x21\x23-\x5b\x5d-\x7e]+", text), key=len).strip() if text else ""
        if len(best) > 300:
            best = best[:300].rsplit(" ", 1)[0]
        if len(best.split()) < 3 or not R.on_line(path, i, best):
            continue
        kind = "number" if "fact" in rec else "setup" if ("setup" in rec or "promise" in rec) else "when"
        own = T.tags(text)
        row = {"codes": own, "book": book, "file": "%s:%d" % (path, i), "quote": best, "source": "plan", "cats": [kind],
               "heading": "%s %s" % (os.path.basename(path), rec.get("id", "")), "record": {k: v for k, v in rec.items() if k in
                                                                                             ("id", "status", "source", "location", "payoff_location", "when", "planted", "payoff")}}
        if own:
            row["named"] = own
        yield row


def rows_of(path):
    ls = R.lines_of(path)
    if ls is None:
        return
    if path.endswith(".jsonl"):
        b = BOOK.search(path)
        for row in jsonl_rows(path, ls, int(b.group(1)) if b else None):
            yield row
        return
    book = BOOK.search(path)
    book = int(book.group(1)) if book else None
    base = os.path.basename(path)
    fcodes = sorted({c for rx, c in FILE_CODE if re.search(rx, base)})
    is_yaml = path.endswith((".yaml", ".yml"))
    heads = {}
    ystack = []
    fence = False
    for i, raw in enumerate(ls, 1):
        if raw.strip().startswith("```"):
            fence = not fence
            continue
        if JUNK.match(raw) or not raw.strip():
            continue
        heading = ""
        if is_yaml:
            m = re.match(r"^(\s*)(?:-\s+)?([A-Za-z0-9_ .'/()-]+):\s*(.*)$", raw)
            if raw.lstrip().startswith("#"):
                body = raw.lstrip("# ").strip()
            elif m:
                ind = len(m.group(1))
                ystack = [(d, k) for d, k in ystack if d < ind] + [(ind, m.group(2).strip())]
                body = m.group(3).strip().strip("'\"|>")
                if not body:
                    continue
                body = m.group(2).strip() + ": " + body
            else:
                body = raw.strip().lstrip("- ").strip("'\"")
            heading = " > ".join(k for _, k in ystack[-3:])
        else:
            h = HEAD.match(raw)
            if h:
                lvl = len(h.group(1))
                heads = {k: v for k, v in heads.items() if k < lvl}
                heads[lvl] = h.group(2).strip().strip("#").strip()
                continue
            body = raw
            heading = " > ".join(heads[k] for k in sorted(heads)[-3:])
        q = text_of(body)
        if len(q.split()) < 3:
            continue
        if not R.on_line(path, i, q):
            # YAML bodies are rebuilt as "key: value"; fall back to the raw line
            q = text_of(raw)
            if len(q.split()) < 3 or not R.on_line(path, i, q):
                continue
        # YAML keys and lists write names in lower case (characters: [ruth, ahdia]).
        own = T.tags(q + (" " + re.sub(r"[_\[\],:]", " ", q).title() if is_yaml else ""))
        ctx = T.tags(heading + (" " + heading.replace("_", " ").title() if is_yaml else ""))
        codes = sorted(set(own) | set(ctx) | set(fcodes))
        row = {"codes": codes, "book": book, "file": "%s:%d" % (path, i), "quote": q, "source": "plan"}
        if heading:
            row["heading"] = heading[:160]
        if own:
            row["named"] = own
        cats = [k for k, rx in CATS if rx.search(q) or (k in ("arc", "theme", "setup", "knowledge", "relationship") and rx.search(heading))]
        if cats:
            row["cats"] = cats
        d = dates().get(path)
        if d:
            row["dated"] = d
        yield row


def build():
    n_files = n_rows = n_untagged = n_over = 0
    per = {}
    over_by = {}
    with io.open(OUT, "w", encoding="utf-8") as out:
        out.write(json.dumps({"_schema": "BIBLE_INDEX", "what": "Every line of the planning files, under the codes it names. source is always plan: 'this file says this on this line', never canon by itself.",
                              "fields": {"codes": "every code named by the line, its headings or its file", "named": "codes named by the line's own words",
                                         "cats": "what kind of statement it looks like (age, health, relationship, knowledge, arc, power, when, where, setup, theme, rule, number, speech, item)",
                                         "book": "current book number of the folder it sits in, or null", "dated": "last commit that touched the file"}}, ensure_ascii=False) + "\n")
        for p in files():
            n_files += 1
            top = "/".join(p.split("/")[:2]) if p.startswith("5_story_bibles") else p.split("/")[0]
            st = per.setdefault(top, [0, 0, 0])
            st[0] += 1
            for row in rows_of(p):
                if mark_overruled(row):
                    n_over += 1
                    over_by[row["superseded_by"]] = over_by.get(row["superseded_by"], 0) + 1
                if not row["codes"]:
                    n_untagged += 1
                    st[2] += 1
                    row["codes"] = ["BK-%d" % row["book"]] if row["book"] else ["BK-SERIES"]
                n_rows += 1
                st[1] += 1
                row = dict(id="X-%06d" % n_rows, **row)
                out.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("BIBLE_INDEX.jsonl  %d rows from %d files (%d lines name no code and sit under their book only)" % (n_rows, n_files, n_untagged))
    for k in sorted(per):
        print("  %-36s %4d files  %6d rows  %6d book-only" % (k, per[k][0], per[k][1], per[k][2]))
    print("flagged as overruled by a ruling (by pattern, overruled.tsv): %d" % n_over)
    for k in sorted(over_by, key=over_by.get, reverse=True):
        print("  %5d  %s" % (over_by[k], k))


if __name__ == "__main__":
    build()
