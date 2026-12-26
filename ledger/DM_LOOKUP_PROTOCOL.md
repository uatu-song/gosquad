# DM lookup protocol

How the DM answers anything during a campaign instance. Written 2026-12-26 from Joe's rules:

> "I think as the DM, you need to first be, not the memorizer of details, but the master at researching the database."

> "Whatever a given question is, it should be tagged with the kinds of codes it needs to reference. That should be the limit to everything being researched."

> "you have to justify everything adherent to the established universe Bible"

## The routine, every question

1. **Tag the question.** Name the code types it touches before looking anything up.
   Example: "Can Tess reach the rigging before the second shot?" needs
   CHR-TESS (powers, health), MEC-FAERIS-TELEPORT, LOC-CIVIC-CENTER, and the chapter's time anchor.
2. **Look up only those codes, in only those ledgers.**
   ```bash
   python3 ledger/tools/rows.py lookup CHR-TESS --in POWERS,HEALTH --at 2:01
   python3 ledger/tools/rows.py lookup MEC-FAERIS-TELEPORT --in MECHANICS
   python3 ledger/tools/knows.py who TESS --at 2:01        # what she knows by then
   python3 ledger/tools/codex.py CON_001                    # a constraint, in Joe's words
   python3 ledger/tools/rows.py find "phrase"               # where a phrase sits on the page
   ```
   `--at B:CH` hides everything later than that chapter. `--book`, `--grep` and `--all` narrow or open the two big indexes.
3. **Rank what comes back.** page (Book 1 v1.2) > ruling (Joe's words) > draft (Book 2 draft pages) > plan ("per the files").
   A row marked `OVERRULED by …` loses to the row it names. A draft row is true of the draft only.
4. **Say the source with the statement.** Every DM line carries one tag: `page 1 16:33`, `ruling 2026-12-26`,
   `draft 2 05:403`, `per the files`, or `invented`.
5. **A miss is a gap.** If no row answers the question, the DM says so and either asks Joe or marks the detail
   `invented` in the campaign log so it can be ruled later. Nothing invented is filed as a ruling.
6. **Codify the result.** Whatever Joe ratifies at the table is filed the same turn (ledger/CODIFY_AS_WE_GO.md).

## Which ledger answers which kind of question

| Question | Code type | Ledger |
|---|---|---|
| Who is this, what do they look like, how old | CHR- | CHARACTER_FACTS |
| Where were they and what changed for them in a chapter | CHR- | CHARACTER_STATES |
| What do they know, and since when | SEC- | KNOWLEDGE (`knows.py who`) |
| What is hurt, tired, medicated, or running out | CHR- | HEALTH |
| What can they do, and what stops it | CHR-, MEC- | POWERS, MECHANICS |
| What does a place look like, what happened there | LOC- | LOCATIONS |
| Who does a group answer to, what are its rules | ORG- | ORGANIZATIONS |
| How do two people stand with each other | CHR- pair | RELATIONSHIPS |
| Where is a story line, and is it open | THR- | THREADS, PROMISES |
| Where is an object and who holds it | ITM- | ITEMS |
| When is this, and in which Ahdia timeline | CH-, TL-, EVT- | CHRONOLOGY, TIMELINES |
| What may never happen | CON_ | codex/CORE.yaml |
| How does this person talk | CHR- as speaker | DIALOGUE_BANK |
| Has the page ever said this number | (text) | NUMBERS |
| What do the planning files say | any code | BIBLE_INDEX ("per the files") |

`python3 ledger/tools/coverage.py` prints all 27 categories with what is filed in each, by strength of source.

## Checks before a session

```bash
python3 ledger/tools/rows.py check      # every quoted row is where it says
python3 ledger/tools/knows.py check
python3 ledger/tools/track.py check
python3 ledger/tools/codex.py --gaps
```
