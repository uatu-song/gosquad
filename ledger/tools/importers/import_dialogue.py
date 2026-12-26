#!/usr/bin/env python3
"""Every line of dialogue in Book 1 (v1.2 pages) and the Book 2 draft, one row per quoted span.

Writes ledger/DIALOGUE_BANK.jsonl. Each row:

    id, book, chapter, line, part (which span of the paragraph), quote, words,
    speaker (CHR- code)   speaker_how: tag | pronoun | beat | turn | unknown
    to (CHR- code)        to_how: vocative | turn
    verb, manner          the tag's verb and adverb when the page gives them
    mood                  read from the verb, adverb and punctuation only (a reader's label)
    form                  question | exclaim | cut-off | trailing | statement | term
    pov, scene            chapter POV (Book 1) or scene heading (Book 2 draft)
    themes, threads, secrets, items, setups   codes of every other ledger row that cites the
                          same page line (so a line that states a theme or plants a setup carries it)
    source                page (Book 1) | draft (Book 2)

What is proven and what is a label:
    quote + book + chapter + line are checked by rows.py check.
    speaker_how "tag" = the page names the speaker next to the line ("Ruth said").
    "beat" = the only character named in the paragraph's narration. "turn" = taken from the
    back-and-forth of the exchange. "unknown" = the page does not say and the exchange does not show.
    mood comes from the page's own verb, adverb or punctuation, or (mood_how: read) from a reader who
    read the line in its scene and labelled it in dialogue_labels.tsv. Labels are readers' labels
    until Joe confirms them.

    python3 ledger/tools/importers/import_dialogue.py
"""
import io
import json
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import rows as R  # noqa: E402
import _suite as S  # noqa: E402

OUT = os.path.join(R.LEDGER, "DIALOGUE_BANK.jsonl")

VERBS = {
    "said": "", "says": "", "asked": "asking", "asks": "asking", "replied": "", "answered": "", "added": "", "continued": "", "went on": "",
    "told": "", "called": "loud", "shouted": "loud", "yelled": "loud", "screamed": "loud", "cried": "loud", "bellowed": "loud", "roared": "loud",
    "barked": "sharp", "snapped": "sharp", "hissed": "sharp", "spat": "sharp", "growled": "sharp", "snarled": "sharp", "demanded": "sharp",
    "whispered": "hushed", "murmured": "hushed", "breathed": "hushed", "muttered": "low", "mumbled": "low", "grumbled": "low",
    "pleaded": "pleading", "begged": "pleading", "sighed": "weary", "groaned": "weary", "laughed": "amused", "chuckled": "amused",
    "joked": "amused", "teased": "amused", "quipped": "amused", "grinned": "amused", "smiled": "warm", "offered": "warm",
    "sobbed": "grieving", "choked": "grieving", "croaked": "strained", "rasped": "strained", "gasped": "strained", "managed": "strained",
    "stammered": "shaken", "stuttered": "shaken", "admitted": "confessing", "confessed": "confessing", "lied": "lying",
    "warned": "warning", "ordered": "commanding", "commanded": "commanding", "instructed": "commanding", "announced": "",
    "repeated": "", "insisted": "insistent", "pressed": "insistent", "protested": "insistent", "agreed": "", "conceded": "",
    "wondered": "asking", "echoed": "", "finished": "", "interrupted": "sharp", "corrected": "", "explained": "", "noted": "",
    "observed": "", "remarked": "", "declared": "", "stated": "", "responded": "", "countered": "", "retorted": "sharp", "deadpanned": "dry",
    "drawled": "dry", "purred": "smooth", "crooned": "smooth", "cooed": "smooth", "pleads": "pleading", "whispers": "hushed", "crackled": "over comms",
}
MANNER = {"flatly": "flat", "quietly": "hushed", "softly": "hushed", "gently": "warm", "dryly": "dry", "coldly": "cold", "sharply": "sharp",
          "bitterly": "bitter", "calmly": "calm", "evenly": "calm", "carefully": "careful", "slowly": "careful", "firmly": "firm",
          "angrily": "angry", "wearily": "weary", "tiredly": "weary", "brightly": "bright", "cheerfully": "bright", "nervously": "nervous",
          "hoarsely": "strained", "weakly": "strained", "sadly": "sad", "finally": "", "simply": "plain", "lightly": "light", "warmly": "warm"}
