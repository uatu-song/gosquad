"""md_items.py — turn a section of a crew-written markdown file into ledger rows that can be checked.

An "item" is a bullet, a table row or a paragraph. For each item the importer looks for a phrase
in double quotes and tries to find that phrase on a manuscript page:
    found      -> a PAGE row (book, chapter, line, quote). The item's sentence is kept as `value`,
                  marked as the crew's wording, not the author's.
    not found  -> a PLAN row that cites the markdown file and line ("per the files").
Nothing is summarized or reworded here, so nothing can be invented here.
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import rows as R

QUOTE = re.compile(r'"([^"]{6,400})"|“([^”]{6,400})”')
SPLIT = re.compile(r"\.\.\.|…|\. \. \.|\[[^\]]*\]| / ")
CH = re.compile(r"\bch(?:apter)?\.?\s?(\d{1,2}[ab]?)", re.I)


def section(path, heading_re, stop_re=r"^## "):
    """(first_line_no, lines) of the section whose heading matches."""
    ls = R.lines_of(path) or []
    start = None
    for i, l in enumerate(ls):
        if start is None and re.match(heading_re, l):
            start = i + 1
            continue
        if start is not None and re.match(stop_re, l):
            return start + 1, ls[start:i]
    return (start + 1, ls[start:]) if start is not None else (0, [])


def items(first_no, lines):
    """Yield (line_no, text) for bullets, table rows and paragraphs."""
    cur, cur_no = [], 0
    for k, l in enumerate(lines):
        no = first_no + k
        s = l.rstrip()
        new = bool(re.match(r"^\s*([-*]|\d+\.)\s+", s)) or s.startswith("|") or s.startswith("#") or s.startswith("`")
        if not s.strip():
            if cur:
                yield cur_no, " ".join(cur)
            cur = []
            continue
        if new and cur:
            yield cur_no, " ".join(cur)
            cur = []
        if not cur:
            cur_no = no
        if re.match(r"^\|[\s:|-]+\|?$", s):   # table rule
            continue
        cur.append(s.strip())
    if cur:
        yield cur_no, " ".join(cur)


def phrases(text):
    out = []
    for m in QUOTE.finditer(text):
        q = m.group(1) or m.group(2)
        for seg in SPLIT.split(q):
            seg = seg.replace("**", "").strip(" ,;:—-")
            if len(seg) >= 12 and len(seg.split()) >= 3:
                out.append(seg)
    return out


def best_hit(text, book=None):
    """(book, chapter, line, phrase) for the first quoted phrase found on a page, preferring a hinted chapter."""
    hints = {h.lower().zfill(2) if h.isdigit() else h.lower() for h in CH.findall(text)}
    fallback = None
    for ph in phrases(text):
        hits = R.locate(ph, book)
        if not hits:
            continue
        for b, ch, ln in hits:
            if str(ch).lower() in hints or str(ch).lower().rstrip("ab") in hints:
                return b, ch, ln, ph
        if fallback is None:
            b, ch, ln = hits[0]
            fallback = (b, ch, ln, ph)
    return fallback


def clean(text, cap=700):
    t = re.sub(r"^\s*([-*]|\d+\.)\s+", "", text).strip()
    return t if len(t) <= cap else t[:cap].rsplit(" ", 1)[0] + " [...]"


def plan_quote(path, line_no):
    """A slice of the cited line that the checker can find again."""
    l = (R.lines_of(path) or [""] * line_no)[line_no - 1]
    l = re.sub(r"^\s*([-*|]|\d+\.)\s*", "", l).strip()
    return l[:110].rsplit(" ", 1)[0] if len(l) > 110 else l


def rows_for(path, heading_re, book=None, stop_re=r"^## "):
    """Yield dicts: {source, value, quote, and either (book, chapter, line) or file}."""
    first, lines = section(path, heading_re, stop_re)
    for no, text in items(first, lines):
        if text.startswith("#") or len(text) < 8:
            continue
        hit = best_hit(text, book)
        base = {"value": clean(text), "from": "%s:%d" % (path, no)}
        if hit:
            b, ch, ln, ph = hit
            base.update(source="page", book=b, chapter=ch, line=ln, quote=ph, verified=False,
                        wording="crew summary (Sept 2026); the quote is the proof")
        else:
            q = plan_quote(path, no)
            if not q:
                continue
            base.update(source="plan", file="%s:%d" % (path, no), quote=q)
        yield base


LABEL = re.compile(r"\*\*([A-Z][^*]{1,60}?)[:.,]\*\*:?")


def labelled(text):
    """Split an item into (label, text) runs on bold labels such as **Home:**."""
    out, last, label = [], 0, ""
    for m in LABEL.finditer(text):
        if len(m.group(1).split()) > 5:
            continue
        if text[last:m.start()].strip(" -*"):
            out.append((label, text[last:m.start()]))
        label, last = m.group(1).strip(), m.end()
    if text[last:].strip():
        out.append((label, text[last:]))
    return out


def clauses(text):
    """Sentence-sized pieces; a quote is never cut in half."""
    parts, buf, depth = [], "", False
    i = 0
    while i < len(text):
        c = text[i]
        if c == '"':
            depth = not depth
        elif c == "“":
            depth = True
        elif c == "”":
            depth = False
        buf += c
        if not depth and c in ".;" and (i + 1 == len(text) or text[i + 1] == " ") and not re.search(r"\b(ch|vs|Dr|Mr|Mrs|Ms|approx|St)\.$", buf):
            if len(buf.strip()) > 3:
                parts.append(buf.strip())
            buf = ""
        i += 1
    if len(buf.strip()) > 3:
        parts.append(buf.strip())
    merged = []
    for p_ in parts:                       # glue fragments like "(ch13)." back on
        if merged and (len(p_) < 14 or re.match(r"^\(?ch", p_)):
            merged[-1] += " " + p_
        else:
            merged.append(p_)
    return merged


def cite(path, start_no, clause):
    """(line_no, quote) such that the quote sits on that line of the file."""
    ls = R.lines_of(path) or []
    c = re.sub(r"^\s*([-|`]|\d+\.)\s*", "", clause).strip().strip("`").lstrip("*").strip()
    words = c.split()
    for j in range(start_no - 1, min(len(ls), start_no + 40)):
        line = R.n(ls[j])
        k = min(len(words), 18)
        while k >= 3:
            if R.n(" ".join(words[:k])) in line:
                return j + 1, " ".join(words[:k])
            k -= 1
    return None, None


def fine_rows(path, heading_re, book=None, stop_re=r"^## "):
    """One row per clause. Each carries its bold label, any chapter it names, and proof."""
    first, lines = section(path, heading_re, stop_re)
    for no, text in items(first, lines):
        if text.startswith("#") or len(text) < 8:
            continue
        for label, run in labelled(re.sub(r"^\s*([-*]|\d+\.)\s+", "", text)):
            for cl in clauses(run):
                chs = [h.lower().zfill(2) if h.isdigit() else h.lower() for h in CH.findall(cl)]
                row = {"label": label, "value": clean(cl), "from": "%s:%d" % (path, no)}
                if chs:
                    row["chapters_named"] = chs
                hit = best_hit(cl, book)
                if hit:
                    b, ch, ln, ph = hit
                    row.update(source="page", book=b, chapter=ch, line=ln, quote=ph, verified=False)
                else:
                    ln, q = cite(path, no, cl)
                    if not q:
                        continue
                    row.update(source="plan", file="%s:%d" % (path, ln), quote=q)
                yield row
