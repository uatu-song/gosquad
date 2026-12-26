"""Import canon/characters/*.md (the Sept 2026 Book 1 continuity sheets) into the ledgers.
Run from the repo root:  python3 ledger/tools/importers/import_character_sheets.py
Every row is either proven on a v1.2 page (source: page) or cites the sheet's line (source: plan)."""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import md_items as M
R = M.R

CODE = {"Ahdia_Bacchus": "CHR-AHDIA", "Firas_Bacchus": "CHR-FIRAS", "Ruth_Carter": "CHR-RUTH", "Leah_Turner": "CHR-LEAH",
        "Victor_Hernandez": "CHR-VICTOR", "Ben_Bukowski": "CHR-BEN", "Tess_Whitford": "CHR-TESS", "Harding_Kain": "CHR-KAIN",
        "Harriet_Bourn": "CHR-BOURN", "Ryu_Matsuda": "CHR-RYU", "Bentley_Mack": "CHR-MACK", "John_Whitford": "CHR-WHITFORD",
        "Bellatrix": "CHR-BELLATRIX", "The_Intermediary": "CHR-INTERMEDIARY", "The_Tanks": "CHR-TANKS", "Rahs_Jericho": "CHR-JERICHO"}
NAMES = [("Ahdia", "CHR-AHDIA"), ("Auerbach", "CHR-AHDIA"), ("Firas", "CHR-FIRAS"), ("Ruth", "CHR-RUTH"), ("Gale", "CHR-RUTH"), ("Nightingale", "CHR-RUTH"),
         ("Leah", "CHR-LEAH"), ("Battlea", "CHR-LEAH"), ("Victor", "CHR-VICTOR"), ("Crimson", "CHR-VICTOR"), ("Ben", "CHR-BEN"), ("Night Knight", "CHR-BEN"),
         ("Tess", "CHR-TESS"), ("Gloom", "CHR-TESS"), ("Kain", "CHR-KAIN"), ("Bourn", "CHR-BOURN"), ("Ryu", "CHR-RYU"), ("Mack", "CHR-MACK"),
         ("Chief Whitford", "CHR-WHITFORD"), ("Whitford", "CHR-WHITFORD"), ("father", "CHR-WHITFORD"), ("Bellatrix", "CHR-BELLATRIX"),
         ("Intermediary", "CHR-INTERMEDIARY"), ("caller", "CHR-INTERMEDIARY"), ("Tanks", "CHR-TANKS"), ("Edgar", "CHR-TANKS"), ("Jericho", "CHR-JERICHO"),
         ("Reed", "CHR-REED"), ("Naima", "CHR-NAIMA"), ("Faraz", "CHR-FARAZ"), ("FAERIS", "MEC-FAERIS"), ("CADENS", "ORG-CADENS"), ("the team", "ORG-GO-SQUAD"), ("Go Squad", "ORG-GO-SQUAD")]
FIELD = [("age", "age"), ("body", "body"), ("health", "health"), ("power", "powers"), ("cost", "powers"), ("gear", "gear"), ("occupation", "occupation"),
         ("home", "home"), ("name", "names"), ("famil", "family"), ("codename", "names"), ("money", "money"), ("skill", "skills")]


def field_of(label, value, default):
    l = (label or "").lower()
    for k, f in FIELD:
        if k in l:
            return f
    v = value.lower()
    if not label:
        if re.search(r"\bage\b|years old|\b(eight|six|twenty|thirty|forty|fifty|sixty)\b.*\b(at|old)\b", v):
            return "age"
        if re.search(r"sister|brother|father|mother|parents|daughter|son\b|wife|husband|girlfriend", v):
            return "family"
    return default if not label else "other: " + label


def write(name, schema, rows, prefix):
    out = [{"_schema": schema}]
    for i, r in enumerate(rows, 1):
        r = dict(r)
        r["id"] = "%s-%04d" % (prefix, i)
        out.append({k: r[k] for k in ["id"] + [k for k in r if k != "id"]})
    # rows filed by hand (codify.py) are kept as they are
    old = os.path.join("ledger", name)
    if os.path.exists(old):
        for ln in open(old, encoding="utf-8"):
            if ln.strip() and json.loads(ln).get("via") in ("hand", "tracker", "derived"):
                out.append(json.loads(ln))
    with open(os.path.join("ledger", name), "w", encoding="utf-8") as f:
        f.write("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n")
    pg = sum(1 for r in rows if r["source"] == "page")
    print("%-26s %4d rows  (%d proven on a page, %d per the files)" % (name, len(rows), pg, len(rows) - pg))