VERB_RX = "|".join(sorted((re.escape(v) for v in VERBS), key=len, reverse=True))
PRON = {"he": "m", "she": "f", "they": "x", "i": "i", "we": "x"}


def cast():
    """[(regex, code)] for every character alias, longest first."""
    idx = yaml.safe_load(open(os.path.join(R.LEDGER, "codex", "INDEX.yaml"), encoding="utf-8")) or {}
    pairs = []
    for code, v in (idx.get("characters") or {}).items():
        for a in (v or {}).get("aliases") or []:
            if not a.startswith("re:"):
                pairs.append((a.replace("’", "'"), code))
    pairs += [("Gloom", "CHR-TESS"), ("Knight", "CHR-BEN"), ("Crimson", "CHR-VICTOR"), ("Colonel", "CHR-MACK"), ("the Director", "CHR-BOURN"),
              ("Director Bourn", "CHR-BOURN"), ("the Chief", "CHR-WHITFORD")]
    pairs = [(a, c) for a, c in pairs if a not in ("Tank", "Tanks", "Farah", "Daniel", "Bennett", "Harding", "Diana", "Prime")]
    pairs.sort(key=lambda p: -len(p[0]))
    return [(re.compile(r"(?<![A-Za-z])" + re.escape(a) + r"(?:'s)?(?![A-Za-z])"), c, a) for a, c in pairs]


CAST = cast()
GENDER = {"CHR-AHDIA": "f", "CHR-RUTH": "f", "CHR-TESS": "f", "CHR-LEAH": "f", "CHR-BOURN": "f", "CHR-NAIMA": "f", "CHR-GENEVA": "f",
          "CHR-LETA": "f", "CHR-BELLATRIX": "f", "CHR-INTERMEDIARY": "f", "CHR-GLORIA-FARAH": "f", "CHR-MAYA": "f", "CHR-SARAH": "f",
          "CHR-DIANA": "f", "CHR-FIRAS": "m", "CHR-BEN": "m", "CHR-VICTOR": "m", "CHR-KAIN": "m", "CHR-RYU": "m", "CHR-WHITFORD": "m",
          "CHR-MACK": "m", "CHR-REED": "m", "CHR-JERICHO": "m", "CHR-FARAZ": "m", "CHR-KOREDE": "m", "CHR-WEBB": "m", "CHR-ISAIAH": "m",
          "CHR-DANIEL-FARAH": "m", "CHR-CARL-TUCKER": "m", "CHR-AR-RYU": "m"}


def names_in(text):
    """Codes named in a stretch of narration, in order of first appearance."""
    t = text.replace("’", "'")
    found = []
    for rx, code, _ in CAST:
        m = rx.search(t)
        if m:
            found.append((m.start(), code))
    seen, out = set(), []
    for _, c in sorted(found):
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def code_of(name):
    t = name.replace("’", "'")
    for rx, code, _ in CAST:
        if rx.search(t):
            return code
    return None


def spans(line, curly):
    """[(start, end, text)] of quoted spans in a paragraph."""
    out = []
    if curly:
        for m in re.finditer(r"“([^”]*)(?:”|$)", line):
            out.append((m.start(), m.end(), m.group(1)))
    else:
        for m in re.finditer(r'"([^"]*)(?:"|$)', line):
            out.append((m.start(), m.end(), m.group(1)))
    return out


TAG_AFTER = re.compile(r"^[,.]?\s*(?:[*_]+)?(?P<who>[A-Z][\w'’. -]{0,30}?|he|she|they|I|we)\s+(?P<verb>%s)\b(?:\s+(?P<adv>\w+ly))?" % VERB_RX)
TAG_AFTER_INV = re.compile(r"^[,.]?\s*(?P<verb>%s)\s+(?P<who>(?:the\s+)?[A-Z][\w'’. -]{0,30}?)(?=[,.;:]|\s+(?:as|and|into|to|from|over|with|without|in|on|at|before|after|while|when)\b|\s*$)(?:,?\s+(?P<adv>\w+ly))?" % VERB_RX)
TAG_BEFORE = re.compile(r"(?P<who>[A-Z][\w'’. -]{0,30}?|[Hh]e|[Ss]he|[Tt]hey|I|[Ww]e)\s+(?P<verb>%s)\b(?:\s+(?P<adv>\w+ly))?[^.!?]{0,40}[,:]\s*$" % VERB_RX)


