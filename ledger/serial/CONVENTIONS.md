# Go Squad codex: code conventions

Joe's rule (2026-12-29): "Character. Book. Chapter. Concept. Serial number." Numbered by
appearance, 1 is Firas, 2 is Ruth. Dewey style: real classes, real subcategories. Every
occurrence is coded, so a count is a lookup.

**Shape:** `SHELF-ITEM . BOOK . CHAPTER . CONCEPT . SERIAL`

`100-1.1.07.310.004` = person 1 (Firas), Book 1, chapter 7, uses an ability, 4th time in Book 1.

- **Shelf** is the kind of thing (table below). **Item** is its number on that shelf, by first appearance.
- **Serial** runs through one book, per thing and concept. Editing one book never renumbers another.
  The last serial in a book is the count for that book.
- One passage can carry several codes. A passage about two things is one row under each of them.
- The unit is the paragraph: one row per thing, concept and paragraph.

## Shelves (what it is)

| Shelf | Holds |
|---|---|
| 100 | People, one number each, named or not (thugs, bystanders, voices) |
| 180 | Enemy classes, the police and TRIOMF: everything that belongs to each, counted together |
| 190 | Groups with no countable members (crowds, squads of police) |
| 195 | Beings that are not people |
| 210 | Tech: FAERIS and its parts |
| 220 | Tech: suits and powered gear |
| 230 | Tech: medical |
| 240 | Tech: vehicles |
| 250 | Tech: surveillance and communications |
| 260 | Tech: other devices |
| 311 | Props, weapons: firearms and launchers |
| 312 | Props, weapons: blades |
| 313 | Props, weapons: blunt and improvised |
| 314 | Props, weapons: grenades and smoke |
| 320 | Props: artifacts |
| 330 | Props: phones, drives, documents |
| 340 | Props: clothing and worn items |
| 350 | Props: personal and household |
| 360 | Props: restraints and fixtures |
| 410 | Places: city and public |
| 420 | Places: homes |
| 430 | Places: the Academy |
| 440 | Places: CADENS sites |
| 450 | Places: Kain's sites |
| 460 | Places: outside Caledonia |
| 470 | Places: not physical |
| 510 | Organizations: squad and community |
| 520 | Organizations: police, military, government |
| 530 | Organizations: business, politics, crime |
| 540 | Organizations: media |
| 550 | Organizations: schools and research |
| 610 | Abilities: powers |
| 620 | Abilities: trained skills |
| 630 | Abilities: parkour and freerunning moves |
| 640 | Abilities: hand-to-hand moves |
| 710 | Story: setups and payoffs |
| 720 | Story: secrets |
| 730 | Story: lore and world history |
| 740 | Story: real-world references (films, games, brands, songs, people) |
| 750 | Story: small callbacks and returning lines |
| 810 | Themes |
| 820 | Craft: humor |
| 830 | Craft: literary devices |
| 840 | Craft: point of view |
| 850 | Craft: action scenes |
| 860 | Craft: how Joe wants it written |
| 910 | Time: the story clock |
| 920 | Time: events, in story order |
| 930 | Chess: the pieces of each book's game |

## Concepts (what is happening)

| Concept | Means |
|---|---|
| 100 | On the page (one row per unbroken stretch) |
| 110 | Named (every paragraph that uses the name; found by machine) |
| 120 | Counts toward this class (one per paragraph where any member is coded; found by machine) |
| 200 | Fact or trait |
| 210 | Physical description |
| 220 | Wears or carries |
| 230 | Body and health |
| 240 | State of mind |
| 300 | Uses an ability |
| 310 | Limit, cost or rule of an ability |
| 320 | Does a parkour or freerunning move |
| 330 | Does a hand-to-hand move |
| 400 | Speaks (one row per speaker per paragraph) |
| 500 | Relationship |
| 600 | Acts, or something happens to it |
| 610 | Used, handled or shown (things and places) |
| 620 | Learns or knows |
| 630 | Setup planted |
| 635 | Setup returns (a reminder between plant and payoff) |
| 640 | Pays off |
| 650 | Occurs (jokes, devices, moves, scenes: one row each time) |
| 660 | An event is told aloud, read or written about (people = who hears it) |
| 670 | An event is remembered or narrated, and nobody on the page is told |
| 680 | An event is played back as footage (people = who watches) |
| 700 | Time placement |
| 800 | Theme |
| 850 | Holds the point of view (one row per unbroken stretch) |
| 860 | Makes a joke |
| 870 | Makes a pop culture reference |
| 880 | Holds a chess piece, or is the piece held |

