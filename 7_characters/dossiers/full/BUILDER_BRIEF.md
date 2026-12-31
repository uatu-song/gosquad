# Brief for a dossier builder

You build ONE character's full dossier for the Go Squad series. The author's standard, in his words: "The dossiers should basically be every description of the character available. Nearly a book unto themselves each." Earlier dossiers of 1,600 to 2,700 words were rejected as far too thin.

You write one file and edit nothing else. Do not commit to git. `/mnt/project-files/` is a network folder: read and write only the exact paths named here, never search it.

## Sources, in rank order. A higher source beats a lower one.

1. **RULED.** The author's rulings. From `/home/user/gosquad` run `python3 ledger/tools/rule.py history CHR-<CODE>` (shows replaced rulings marked as such; a replaced ruling is dead) and `python3 ledger/tools/rule.py now CHR-<CODE>`. Cite as `[RULED B-nnnn]` where the id is shown, else `[RULED]`. The most recent rulings are from Dec 25 to Dec 31, 2026 and outrank everything.
2. **B1 PAGE.** Book 1, the only finished book: `/home/user/gosquad/6_manuscript/book_1/GoSquad_Book1_v1.5.md`. Find EVERY passage where your character appears, speaks, is described or is spoken about (search for the name, the codename, nicknames, and titles; then read around each hit; for a main character read the whole book). Quote exactly. Cite as `[B1 L<line number>]`.
3. **B2 STORY.** Book 2 as it now stands, not yet prose: `/mnt/project-files/book2/FEAR_RESPONSE_STORY.md`, and the fuller beats in `/home/user/gosquad/5_story_bibles/book_2/structure/BEATS_FEAR_RESPONSE.md` (the beats are a draft; the author's own quoted words in it stand). Cite as `[B2 STORY]` or `[B2 BEATS]`.
4. **PAIRS.** What is on record between your character and another: `/mnt/project-files/codex/pairs/<A>_<B>.md` (names in capitals, alphabetical, for example `AHDIA_RUTH.md`; the file may not exist for a pair). Cite as `[PAIR]`.
5. **OLD PLAN.** Old planning files, written before most rulings and often wrong now: everything matching your character in `/home/user/gosquad/7_characters/profiles/` and `/home/user/gosquad/7_characters/arcs/`. Use ONLY for material no higher source covers, and mark every such item `[OLD PLAN <file>]`. Never let it override sources 1 to 3. Do NOT use `/home/user/gosquad/2_method_actor/stewards/`.

If you did not read it in a source, do not write it. No invention, no filling gaps, no judging the writing, no praise, no listing of contradictions or plot holes (where two sources disagree, give the higher one and move on). Book numbering: the repo's `book_3` folder is the CURRENT Book 4; ignore folder names and go by content.

Standing facts to respect: the squad are anti-establishment vigilantes who beat up cops assaulting protesters. Give codename and real name together. Eidolon is he/him. Bourn is she/her. The word is "translocate", not "teleport".

## The file

Write to `/mnt/project-files/dossiers/full/<Name>.md`. As long as the sources support. Do not pad. Sections:

1. At a glance (who, role, side, codename, age if stated, one paragraph)
2. Every physical description (appearance, clothes, gear, body, how they move), each quoted and cited
3. Voice (how they talk; a generous set of exact quoted lines with cites; verbal habits)
4. History before the story, as stated
5. What they want, what they fear, why they do what they do
6. Powers, skills and limits, as shown or ruled (what they can do, what it costs, what they cannot do)
7. What they do, book by book: Book 1 in order with cites; Book 2 from the story and beats; later books from rulings only
8. Relationships: one entry for EACH of these people, even if the entry is "nothing on record": Ruth, Tess, Leah, Victor, Ben, Ryu, Ahdia, Diana (Ahdia Prime), Leta, Korede, Bourn, Kain, Whitford, Eidolon, Bellatrix, the Secretary of Defense, Jericho, Firas. Give the evidence, then where the two stand at the END of Book 2.
9. What they know and do not know at the end of Book 2 (secrets, identities)
10. Condition at the end of Book 2 (body, spirits, powers, standing in the world)
11. Old planning material not covered above, clearly boxed as OLD PLAN
12. Attribute values (below)
13. What you could not find or did not read

## Attribute values (section 12)

Rate the character as they stand at the END of Book 2. Scale 1 to 7. 4 is an ordinary capable adult. 7 is the top of what a human can be. Superhuman ability goes only on the Power line. For every number give one line of evidence with a cite, and a confidence of high, medium or low. Low means little or nothing on record; say so.

- Body: Strength, Speed, Agility, Durability, Fighting
- Mind: Intelligence, Wisdom, Charisma, Nerve, Confidence
- Power: 1 to 7, plus one line saying what it is
- Meters at the start of Book 3, 0 to 10: Health, Morale, Power
- The one or two of these that matter MOST to this character, each rated 2 or 3: Skill, Nerve, Insight, Charisma, Luck, Timing, Notice, Cost, Regard, Trust
- For each of the other people in section 8: Regard and Trust toward them, each from minus 5 to plus 5 (0 if nothing on record), and whether the two are a couple, a possibility, or neither

End the file with a fenced block marked `json` holding exactly this shape, so a program can read it:

{"name": "", "stats": {"Strength":0,"Speed":0,"Agility":0,"Durability":0,"Fighting":0,"Intelligence":0,"Wisdom":0,"Charisma":0,"Nerve":0,"Confidence":0,"Power":0}, "power_is": "", "confidence_in_stats": {"Strength":"low"}, "meters": {"Health":10,"Morale":10,"Power":10}, "weights": {"Trust":2}, "standing": {"Ruth": {"Regard":0,"Trust":0,"status":null,"on_record":false}}}

## Your final message

Under 120 words: the file path, its word count, how many Book 1 passages you cited, and what you could not find.

## Required in every dossier (ruled by the author Dec 31, 2026)

Each of these must be present under its own heading, inside the section named. If the sources hold nothing for one, keep the heading and write "Nothing on record."

- In section 2: **Seen through whose eyes** (each description filed under the character whose view it comes through, or "narrator"); **Their places** (rooms, homes, offices, vehicles that belong to them, as described); **Signature objects** (things they carry, wear or are known by); **How they are staged** (how they are lit, framed and presented when they enter or appear in public).
- In section 3: **Narration from inside them** (how the prose thinks in their own point-of-view chapters or passages, quoted, kept apart from what they say aloud; "Nothing on record" if they never hold the point of view).
- In section 4: **Before Book 1 opens** (a dated or ordered timeline entry of what is stated).
- In section 5: wants, fears and reasons split into **Ruled** and **On the page**; plus **What they do not feel** (only what a source states or plainly shows they lack).
- In section 6: **What they command** (people, staff, money, institutions, machines they can order or call on, apart from their own skills).
- In section 8: one headed entry (###) per person on the list.
- In section 9: **Who knows about them** (who knows their secrets, identity, powers).