def form_of(q):
    s = q.rstrip()
    if not s:
        return "term"
    if s.endswith(("—", "--", "-")):
        return "cut-off"
    if s.endswith(("…", "...")):
        return "trailing"
    if s.endswith("?"):
        return "question"
    if s.endswith("!"):
        return "exclaim"
    if s[-1] in ".,":
        return "statement"
    return "term" if len(s.split()) <= 4 else "statement"


def vocative(q):
    m = re.search(r"(?:^|[,—-]\s*)([A-Z][a-z]+(?: [A-Z][a-z]+)?)[,.!?—]?\s*$", q.strip()) or re.match(r"^([A-Z][a-z]+),", q.strip())
    return code_of(m.group(1)) if m else None


def cited_lines():
    """(book, chapter, line) -> {kind: [codes]} from every other ledger."""
    idx = {}
    kinds = {"THEMES.jsonl": "themes", "THREADS.jsonl": "threads", "KNOWLEDGE.jsonl": "secrets", "ITEMS.jsonl": "items"}
    for fn, kind in kinds.items():
        p = os.path.join(R.LEDGER, fn)
        if not os.path.exists(p):
            continue
        for _, r in R.load(p):
            if not r or "id" not in r or not r.get("line") or r.get("source") not in ("page", "draft"):
                continue
            code = r.get("code") or r.get("secret")
            k = (str(r.get("book", 1)), str(r.get("chapter")).lstrip("0"), int(r["line"]))
            idx.setdefault(k, {}).setdefault(kind, [])
            if code and code not in idx[k][kind]:
                idx[k][kind].append(code)
    # setups and payoffs: a PROMISES row planted on this line, or paid on it
    p = os.path.join(R.LEDGER, "PROMISES.jsonl")
    if os.path.exists(p):
        for _, r in R.load(p):
            if not r or "id" not in r:
                continue
            if r.get("line") and r.get("source") in ("page", "draft"):
                k = (str(r.get("book", 1)), str(r.get("chapter")).lstrip("0"), int(r["line"]))
                idx.setdefault(k, {}).setdefault("setups", []).append(r["id"])
            m = re.match(r"B(\d) (\w+):(\d+)", str(r.get("payoff") or ""))
            if m:
                k = (m.group(1), m.group(2).lstrip("0"), int(m.group(3)))
                idx.setdefault(k, {}).setdefault("payoffs", []).append(r["id"])
    return idx


