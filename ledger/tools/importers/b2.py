#!/usr/bin/env python3
"""Shorthand for filing what a reader finds on Book 2 draft pages.

A reading script sets b2.CH = "01" and then calls, for each thing found on a page line:

    T(code, beat, quote, note)            thread beat        (THREADS)
    K(secret, who, state, quote, how)     who knows what     (KNOWLEDGE)
    I(code, beat, quote, holder, note)    item               (ITEMS)
    H(code, beat, quote, note)            theme              (THEMES)
    HL(code, field, quote, value, n)      health / vitality  (HEALTH)
    PW(code, mec, field, quote, value)    power use          (POWERS)
    LC(code, field, quote, value)         place              (LOCATIONS)
    CS(code, quote, did, changed, where)  character state    (CHARACTER_STATES)
    RL(a, b, quote, value)                relationship beat  (RELATIONSHIPS)
    FC(id, fact, value, quote)            hard fact          (CANON_FACTS, with its page line)
    PR(id, promise, quote, notes)         setup candidate    (PROMISES, open; only Joe labels it)
    POV(pov, tense, quote, note)          the chapter's POV  (CHAPTERS)
    define(ledger, key, code, title)      first use of a new code

Every quote is found on a Book 2 draft page in that chapter before the row is written (source: draft).
LAB("24 joking S=AHDIA T=RUTH ; 28 reassuring ...") files dialogue labels for the chapter.
"""
import io
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codify as C  # noqa: E402

R = C.R
CH = "01"
BOOK = 2
WHO = {"A": "CHR-AHDIA", "R": "CHR-RUTH", "B": "CHR-BEN", "T": "CHR-TESS", "L": "CHR-LEAH", "V": "CHR-VICTOR", "Y": "CHR-RYU", "K": "CHR-KAIN",
       "G": "CHR-GENEVA", "H": "CHR-BOURN", "F": "CHR-FIRAS", "M": "CHR-MACK", "LT": "CHR-LETA", "KO": "CHR-KOREDE", "W": "CHR-WEBB",
       "E": "CHR-EIDOLON", "GL": "CHR-GLORIA-FARAH", "J": "CHR-JERICHO", "WH": "CHR-WHITFORD", "BX": "CHR-BELLATRIX", "IN": "CHR-INTERMEDIARY",
       "RD": "CHR-REED", "TK": "CHR-TANKS", "FZ": "CHR-FARAZ", "NM": "CHR-NAIMA", "CT": "CHR-CARL-TUCKER", "TEAM": "TEAM", "X": "OTHER", "FA": "FAERIS",
       "PT": "Patterson", "AR": "CHR-AR-RYU", "AR-Ryu": "CHR-AR-RYU", "SR": "CHR-SARAH", "IS": "CHR-ISAIAH", "MY": "CHR-MAYA", "DN": "CHR-DIANA"}
THEME = {"AV": "THM-AVOIDANCE-VS-ACTION", "FEAR": "THM-FEAR-SOLD-AS-SAFETY", "GRIEF": "THM-GRIEF-AND-HOW-TO-CARRY-IT", "HOPE": "THM-HOPE-AND-WHAT-SUSTAINS-IT",
         "IMP": "THM-IMPUNITY-OF-THE-POWERFUL", "INST": "THM-INSTITUTIONS-FAIL-THE-PEOPLE-THEY-SE", "ORD": "THM-ORDINARY-PEOPLE-CHOOSING-TO-ACT",
         "COST": "THM-POWER-AND-WHAT-IT-COSTS-THE-BODY", "NOKILL": "THM-REFUSING-TO-KILL", "SECR": "THM-SECRETS-AND-THEIR-COST",
         "SURV": "THM-SURVEILLANCE-AND-BEING-WATCHED", "WHATIF": "THM-WHAT-IF", "WORTH": "THM-WORTHY-VS-USEFUL", "FIX": "THM-YOU-DON-T-HAVE-TO-FIX-THINGS-FOR-OTH",
         "BOTH": "THM-BOTH-AND", "FAITH": "THM-FAITH-AND-ITS-COLLAPSE"}
LABELS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dialogue_labels.tsv")


def _src():
    return "page" if BOOK == 1 else "draft"


def _d(ledger, prefix, quote, **f):
    return C.page(ledger, prefix, BOOK, quote, chapter=CH, **f)