facts, states, knows, rels, arcs = [], [], [], [], []
for f in sorted(glob.glob("canon/characters/*.md")):
    stem = os.path.basename(f)[:-3]
    if stem not in CODE:
        continue
    code = CODE[stem]
    for r in M.fine_rows(f, r"^## 1\. FIXED FACTS", book=1):
        r["code"] = code
        r["field"] = field_of(r.pop("label"), r["value"], "identity")
        facts.append(r)
    for r in M.fine_rows(f, r"^## 5\. VOICE", book=1):
        r["code"] = code
        r.pop("label")
        r["field"] = "voice"
        facts.append(r)
    # state ledger: one row per line, fields split on the middle dot
    first, lines = M.section(f, r"^## 2\. STATE LEDGER")
    for no, text in M.items(first, lines):
        t = re.sub(r"^\s*[-*]\s+", "", text.strip()).strip("`").replace("**", "")
        m = re.match(r"^ch\s?([\dab–\-, ]+?)\s*·\s*(.*)$", t)
        if not m:
            continue
        parts = [x.strip() for x in m.group(2).split(" · ")]
        chs = re.findall(r"\d+[ab]?", m.group(1))
        lo = chs[0].zfill(2) if chs[0].isdigit() else chs[0]
        row = {"code": code, "book": 1, "chapter": lo, "at_chapter": lo, "chapters": m.group(1).strip(),
               "when": parts[0] if parts else "", "where": parts[1] if len(parts) > 1 else "",
               "did": " · ".join(parts[2:-1]) if len(parts) > 3 else (parts[2] if len(parts) > 2 else ""),
               "changed": parts[-1].replace("**", "") if len(parts) > 3 else "", "from": "%s:%d" % (f, no)}
        hit = M.best_hit("ch" + lo + " " + t, 1)
        if hit:
            b, ch, ln, ph = hit
            row.update(source="page", chapter=ch, line=ln, quote=ph, verified=False)
        else:
            ln, q = M.cite(f, no, t)
            row.update(source="plan", file="%s:%d" % (f, ln or no), quote=q or t[:60])
        states.append(row)
    for r in M.fine_rows(f, r"^## 3\. KNOWLEDGE GATES", book=1):
        lab = r.pop("label")
        low = (lab + " " + r["value"][:40]).lower()
        r["code"] = code
        r["state"] = "does-not-know" if "not know" in low or low.strip().startswith("does not") else ("known-about-them" if "team knows" in low or "knows about" in low else "knows")
        r["as_of"] = "end of Book 1" if "end of book" in low else "Book 1"
        if lab:
            r["under"] = lab
        knows.append(r)
    first, lines = M.section(f, r"^## 4\. RELATIONSHIPS")
    for no, text in M.items(first, lines):
        t = re.sub(r"^\s*[-*]\s+", "", text)
        m = re.match(r"^\**([^:*]{2,60}?)\**:\**\s*(.+)$", t)
        if not m:
            continue
        who = m.group(1).strip()
        b = next((c for nme, c in NAMES if nme.lower() in who.lower()), None)
        for cl in M.clauses(m.group(2)):
            row = {"a": code, "b": b or who, "b_as_written": who, "value": M.clean(cl), "from": "%s:%d" % (f, no), "book": 1}
            hit = M.best_hit(cl, 1)
            if hit:
                bk, ch, ln, ph = hit
                row.update(source="page", chapter=ch, line=ln, quote=ph, verified=False)
            else:
                ln, q = M.cite(f, no, cl)
                if not q:
                    continue
                row.update(source="plan", file="%s:%d" % (f, ln), quote=q)
            rels.append(row)
    for r in M.fine_rows(f, r"^## END OF BOOK 1", book=1):
        lab = r.pop("label")
        r["code"] = code
        r["field"] = "end of Book 1" + (": " + lab if lab else "")
        arcs.append(r)

write("CHARACTER_FACTS.jsonl", {"row": "{id, code: CHR-, field: identity | age | family | body | health | powers | gear | occupation | home | names | voice | ..., value, source, proof}", "rules": "value is the crew's or the file's wording unless source is ruling. A page row's quote is found on that page line. Query: rows.py lookup CHR-NAME."}, facts, "CF")
write("CHARACTER_STATES.jsonl", {"row": "{id, code: CHR-, book, chapter, when, where, did, changed, source, proof}", "rules": "One row per character per chapter (or chapter run) they appear in or are changed by. Health, injuries, location and what changed live here."}, states, "CS")
write("KNOWLEDGE_STATES.jsonl", {"row": "{id, code: CHR-, state: knows | does-not-know | known-about-them, as_of, value, source, proof}", "rules": "Summaries of what a character knows at a point. The line-by-line record of who learns what, when, is KNOWLEDGE.jsonl (knows.py)."}, knows, "KS")
write("RELATIONSHIPS.jsonl", {"row": "{id, a: CHR-, b: CHR- or name, value, book, chapter?, source, proof}", "rules": "a's side of the relationship with b: what they call them, how they regard them, what is owed. Beats over time (including romantic arcs) are rows with a chapter."}, rels, "RL")
write("CHARACTER_ARCS.jsonl", {"row": "{id, code: CHR-, field, value, book, source, proof}", "rules": "Where a character starts, turns and ends, per book and across the series."}, arcs, "AR")