def chapter_rows(book, ch, path, pov, cites):
    ls = R.lines_of(path) or []
    curly = any("“" in l for l in ls)
    scene = None
    last = []          # speakers of the last dialogue paragraphs, newest last
    gap = 9            # narration paragraphs since the last dialogue paragraph
    recent = []        # characters named lately, newest last (for "she said")
    pov_code = code_of(pov) if pov else None
    for i, line in enumerate(ls, 1):
        raw = line.strip()
        if not raw:
            continue
        if raw.startswith("#") or re.match(r"^\*{0,2}(Scene|SCENE|Beat|BEAT|Chapter|CHAPTER)\b", raw) or raw in ("***", "* * *", "---", "⁂"):
            if re.search(r"[Ss]cene|SCENE", raw):
                scene = raw.strip("#* ").strip()[:120]
            last, gap = [], 9
            continue
        sp = spans(line, curly)
        sp = [s for s in sp if s[2].strip()]
        if not sp:
            gap += 1
            if gap > 2:
                last = []
            recent = (recent + names_in(line))[-6:]
            continue
        # narration = the paragraph with its quoted spans removed
        narr, pos = "", 0
        for a, b, _ in sp:
            narr += line[pos:a] + " "
            pos = b
        narr += line[pos:]
        speaker = how = verb = adv = None
        # 1. an explicit tag next to any span
        for a, b, _ in sp:
            after = line[b:b + 90]
            before = line[max(0, a - 110):a]
            m = TAG_AFTER.match(after) or TAG_AFTER_INV.match(after) or TAG_BEFORE.search(before)
            if not m:
                continue
            who = m.group("who").strip()
            verb = m.group("verb")
            adv = (m.groupdict().get("adv") or None)
            if who.lower() in PRON:
                g = PRON[who.lower()]
                # "she said": the last character of that gender named in this paragraph or the ones just before
                pool = [c for c in names_in(narr) if GENDER.get(c) == g] or [c for c in reversed(recent) if GENDER.get(c) == g]
                if g in ("m", "f") and pool:
                    speaker, how = pool[0], "pronoun"
                    break
                if g == "i" and pov_code:
                    speaker, how = pov_code, "pronoun"
                    break
                continue
            if not re.match(r"^(?:the |The )?[A-Z][\w'’.-]*(?: [A-Z][\w'’.-]*){0,2}$", who) and not code_of(who):
                continue
            c = code_of(who)
            if c:
                speaker, how = c, "tag"
                break
            speaker, how = who, "tag"
            break
        # 2. the only character named in the paragraph's narration
        if not speaker:
            named = names_in(narr)
            if len(named) == 1:
                speaker, how = named[0], "beat"
            elif len(named) > 1 and re.match(r"^\s*[\"“]", line) is None:
                speaker, how = named[0], "beat"   # paragraph opens on narration: its first-named actor
        # 3. the back-and-forth
        if not speaker and len(last) >= 2 and gap <= 1 and last[-2] != last[-1]:
            speaker, how = last[-2], "turn"
        if not speaker:
            speaker, how = None, "unknown"
        to = to_how = None
        for _, _, q in sp:
            v = vocative(q)
            if v and v != speaker:
                to, to_how = v, "vocative"
                break
        if not to and last and last[-1] and last[-1] != speaker and gap <= 1:
            to, to_how = last[-1], "turn"
        k = (str(book), str(ch).lstrip("0"), i)
        cite = cites.get(k, {})
        for j, (a, b, q) in enumerate(sp, 1):
            text = q.strip()
            if len(text) > 400:
                text = text[:400].rsplit(" ", 1)[0]
            f = form_of(q)
            if f == "term" and how in ("unknown", "beat") and len(sp) == 1 and len(narr.split()) > 12:
                kind = "quoted-term"
            else:
                kind = "speech"
            mood = []
            if verb and VERBS.get(verb):
                mood.append(VERBS[verb])
            if adv and MANNER.get(adv.lower()):
                mood.append(MANNER[adv.lower()])
            row = {"book": book, "chapter": str(ch), "line": i, "part": "%d/%d" % (j, len(sp)), "quote": text, "words": len(q.split()),
                   "kind": kind, "speaker": speaker, "speaker_how": how}
            if to:
                row["to"], row["to_how"] = to, to_how
            if verb and how == "tag":
                row["verb"] = verb
            if adv:
                row["manner"] = adv
            if mood:
                row["mood"] = ", ".join(dict.fromkeys(mood))
            row["form"] = f
            if pov:
                row["pov"] = pov
            if scene:
                row["scene"] = scene
            for kk in ("themes", "threads", "secrets", "items", "setups", "payoffs"):
                if cite.get(kk):
                    row[kk] = cite[kk]
            row["source"] = "page" if book == 1 else "draft"
            yield row
        last.append(speaker)
        last = last[-4:]
        gap = 0
        recent = (recent + names_in(narr) + ([speaker] if speaker and str(speaker).startswith("CHR-") else []))[-6:]


def fill_turns(rows):
    """Within one exchange (dialogue paragraphs at most three lines apart, same scene), if exactly
    two speakers are known, give the unknown paragraphs to whoever did not speak the paragraph before."""
    paras, cur = [], None
    for r in rows:
        if cur and cur[0]["line"] == r["line"]:
            cur.append(r)
        else:
            cur = [r]
            paras.append(cur)
    runs, run = [], []
    for p in paras:
        if run and (p[0]["line"] - run[-1][0]["line"] > 4 or p[0].get("scene") != run[-1][0].get("scene")):
            runs.append(run)
            run = []
        run.append(p)
    if run:
        runs.append(run)
    for run in runs:
        known = [p[0]["speaker"] for p in run if p[0]["speaker"] and str(p[0]["speaker"]).startswith("CHR-")]
        pair = list(dict.fromkeys(known))
        if len(pair) != 2:
            continue
        for sweep in (range(1, len(run)), range(len(run) - 2, -1, -1)):
            for i in sweep:
                p = run[i]
                if p[0]["speaker"]:
                    continue
                nb = run[i - 1] if sweep.start == 1 else run[i + 1]
                other = nb[0]["speaker"]
                if other in pair:
                    me = pair[1] if other == pair[0] else pair[0]
                    for r in p:
                        r["speaker"], r["speaker_how"] = me, "turn"
                        if "to" not in r:
                            r["to"], r["to_how"] = other, "turn"
    return rows


