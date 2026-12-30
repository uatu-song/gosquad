#!/usr/bin/env python3
"""coverage.py — the 27 agreed categories, where each one lives, and how much is filed in it, by strength of source.

    python3 ledger/tools/coverage.py

page = Book 1 v1.2 pages · ruling = Joe's words in a decisions log · draft = Book 2 draft pages · plan = planning files.
Counts are live. A count says how much is filed; it does not say nothing is missing.
"""
import json, os, re
L = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def rows(name, keep=None):
    p = os.path.join(L, name + ".jsonl")
    out = []
    if os.path.exists(p):
        for ln in open(p, encoding="utf-8"):
            if ln.strip():
                r = json.loads(ln)
                if ("id" in r or name in ("CANON_FACTS", "PROMISES", "STRUCTURE_MAP")) and "_schema" not in r and (keep is None or keep(r)):
                    out.append(r)
    return out


def by_source(rs):
    c = {}
    for r in rs:
        s = r.get("source") or ("ruling" if r.get("status") in ("canonical", "ruled") else "other")
        c[s] = c.get(s, 0) + 1
    return " · ".join("%s %d" % (k, c[k]) for k in ("page", "ruling", "draft", "plan", "other") if k in c) or "0"


def codes(kind):
    t = open(os.path.join(L, "codex", "INDEX.yaml"), encoding="utf-8").read()
    return len(set(re.findall(r"^  (%s-[A-Z0-9-]+):" % kind, t, re.M)))


def defined(name, key):
    p = os.path.join(L, name + ".jsonl")
    return len({json.loads(l).get(key) for l in open(p, encoding="utf-8") if l.strip() and key in json.loads(l) and "id" not in json.loads(l)})


def yaml_count(fname, pat):
    p = os.path.join(L, "codex", fname)
    return len(re.findall(pat, open(p, encoding="utf-8").read(), re.M)) if os.path.exists(p) else 0