def define(ledger, key, code, title, **extra):
    rows = C._load(ledger)
    if any(r.get(key) == code and "id" not in r for r in rows):
        return
    row = {key: code, "title": title}
    row.update(extra)
    # definition rows sit before the event rows
    last_def = max([i for i, r in enumerate(rows) if "id" not in r] or [0])
    rows.insert(last_def + 1, row)
    C._ADDED[os.path.basename(C._path(ledger))] = C._ADDED.get(os.path.basename(C._path(ledger)), 0)


def T(code, beat, quote, note=""):
    return _d("THREADS", "T", quote, code=code, beat=beat, note=note, verified=False)


def K(secret, who, state, quote, how=""):
    return _d("KNOWLEDGE", "K", quote, secret=secret, who=WHO.get(who, who), state=state, how=how, verified=False)


def I(code, beat, quote, holder="", note=""):  # noqa: E741
    return _d("ITEMS", "I", quote, code=code, beat=beat, holder=holder, note=note, verified=False)


def H(code, beat, quote, note=""):
    return _d("THEMES", "H", quote, code=THEME.get(code, code), beat=beat, note=note, verified=False)


def HL(code, field, quote, value, n=None):
    f = dict(code=WHO.get(code, code), field=field, value=value)
    if n is not None:
        f["number"] = n
    return _d("HEALTH", "HL", quote, **f)


def PW(code, mec, field, quote, value):
    return _d("POWERS", "PW", quote, code=WHO.get(code, code), mec=mec, field=field, value=value)


def LC(code, field, quote, value):
    return _d("LOCATIONS", "LC", quote, code=code, field=field, value=value)


def MC(code, field, quote, value):
    return _d("MECHANICS", "MC", quote, code=code, field=field, value=value)


def OG(code, field, quote, value):
    return _d("ORGANIZATIONS", "OG", quote, code=code, field=field, value=value)


def CF(code, field, quote, value):
    return _d("CHARACTER_FACTS", "CF", quote, code=WHO.get(code, code), field=field, value=value)


def CS(code, quote, did, changed="", where=""):
    return _d("CHARACTER_STATES", "CS", quote, code=WHO.get(code, code), at_chapter=CH, chapters=CH, did=did, changed=changed, where=where)


def RL(a, b, quote, value):
    return _d("RELATIONSHIPS", "RL", quote, a=WHO.get(a, a), b=WHO.get(b, b), value=value)


def AR(code, quote, value):
    return _d("CHARACTER_ARCS", "AR", quote, code=WHO.get(code, code), field="Book %d draft" % BOOK, value=value)


def KS(code, state, quote, value):
    return _d("KNOWLEDGE_STATES", "KS", quote, code=WHO.get(code, code), state=state, value=value, as_of="Book %d ch %s" % (BOOK, CH))


def POV(pov, tense, quote, note=""):
    return _d("CHAPTERS", "C", quote, code="CH-%d-%s" % (BOOK, CH), field="pov", value=pov, tense=tense, note=note)


def CHN(field, quote, value):
    return _d("CHAPTERS", "C", quote, code="CH-%d-%s" % (BOOK, CH), field=field, value=value)


def WHEN(quote, when, note=""):
    return _d("CHRONOLOGY", "Y", quote, code="CH-%d-%s" % (BOOK, CH), when=when, note=note)


def _facts():
    p = os.path.join(R.LEDGER, "CANON_FACTS.jsonl")
    return p, [json.loads(l) for l in io.open(p, encoding="utf-8").read().splitlines() if l.strip()]


_PENDING = {"CANON_FACTS.jsonl": [], "PROMISES.jsonl": []}


def _where(quote):
    hits = [h for h in R.locate(quote, BOOK) if str(h[1]).lstrip("0") == CH.lstrip("0")]
    if not hits:
        C._REFUSED.append(("FACT/PROMISE", "-", quote[:70], "not on a Book %d ch %s page" % (BOOK, CH)))
        return None
    return "B%d %s:%d" % (BOOK, CH, hits[0][2])


def FC(fid, fact, value, quote, status="draft"):
    """A hard number, date, age, distance or spec asserted on a draft page."""
    w = _where(quote)
    if w:
        _PENDING["CANON_FACTS.jsonl"].append({"id": fid, "fact": fact, "value": value, "sources": [w], "status": status,
                                               "notes": "Book %d draft page. \"%s\"" % (BOOK, quote), "book": BOOK, "chapter": CH,
                                               "line": int(w.rsplit(":", 1)[1]), "quote": quote, "source": _src()})