LABELS = os.path.join(HERE, "dialogue_labels.tsv")


def labels():
    """Labels given by a reader who read the line in its scene: (book, chapter, line) -> dict.
    File columns, tab-separated: book  chapter  line  mood  theme  speaker  to   (blank = no label)."""
    out = {}
    if os.path.exists(LABELS):
        for ln in io.open(LABELS, encoding="utf-8"):
            if ln.startswith("#") or not ln.strip():
                continue
            f = (ln.rstrip("\n").split("\t") + [""] * 7)[:7]
            out[(f[0], f[1].lstrip("0") or "0", int(f[2]))] = {"mood": f[3], "theme": f[4], "speaker": f[5], "to": f[6]}
    return out


def apply_labels(row, lab):
    k = (str(row["book"]), str(row["chapter"]).lstrip("0") or "0", row["line"])
    v = lab.get(k)
    if not v:
        return row
    if v["mood"]:
        row["mood"], row["mood_how"] = v["mood"], "read"
        if "quoted" in v["mood"].split() and row.get("kind") == "speech":
            row["kind"] = "quoted-text"      # words in quote marks that nobody speaks aloud in the scene: a term, a readout, a post, a caption
    if v["theme"]:
        row["themes"] = sorted(set(row.get("themes", [])) | set(v["theme"].split(",")))
        row["theme_how"] = "read"
    if v["speaker"]:
        if row.get("speaker") == v["speaker"] and row.get("speaker_how") in ("tag", "pronoun", "beat"):
            row["speaker_read"] = "agrees"      # the page already shows it; the reader's label only confirms
        else:
            if row.get("speaker") and row.get("speaker_how") == "tag" and row["speaker"] != v["speaker"]:
                row["speaker_tagged"] = row["speaker"]   # the page's own tag said otherwise; kept for review
            row["speaker"], row["speaker_how"] = v["speaker"], "read"
    if v["to"]:
        row["to"], row["to_how"] = v["to"], "read"
    return row


def build():
    lab = labels()
    cites = cited_lines()
    try:
        povs = S.pov_map()
    except Exception:
        povs = {}
    n = 0
    tally = {}
    with io.open(OUT, "w", encoding="utf-8") as out:
        out.write(json.dumps({"_schema": {
            "row": "{id, book, chapter, line, part, quote, words, kind: speech | quoted-term | quoted-text, speaker, speaker_how: tag | pronoun | beat | turn | unknown, to, to_how, verb, manner, mood, form, pov, scene, themes, threads, secrets, items, source}",
            "rules": "One row per quoted span. quote/book/chapter/line are machine-checked. speaker_how says how the speaker was read; mood is blank unless the page's own verb, adverb or punctuation gives it. Only Joe confirms a label.",
            "query": "rows.py lookup CHR-RUTH --grep word | --book 2 | --cat sharp (mood)"}}, ensure_ascii=False) + "\n")
        for book, ch, path in R.prose_books():
            pov = None
            if book == 1:
                try:
                    pov = S.pov_of(path, povs)
                except Exception:
                    pov = None
            for row in fill_turns(list(chapter_rows(book, ch, path, pov, cites))):
                n += 1
                row = apply_labels(row, lab)
                out.write(json.dumps(dict(id="D-%05d" % n, **row), ensure_ascii=False) + "\n")
                key = (book, row["speaker_how"] if row["kind"] == "speech" else "quoted-term")
                tally[key] = tally.get(key, 0) + 1
    print("DIALOGUE_BANK.jsonl  %d rows" % n)
    for b in (1, 2):
        t = {k[1]: v for k, v in tally.items() if k[0] == b}
        print("  Book %d: %d spans.  speaker named by the page %d · by 'he/she said' %d · by the paragraph's one actor %d · by turn-taking %d · not shown %d · quoted terms %d"
              % (b, sum(t.values()), t.get("tag", 0), t.get("pronoun", 0), t.get("beat", 0), t.get("turn", 0), t.get("unknown", 0), t.get("quoted-term", 0)))


if __name__ == "__main__":
    build()