## Story time (added 2026-12-30: "A timeline code for every event")

Page order is already in the code (book, chapter). Story time says when a thing happens. Every event has one, and every page row, shot and beat carries the one its line belongs to.

**Shape:** `T5.1510.030` = timeline 5, day slot 1510, place 030 within that day.

- **T** is which of Ahdia's timelines. T5 is ours, the one the pages show. T1 to T4 are the earlier ones. T0 is a ruling that holds in all of them. The same slot is the same moment in every timeline: `T1.2010.100` and `T5.2010.100` are both the shot that kills Geneva.
- **Day slot** (4 digits) and **place** (3 digits) are an order, not a date or a clock. A slot runs until dawn. Below 1000 is before Book 1; 1000 to 1999 is Book 1; 2000 to 2999 is the period of Books 2 and 3, which cover the same months; 3000 on is Book 4 and after.
- **To add an event later**, use a gap (slots and places are spaced by tens) or add a digit: `.035`, then `.0355`. Codes sort as text. Nothing already placed moves. (One exception, 2027-01-01: the end of Book 3 went from `T5.2900.030` to `T5.2990.010`, because Book 3's moves run from `T5.2900` on.)
- `T5.1510.040~1510.240` means somewhere between those two points.
- **How it was placed** is on every event: *stated* (a page fixes it), *before/after only* (the page gives only the order), *somewhere between*, or *ruled*. Nothing has an invented date. Where pages disagree, both lines are given.
- An event is a thing like any other: shelf 920, permanent number, one page in `things/`. Concept 650 is where it is shown, 660 where someone tells it, 670 where it is remembered, 680 where footage of it plays.
- An occurrence row's `story time` is the time of the scene its line is in. A flashback line takes the flashback's time, not the time of the chapter around it. `tells of` lists other events that line speaks of, with their times.
- Something done in secret inside a scene is its own event (the eighth dose, 24:141), so that being in the room does not count as knowing it.
- An event a rewind undoes keeps its place and says so. Only the people who keep the memory are listed.
- A ruling is not an event, so its story time is blank unless it says when something happens (`timeline/ruled.txt`).

**Files:** `timeline/b1.txt`, `b2.txt`, `ruled.txt` are the source, by hand. `out_timeline/STORY_ORDER.md` is every event in order. `when.py` answers the knowledge questions:

- `when.py who RUTH --at 1:21:7`: what Ruth has seen, been told, cannot know yet, and what has happened with no page showing that she learned it.
- `when.py event eighth dose`: when it happens, who was there, who was told and when.
- `when.py order T5.1500 T5.1520`: a stretch in order.

*Seen* and *told* say the person was there and conscious, or heard it. They do not say the person believed it or understood it. "No page shows it" is not proof of ignorance. The older `KNOWLEDGE.jsonl` rows (learns, suspects, believes wrongly) are printed below, sorted by the same story time.

When Book 1 lines move, `shift.py` moves the line numbers in `timeline/b1.txt` with the others. The build stops if a page line or a beat has no scene or two, or if a quoted word is no longer on its line.

## Humor, devices, point of view, action (added 2026-12-30, on Joe's list)

- **Humor (820).** Each joke is one row with its exact words, and every joke is in "All jokes" (820-1). A joke can be more than one type, so the types add up to more than the total. The teller gets concept 860. When the narration is the one joking, the teller is "The narration, as a joke teller".
- **Literary devices (830).** One row each time, with the exact words. "Forty-seven" is found by machine. Sentence rhythm, fragments, sentence length and ordinary description are not counted. Real people, brands and films are on shelf 740 as before.
- **Point of view (840).** Every paragraph of prose belongs to exactly one stretch, and the build fails if one is missing. The person gets concept 850, one row per unbroken stretch. "Narrator outside any one person" is used where the page is in nobody's head, or passes between people too fast to split. This follows the page paragraph by paragraph, so it shows short switches that `codex/CHAPTER_INDEX.yaml` (one or two names per chapter) does not.
- **Action scenes (850).** One number per scene, plus a row under its kind. A scene that runs over a break or a chapter end is one scene with two stretches. Action played back on a screen is listed and not counted as new. Who is in it comes from the rows inside its lines.
- **Parkour and freerunning moves (630) and hand-to-hand moves (640).** One row per move, plus one in the shelf's "All moves". A sentence with three moves gives three rows. A fight told in summary ("disabling anyone he could get to") gives one.
- **Krav Maga (620).** Only the place that names it. No page says a given move is Krav Maga. Four moves that look like it (close defense against a gun) are under "Reads as Krav Maga", which is Claude's reading.
- **Enemy classes, police and TRIOMF (180).** The members of each are listed in `classes.txt`. One row for each paragraph where any member is coded, so a paragraph with six guards counts once. "Named" is the paragraphs that use the class's own words. A class can sit inside another: the Tanks are inside the police. "Regular police officers" are individual officers and groups; "THE POLICE, everything" adds Whitford, the department, SWAT, the dogs, the helicopter, their gear and the Tanks. "TRIOMF, everything" is TRIOMF plus the people, places and gear Kain runs, which is Claude's grouping; the TRIOMF entry on shelf 530 is the company itself.
- "Brute" is never used in Book 1. Since 2027-01-01 it is a new make of Joe's in Book 3 (`brutes`, B-1021 to B-1024): Kain's own oversized clones, no Heart piece. The Book 1 officers are the Tanks (180-10), and each entry's name points to the other, so looking up "Brute" finds both. When Joe uses a word the pages don't, put it in the name of the thing it means.
- Which type a joke is, what counts as a device, and where a scene starts and stops are readings. The words and the line are checked by machine.

Method: one full read of all 31 files for these, a second pass over the lines with nothing tagged, pattern sweeps (similes, questions in narration, about 45 action verbs, police words), then a check of about 55 story threads, organizations and powers in both directions (lines that mention it and were not coded; lines coded that don't support it), then random pages read against their codes.

Files: `tags/craft/` (Book 1), `tags/craft_b2/` (Book 2 shots), `register_craft.txt`, `classes.txt`, `craft.py`. To add a new kind of thing, add a shelf row above, a line in the register and the tags, and rebuild.

### Second pass on Book 1 (2026-12-30)

A blind check of chapters 2, 5, 22 and 30 found devices, jokes, places and time cues that had no code. All 31 files were then read again from the first line for devices, with jokes, places, powers and time cues rechecked in every chapter. After that: a second read of every paragraph of 14 or more words that still had no device, and a sweep of the book for time words, place words and power words. People, props, tech, organizations, themes, point of view, action scenes and moves were NOT reread in this pass; rows were added there only where the check named one. Two careful readers will still differ on what is a device, so a device or joke count is this reading's count, not a fact about the book.

- **Time cues (910).** Every time phrase that dates or measures something in the story gets a row, including passing ones ("tonight", "yesterday", "ten minutes", "four years of masks"). Left out: names and titles (Night Knight, a show called Tonight) and idioms that measure nothing ("for a second").
- **Powers with no explanation on the page.** If the page shows something no ordinary body can do, it is a power row even when nobody explains it. Ruth lifting off the gravel (30:351) is a power, "Ruth's lift off the gravel". Ahdia outside her body, in the hallway of doors (ch 29, and spoken of at 30:425), is a power, "Ahdia outside her body". Both keep their story-thread rows. This says what the page shows, not where the ability comes from.
- **The squad's powers spoken of as a set** have their own number; a row there does not add to any one person's power.
- **Working out of a hold** is its own hand-to-hand move.
- Two devices of the same kind on the same words count once.

### After the second blind check (2026-12-30)

New readers checked chapters 1, 19 and 27. Their unmatched lines were each checked against the page; the real ones were added.

- **Device totals (830) and joke totals (820) are one reader's picks, not exact counts.** Careful readers pick different lines, and another reread would not settle it. Use those shelves to find examples, not to state how many there are.
- **The Heart on the powers shelf (610).** The Heart itself is an artifact (320). What it does is a power, in three kinds: bonding with a body and remaking it; its light leaving people and going back into Kain; its effect on time and things near it. Kain's growth and strength is a separate power, coded wherever his changed body acts or its size is described.
- **More time cues that count:** questions about how long, short intervals between actions ("a moment later", "in seconds"), and "soon", "lately", "recently". Not counted: countdowns ("on three"), greetings ("good evening"), "right now", a pause or look that lasts "for a while" or "a long moment", and sayings ("clock's ticking").

## Books without finished pages (Books 2 to 7)

`python3 build_book.py N` builds Book N; `books.txt` lists the books and the rulings filed under an older book number. A thing has one number in every book. Numbers are permanent (`numbers.tsv`, written by the build, never edited): new things take the next free number and nothing already numbered moves. A P number means the thing first came in through a beat or a ruling, and it keeps it. The one exception is a thing Joe rules to be something else: `moves.txt` gives it a new number on the right shelf, and the old number stays retired with a page pointing to the new one (the dagger, 312-2, is an ornament: B-0367). Books 3 to 7 have rulings only, so their files are called RULINGS and hold no page counts. A ruling for the whole series is numbered once, with Book 2.

There are no finished pages, so nothing in Book 2 is a page count. `build_book.py 2` numbers three other kinds of source, kept apart from pages in the code itself:

- `100-P1.2.b01.600.002`: a ratified shot (b01 = beats for chapter 1; b00 = ratified, chapter not set, which is the tearing). Tagged by hand in `tags/b2_beats.txt`.
- `100-12.2.p03.600.004`: a PROPOSED beat (p03 = filed under chapter 3; p00 = place not set). Joe has not ratified it. Proposed beats are numbered apart from the ratified ones, sit in their own file (`BOOK_2_PROPOSED.tsv`), their own section on each thing's page and their own column in the lookup, and are in no other total. The heading in `BEATS_FEAR_RESPONSE.md` decides: when a section stops saying PROPOSED, its rows move over on the next build. No point of view is coded for them.
- `100-2.2.v00.600.003`: a beat Joe ratified PROVISIONALLY (B-0354: moves 8 to 11 hold the place and are expected to change). Kept apart the same way, in `BOOK_2_PROVISIONAL.tsv` and its own column, so rewriting those moves shifts no ratified number. It does carry a point of view.
- A beat added between two others keeps the letter it has in the beats file (`6a`), sorts after 6, and is cited the same way everywhere.
- A ruling Joe gave as a maybe says "holding idea" in its source column. If only part of it was a maybe, it says "part of it a maybe".
- Setup planted, Setup returns and Pays off (630, 635, 640) come only from `setups_b2.txt`, for beats and for rulings that have no beat yet; `tags/b2_beats.txt` no longer carries them. For Book 1 pages they come only from `setups.txt`. The page is `out_book2/SETUPS_AND_PAYOFFS_B2.md`. Joe's own setups carry Joe's words (`J`, checked against the decisions logs), a pairing Claude worded and Joe approved is `A`, and one with neither is a reader's pick; the page keeps the three apart. A `*` marks a place Joe named.
- `100-2.2.r00.900.014`: a ruling (concept 900; r00 = not tied to one chapter). Read live from the ledgers, so running it again takes in every new ruling. The counts file says how many are in force. Replaced rulings are listed but not counted.
- `out_book2/BOOK_2_COUNTS.md` is the lookup; `out_book2/things/` has one document per thing.

### The FAERIS drones are a flock

Joe ruled for the whole series (B-0480, 2026-12-30, which clarifies B-0465) that the FAERIS drones are a flock: Tess has her own, Ryu has his own. Each one can be many, wherever it needs to be at any time, within its field range. That is one of their field adaptive abilities, and no one knows the upper limits of those. They can teleport anywhere (B-0467). So the entries on shelf 210 for single units are different drones, and stay separate. An "in many places at once" is still the same drone.

### Who holds which chess pieces

Shelf 930 has every piece of a book's game, 32 per game, each with a permanent number. `pieces.py` reads the sets live from the book's triplets file (Book 2: `5_story_bibles/book_2/BOOK2_TRIPLETS_PROPOSED.md`), so a changed set recodes itself. Each holding is a row on the person and a row on the piece (concept 880); each piece's moves are one row (concept 200). The whole thing on one page: `out_book2/PIECES_B2.md`. A new book's game needs its triplets file and working ruling named at the top of `pieces.py`, and its 32 lines in that book's register (`pieces.reglines(N)` prints them).

### When a book's moves go back to a draft

On 2026-12-30 (B-0569) Joe set Book 2's laid-out moves back to a draft and started over from which character holds which pieces ("just consider this a draft ... let's start over. We start with ASSIGNING CHARACTERS PIECES"). While `tags/b2_draft.txt` exists:

- every shot, event and payoff that came from those moves is labelled first draft, and nothing is called ratified. The `bNN` and `vNN` codes stay as they are, so nothing already looked up breaks.
- Joe's own rulings, lines, setups and motives stay in force. The rulings that ratified a move are named in that file and marked as no longer standing.
- nothing is deleted. The first draft's shots are in the beats file as of commit 0500dc4, and its codes are complete as of this section's commit.
- new beats, when Joe ratifies them, get coded beside the draft and take over from it.

### When beats are ratified

Joe's standing rule (2026-12-30): "Every beat structure that gets ratified requires a codex update automatically". Nobody has to ask for it. Each time:

1. Merge the commit that ratifies the beats. The heading in the beats file decides: once it no longer says PROPOSED or NOT ratified, the rows move into the ratified totals on the next build. RATIFIED PROVISIONALLY in the heading moves them to the provisional count instead. A beat inside a ratified section that says "placed here as a maybe" stays with the proposed beats until those words go. Inserted beats may be numbered 4a, or 4a-ii (after 4a, before 4b).
2. Run `build_book.py 2`. It stops on any beat, or any note under a section's heading (`2.note`), that is new or reworded since its tags were last read, and on any beat with no story time.
3. Reread the tags (`tags/b2_beats.txt`, `tags/craft_b2/`) of every beat in the ratified section against its current wording, not only the ones the build names. Ratified beats also need a point of view. Then `build_book.py 2 --reread D.1 D.3` (or `all`) records that they were read.
4. Check their events in `timeline/b2.txt`, and place any ruling that says when something happens in `timeline/ruled.txt`.
5. Setups and payoffs: for every new or reworded beat and every new ruling, update `setups_b2.txt`. Read Joe's message in `ledger/decisions/` first: a setup, payoff, reveal or hint Joe names goes in as `J` with the words. When a beat arrives for something only ruled, point its line at the beat. The build stops on any ruling not yet read for this; `--setups-read` records that it was, and `--reread` covers the beats.
6. New rulings are taken in by the same build. Rebuild Books 3 to 7, commit, push, publish the copies, and report what was covered and what was not.

Every book keeps the same lists as Book 1, without being asked: counts by thing with a column for each concept, a table by section, setups and payoffs, named codes, and what Book 1 has that this book does not yet. A batch of rulings alone is enough reason to run all of this; it does not wait for a ratification.

- `python3 build_book.py 2 --nouns` lists every name in a beat that has no row there, and every quoted line with no speaks row. Run it after coding a move. What is left should only be staging notes, cut lines and Joe's remarks.
- A proposed move whose shots are still changing goes in tags/b2_wait.txt. It is named on the counts page as not coded yet. Once ratified it is never skipped.

## Calls made while coding Book 1 (change any of them and rebuild)

- The Kain of chapters 23 to 28 is counted under Harding Kain, because the page calls him that. Forty-seven has his own number for the places chapter 30 speaks of him.
- The woman on Kain's phone and the woman in the white coat share one number, the Intermediary, as the ledgers already had it.
- The thing in the hallway in chapter 24 has its own number. Bellatrix is used where chapters 29 and 30 make it her.
- The tank at the docks is Philips (26:7).
- "We killed them" (27:41) is given to Tess, because 28:3 names her. Other untagged shouts have no speaker.

- The room in chapter 30 where the squad quits and starts again (30:125 to 30:193 and 30:285 to 30:319) is coded as Ahdia's penthouse. The page never names it; the elevator (30:129), the fireplace and Ruth's line about access to the penthouse (30:167) are why. It was first coded as the Academy by mistake and corrected on 2026-12-30.
- "Used" on a place covers a place that is only remembered, spoken of or on playback as well as the one a scene is set in. For the Academy and the penthouse those rows now say so in the "what" column ("remembered", "spoken of", "on playback"). For other places many do not yet.

## What is judgment

Names, quotes, line numbers and serials are checked by machine. Which theme a line carries, what
counts as a setup or payoff, and who speaks an untagged line are Claude's reading until Joe rules.

## How far it goes

Every paragraph of prose carries at least one code. Names are matched by machine, so those counts are complete for the names listed in the register; pronouns are not counted as names. Everything else was read and coded by hand in three passes: a first read, a check against lists of common nouns, and a second full read of all 31 files for small props, places and real-world references. After that, about 70 patterns for repeated things (phones, chairs, windows, roofs, screens...) and every capitalized word in mid-sentence were checked against the codes, and the misses were added.

Left out on purpose: things that exist only as a figure of speech ("like a truck"), passing words for a kind of thing with no particular one meant ("restaurants", "people's phones"), and bare fittings such as walls, floors, doorknobs. A hand count can still be off by one or two on a very common thing; a name count cannot, unless a new nickname appears.

- A real-world reference (shelf 740) is counted under Used, once per paragraph, including jokes and unnamed nods ("the Force-choke hand" counts as Star Wars).
- `not 24 key` in a tag file cancels a machine name match that is really something else.

## How it is kept

- `register.txt`: every thing, with a short key, its shelf, its name, the older codex code it matches, and the names it goes by.
- `tags/b1_chNN.txt`: the reading, line by line, using keys instead of numbers.
- `build.py`: turns keys into numbers and writes `out/`. Item numbers are permanent. Occurrence serials follow the pages, so adding an occurrence moves the later ones of that same thing and concept in that book.
- `out/NAMED_CODES.md`: each named code in the other ledgers (CHR-, ITM-, SEC-...) and its number here.
- `out/BOOK_1_COUNTS.md`: every count. `out/BOOK_1_OCCURRENCES.tsv`: every row. `out/things/`: one document per thing.

## Ahdia's pop culture references (740-1 to 740-5)
- One row for each reference Ahdia makes in Book 1, in 740-1. The same rows are split into spoken or narrated, and joke or not a joke, in 740-2 to 740-5. The count is the last serial number. They also sit on Ahdia's own page under concept 870.
- Spoken means Ahdia says it. Narrated means the narration says it while Ahdia holds the point of view.
- Counted: films, shows, games, comics, songs, books, public figures and children's games, by name or as a nod; whole genres (TV medical dramas, kaiju movies); and film-making terms used as a comparison (dailies, boom mic, voiceover).
- Left out: plain mentions of watching TV, and brands or food with no joke on the brand (Big Gulps, 7-Eleven). References other people make (Firas, Ryu, Ben) are not Ahdia's, though the titles are still on shelf 740.
- "Possible nod" marks an unnamed one that could be chance (20:199, 26:25). Unnamed nods and joke-or-not are readings.
- Tag line: `37 AP s,j Title = exact words` (s or n, j or p).

## Third reading, the shelves the second pass left out
- All 31 files read again on 2026-12-30 for people, props, tech, organizations, themes, setups and payoffs, point of view, action scenes and moves. Per chapter: THIRD_READING_B1.md. Same reader as before, so gaps can remain. Devices and jokes in general were not reread.
- Book 1 pages coded: branch claude/project-thread-viqnsy at 6e5ff62 (includes du8nhk up to 74891aa).

## Setups, reminders and payoffs (concepts 630, 635, 640)
- setups.txt is the only source. One block per setup: `= key|shelf|name` for a new thread (`= key` for a thing already in register.txt), then `S`, `R` or `P`, chapter:line, and the exact words, which the build checks against the line. Text after ` ## ` is a note.
- S is where something is planted, R is a reminder or return along the way, P is where it pays off. Every payoff sits in the same block as its setup, so the link is the shared number.
- Shelf 710 to 730 hold threads, secrets and lore; 750 holds small callbacks and returning lines. A few setups stay on the object or power they belong to.
- Open means no payoff was found in Book 1. Only Joe labels a setup a red herring or unimportant.
- One page for all of it: out/SETUPS_AND_PAYOFFS.md. Rows per chapter, before and after: SETUPS_PASS_B1.md.
- Which lines count is one reader's judgment, like themes, jokes and devices. Gaps can remain.
- Three themes (team and chosen family; depression and isolation; choosing what to do with power) were added on 2026-12-30 from a word search and memory of the read, not a separate full reread.
- When lines are added to or cut from a chapter, run `shift.py CHAPTER FIRST_OLD_LINE DELTA` first, then code the new lines.

## Looking up two people together

- `pair.py NAME NAME` gives everything on record between any two people, strongest source first: Book 1's pages, Joe's rulings, Book 2's first draft, scenes they share, then old files. Later books are kept in their own part, because they are not true yet at the end of Book 2.
- `pair.py --all` writes `out_pairs/`: `PAIRS.md` (all pairs of the Book 3 cast, with the thin and empty ones named) and one page a pair.
- Joe's rulings are tied to pairs by hand in `tags/pairs.txt`: ruling, two names, one plain line. `SQUAD` means it was said of the whole squad; it is shown apart and never counted as a fact about two people. `>3` means it happens in Book 3.
- After every batch of rulings, run `pair.py --all`. It stops on a replaced ruling and on any new ruling that names two of the cast and has not been read for pairs.
- It holds what is filed. Dice weights are not in the codex.

## Book 3's test run

- A test move is coded once the quality board or Joe clears it, in `out_book3/test_run/` only. Slot `tNN` stands where a chapter would. It is in no total and not on the timeline.
- Who knows a sentence is written in one place: the list on that sentence in the played-moves file. `testrun.py` reads it live and turns each name into a Knows row. The codex keeps no second list.
- `testrun.py who TESS --at 1` answers what Tess has been shown by then: Books 1 and 2 from `when.py`, then the test moves.
- Joe's rulings for the test alone are listed in `tags/b3_test.txt` and carry "for the Book 3 test run only, not the book" everywhere.
- After each cleared move: add its lines to `tags/b3_test.txt`, run `testrun.py --read`, then the ruling steps as usual, with `pair.py --all` last.

## Book 3's actual run

- Kept apart from the test run: `tags/b3_run.txt`, `out_book3/run/`, pages built by `testrun.py run` (plain `testrun.py` builds both).
- A move is coded when it clears the quality board. Until Joe ratifies it the slot is `pNN` and it is marked not ratified. When Joe ratifies it, change `cleared` to `ratified` on its line and the slot becomes `bNN`. Its rows are then counted in `out_book3/run/RATIFIED_COUNTS.md`, and it gets an event in `timeline/ruled.txt`.
- Things that first appear in an unratified move get their permanent numbers when Joe ratifies it.
- `testrun.py run who TESS --at 2` answers what Tess has been shown by the end of move 2, both sides; add `squad` to stop at the squad's half.
- A move is both sides' turns, and each half is named "move 1, squad" or "move 1, villains" (B-0801). Both halves share the slot of their move.
- Someone with no named code gets a permanent number as soon as a coded move needs one: a line in `register_b2.txt`, used in `tags/b3_run.txt`. `testrun.py` also needs the name the played-moves file uses for them, on the line beside `Lieutenant`.

## The run-up to the election (added 2027-01-01, B-0997)

`out_book3/ELECTION_RUN_UP.md` is the one list, move 1 to the end. Source: `tags/election.txt`, one line for every coded half, `none` included. `testrun.py run` rebuilds it and prints `! election:` if a coded half has no line, if quoted words aren't in the half's file, or if a ruling names the election and isn't on the list (add it in `election.py`).

## Being found (B-1028)

Joe: "check the codex first. And if it's not there, then you look at raw text or source material." So people look here without knowing the codex's names for things.
- `find.py` writes `START_HERE.md` and `FIND.md` at the top of the published codex: every thing, the other words for it, its number and its pages. `publish.sh "message"` builds, commits, pushes and publishes everything, this included.
- When a lookup comes up empty, add the word to `tags/also_called.txt` the same turn, and add the thing if it isn't coded.
- The limits on clones, translocating and Ahdia's time powers are on one page, `book3/notes/POWER_LIMITS_WORKING.md`, kept with the main Book 3 thread. Don't make a second one. Each new half's uses, with what they cost, go on it.

## Book 3's setups and who knows what

- `tags/setups_read_b3.txt` holds each Book 3 setup, whether it's in, in part, not in, or for a later book, with the sentences that show it. `setups3.py` checks every quote against its sentence and writes book3/SETUPS_AND_PAYOFFS_B3.md. When a sentence is reworded at the polish, it stops and names the quote.
- `tags/who_knows_b3.md` is written by hand and copied to book3/WHO_KNOWS_AT_THE_END.md. Change it whenever a secret moves to somebody new.

## Book 1's rulings

Book 1 is coded from its pages, so a ruling about Book 1 gets no occurrence row until the pages change. `find.py` lists every ruling filed for Book 1, style rulings included, in `book1/RULINGS_B1.md`. Nothing to do by hand.

## Book 2's chapter numbers

The march and the rescue are one chapter, chapter 1: "That's one chapter" (B-1072), "Right. Make it 1." (B-1073). The first-draft shots keep the numbers they were given (b01 the march, b02 the rescue, b03 the Firas flashback), so a number in a beat or ruling code is the beat sheet's, not the finished book's. Older rulings that say chapter 2 or 3 use the old count too. That later chapters move down by one is the prose thread's reading. Pages get their own numbers when they're coded, from the approved chapter files.
