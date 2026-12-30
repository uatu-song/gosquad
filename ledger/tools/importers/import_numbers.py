#!/usr/bin/env python3
"""Every sentence on the pages that states a number, into ledger/NUMBERS.jsonl.

    python3 ledger/tools/importers/import_numbers.py

This is the exhaustive base under CANON_FACTS.jsonl (category 6, hard facts). CANON_FACTS holds the
facts someone named and filed by hand; NUMBERS holds every number the prose asserts, found by rule:
a digit or a number word next to a unit (years, minutes, percent, feet, dollars, people, ...), an age,
a clock time, an ordinal count. One row per sentence. Each row carries book, chapter, line and the
sentence itself, so `rows.py check` proves it, plus the codes the sentence names (tagger).

A row says only "the page states this number here". It does not say the number is consistent with
any other. Rebuilt from scratch on every run; nothing is hand-edited here.
"""
import io
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import rows as R  # noqa: E402
import tagger  # noqa: E402

OUT = os.path.join(R.LEDGER, "NUMBERS.jsonl")
WORDS = ("zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|"
         "twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|dozen|half|couple|several")
NUM = r"(?:\d[\d,.:]*|(?:%s)(?:[- ](?:%s))*)" % (WORDS, WORDS)
UNITS = {
    "duration": r"seconds?|minutes?|hours?|days?|nights?|weeks?|months?|years?|decades?|centur(?:y|ies)|millennia|summers?|winters?",
    "distance": r"feet|foot|inch(?:es)?|yards?|miles?|meters?|metres?|kilometers?|blocks?|floors?|stor(?:y|ies|eys?)|stories|paces|steps",
    "share": r"percent|%|points?|degrees?",
    "money": r"dollars?|bucks|grand|cents?",
    "count-people": r"people|men|women|kids|children|officers?|cops|guards?|agents?|soldiers?|protesters?|civilians?|bodies|members?|students?|"
                    r"clones?|dictators?|victims?|dead|injured|deaths?|of us|of them",
    "count-things": r"times|rounds?|shots?|bullets?|doses?|vials?|drones?|tanks?|cars?|trucks?|vehicles?|calls?|messages?|sites?|cities|"
                    r"riots?|chapters?|pounds?|tons?|kilos?|volts?|watts?|accounts?|screens?|monitors?|cameras?|rooms?|doors?",
}
RX = {k: re.compile(r"(?<![\w-])(%s)[- ]+(?:(?:and a half|more|or so|full|straight|long|whole|solid|short|different|new|other|additional|extra|"
                    r"odd|plus|hundred|thousand|million|billion)[- ]+){0,2}(%s)\b" % (NUM, u), re.I) for k, u in UNITS.items()}
AGE = re.compile(r"(?<![\w-])(%s)[- ]years?[- ]old\b|\b(?:aged?|turn(?:s|ed|ing)?)\s+(%s)\b|\bin (?:his|her|their) (?:early |mid-?|late )?(%s)s\b|"
                 r"\b(?:early|mid|late)[- ](twenties|thirties|forties|fifties|sixties|seventies)\b" % (NUM, NUM, r"twent|thirt|fort|fift|sixt|sevent|eight"), re.I)
CLOCK = re.compile(r"\b(\d{1,2}:\d{2}(?::\d{2})?\s?(?:[AaPp]\.?[Mm]\.?)?|\d{1,2}\s?(?:[AaPp]\.?[Mm]\.?)\b|(?:%s) (?:in the morning|o'clock|at night|in the afternoon)|midnight|noon)" % WORDS, re.I)
MONEY = re.compile(r"\$\s?\d[\d,.]*(?:\s?(?:million|billion|thousand|k|grand))?", re.I)
ORD = re.compile(r"\b(first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|\d+(?:st|nd|rd|th))\s+(time|day|night|week|month|year|floor|"
                 r"dose|shot|attempt|engagement|timeline|iteration|utopia|visit|trip|treatment)\b", re.I)
DATE = re.compile(r"\b(January|February|March|April|June|July|August|September|October|November|December)(?:\s+\d{1,2}(?:st|nd|rd|th)?)?\b|"
                  r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b|\bMonth \d+\b")
SENT = re.compile(r"[^.!?]*[.!?]+[\"'”’)*_]*|[^.!?]+$")
VAGUE = re.compile(r"^(a|one|couple|several|half)$", re.I)


def find(sentence):
    out = []
    for kind, rx in RX.items():
        for m in rx.finditer(sentence):
            if kind in ("count-things", "count-people") and VAGUE.match(m.group(1)) and m.group(1).lower() == "one":
                continue
            out.append((kind, m.group(0)))
    for kind, rx in (("age", AGE), ("clock", CLOCK), ("money", MONEY), ("ordinal", ORD), ("date", DATE)):
        for m in rx.finditer(sentence):
            out.append((kind, m.group(0)))
    seen, keep = set(), []
    for k, v in out:
        if (k, v.lower()) not in seen:
            seen.add((k, v.lower()))
            keep.append((k, v.strip()))
    return keep


def build():
    rows = [{"_schema": {"row": "{id, book, chapter, line, quote, numbers: [{kind, text}], kinds, codes, source}",
                         "rules": "One row per sentence that states a number. Found by rule, proved by rows.py check. Says the page states it; "
                                  "does not say it agrees with any other row. Named, hand-filed facts live in CANON_FACTS.jsonl.",
                         "query": "rows.py lookup CHR-RUTH --cat age | --cat duration | --grep percent"}}]
    n = 0
    stats = {}
    for book, ch, path in R.prose_books():
        src = "page" if int(book) == 1 else "draft"
        for i, line in enumerate(R.lines_of(path) or [], 1):
            text = line.strip()
            if not text or text.startswith("#"):
                continue
            for m in SENT.finditer(text):
                s = m.group(0).strip()
                if len(s) < 8:
                    continue
                hits = find(s)
                if not hits:
                    continue
                n += 1
                kinds = sorted({k for k, _ in hits})
                for k in kinds:
                    stats[(int(book), k)] = stats.get((int(book), k), 0) + 1
                rows.append({"id": "N-%05d" % n, "book": int(book), "chapter": str(ch), "line": i, "quote": s,
                             "numbers": [{"kind": k, "text": v} for k, v in hits], "cats": kinds, "codes": tagger.tags(s), "source": src})
    with io.open(OUT, "w", encoding="utf-8") as fh:
        fh.write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
    print("NUMBERS.jsonl  %d rows" % n)
    for b in (1, 2):
        print("  Book %d: " % b + " · ".join("%s %d" % (k, v) for (bb, k), v in sorted(stats.items()) if bb == b))


if __name__ == "__main__":
    build()
