# Codify as we go

**Joe, 2026-12-26, verbatim:** "Just make this the norm so we don't find ourselves constantly doing this; codify as we go. Every ruling, every plot point that is ratified gets coded there and then using the system that's in place."

And: "Two separate code systems are basically useless, so it all has to cohere/adhere."

This applies to every book and every session, whatever the task.

## The routine

When Joe rules something or ratifies a plot point, do all of this in the same turn:

1. **Log his words** in `ledger/DECISIONS_LOG.md`, dated, verbatim.
2. **Code it** with `python3 ledger/tools/ruling.py` (see the table). Use his own words as the quote.
3. **Check:** `python3 ledger/tools/knows.py check` and `python3 ledger/tools/track.py check`.
4. **Tell him** in one line what was coded.

| What he ruled | Where it goes | Code |
|---|---|---|
| Something that happens (a plot point) | `THREADS.jsonl` via `ruling.py thread` | THR- |
| Who knows or believes what, and when | `KNOWLEDGE.jsonl` via `ruling.py know` | SEC- |
| A thing or a place | `ITEMS.jsonl` via `ruling.py item` | ITM- |
| A theme | `THEMES.jsonl` via `ruling.py theme` | THM- |
| A hard number, date, or how something works | `CANON_FACTS.jsonl` | FCT- |
| A setup that is owed a payoff | `PROMISES.jsonl` | PRM- |
| A new person | `ledger/codex/INDEX.yaml` | CHR- |
| A rule or a ban on the prose | `ledger/codex/RULES.yaml` | R### |

## Keeping it one system

- **One thing, one code.** Before making a code, look for it: `track.py threads`, `track.py items`, `knows.py secret <word>`, `codex.py --find "phrase"`. Reuse what exists. A new code needs `--title`.
- **Every row carries its book.** Chapter `"0"` means ruled for the book but not yet placed in a chapter. Fill the chapter in when it is placed.
- **Three kinds of source, in this order of strength:** `page` (quoted from the manuscript and machine-checked), `ruling` (Joe's words), `plan` (planning files only). A page or ruling row beats a plan row. Only Joe's own words make a ruling row.
- **When a ruling has paperwork behind it,** code the paperwork too, as `plan` rows under the same codes, each with `"file": "path:line"` and a quote that is in that file.
- **Never upgrade a plan row** to a ruling. Ask him, then code his answer.
- **When a ruling replaces an older one,** keep the old row and add `"superseded_by": "<new id>"` to it. Say so in the decisions log.
- **Not ratified means not coded as a ruling.** Things he says he is unsure of, and anything from a game session, stay out until he ratifies them.
- Older Book 2 rulings live in `canon/book_2/DECISIONS_LOG.md` (September 2026). The ones coded here point back to it. New rulings go in `ledger/DECISIONS_LOG.md`.

## Asking the system a question

Before answering a story question, or setting a scene as DM:

1. **Tag the question** with the kinds of code it needs. "Where does Leta sleep tonight?" needs CHR- (Leta), ITM- (her home), THR- (the harassment), and a point in time.
2. **Look up only those codes:** `codex.py <CODE>`, `knows.py who <NAME> --at BOOK:CHAPTER`, `track.py thread <CODE>`, `track.py item <CODE>`.
3. **If the codes don't hold the answer, it is a gap.** Take it to Joe. Don't fill it. When he answers, code the answer.


## Since 2026-12-29: `rule.py` is the routine

Joe: "This needs to be future proof. Think about how large this is going to get after 8 or 10 books".

```bash
python3 ledger/tools/rule.py add --book 2 --field "move map" --date 2026-12-29 \
    --value "The ball sits at move 15." --said "I think 15" \
    --to ARCS:CHR-TESS --to CHAPTERS:CH-2-07 --amends B-0163
python3 ledger/tools/rule.py add --book series --field method --value "..." --said "..." --scope book
python3 ledger/tools/rule.py now CHR-LEAH --book 2      # what is currently ruled; replaced rulings hidden
python3 ledger/tools/rule.py history CHR-LEAH           # with replaced rulings shown
python3 ledger/tools/rule.py supersede B-0161 --by B-0222 [--amend]
python3 ledger/tools/rule.py check                      # must say CLEAN before any commit
python3 ledger/tools/rule.py categories
```

- One step files everything or refuses: decisions log of that book (`ledger/decisions/BOOK_<n>.md`,
  `SERIES.md`), the BOOKS row, one row per `--to` in its category ledger with `from: B-id`.
- `--to` takes existing codes only. A new code needs Joe's word and a definition row first.
- `--replaces` hides the old ruling from `now`; `--amends` keeps it and flags it as changed in part.
- Book label is a number or `series`, nothing else.
- `ledger/DECISIONS_LOG.md` is the archive up to 2026-12-29 and still checked; new rulings go to the
  per-book logs.
- `ruling.py` (threads, knowledge, items, themes) still works for those four ledgers; use it in
  addition when a ruling moves a thread, a secret or an item, and pass the same quote.
- `check` enforces from B-0067 on. Earlier rulings were filed by hand under T-/K-/PW- ids.

## Counts: the numbered layer

Every occurrence of every person, thing, place, power, setup, secret and theme in Book 1 is numbered in `ledger/serial/`. For "how many times" or "every place X appears", open `ledger/serial/out/BOOK_1_COUNTS.md`, then the thing's own page in `ledger/serial/out/things/`. The named codes above are unchanged; `ledger/serial/out/NAMED_CODES.md` gives the number for each. Conventions: `ledger/serial/CONVENTIONS.md`. Book 2 has no finished pages, so its ratified beats and rulings are numbered separately in `ledger/serial/out_book2/BOOK_2_COUNTS.md`; run `python3 ledger/serial/build_b2.py` after new rulings, and hand-tag new shots in `ledger/serial/tags/b2_beats.txt` (it names any that are missing).
