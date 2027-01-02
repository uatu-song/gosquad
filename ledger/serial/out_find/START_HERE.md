# Look here first

Joe, Jan 1: "Anytime you have to look something up, make it a rule that you check the codex first. And if it's not there, then you look at raw text or source material." (B-1028)

Rulings are in through B-1068.

1. Search FIND.md for your word: `grep -i "teleport" /mnt/project-files/codex/FIND.md`. It lists every thing, the other words for it, and its pages.
2. Nothing there? Search all the pages: `grep -ril "your word" /mnt/project-files/codex/book*`
3. Still nothing? Then read the source, and tell "Build the Go Squad codex" the word you searched for, so it's added.

| You want | Look in |
|---|---|
| What Joe ruled | book1/RULINGS_B1.md (writing style too), book2/BOOK_2_BEATS_AND_RULINGS.tsv, book3/BOOK_3_RULINGS.tsv |
| How Joe wants it written | search FIND.md for "writing style" (two entries, dialogue and narration); Book 1's are in book1/RULINGS_B1.md |
| Setups and payoffs | book1/SETUPS_AND_PAYOFFS.md, book2/SETUPS_AND_PAYOFFS_B2.md, book3/SETUPS_AND_PAYOFFS_B3.md (what's in and what isn't) |
| Book 3's moves, sentence by sentence, with who knows each one | book3/run/RUN.md |
| Who knows which secret when Book 3 ends | book3/WHO_KNOWS_AT_THE_END.md |
| Kain's election | book3/ELECTION_RUN_UP.md |
| What's between two people | pairs/PAIRS.md |
| When something happens | timeline/ |
| Limits on clones, translocating and Ahdia's time powers | /mnt/project-files/book3/notes/POWER_LIMITS_WORKING.md |

Book 1 is coded from its pages. Books 2 to 7 have no finished pages, so they're coded from Joe's rulings and the moves.