def PR(pid, promise, quote, notes="", typ="setup-awaiting-payoff", payoff="", status="open"):
    """A detectable setup. Open until a payoff is found; only Joe labels red-herring or unimportant."""
    w = _where(quote)
    if w:
        _PENDING["PROMISES.jsonl"].append({"id": pid, "type": typ, "promise": promise, "planted": w, "payoff": payoff, "status": status,
                                            "notes": notes, "book": BOOK, "chapter": CH, "line": int(w.rsplit(":", 1)[1]), "quote": quote, "source": _src()})


def PAID(pid, quote, how):
    """Mark a setup paid, with the page line of the payoff."""
    w = _where(quote)
    if w:
        _PENDING["PROMISES.jsonl"].append({"_pay": pid, "payoff": "%s — %s" % (w, how), "payoff_quote": quote})


def LAB(text):
    """'24 joking S=A T=R ; 28 reassuring ; 30 bitter INST' -> dialogue_labels.tsv rows for this chapter."""
    have = {}
    if os.path.exists(LABELS):
        for ln in io.open(LABELS, encoding="utf-8"):
            if ln.strip() and not ln.startswith("#"):
                f = ln.rstrip("\n").split("\t")
                have[(f[0], f[1], f[2])] = ln.rstrip("\n")
    for part in text.replace("\n", ";").split(";"):
        tok = part.split()
        if not tok:
            continue
        line, mood, theme, sp, to = tok[0], [], [], "", ""
        for t in tok[1:]:
            if t.startswith("S="):
                sp = WHO.get(t[2:], t[2:])
            elif t.startswith("T="):
                to = WHO.get(t[2:], t[2:])
            elif t in THEME or all(x in THEME for x in t.split(",")):
                theme += [THEME[x] for x in t.split(",")]
            else:
                mood.append(t)
        have[(str(BOOK), CH, line)] = "\t".join([str(BOOK), CH, line, " ".join(mood), ",".join(theme), sp, to])
    with io.open(LABELS, "w", encoding="utf-8") as f:
        f.write("# Dialogue labels given by a reader who read the line in its scene. Readers' labels until Joe confirms.\n")
        f.write("# book\tchapter\tline\tmood\ttheme\tspeaker\tto\n")
        for k in sorted(have, key=lambda k: (int(k[0]), k[1], int(k[2]))):
            f.write(have[k] + "\n")


def LABR(lo, hi, text):
    """Default label for every dialogue line of this chapter from line lo to hi that has no label yet:
    LABR(77, 283, "earnest S=G HOPE")."""
    have = set()
    if os.path.exists(LABELS):
        for ln in io.open(LABELS, encoding="utf-8"):
            f = ln.rstrip("\n").split("\t")
            if len(f) > 2 and f[0] == str(BOOK) and f[1] == CH:
                have.add(int(f[2]))
    lines = set()
    for ln in io.open(os.path.join(R.LEDGER, "DIALOGUE_BANK.jsonl"), encoding="utf-8"):
        r = json.loads(ln)
        if r.get("book") == BOOK and str(r.get("chapter")) == CH and lo <= r.get("line", 0) <= hi:
            lines.add(r["line"])
    todo = sorted(lines - have)
    if todo:
        LAB(" ; ".join("%d %s" % (n, text) for n in todo))


def over(rid, by):
    """Mark a filed row as overruled by a ruling row (it stays in the ledger)."""
    if not rid:
        return
    for p, rows in C._CACHE.items():
        for r in rows:
            if r.get("id") == rid and r.get("superseded_by") != by:
                r["superseded_by"] = by
                C._DIRTY.add(p)


def done():
    for fn, pend in _PENDING.items():
        if not pend:
            continue
        p = os.path.join(R.LEDGER, fn)
        rows = [json.loads(l) for l in io.open(p, encoding="utf-8").read().splitlines() if l.strip()]
        ids = {r.get("id"): r for r in rows}
        n = 0
        for r in pend:
            if "_pay" in r:
                tgt = ids.get(r["_pay"])
                if tgt and tgt.get("status") != "paid":
                    tgt["status"], tgt["payoff"], tgt["payoff_quote"] = "paid", r["payoff"], r["payoff_quote"]
                    n += 1
                continue
            if r["id"] in ids:
                continue
            rows.append(r)
            ids[r["id"]] = r
            n += 1
        with io.open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
        if n:
            print("%-24s +%d rows" % (fn, n))
        pend[:] = []
    return C.done()
