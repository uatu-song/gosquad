"""Motif candidates: phrases and images that come back across chapters, counted on the page.

CANDIDATES ONLY. Only Joe confirms a motif; a confirmed one goes in ledger/config.json -> motifs and is then
exempt from the repetition passes. Nothing here changes config.json. `note` is a reader's note on what the
repetition appears to do (the function test), not a ruling.

Rebuilt on each run from ledger/PAGE_INDEX.jsonl (every prose line of Book 1 v1.2 and the Book 2 draft).
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codify as C

CAND = [
    ("no better place than here / no better time than now", r"no better (place|time)", "The team's call and answer."),
    ("the cold in her chest", r"reached for the cold|cold in her chest|behind her sternum|cold spot|the cold poured", "How the Seed is felt from inside."),
    ("in frozen time", r"frozen time", "Already listed in config.json as awaiting the author."),
    ("the Seed's light going red", r"went red|light[^.]{0,40}\bred\b", "The Seed's light changing colour."),
    ("since the warehouse", r"since the warehouse", "The night everything is dated from."),
    ("four years", r"four years", "How long the team has run on a belief."),
    ("eighteen months", r"eighteen months|18 months", "Her clock."),
    ("Carl Tucker Tonight", r"carl tucker tonight", "The broadcast frame."),
    ("nosebleed", r"came away red|nosebleed|bleeding from the nose|blood ran[^.]{0,30}nostril", "The visible cost of the power."),
    ("Tess's middle finger", r"middle finger", "Her trigger."),
    ("she filed that under", r"filed (that|it|this|him|her) under", "Ahdia's way of putting things away."),
    ("the list of things", r"list of things", "A running list."),
    ("cost more than", r"cost more than", "Ahdia pricing what is in front of her."),
    ("do it again", r"do it again", "The training refrain."),
    ("good enough", r"good enough", "Also the cover tagline."),
    ("But, and / Both and", r"\bbut[,.]? and\b|both/and|both and", "Victor's lesson."),
    ("the television", r"\btv\b|television", "Ahdia in front of a screen."),
    ("shaking hands", r"hands? (were|was) shaking|hands shook|the shake was visible", "The body giving her away."),
    ("I'm fine", r"\bi(’m|'m| am) fine\b", "The standard denial."),
    ("we go", r"\bwe go\b|when nobody else will", "The creed."),
    ("the Hyper Seed", r"hyper seed", "Already listed in config.json as awaiting the author."),
    ("the Tamois Heart", r"heart of tamois|tamois heart|\bthe heart\b", "Already listed in config.json as awaiting the author."),
    ("the Go Squad", r"go squad", "Already listed in config.json as awaiting the author."),
]


def main():
    pages = [json.loads(l) for l in open(C._path("PAGE_INDEX"), encoding="utf-8") if l.strip()]
    pages = [r for r in pages if "book" in r]
    out = [{"_schema": {"row": "{id, motif, pattern, count_book_1, count_book_2, chapters, places, note, status}",
                        "rules": "Candidates only. Only Joe confirms a motif; confirmed motifs are registered in ledger/config.json. Counts are live from the page index."}}]
    for i, (name, pat, note) in enumerate(CAND, 1):
        hits = [r for r in pages if re.search(pat, r["quote"], re.I)]
        b1 = [r for r in hits if r["book"] == 1]
        b2 = [r for r in hits if r["book"] == 2]
        out.append({"id": "MO-%03d" % i, "motif": name, "pattern": pat, "count_book_1": len(b1), "count_book_2": len(b2),
                    "chapters": len({(r["book"], str(r["chapter"])) for r in hits}),
                    "places": ["B%d %s:%s" % (r["book"], r["chapter"], r["line"]) for r in hits],
                    "first": hits[0]["quote"][:200] if hits else None, "note": note, "status": "candidate", "source": "page" if b1 else "draft"})
        print("  %-52s Book 1 %3d · Book 2 draft %3d · %2d chapters" % (name, len(b1), len(b2), out[-1]["chapters"]))
    with open(os.path.join(os.path.dirname(C._path("PAGE_INDEX")), "MOTIF_CANDIDATES.jsonl"), "w", encoding="utf-8") as f:
        for r in out:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("MOTIF_CANDIDATES: %d candidates" % (len(out) - 1))


if __name__ == "__main__":
    main()