age = lambda r: "age" in str(r.get("field", "")).lower() or "born" in str(r.get("field", "")).lower()
rom = lambda r: r.get("kind") == "romantic"
cfg = json.load(open(os.path.join(L, "config.json"), encoding="utf-8"))
D = rows("DIALOGUE_BANK")
T = [
    (1, "Characters", "CHARACTER_FACTS, CHARACTER_STATES", "%d codes · facts: %s · states by chapter: %s" % (codes("CHR"), by_source(rows("CHARACTER_FACTS")), by_source(rows("CHARACTER_STATES")))),
    ("1a", "  Age", "CHARACTER_FACTS (age rows), NUMBERS (age)", "%s · sentences stating an age: %d" % (by_source(rows("CHARACTER_FACTS", age)), len(rows("NUMBERS", lambda r: "age" in (r.get("cats") or []))))),
    (2, "Secrets, who knows what", "KNOWLEDGE", "%d codes · %s" % (defined("KNOWLEDGE", "secret"), by_source(rows("KNOWLEDGE")))),
    (3, "Threads", "THREADS", "%d codes · %s" % (defined("THREADS", "code"), by_source(rows("THREADS")))),
    (4, "Items", "ITEMS", "%d codes · %s" % (defined("ITEMS", "code"), by_source(rows("ITEMS")))),
    (5, "Themes", "THEMES", "%d codes · %s" % (defined("THEMES", "code"), by_source(rows("THEMES")))),
    (6, "Hard facts", "CANON_FACTS, NUMBERS", "facts: %s · every sentence stating a number: %s" % (by_source(rows("CANON_FACTS")), by_source(rows("NUMBERS")))),
    (7, "Setups and payoffs", "PROMISES", "%d filed by hand, %d derived from threads and secrets · paid %d, open %d" % (
        len(rows("PROMISES", lambda r: r.get("via") != "derived")), len(rows("PROMISES", lambda r: r.get("via") == "derived")),
        len(rows("PROMISES", lambda r: r.get("status") == "paid")), len(rows("PROMISES", lambda r: r.get("status") == "open")))),
    (8, "Writing rules", "codex/RULES.yaml, RULES_CANDIDATES.yaml", "%d ruled · %d candidates (only Joe promotes)" % (yaml_count("RULES.yaml", r"^  R\d+"), yaml_count("RULES_CANDIDATES.yaml", r"^  R\w+"))),
    (9, "Point of view by chapter", "CHAPTERS (pov rows)", by_source(rows("CHAPTERS", lambda r: str(r.get("field", "")).startswith("pov")))),
    (10, "Structure map", "STRUCTURE_MAP", "%d chapters (Book 1: %d, Book 2 draft: %d)" % (len(rows("STRUCTURE_MAP")), len(rows("STRUCTURE_MAP", lambda r: r.get("source") != "draft")), len(rows("STRUCTURE_MAP", lambda r: r.get("source") == "draft")))),
    (11, "Mechanics", "MECHANICS", "%d codes · %s" % (codes("MEC"), by_source(rows("MECHANICS")))),
    (12, "Watched words", "codex/INDEX.yaml (WRD-)", "%d" % codes("WRD")),
    (13, "Constraints", "codex/CORE.yaml", "%d, each in Joe's words (severity left to Joe)" % yaml_count("CORE.yaml", r"^\s*- id: CON_\d+")),
    (14, "Chronology", "CHRONOLOGY", by_source(rows("CHRONOLOGY"))),
    (15, "Dialogue bank", "DIALOGUE_BANK", "%d spoken or quoted spans (Book 1 %d, Book 2 draft %d) · with mood %d · with a theme %d · speaker still not shown %d" % (
        len(D), sum(1 for r in D if r.get("book") == 1), sum(1 for r in D if r.get("book") == 2), sum(1 for r in D if r.get("mood")), sum(1 for r in D if r.get("themes")), sum(1 for r in D if not r.get("speaker")))),
    (16, "Motifs", "MOTIF_CANDIDATES, config.json", "%d confirmed · %d candidates awaiting Joe" % (len(cfg.get("motifs", [])), len(rows("MOTIF_CANDIDATES")))),
    (17, "Locations", "LOCATIONS", "%d codes · %s" % (codes("LOC"), by_source(rows("LOCATIONS")))),
    (18, "Organizations", "ORGANIZATIONS", "%d codes · %s" % (codes("ORG"), by_source(rows("ORGANIZATIONS")))),
    (19, "Relationships", "RELATIONSHIPS", by_source(rows("RELATIONSHIPS"))),
    ("19a", "  Romantic arcs", "RELATIONSHIPS (kind romantic)", by_source(rows("RELATIONSHIPS", rom))),
    (20, "Timelines (Ahdia-1 to 5)", "TIMELINES", "%d codes · %s" % (codes("TL"), by_source(rows("TIMELINES")))),
    (21, "Powers and limits", "POWERS", by_source(rows("POWERS"))),
    (22, "Chapters", "CHAPTERS", by_source(rows("CHAPTERS"))),
    (23, "Knowledge states by chapter", "KNOWLEDGE (knows.py who X --at B:CH), KNOWLEDGE_STATES", "events: %s · state summaries: %s" % (by_source(rows("KNOWLEDGE")), by_source(rows("KNOWLEDGE_STATES")))),
    (24, "Books", "BOOKS", by_source(rows("BOOKS"))),
    (25, "Timeline position", "CHRONOLOGY (order, timeline), CHAPTERS (month)", "%d rows carry an order or a timeline" % len(rows("CHRONOLOGY", lambda r: r.get("order") is not None or r.get("timeline")))),
    (26, "Character arcs", "CHARACTER_ARCS", by_source(rows("CHARACTER_ARCS"))),
    (27, "Health and vitality", "HEALTH", by_source(rows("HEALTH"))),
    ("+", "Every prose line", "PAGE_INDEX", by_source(rows("PAGE_INDEX"))),
    ("+", "Every planning-file line", "BIBLE_INDEX", "%s · overruled lines flagged %d" % (by_source(rows("BIBLE_INDEX")), len(rows("BIBLE_INDEX", lambda r: r.get("superseded_by"))))),
]
for n, name, where, what in T:
    print("%-4s%-30s %s\n      in %s" % (n, name, what, where))
