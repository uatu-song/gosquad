# Decisions Log — the Don't-Relitigate List

Every ruling the author makes, logged the moment he makes it: date, **his words verbatim**,
scope, and rationale. Check this before reopening anything. An agent's gloss of a ruling is
not the ruling (a gloss once over-scoped a ruling and cost 33 sites); quote him.

A sweep or trim claim needs a measured count (`census.py "<pattern>" --since <ref>`): the
pre-commit gate blocks an entry that says "sweep"/"eliminated"/"trim executed" with no number.

---

## 2026-12-18 — Negation restatement banned in Go Squad Book 1 narration (R008b ruled in)

**Joe, verbatim:** "Handle the negation restatements. Just get rid of them"

**Context.** Said after he was shown the 15 narration sites `check_negation.py --census` found in the
v1.2 sources (five shapes, dialogue exempt), in reply to the question of which Resonance candidate
rules apply to this book.

**Done.** R008b moved from RULES_CANDIDATES.yaml into RULES.yaml (blocking; codex_version 1 -> 2).
All 15 sites rewritten. Measured with `check_negation.py`: 15 -> 0. No seal was installed, so no
break-glass. A rogers cold read graded the first drafts (9 OK, 6 weak); the six were revised.

| site | before | after |
|---|---|---|
| 02:38 | It wasn’t a question. Ahdia froze for a moment, then shrugged. | Ahdia froze for a moment, then shrugged. |
| 10:34 | to try to keep up and not get spotted by the helicopter. | to try to keep up without getting spotted by the helicopter. |
| 10:53 | their general rule was to record it with their cameras and not intervene. | their general rule was to record it with their cameras and stay out of it. |
| 11:13 | she could claim she was some crazy woman in the eyes of a judge and not a street vigilante. | she could tell a judge she was some crazy woman. |
| 14a:67 | she filed that under broken watch and rich guy and not her problem. | she filed that under broken watch and rich guy and somebody else’s problem. |
| 14a:89 | By fifteen she was dying, not decoratively but actually dying: | By fifteen she was dying, actually dying: |
| 15:335 | She stood in the doorway a moment, holding the case and not building one. | She stood in the doorway a moment, holding the case. |
| 18:99 | and then Victor was on the concrete and not using that arm to get up. | and then Victor was on the concrete, getting up with the other arm. |
| 19:79 | a mother’s gesture and not a physician’s, and did it anyway. | a mother’s gesture, clinically crude, and did it anyway. |
| 20:91 | Ruth looked at the vial and not at him. | Ruth kept her eyes on the vial. |
| 20:275 | Ruth watched the line and not the syringe. | Ruth watched the line. |
| 23:1 | Tess tasting pennies and not saying so, | Tess tasting pennies and keeping it to herself, |
| 23:171 | Awake was an event and not a condition; the girl had surfaced, | Awake had been an event; the girl had surfaced, |
| 25:25 | Ruth watched the blood and not the face. | Ruth watched the blood. |
| 30:405 | He looked at the empty cylinder and not at her. | He looked at the empty cylinder. |

**Not covered, not touched.** The tool's five shapes do not match the comma form ("X, not Y").
Narration sites of that form exist (for example 14b:61, 16:29, 17:73, 17:105, 25:87, 29:49).
Shown to Joe; awaiting his word on whether they fall under this ruling.

**Not ruled.** R008 (tics), R008c (thing), R014 (seam) remain candidates.

## 2026-12-19 — Book 1 ch21: blackout between Kain and Leah (story direction, not yet in prose)

**Joe, verbatim:** "Let's actually take it from somewhere else, prior. We should add, before Kain is
detained, him trying to sexually assault Leah while she's still under cover as the french donor."

**Joe, verbatim (next message):** "Okay, he asks for the room with Leah, pushes a button that jams any
signals, they're in the dark for a while. We don't see what happens for up to 20 minutes between them.
This can open the connection to Leah's assault trauma in book e2"

**Scope.** Chapter 21, Kain's office, after "Give us the room" and before Leah takes him down.
Joe is writing the passage himself. Nothing is applied to the manuscript yet. When it lands, file the
setup in PROMISES.jsonl (payoff: Leah's assault trauma, Book 2).

**Also noted.** Joe recalls writing Leah's cover as Russian. Every version in the repo, back to the
December 2025 first-edition export, says "Sophie Clement, wealthy French donor". Not changed.

## 2026-12-19 — Book 1 ch21-22 mansion sequence: start over (story direction, not yet in prose)

**Joe, verbatim:** "I don't like it. It feels improvised that they're going to the office."

**Joe, verbatim:** "I hate all this. We need to start over. First, why do they decide to infiltrate
Kain's mansion?"

**Joe, verbatim (new lead-in scene):** "So they lose their powers, they lost Ruth, so they think. Do
they think she's dead? She's missing from the tank battle and maybe since her body isn't found, no one
believes she's dead but they're worried. They seek counsel from Firas, bedridden in Ahdia's penthouse.
They say things that are down on themselves. Firas motivates and something someone says, "I wish we
never ended up at the warehouse that night" or something and Firas feels guilty at first and thinks
why did we even go there? Cut to the Tess pov chapter"

**Status.** Direction only. Joe is working out the sequence and writing it himself. The page as it
stands: 21:13 Ruth "sent one text saying she was clear and then went dark"; 21:15 Firas is downstairs
at the Academy; 05:14-27 Firas went to the warehouse because he saw a man forced out of the Natural
History Museum into a truck and followed it.

**Joe, verbatim (correction, same day):** "Correction, Firas isn't bedridden. The CR therapy is slowly
working. He's making magrehbi tea for himself and the team who ask what it is and he says it's
something his parents used to make when he was sick as a kid before they... doesn't finish the
sentence."

**Joe, verbatim (same scene, same day):** "He's in the penthouse, no Ahdia, no Ruth, but he's no
worried, he says Ruth is the toughest one among all of them, including himself. He'll only believe
she's dead when he can ID her body. Until then, she's going to turn up, probably just to tell him to
go back to bed."

## 2026-12-19 — Book 1 ch21: the drone outside Tess's window is cut; FAERIS leaning invisible

**Joe, verbatim:** "As always? That's so dumb. She just notices a drone always near her and just shrugs
it off?"

**Joe, verbatim:** "Take it out. Change it to bird. the FAERIS disguises itself. But honestly, it's
probably better that the FAERIS is invisible."

**Done.** One sentence removed from 21:7: "Outside the window a drone hung at roof height with its
lights off, as always, and it stayed there a while after she had stopped moving." No bird was written
in, following his second thought (invisible). No seal installed.

**Not changed, shown to Joe.** Lines that still have the team seeing or naming the drones before
they are told: 21:7 "FAERIS drones doing the actual teleporting" (Tess's video); 23:31-35 "Drones,"
/ "I thought those were just surveillance."

**Status of "invisible".** A lean ("probably better"), not yet a ruling. Not filed as a rule.

## 2026-12-19 — The team does not know about FAERIS drones until CADENS reveals itself and they meet Ryu

**Joe, verbatim:** "There's no way she should know about the FAERIS drones until after CADENS reveals
themselves to them, and after they meet Ryu."

**Scope.** "She" is Tess; said about 21:7 (her video names "FAERIS drones") and 23:31-35 ("I thought
those were just surveillance"). Fix wording proposed to Joe, not applied. Open: whether Ruth's
transport briefing in ch23 counts as CADENS revealing itself (the team does not meet Ryu on the page
in ch23).

**Applied 2026-12-19. Joe, verbatim, on the two proposed fixes:** "Yeah make those changes"

| site | before | after |
|---|---|---|
| 21:7 | "See? Mine still works. Knight thinks it's because mine was always tech-based—FAERIS drones doing the actual teleporting. Which means maybe all of it was tech. Maybe we were never actually super." | "See? Mine still works. Nobody can tell me why. Knight says if powers can switch off like a light, somebody else had the switch. Maybe we were never actually super." |
| 23:31-37 | "Drones," she said. / "FAERIS." The question reached Tess's face and stopped. "Yes." / "I thought those were just surveillance." / "They were that too." | "Drones," she said. "What drones?" / "You never saw them. You weren't meant to." |

Still open: whether Ruth's transport briefing counts as CADENS revealing itself.

## 2026-12-19 — v1.2 builds set for deprecation

**Joe, verbatim:** "just designate the existing current ones as set for deprecation."

Said in reply to "The epub, PDF and Markdown builds still have the old text. Say when you want them
rebuilt." Done: notice added to 6_manuscript/book_1/README.md. No file rebuilt, moved or deleted.

## 2026-12-19 — "Who knows what, when" device, Book 1 only

**Joe, verbatim:** "do we have a \"what a character knows, and when\" device?" then "Need one for all
books, need one for the entire series." then "just do book 1. We don't know for sure how the rest of
the series will play out."

Built: `ledger/KNOWLEDGE.jsonl` (107 secrets, 487 events, Book 1 only) and `ledger/tools/knows.py`.
Rows were logged by three independent readers, one per chapter range (1-11, 12-19, 20-30), reading
the pages in full and nothing else. Every quote is machine-checked to sit on the line it is filed at.
The "how" on each row is a reader's summary and every row is `verified: false` until Joe or a second
reader confirms it. Secret names are the readers' labels, merged where they named the same thing;
Joe has not ruled on the list. No Book 2+ data was imported.

## 2026-12-19 — Ruth journey rulings (one at a time)

Joe, verbatim: "use the newly created character dossier and do a single character journey analysis
based on it. Try to find errors or inconsistencies" then "ask me questions and to make rulings to
resolve these one at a time". Seven items reported from Ruth's dossier and knowledge rows.

**Ruling 1 (card):** the team learns Gloom Girl is the Police Chief's daughter **between ch10 and
ch12**. Ch4 (04:61, 04:65) and ch9 (09:49) stay as written; ch12 needs a short bridge saying how
they learned it. Prose not changed yet.

**Ruling 1, how they learn it — Joe, verbatim:** "The way I remember it, each of them figured it out
themselves and kept it to themselves." So: no one tells the team and no scene shows it; each member
worked out who Gloom Girl is privately and said nothing until ch12. Prose not changed yet.

**Ruling 1, the ch12 beat — Joe, verbatim:** "A few of them can add a couple clues; the unusual
amount of singles she's always carrying, the heels only strippers ever wear, her nice body--Leah
elbows Victor before he finishes the sentence." Draft shown to Joe in thread 2026-12-19; not in
prose until he marks it.

**Same beat, addition — Joe, verbatim:** "He should then correct himself to say her eye shadow."
(Victor, after Leah's elbow.) Still open: what told the team about her father.

**Same beat, correction — Joe, verbatim:** "Not her eyeshadow. \"your nice eye shadow.\"" Victor is
speaking to Tess directly.

**Same beat, final Sable line — Joe, verbatim:** "\"And the nice bod—\" Sable got that far before
Battlea's elbow found his ribs. \"Eye shadow,\" he said. \"The nice eye shadow.\"" Draft kept in
ledger/drafts/ch12_gloom_girl_clues_beat.md.

**Same beat — Joe, verbatim:** "Give the clue line from Battlea to Ben". The singles line is now Night Knight's.

**Same beat — Joe, verbatim:** "Change Ruth to Nightingale". Applied to the heels line in the draft beat only.

**Same beat — Joe, verbatim:** "Swap the clues that Ben and Ruth share". Now: Nightingale has the singles, Night Knight has the heels.

**Ruling 1, what gave away her father — Joe, verbatim (a "maybe", not final):** "Wait, they worked
out that she's a stripper but isn't the reveal that they knew she was chief whitford's daughter?"
then "Maybe the fact that the police chief's daughter being a stripper would actually be well known
news that broke". Reading: the scandal was public; each teammate guessed the dancing from the clues
and matched it to the news story. Draft line for Battlea added to the beat, awaiting his mark.

**Same beat — Joe, verbatim:** "Not on every channel. Every feed." Applied to Battlea's line; taken as his yes to the news-story link.

**Tess, character note — Joe, verbatim:** "Her life as a stripper makes sense--to throw off the scent that she's a street vigilante." Not on the page yet.

**Same beat, Joe's two new lines (Leah's reassurance, Tess's explanation):** kept verbatim in ledger/drafts/ch12_gloom_girl_clues_beat.md under "Joe's lines as typed". Fitted into the draft with codename tags and past tense.

**Tess, why the cover works — Joe, verbatim:** "This works because anything else she did for work would arouse suspicion about what she actually did at night. We can add more backstory for it in future stories." Backstory deferred to later books; file a PROMISES entry when the ch12 beat lands in prose.

**Ruling 2 — Joe, verbatim:** "Change it to Gale" (after asking "In what context?" about 08:31).
Applied in the source: 08:31 `"Ruth, no one could have survived that blast` -> `"Gale, no one could
have survived that blast`. Ruth's "Lea" at 09:51 was not ruled on and is unchanged.

**Ruling 3 (card):** the text at 19:209 stands ("Had to split off. I'm clear. Meet at Academy.");
Ruth's thought at 20:167 ("the four people searching the docks for her body") is to be fixed.
Replacement wording shown to Joe; not applied until he marks it.

**Ruling 3 REVISED, and ruling 4 — Joe, verbatim:** "She doesn't make herself known to be alive
until she saves them with CADENS at Kain's compound". This replaces the card pick above ("the text
stands"). So: no "I'm clear" text at 19:209, no plan to return her near the Academy (19:205), and
Tess's "Gale sent one text" at 21:13 goes. 20:167 ("searching the docks for her body") stands as
written. Item 4 ("Meet at Academy" never happens) is resolved by the same ruling. Edits proposed to
Joe; not applied until he marks them.

**Rulings 3+4 applied — Joe, verbatim:** "Why does Ruth need to do anything or mention the team at
all" then "yes" to: cut 19:203-209 entirely; trim 21:13.

| Where | Before | After |
|---|---|---|
| 19:203-209 | "One more thing," Ruth said. ... "I tell my team I got separated during the fight. I tell them I'm clear. They can't know about this. Not yet." / "Agreed. We'll translocate you back near the Academy. Make it look like you escaped on your own." / Her phone had survived the night. Her goggles had not. She typed it with her thumb. / "Had to split off. I'm clear. Meet at Academy." | (cut; 19:201 "Deal. Dr. Ryu will give you the tour. Then we'll discuss terms." now runs straight into "Then she looked once more through the glass...") |
| 21:13 | "And Gale . . . Gale sent one text saying she was clear and then went dark. Nothing since the docks. | "And Gale . . . nothing since the docks. |

20:167 unchanged. Knowledge ledger: K-0294/0295/0296 removed (their lines are gone), K-0297 re-lined.

**Ruling 5 — Joe, verbatim:** "I think the line works. She published. A year later, they found it
and have been tracking her." No prose change. Filed in CANON_FACTS: published three years ago;
CADENS tracking for two.

**Ruling 6 — Joe, verbatim:** "Tank never gets ahold of ruth?" then "yeah just do that" (to: have
the Tank take her by the throat instead of the arm at 18:163, as the source of the bruise at 24:165,
24:171, 25:21). Applied: 18:163 "His hand closed on her arm" -> "His hand closed on her throat".

**Ruling 7 — Joe, verbatim:** "no more than two days" (docks to downtown). Upper limit set. Which
of one or two days, and what to do with "Two nights back" at 21:147, still to be settled; filed as
wobbling in CANON_FACTS.

**Ruling 7 settled (card):** one day from docks to downtown. Applied: 21:147 "Two nights back Ben
had laid it out on a table with a marker." -> "That morning Ben had laid it out on a table with a
marker." 21:5, 22:69 and 25:55 unchanged. CANON_FACTS entry now canonical.

All seven Ruth-journey items are ruled. Still open from them: the ch12 clues beat is a draft, not
in the chapter; Ruth's "Lea" at 09:51 was not ruled on.

**"Lea" at 09:51 — Joe, verbatim:** "Lea and Leah are supposed to sound the same." Deliberate: Ruth's
"Lea" is short for Battlea and is meant to echo her real name. Leave it. Do not flag or "fix" it.
Knowledge ledger: the 09:51 row that read it as Ruth knowing Leah's real name is removed.

**ch12 clues beat placed — Joe, verbatim:** "in". Inserted into the ch12 source as eight paragraphs
directly after `"Gloomy," Ruth said. "We know."` (was 12:53), NOT after 12:61 as first proposed:
after 12:61 the next line on the page is Gloom Girl's "I . . . I don't know," which answers Ruth's
question about her father and would have been cut off from it. Joe told of the placement. Open: the
beat ends on Gloom Girl's speech and the next existing line ("That's not fair...") is also hers,
untagged. PROMISES: tess-stripper-cover-backstory filed open.

## 2026-12-19 — Rule: tag the speaker when in doubt

**Joe, verbatim:** "err on the side of tagging IDs, make that a rule". Said in reply to the untagged
"That's not fair..." line after Gloom Girl's speech in ch12. Filed as R017 in RULES.yaml (warning;
codex_version 3). Applied at that seam: `"That's not fair. I don't know a thing about any of you."`
-> `"That's not fair," she said. "I don't know a thing about any of you."` No other line changed.

## 2026-12-19 — Codification: themes, plot threads, props (Book 1)

**Joe, verbatim:** "Okay, let's continue codification of the book. Themes, plot threads, props/items".

Built: `ledger/ITEMS.jsonl` (113 props, 319 rows), `ledger/THREADS.jsonl` (59 threads, 588 rows),
`ledger/THEMES.jsonl` (13 candidate themes, 149 rows), `ledger/tools/track.py`. Same method as the
knowledge ledger: three independent readers by chapter range (1-11, 12-19, 20-30), pages only,
every quote machine-checked on its line. Notes are readers' summaries; all rows `verified: false`.
Labels were seeded with a starter list and merged where readers named the same thing. Joe has not
ruled on any label. Themes are candidates; none registered as motifs. PROMISES.jsonl not filled
from the threads: only Joe decides which open threads are promises, red herrings or unimportant.

## 2026-12-26 — Codify as we go (standing rule, all books)

**Joe, verbatim:** "Just make this the norm so we don't find ourselves constantly doing this; codify as we go. Every ruling, every plot point that is ratified gets coded there and then using the system that's in place."

Also that day: "just make it consistent with whatever exists. Two separate code systems are basically useless, so it all has to cohere/adhere." And on DM research: "Whatever a given question is, it should be tagged with the kinds of codes it needs to reference. That should be the limit to everything being researched, which starts with a careful codifying of the story bible and existing plot."

Built: `ledger/CODIFY_AS_WE_GO.md` (the routine) and `ledger/tools/ruling.py` (appends a `source: ruling` row with the next id). The ledgers already carried a `book` field, so Book 2 rows sit in the same files under the same codes. Convention added: chapter "0" = ruled for the book, not yet placed. `track.py` now prints the book on rows outside Book 1. This replaces the 2026-12-19 limit ("just do book 1") for ruling rows only. Page rows are still Book 1 only; the Book 2 draft chapters have not been read into the ledgers.

## 2026-12-26 — Book 2 rulings coded (first use of the routine)

Coded as ruling rows T-0589 to T-0603 and K-0488 to K-0498, plus five `b2-` facts. Joe's words, verbatim:

**2026-12-25, Ahdia in Book 2:** "she hasn't stopped, just got better at hiding it--she goes on a secret operation by basically extorting Ryu into helping her with CR-7 treatments and Intel, while tricking the Go Squad (and the reader) into thinking she was just down and out after the assassination of Geneva Windrow early in book 2. She's fridged for the story but only because she's been running a global political cleansing campaign that comes to a head when Ruth stumbles upon her secret when she unexpectedly pays Ahdia a visit one night, finding her exhausted on her bed watching reality TV. While she's tucking her into bed, she eventually can't help but hear the bizarre things being said on the TV show that she was initially barely aware of; they're the missing despots and monarchs of corrupt regimes that have evidently been gathered in a "Real World" style reality show on a tropical island, not unlike Survivor. End of book 2, even before Ahdia wakes up."

**2026-12-20:** "exile island reveal is how book 2 ends". "Ahdia doesn't collapse. She's just exhausted from overworking, not in medical peril." On dictators vanishing early in Book 2: "Instead of this early on, start smaller, like a regime army succumbing to a protest despite superior numbers."

**2026-09-07** (from `canon/book_2/DECISIONS_LOG.md`, punches #12, #13, #15, #16, #17, #18, #20, #21, #22): never dormant; grief as the cover; the team learns and the world doesn't; translocation is FAERIS; the handler recurs unnamed; the Book 1 debts collected; the proportional decay model; 28; undated with months allowed.

New codes: THR-AHDIA-SECRET-CAMPAIGN, THR-WORLD-NEWS-SEEDS, THR-KAIN-HANDLER, SEC-AHDIA-SECRET-CAMPAIGN, SEC-AHDIA-POWER-IS-LIVE. All others reuse Book 1 codes.

Not coded, because Joe has not ratified them: his Book 3 to Book 5 arc statements of 2026-12-25 (he called them fuzzy), the two chess games and piece sets, anything from the planning files, and the D&D session of 2026-12-26.

## 2026-12-26 — Book 2 opening: Ahdia works from the MCC and teleports in

Joe asked of the draft's assassination scene: "Ahdia is stage left? Shouldn't she be in the MCC she ended book 1 with?" The Book 1 page (ch30:353-359) and his 2026-09-07 ruling (#18, the MCC as her base) agree with him; the Book 2 draft chapter 2 does not.

**Joe, verbatim:** "So, book 2 should reveal in this scene, that Ahdia has been smartly using the FAERIS system to teleport from the MCC to the Go Squad whomever she observes needs her time abilities. Only Tess is left to her own devices with her own personal FAERIS. The team is fully aware this is happening. They've come to a working dynamic with Ahdia and their expected triggers and ways of using their powers established in book 1. Maybe we can even add some moves they've workshopped in the interim between books."

Coded: T-0604 to T-0607, K-0499, K-0500, I-0320. New codes THR-AHDIA-RUNS-SUPPORT-FROM-THE-MCC, SEC-AHDIA-TELEPORTS-IN-FROM-THE-MCC, ITM-MCC. Not coded: the workshopped moves, which he offered as a "maybe". The Book 2 draft chapter 2 has not been changed.

## 2026-12-26 — Geneva's death, the fifth Ahdia, and what Ahdia is

**Joe, verbatim:** "Okay, so let's talk about Geneva. She is shot early on and killed. This is something that we know and the reader finds out later is an event that previous Ahdia timeline iterations prevented, paving the way for utopias that all eventually failed. This is the fifth Ahdia, and that's important too; everyone has infinite versions of themselves across parallel univeres. Ahdia only has one for every time she goes back and tries to alter the past. This is meant to be a clue about who/what she is, which is that she's the daughter of an extradimensional being, the product of human avatars for said beings falling in love with one another due to the human biological substrate that permitted this to occur."

Coded: T-0608 to T-0612, K-0501, K-0502, facts `series-ahdia-iteration` and `series-ahdia-versions`. New codes THR-GENEVA-ASSASSINATION, THR-AHDIA-ITERATIONS, THR-WHAT-AHDIA-IS, SEC-EARLIER-AHDIAS-PREVENTED-GENEVA-S-DEATH, SEC-WHAT-AHDIA-IS. Rows are filed under Book 2 because that is where he said it; the last three are series-wide. Not ruled: where the reader learns each of these, and which characters know.

**Paperwork behind this ruling (Joe, same day: "it's been things I've developed years ago. Find the paperwork in the rep." "And the utopias").** Located and coded as `source: plan` rows T-0613 to T-0627 (each row carries its file and line), under the same codes as the ruling plus THR-UTOPIA-ITERATIONS. They stay `plan`, below Joe's ruling, unless he ratifies a detail:
- Earlier Ahdias saving Geneva: `5_story_bibles/book_2/sessions/SESSION_REFLECTION_2025-12-10.md` (Joe's question at line 183) and `SESSION_HANDOFF_2025-12-10.md`; `5_story_bibles/universe/CYCLIC_UNIVERSE_COSMOLOGY.md`.
- The utopias: `5_story_bibles/book_2/planning/Time_Loop_Utopia_Iterations.md` (2025-10-09).
- One Ahdia per trip back: `5_story_bibles/book_2/concepts/Cosmology_Designed_Singularity.md` (2025-10-10), "Nexus Beings". Five iterations: `5_story_bibles/CANON_ARBITRATIONS.md` C1.
- Her parentage: `7_characters/profiles/Bellatrix_Naima.md`, `7_characters/profiles/The_Conclave.md`.

## 2026-12-26 — Book 3: Ahdia's retelling, time travel, and Prime at the end

**Joe, verbatim:** "So, I think that's what book 3 will cover, right? Since it's Ahdia's retrospective of what she's done since book 2, making book 3 a retelling from her perspective (meaning we should make some meaningful ties and reference book 2 tastefully), book 3 ends with Ahdia Prime revealing herself as something/someone that exists. Book 3 has to be somewhat indirectly but clearly showing Ahdia finding out more about the physics of time travel, why she shouldn't but what possibilities it could allow her. We can even use it as a flashback to her childhood where after her parents disappear, she becomes obsessed with inventing time travel (a child's fancy and coping mechanism) to prevent their disappearance, which acts to alienate her from her brother, who is more grounded in "reality"."

This matches what he said on 2026-12-25, which is coded with it. His words that day: "Book 3 starts with the telling of Ahdia's secret campaign, how she came to the conclusion of gathering them on an island, using the FAERIS drones as cameramen. Ruth redeems herself from book 1 by not keeping Ahdia's secret from the rest of the team. Ahdia reveals that she tried taking Kain but when she brought him to the island, he melted; he's a genetic clone, one of countless clones of Kain that have been decoys since the beginning. I don't fully remember what happens but by the end of book 3, Ahdia is, for some reason, in a distraught state of desperation, and she tries to time travel by slowing time and then running as fast as she can, just enough to be faster than the speed of light. Right before she achieves it, she's knocked down by someone, revealed none other than herself. End of book 3. It's Ahdia-Prime." And: "the idea of time traveling is hinted at and Ryu (and/or others, maybe Jericho) warn her that that's not a solution and it's more likely to just displace her in time than to be able to change anything. She can't stop thinking about it--which is why the last scene of the book would land as a moment built up, interrupted by the completely unexpected."

Coded as Book 3 ruling rows T-0628 to T-0635 and K-0503 to K-0506. New codes THR-AHDIA-AND-TIME-TRAVEL, SEC-AHDIA-PRIME-EXISTS.

Not coded: the childhood flashback (after her parents disappear she becomes obsessed with inventing time travel, which alienates her from Firas). He offered it as "We can even use it"; it waits for his yes. Also not ruled: why she is desperate at the end, and the middle of Book 3.

**Book 3's theme — Joe, verbatim, same day:** "The "What if..." mentality being explored in book 3 and how toxic it can be as a theme." Coded as THM-WHAT-IF (status confirmed, since he named it), row H-0150.

**Childhood flashback — Joe, verbatim, same day:** "Add the childhood flashback as a scene to eventually add somewhere, currently TBD." Coded as T-0636 to T-0638 (time travel, Ahdia and Firas, the Bacchus parents) and filed in PROMISES as `ahdia-childhood-time-travel-flashback`, open, placement TBD. This replaces the "not coded" note above.

## 2026-12-26 — Geneva is Bellatrix (workshop opened)

**Joe, verbatim:** "Now, let's examine Geneva herself, who is actually Bellatrix in an alternate human avatar--this is the plot point that may need the most workshopping in order for readers not to roll their eyes".

Coded: K-0507, new code SEC-GENEVA-IS-BELLATRIX (reader does not know in Book 2). How the reveal works is open and being workshopped; nothing else coded. Paperwork: `7_characters/profiles/Bellatrix_Naima.md` ("The Geneva Project", line 248 on), Book 1 ch29:121-129 and ch30:419-435 for what the pages show of Bellatrix.

**Direction for the reveal — Joe, verbatim, same day:** "I feel like "the most obvious" being right in front of their faces the whole time and missing it until the reveal is itself a trick and most readers enjoy it." Logged as his direction for how the Geneva reveal should work (in plain sight, missed until the reveal). Not coded as a row: it is an approach, and the specific plants are not chosen yet.

## 2026-12-26 — Bellatrix's beginning: Faraz and Naima

**Joe, verbatim:** "Let's talk about Bellatrix now: From the beginning, or at least the functional beginning, she and another superior being are commissioned to Earth as infiltrators, taking on Human avatars for their consciousnesses that exist extradimensionally. They do so because the conclave of the superiors (I believe mentioned in book 1) are fascinated with Earth in the third dimension (the only one with the three axes of physics) and what it has that none of the other dimensional planes have that allow it to [do something they can't but need to survive or maintain control, idk or I don't remember, look it up]. That's Faraz and Naima, who unexpectedly fall in love and have a family. They are convinced this is just to keep up appearances on Earth, to get the full scope of existence of living on Earth. Before they have a full understanding, after having settled into a happy family life depicted in chapter 2 of book 1, they are recalled, leaving their children behind with no explanation."

Coded: three rows on THR-BACCHUS-PARENTS, new THR-CONCLAVE-INTEREST-IN-EARTH (opens; what Earth has is NOT ruled), new SEC-BACCHUS-PARENTS-ARE-CONCLAVE-INFILTRATORS. Looked up for him, unruled, per the files: `7_characters/profiles/The_Conclave.md:42-80` (Earth is farmed to feed the Helminth), `7_characters/profiles/Bellatrix_Naima.md:9-40` (mission; love exists only on mortal worlds). The Conclave is not named in Book 1 pages; it is named in the Book 2 draft, ch5:229.

## 2026-12-26 — Why Earth; Faraz withheld; why Bellatrix returns as Geneva

**Joe, verbatim** (answering "Which of the two is the reason, or is it both?", the two being survival via feeding the Helminth, and love existing only on mortal worlds): "It's both. Also, Dr. Jericho could be a returning Faraz. That could be a reveal, I don't know. It would be a neat explanation, but I don't prioritize neat for the sake of it. There could be connective tissue there--but I think for now it's better to withhold who Faraz may be in the contemporary. Bellatrix, on the other hand, returns as Geneva, not to reconnect with her children, but to reshape the world into one she knows her children could enjoy, failing each time with each Utopia. She can't go further back in time than when the avatars of Faraz and Naima are recalled because then it wouldn't be her own children, it would be a different iteration of them, polluted by the chaos of maths and probabilities that would make them someone else, not the one she and her husband nurtured and raised."

Coded: T-0643 (both reasons), T-0644 (Faraz's present identity withheld), new THR-BELLATRIX-RETURNS-AS-GENEVA (motive, and the limit at the recall), one row on THR-UTOPIA-ITERATIONS. NOT coded: Jericho as Faraz (a maybe).

## 2026-12-26 — Ahdia Prime / Diana: the four trips

**Joe, verbatim:** "Before going on, let's talk about Ahdia-Prime/Diana. She's Ahdia Prime because no one stopped her from discovering her ability to go back in time to prevent the murder of Geneva Windrow; in the prime timeline, the one and only timeline in which Ahdia exists (because of her genetic distinction that makes her extra-human) at the time, Geneva is killed. The world gets thrown into immediate chaos as a result and shortly after, Ahdia Prime stumbles on her ability to travel through time. She prevents the murder of Geneva in the Ahdia-2 timeline. The first utopia occurs, fails. Ahdia tries again, older and wiser; she travels back to the convention, prevents the murder again and advises Ahdia-3 to do things differently. The second utopia rises and falls. Repeat a third time, Diana travels back again, advises Ahdia-4, and that utopia rises and falls again. Each utopia fails for their own reasons, as researched in the documentation. In the last attempt, Ahdia-5, our Ahdia, Diana allows Geneva to be killed and prevents Ahdia-5 from traveling back in time."

Coded: T-0648..T-0654 (THR-AHDIA-ITERATIONS x5, THR-UTOPIA-ITERATIONS, THR-GENEVA-ASSASSINATION), K-0509 (our Ahdia does not know Prime exists in Book 2), fact `series-utopia-count` = three.

**Same day, Joe, verbatim:** "I think it's also canonical to say that every timeline she jumps from immediately gets "erased" because Ahdia can only exist in one timeline, so doesn't exist in a multiverse." Coded: T-0655 on THR-AHDIA-ITERATIONS, fact `series-ahdia-timeline-erasure`.

**Same day, Joe, verbatim:** "Exactly. And in the last world, that's our (the reader's) reveal that Geneva was Bellatrix all along. Before Ahdia jumps again, Bellatrix reveals herself, saying... something--look for this, at least something was decided as the working idea for why she reveals herself and how it influences Diana." Coded: K-0510 (reader learns, via the last utopia). What she says is NOT ruled. Paperwork coded as plan rows on THR-BELLATRIX-RETURNS-AS-GENEVA: `book_2/planning/Time_Loop_Utopia_Iterations.md:93-134`, `Book_2_Structure_v1.md:150`, `Synthesis_Time_Loops_and_Chess.md:45`.

**Same day, Joe, verbatim:** "What Diana doesn't know, what Bellatrix does not reveal is that she was once Naima, too, Diana's mother." Coded: K-0511, new code SEC-BELLATRIX-IS-NAIMA (Diana does not know).

**Same day, Joe, verbatim:** "Okay, back to Bellatrix now. Why would she want Diana to allow Geneva to be killed? Trace it back further, apparently she came back to Earth as Geneva Windrow, and she has to be arrive on Earth at some point AFTER Naima is recalled for aforementioned reasons of preserving Ahdia and Firas's existences as they were when she left them; this itself invites philosophical musings about self and existence that we can keep in mind. At the heart of things, Bellatrix is deeply confused and is trying to make sense of trauma and loss in ways only an extradimensional being without guidance is tasked with navigating human emotion and experience; the joke is all she needs is a good therapist." Coded: T-0659, T-0660. The opening question is open, not ruled.

**Same day, Joe, verbatim:** "Okay, here's the problem with much of what you just said: Bellatrix is the mastermind of book 1; Kain is her puppet. Her plan makes almost no sense in the way it currently sits and that's the main structural weakness of the series. Why is she empowering Kain by giving him endless clone avatars of himself? Research the notes, I recall some ideas being recorded." Coded: T-0661 on new THR-BELLATRIX-RUNS-KAIN. The why is OPEN. Five ideas from the notes coded as plan rows T-0662..T-0666.

**Same day, Joe, verbatim:** "One thing to keep in mind--in Diana's prime timeline, book 1 still happens. The only place where it diverges is Windrow's survival. The question is, is Windrow's assassination planned? Who is the triggerman? I think that was also partially detailed previously. Was it CADENS?" Coded: T-0667 (Book 1 common to all timelines). Shooter and planning are OPEN. Notes coded as plan rows T-0668..T-0671 on THR-GENEVA-ASSASSINATION.

**Same day, Joe, verbatim:** "It just needs to track, and the less convoluted the better. I think it only makes sense that the assassination in the prime timeline wasn't part of Bellatrix's plan. Perhaps Bellatrix's plan was to reveal herself to Ahdia once a successful utopia was in place, to then be able to say to Ahdia and Firas (who she cannot save from his choices at the end of book 1 to sacrifice himself) sorry and here's my recompense for my absence and deception, a perfect world. It's misguided and heavy-handed but that's how people with no emotional intelligence would view it." Coded: T-0672 (the assassination was not her plan). NOT coded, a "perhaps": her plan was to reveal herself to her children once a utopia stood, as her apology.

**Same day, Joe, verbatim (an idea, not coded):** "Here's an idea. The Ahdia-5 timeline is the only one where Bellatrix deploys Kain--Bellatrix also learns from the previous timelines and takes away that perfection requires an agent of opposition. People kill themselves when there are no problems. This is like her introduction of a predator to an ecosystem that's being overrun by another species; also short-sighted solution to a more global issue." Page checked against it: Book 1 ch30:395-449 (the tanks; "Forty-seven was our best integration... Years of work").

**Same day, Joe, verbatim:** "I did say that Bellatrix won't go further back in time than when Naima was recalled. So everything after that is fair game. The fork from Geneva's assassination is there but it's a nexus point, while all other points before that are "negotiable". We can say, for some reason, while all other things vary, the one constant is the murder of Geneva Windrow; disallowing that throws all into their own kinds of ruin." Coded: T-0673, T-0674.

**Same day, Joe, verbatim (a lean, not coded; earlier today he ruled Faraz's present identity withheld):** "Who wants her dead in every timeline? I can't help but say it's Faraz as Dr. Jericho, motive pending." Page checked: Book 1 ch2:7 (Faraz and Naima, "ancient art and antique specialists and collectors"), ch17:173-185 (Jericho, museum artifact expert; the Heart "Recovered from a dig site in the Maghreb"), ch21:15 (Firas suggests rescuing him).

**Same day, Joe, verbatim:** "Well, no, not exactly. I'm with you up to "they disagree about how to love them." Bellatrix returns as Geneva Windrow the first time, Ahdia Prime's timeline. The question is why, at least what is her motive to return? It should be that it was against the wishes of the conclave of the superiors--they recalled Naima and Faraz because they deemed their mission was over, they've gathered sufficient evidence for what they were initially sent for to Earth. Naima jeopardizes the findings or the resources gathered from their deployment by going back to Earth. She can't go back as Naima because--reasons, TBD. Her only recourse is to return to Earth in a different genetic avatar, designated as Geneva Windrow, a human construct that is in her teen years (older than Ahdia by a few years). Faraz objects but Naima does it anyway. Now, having returned to their true extradimensional forms, they are no longer lovers, they don't have the language/substrate to feel and behave as such; but something lingers from their experiences on Earth that neither are equipped to grapple with." Coded: T-0675..T-0679, fact `series-geneva-age-on-arrival`. Rejected by Joe: Claude's "he has accepted it / watches over them" motive for Faraz. TBD: why she can't return as Naima.

**Same day, Joe, verbatim:** "This has to also tie to Dr. Raz Jericho and his motives. I've been writing him as the Dr. Doom of the Go Squad universe. He has grand ambition--he wants to rule Earth because maybe he discovers something about it that can make him usurp the Conclave of Superiors." Coded: T-0680 on new THR-JERICHO-AMBITION (the "maybe" reason noted, not settled). Notes coded as plan rows T-0681..T-0683 from `7_characters/arcs/Rahs_Jericho_Arc_Tracker.md`.

**Same day, Joe, verbatim:** "It think Raz Jericho has to be the shooter--he becomes the chief science officer of CADENS so he'd have access to the FAERIS drone teleportation tech." Coded: T-0684, T-0685, K-0512 (new SEC-JERICHO-IS-THE-SHOOTER). Settles who fielded the sniper's tech (open since 2026-09-07, #16). Whether Jericho is Faraz remains a lean, uncoded.

**Same day, Joe, verbatim:** "This might need adjustment. The Helminth, I think should be kind of like a blue whale to humans; massive, inaccessible to relate, and driven by instinct and natural purpose. The Helminth devouring worlds is part of fundamental astrophysics or something, just on a scale too large for humans to comprehend." Coded: T-0686 on new THR-THE-HELMINTH; profile notes as plan rows T-0687, T-0688. The profile (`7_characters/profiles/The_Helminth.md`) still says "not a creature"; not edited.

**Same day, Joe, verbatim:** "The Helminth IS a giant tardigrade, not the thing that deploys tardigrade agents." Coded: T-0689; plan row T-0687 marked superseded_by T-0689.

**Same day, Joe, verbatim:** "I think we need to refine this to make the hyper seed something more than that. Let's talk about they hyper seed and what it is. To that effect, what is a time crystal and is that something we can incorporate instead of just space magic rock" and then, after the time crystal was explained, "Yeah but what makes it more than a time crystal? We can imbue it with some kind of property that the conclave of their society adds,." Coded: one ruling row on ITM-HYPER-SEED (time crystal plus a Conclave-added property; the property is open).

**Same day, Joe, verbatim** (on Bourn's line "There was a confrontation. An explosion." at Book 1 ch14b:185): "Explosion in Montana? I don't recall describing an explosion." then, shown the line, "That actually still works. The children were at the campsite while all that may have occurred." Coded: one ruling row on THR-BACCHUS-PARENTS. The line stays as written.

**Same day, Joe, verbatim (labelled by him as his latest idea; logged, not coded):** "Okay, here's my latest idea: The conclave does use the hyper seeds as chum to keep the Helminth at bay. Earth is just seemingly another on the long line of these. Installing a hyper seed on a planet requires a team of surveyors to maintain and protect it on said planet until the Helminth arrives, in which they extract and move the hyper seed to the next planet." Claude's "anchor" property was offered before this and is not adopted.

**Same day, Joe, verbatim** (asked: one Seed moving planet to planet, or several each with its own crew?): "Several, like infinity gems". Coded: a ruling row on ITM-HYPER-SEED, fact `series-hyper-seed-count`.

**Same day, Joe, verbatim** (asked whether each Seed carries its own power, Ahdia's being time, and whether the Tamois Heart could be one): "Yeah, I think that's what I've always envisioned in some form but couldn't exactly pin down. But that isn't very important now. I think the mechanics of this determines everything else and it's coming together a bit clearer now." Logged as a soft yes he set aside; not coded.

**Same day, Joe, verbatim** (after three suggestions for how a utopia could avoid the Helminth): "Yeah, so Bellatrix sees Geneva as a way to recreate the conditions for the Conclave to emerge on Earth. Maybe this is what Faraz wants to prevent--I just want Faraz's ambitions to be grandiose and self-serving whatever it is. He should also be affected by being a parent but differently than Bellatrix." Coded: T-0691, T-0692. Earlier in this exchange he asked, "The helminth's arrival could be avoided somehow with a utopia maybe? ideas?"

**Same day, Joe, verbatim:** "Faraz sees Earth as a potential carrot to dangle in front of a horse to control it, never giving it the carrot." Coded: T-0693 on THR-JERICHO-AMBITION. The horse is not named.

**Same day, Joe, verbatim:** "Ahdia being imbued with the hyper seed is also a nexus event (but don't call it that because I think Marvel uses that in their movies)." Coded: T-0694. Two constants now: Geneva's murder and Ahdia's bonding with the Seed. Term rule: avoid "nexus"; use "constant".

**Same day, Joe, verbatim:** "Actually, Geneva always being shot is not a given--it only happens everytime because Faraz/Raz makes it happen". Coded: T-0695 (T-0674 marked superseded), K-0513 new SEC-JERICHO-IS-FARAZ, coded because he now names them as one person; told him so he can correct it.

**Same day, Joe, verbatim:** "Yeah, I mean, that's how we used the basis for the rest of it. so rule it, Jericho is Faraz, late arc reveal". RULED. Coded: K-0514 (reader learns, late arc, not placed), PROMISES `jericho-is-faraz-reveal` (open).

**Same day, Joe, verbatim** (to "three hidden-in-plain-sight reveals, spaced apart: Geneva is Bellatrix first, Bellatrix is Naima after that, Jericho is Faraz late"): "ok. we'll go with that\". Logged as his acceptance of that order; rows already exist for each reveal (SEC-GENEVA-IS-BELLATRIX, SEC-BELLATRIX-IS-NAIMA, SEC-JERICHO-IS-FARAZ).

## Carried over from other threads (2026-12-19 to 2026-12-25), verbatim from project memory

These are Joe's words from earlier threads in this project, as recorded at the time in project memory (ahdia_arc, series_arc, book1_story_decisions). They are copied here so that every ruling row in the ledgers can be checked against a log.

- 2026-12-19, on the Book 1 ch21-22 mansion raid: "I hate all this. We need to start over"
- 2026-12-20: "Instead of this early on, start smaller, like a regime army succumbing to a protest despite superior numbers."
- 2026-12-20: "exile island reveal is how book 2 ends"
- 2026-12-20: "Ahdia doesn't collapse. She's just exhausted from overworking, not in medical peril."
- 2026-12-20: "Tess brutalizing Webb happens later."
- 2026-12-20: "This is supposed to be a late arriving unexpected save."
- 2026-12-20: "Like book 2, book 4 (formerly book 3) is likely going to get split into two books (4 and 5)."
- 2026-12-20: "It's likely for the subsequential plans to do the same"
- 2026-12-20: "After ahdia is lost to the dimensional rift, she's presumed dead again, and we don't return to her until it's time, when it's least expected."
- 2026-12-20: "We aren't entirely without ahdia. Diana is ahdia-prime after all and she's got a much better handle on her powers to help the go squad."
- 2026-12-20: "It's where things could start feeling like the series is jumping the shark. Gotta be careful. But it's where the Geneva revealed to be Bellatrix earns its place."
- 2026-12-20: "potentially a dozen books"
- 2026-12-25, Book 1: "she gains her powers, she uses them surreptitiously, mostly due to a sense of self-worth and overcompensation, but is saved in the last minute from sacrificing herself for this self-martyrdom by her brother, and not before she (we) get a glimpse of Bellatrix."
- 2026-12-25, Book 2: "she hasn't stopped, just got better at hiding it--she goes on a secret operation by basically extorting Ryu into helping her with CR-7 treatments and Intel, while tricking the Go Squad (and the reader) into thinking she was just down and out after the assassination of Geneva Windrow early in book 2. She's fridged for the story but only because she's been running a global political cleansing campaign that comes to a head when Ruth stumbles upon her secret when she unexpectedly pays Ahdia a visit one night, finding her exhausted on her bed watching reality TV. While she's tucking her into bed, she eventually can't help but hear the bizarre things being said on the TV show that she was initially barely aware of; they're the missing despots and monarchs of corrupt regimes that have evidently been gathered in a "Real World" style reality show on a tropical island, not unlike Survivor. End of book 2, even before Ahdia wakes up."
- 2026-12-25, Book 3: "Book 3 starts with the telling of Ahdia's secret campaign, how she came to the conclusion of gathering them on an island, using the FAERIS drones as cameramen. Ruth redeems herself from book 1 by not keeping Ahdia's secret from the rest of the team. Ahdia reveals that she tried taking Kain but when she brought him to the island, he melted; he's a genetic clone, one of countless clones of Kain that have been decoys since the beginning. I don't fully remember what happens but by the end of book 3, Ahdia is, for some reason, in a distraught state of desperation, and she tries to time travel by slowing time and then running as fast as she can, just enough to be faster than the speed of light. Right before she achieves it, she's knocked down by someone, revealed none other than herself. End of book 3. It's Ahdia-Prime."
- 2026-12-25, Book 3 ending: "the idea of time traveling is hinted at and Ryu (and/or others, maybe Jericho) warn her that that's not a solution and it's more likely to just displace her in time than to be able to change anything. She can't stop thinking about it--which is why the last scene of the book would land as a moment built up, interrupted by the completely unexpected."
- 2026-12-25, Book 3 middle: "a chasm" / "For now, it's enough to know what the shape of it is, not exactly what it is, which is best built off the other story threads."
- 2026-12-25, Book 4: "book 4 opens with Ahdia prime standing over Ahdia... by the end of book 4, she's been stranded in the between, where Bellatrix emerges from a dimensional rift caused by a TRIOMF funded mini-sun--right?"
- 2026-12-25, Book 5: "The AR-Ryu and Ahdia love story--by the time she returns to Earth, and is within range of Ryu, her AR-Ryu's battery died right before, showing no upload over the past (x amount of time) that Ahdia was trapped in the between. AR-Ryu effectively died and Ahdia's feelings for Ryu are strangely not for him."
- 2026-12-25: "No, that's dumb. AR-Ryu and Ryu never meet. That exchange would have never happened. That's AI slop that made it in."
- 2026-12-25, Book 6 opening: "Ahdia does parkour training with Korede." / "they're training together, not learning from him"
- 2026-12-26: "Add the childhood flashback as a scene to eventually add somewhere, currently TBD."

## 2026-12-26 — Codify the whole bible, one category at a time (and the DM answers only from it)

**Joe, verbatim:** "I think we have enough for the foundation. But let's talk about dM protocols and the fact that you have to justify everything adherent to the established universe Bible that I can only assume has been completely and properly codified."

**Joe, verbatim:** "Okay, so first list all the code categories because I feel like you always take shortcuts when I say codify everything and unless I do everything systematically, that will always be the case."

**Categories he added, verbatim, same day:** "you should also codify chapters and knowledge states" / "chapters, books, timeline position" / "is age part of characters? If not, it should be a sub category" / "Setups and payoffs should also be codified" / "romantic arcs? Arcs in general?" / "Health and vitality stats/descriptors" / "idk if this is tracked or not but every line of dialogue should be codified, by character, theme, mood/tone, setup and payoff, etc."

**How, verbatim:** "Go through each one individually to tag everything respective to each category." then "Just keep going until it's all done and ready to start the campaign the way it was always meant to."

**Term rule, same day:** a fixed point across timelines is a "constant". The word "nexus" is filed as WRD-NEXUS, banned, zero hits in the prose today.

**What was built for it (crew, veto open):** the registry in `ledger/codex/INDEX.yaml` gained characters, mechanics, a watched word, and three new sections (locations LOC-, organizations ORG-, timelines TL-). New ledgers: BOOKS, CHAPTERS, CHARACTER_FACTS, CHARACTER_STATES, KNOWLEDGE_STATES, RELATIONSHIPS, CHARACTER_ARCS, MECHANICS, LOCATIONS, ORGANIZATIONS, TIMELINES, POWERS, HEALTH, CONSTRAINTS, BIBLE_INDEX (every line of the planning files under the codes it names), and a full DIALOGUE_BANK. Four strengths of row: page (Book 1 v1.2), ruling (his words in a log), draft (Book 2 draft pages), plan (a planning file's line, "per the files"). `rows.py check` proves every quoted row sits where it says.

**Same day, on the code system itself (a question and a hold, not a ruling):** Joe asked, "Would a dewey decimal-inspired system be more effective?" Offered: keep the named codes and add a numbered class table with sub-classes over them, plus a coverage report. Joe: "Yeah, just do what we initially had you doing, finish that up and then we'll evaluate". Nothing was renumbered. `ledger/tools/coverage.py` prints the 27 categories with live counts for that evaluation.

## 2026-12-26 — Victor and rebar

**Joe, verbatim (during the test DM run, after the DM gave Victor's trigger as "the grip shaped for rebar"):** "The whole rebar thing shouldn't necessarily be his "thing". It was just what he used in book 1."

**Coded:** POWERS PW-0040 (CHR-VICTOR, ruling) and a ruling row on ITM-VICTOR-REBAR-STAFF. The Book 1 page rows stay as they are (16:59 the grip, the staff in ch11 and ch25-30). The campaign player brief no longer names rebar as his trigger.

## 2026-12-27 — DM note: Jericho named in Book 2

**Joe, verbatim:** "Dm notes, include a scene where dr. Jericho is at least name dropped as the CADENS chief science officer."

**Coded:** a ruling row on THR-JERICHO-AMBITION for Book 2 (chapter not placed), and a DM note at the top of the campaign log. Which scene is not ruled.

**Joe, same day, asked whether he had a scene in mind:** "I don't. Try to make it somewhat load bearing."

**Coded:** a second ruling row on THR-JERICHO-AMBITION: the mention of Jericho as chief science officer must have something in the plot depend on it. Placement is for the DM to propose.

## 2026-12-27 — Book 2 campaign restarts on the 17-move game

**Joe, verbatim:** "The wild swings of win percentage could make for a different source to build from. Restart, using this." Asked which book: "Yes book 2." Asked who White is: "Go Squad, black"

**Coded:** BOOKS B-0050 and B-0051. The win percentages are computed (Stockfish 16), not Chess.com's. Who White is was not stated; the DM reads it as the other side (Bellatrix and Kain) until he says otherwise. The earlier instance 1 log, the 12-instance list and all rulings are kept.

**Joe, same exchange, on the squad as Black:** "They lose by the end"

**Coded:** BOOKS B-0052.

## 2026-12-27 — Campaign method: play it all out first, chop into chapters afterwards

**Context:** the ten instances were played, one sample chapter was assembled from raw steward text and edited (past tense, third person, omniscient), and a fresh reader reported that it read as a roll call and stopped instead of ending.

**Joe, verbatim:** "I think we need to move away from the chapter structure and just play out the campaign. And then once we have the whole campaign, we can chop it up."

**Coded:** BOOKS B-0053 (method). Chapters are cut from the finished campaign afterwards; play is not shaped to chapters. How the continuous play runs (replay from the start, or play out inside the ten instances already logged) is not ruled.

## 2026-12-26: Ahdia's side of the campaign is held for Book 3

**Context:** the finished campaign record carried Ahdia's hidden campaign in her steward's turns. Joe asked whether she gets scenes in this book that should be reserved for Book 3.

**Joe, verbatim:** "Remove the entirety of ahdias steward contributions, to be used in book 3." Then, on where it starts: "After Geneva's assassination."

**Coded:** BOOKS B-0054 (Book 2) and B-0055 (Book 3). Instance 1, the assassination itself, keeps her turn. Turns by other stewards that show her side were not ruled on and stay where they are.

**Joe, same exchange, on why:** "It's about knowing what to withhold from the reader at a given point in the story."

**Coded:** BOOKS B-0056. The DM applied it to 25 turns by Ryu and Bellatrix and one by Eidolon that show Ahdia's hidden side; they are set aside with hers (the choice of turns is the DM's, listed in campaign/continuous/withheld_turns.txt). Whether Bellatrix's turns that give away Geneva are held back too is not ruled.

## 2026-12-26: The Book 2 draft and the campaign are combined, as a trial

**Context:** Joe asked, "Are we keeping the previous draft prose? The protest scene?" The DM proposed: keep the riot as the opening with Ahdia moved to the MCC; keep the draft's shooting, alley, patrol mob and protest night; move Ahdia's own scenes after the shooting to Book 3; sort the quieter chapters scene by scene; let the campaign supply what happens between.

**Joe, verbatim:** "Yes, try that"

**Coded:** BOOKS B-0057. It is a trial, so the draft files in 6_manuscript/book_2 are unchanged. The assembly is in 5_story_bibles/agent_scaffolds/campaign/combined/. Where each scene sits, and which quieter scenes are kept, are the DM's choices and not ruled.

## 2026-12-26: Korede is not on the Go Squad in Book 2

**Joe, verbatim:** "Korede is not on go squad yet. He should barely be in it unless plot centric"

**Coded:** BOOKS B-0058. Applied to the combined Book 2: his patrol lines in draft chapter 5 go to Leah or Victor or come out, and his own campaign turns are kept only in six beats (records the shot, posts it, hunted at the vigil, brings the crowd to the academy, finds the cuff, films Kain's hands). Which beats count as plot is the DM's reading.

## 2026-12-26: No guns

**Context:** Joe quoted the draft's chapter 1 paragraph that puts Night Knight on a rooftop "prone behind his scope" with "crosshairs drifting."

**Joe, verbatim:** "No guns"

**Coded:** BOOKS B-0059 and a ruling row on the squad's gear. Read as: Ben and the rest of the Go Squad don't carry guns. In the combined Book 2, Ben's scope is now binoculars, and the kid on patrol asks about his rooftop jumps instead of whether he is a sniper. The people they face (police, the shooter) are not covered by this reading.

## 2026-12-26: Ben carries nothing

**Context:** Follow-up to "No guns," about Ben (Night Knight) on the rooftop.

**Joe, verbatim:** "Doesn't carry anything."

**Coded:** BOOKS B-0060 and an ITEMS ruling row. Replaces the binoculars swap logged just above. Read as: as Night Knight, in the field, Ben carries no gear at all. In the combined Book 2 his binoculars, his scanner (ch. 5) and his zip-ties (ch. 11, 12) are gone. His phone and notebook as a civilian investigator are left in, which is Claude's reading.

## 2026-12-27: Ben can have binoculars or a scope

**Context:** Adjusts "Doesn't carry anything." from the night before.

**Joe, verbatim:** "He can have binocs or just a scope"

**Coded:** BOOKS B-0061 (supersedes B-0060) and an ITEMS ruling row. Read as: binoculars, or a scope with no gun attached, are fine; the rest of "Doesn't carry anything" stands, so the scanner and zip-ties stay out. The combined Book 2 uses binoculars.

## 2026-12-27: The Go Squad's identities stay secret in Book 2

**Context:** Joe asked how Kain knew who the squad were in the campaign, then what tied those people to the Go Squad. Claude proposed that the squad show their bare faces the night before the election.

**Joe, verbatim:** "Nothing ties what kain knows as go squad. And why are you trying to preserve that he knows"

**Joe, verbatim:** "You have them revealing their identities to the city?? That's a hard no."

**Coded:** BOOKS B-0062 (the city never learns), B-0063 (Kain doesn't know in Book 2), and two KNOWLEDGE rows on SEC-GO-SQUAD-IDENTITIES. Read as: Kain goes after Leah, Victor, Ben, Korede and Leta as ordinary people. In the combined Book 2 every bare-faced scene is changed so they sit and queue as Leta's friends (combined/secret_identities.py). Tess telling Leta privately is left in.

## 2026-12-27: The penthouse, no CADENS leave, and the HQ stays secret

**Context:** Joe questioned the campaign's meeting place (Ruth's apartment), Ahdia's "medical leave," and Kain posting the academy's address.

**Joe, verbatim:** "They can still meet at the penthouse. At least that's established. I don't know what a safe house is."

**Joe, verbatim:** "Go on medical leave? Did she join CADENS?"

**Joe, verbatim:** "Kain shouldn't either know or post the team's hq. Why?"

**Coded:** BOOKS B-0064 (the squad meets at the penthouse; no safe house), B-0065 (Ahdia is not CADENS staff, so no medical leave) and B-0066 (Kain never knows or posts the HQ). Applied in the combined Book 2 (combined/penthouse.py). Claude's choices to carry them out, open to Joe: Ahdia refuses an examination and shuts her own bedroom door while the squad uses the front room; Victor's children's class is at the community center; on the last two nights only Tess is on the ground, as Leta's girlfriend, and the others stay masked on the rooftops.

## 2026-12-29: The penthouse is the Go Squad HQ

**Joe, verbatim:** "The penthouse becomes the go squad hq after the end of book 1. nobody needs to refer to it, it's just treated as such."

**Coded:** BOOKS B-0067, LOCATIONS LC-0079. This settles where the HQ is from Book 2 on; the planning line that makes the academy the covert base (LC-0004) is overruled for that period. Applied in the combined Book 2 (combined/hq.py): the chapter 12 debrief moves from the academy to the penthouse, and lines that explain or offer the penthouse as a meeting place are cut.

## 2026-12-29: Book 2 belongs to Ruth

**Joe, verbatim:** "What is Ruth's story arc? I guess we need a new PGN to determine that, but book 2 is for all intents and purposes, the ruth show."

**Joe, verbatim:** "Right--so book 2, Ruth is exhausted when she pays Ahdia a visit at her penthouse. Why is she exhausted? Is she and her team spent? Licking wounds? What?"

**Coded:** BOOKS B-0068 (Book 2 is Ruth's book) and B-0069 (Ruth is exhausted when she visits). Why she is exhausted, and her arc, are still open.

## 2026-12-29: What the D&D dice are for

**Joe, verbatim:** "the d and d stuff is just to determine the condition in which characters arrive at the next point on the move map."

**Coded:** BOOKS B-0070. The dice do not make plot. The move map (studs pinned to moves, triplets, move ownership) sets where the story goes; the D&D play only settles what state each character is in when they reach the next point. The 17-move campaign was run without a move map, triplets or move ownership, so it does not follow this method.

## 2026-12-29: How Joe's Book 2 opens

**Joe, verbatim:** "mine started with a focus on the people of Caledonia and the actual protest march. The Go Squad don't make an appearance until the cops start assaulting the protesters."

**Joe, verbatim:** "Then we see them in action, and how they operate."

**Coded:** BOOKS B-0071. This describes Joe's own opening, which is not in the repo. Every chapter 1 in the repo opens on Ahdia at her screens (generated October 2025 per Chapter_1_STRUCTURE.md); Joe does not accept that opening.

## 2026-12-29: Cinematic, not interior

**Joe, verbatim:** "You were going more interior, I'm thinking more cinematic"

**Coded:** BOOKS B-0072. Said while comparing the repo's chapter 1 (Ahdia alone at her screens) and the campaign text (first-person steward turns) with his own opening (the people of Caledonia and the march, the squad entering on the action).

**Joe, verbatim (same exchange):** "The Go Squad arriving to kick ass in style is just more visually and emotionally punchy"

## 2026-12-29: The squad fights the police in the opening, on purpose

**Joe, verbatim:** "And, for people who just picked up book 2, the Go Squad are beating up cops. That's a massive wtf and on purpose. They're anti-establishment. They're vigilantes."

**Coded:** BOOKS B-0073. In the Book 2 opening the squad's first act on the page is fighting the police who are assaulting protesters. The shock to a new reader is intended. The repo's chapter 1, where the squad stands by as a "protective presence" and never fights police, does not do this.

## 2026-12-29: What a character dossier is

**Joe, verbatim:** "The dossiers should basically be every description of the character available. Nearly a book unto themselves each. 1000 words per character is horseshit"

**Logged as the standard for character dossiers and for anything a steward plays from.** A dossier gathers every description of the character that exists. The roughly 1,000-word steward files used for the Book 2 campaign do not meet it.

## 2026-12-29: Book 2's climax and thematic spine

**Joe, verbatim:** "This is why I asked what checkmate was. It needs to match how the book ends or at least the climactic moment. The climax is that Ruth accepts leadership and finally embodies it. Meaning the thematic spine of the book is what makes for good leadership, alongside grief and the things it makes people do; withdraw, overcompensate, or whatever else the various squad members exhibit."

**Coded:** BOOKS B-0074 (checkmate must match the book's ending or climax), B-0075 (climax: Ruth accepts leadership and embodies it), B-0076 (thematic spine: what makes good leadership, alongside grief and what it makes people do).

## 2026-12-29: The 17-move game is the series game; Book 2 needs its own

**Joe, verbatim:** "We don't have a PGN anymore because of my ruling about using this one as the one for the whole series arc. So we need one that reflects a somewhat muted victory--this is the empire strikes back good guys taking a beating book. The backdrop is a city protesting the police for the days and weeks this book takes place within."

**Coded:** BOOKS B-0077 (the 17-move game is the series-arc game, not Book 2's; this supersedes B-0050..B-0052 for Book 2), B-0078 (Book 2's game must show a somewhat muted victory after the good guys take a beating), B-0079 (backdrop: the city protests the police through the days and weeks of the book).

## 2026-12-29: Book 2's game

**Joe, verbatim, on the 36-move game he pasted on Dec 25 (White wins without checkmate after losing the queen), with the squad as White:** "fine, use it, reassign characters"

**Coded:** BOOKS B-0080. Game saved at 5_story_bibles/book_2/book2_game.pgn. Piece assignments proposed the same night are proposals until Joe ratifies them.

**Joe, verbatim (same night, on the pieces):** "pieces getting captured does not automatically equal character death. It could metaphorically mean anything we need it to."

Same policy as Book 1's ratified triplets (BOOK1_TRIPLETS.md: piece-fate is not character-fate). Applies to Book 2's game.

## 2026-12-29: One move at a time

**Joe, verbatim:** "I need you to do this one move at a time, because I should know better by now than to let you just run. You're not emotionally equipped to write a compelling story, merely a correct one."

**Working rule for Book 2's game:** one move per turn. Claude lays out what the board does on that move and stops. Joe says what it means in the story before the next move is touched.

**Joe, verbatim (move 1, on Black's reply):** "In this case, we don't need to know what black is doing, just that they're doing it, as far as what we write."

## 2026-12-29: Book 2 game, moves 1 to 5

**Joe, verbatim:** "So, it's a standoff of sorts--the calm before the storm, neither side really gaining an edge. So, five moves means five character moments."

Joe's reading of moves 1 to 5 of Book 2's game. Each White move is one character moment. Which characters is not yet ratified.

## 2026-12-29: Book 2 game, move 1 (d4) is Ahdia

**Joe, verbatim:** "okay, so Ahdia stepping into the center first can/should be considered metaphorical. She doesn't even need to be mentioned or the character that's focused in the prose--just that she's the center of the storm because she's the thing that is keeping everyone safe with her powers even if it's from the distance of the MCC on the roof of her penthouse."

**Coded:** BOOKS B-0081 (move 1 reading). LOCATIONS LC-0080 (the MCC is on the roof of her penthouse). This also ratifies the d-pawn as Ahdia's piece for move 1.

## 2026-12-29: Book 2 game, move 2 (c4) is Victor in the march

**Joe, verbatim (to the reading: the pawn that walks out unguarded beside Ahdia's is the march, with Victor among the people in the street):** "Yeah, that's fine. Victor is only known by returning readers as a member of Go Squad. Don't center him, just describe the community center director (or whatever) taking part of the protest."

**Coded:** BOOKS B-0082.

## 2026-12-29: Book 2 game, move 3 (Nc3); and how to exposit

**Joe, verbatim (to the reading: the knight is someone taking up a position behind the marchers and watching over them, Ben up high with binoculars, Leah possibly the same at street level):** "Fine. The way we exposit information like this is the trick, not making sure people follow. My preferred method is natural dialogue that explains things to readers, instead of narration. The trick is finding scenes and moments where they would say something that's helpful context for the reader while being believable they'd say that at that moment."

**Coded:** BOOKS B-0083 (move 3), B-0084 (exposition rule, series-wide).

**Joe, verbatim (same night, an idea for how move 2 plays; logged, not coded as a ruling because he said "could"):** "It could be Korede talking to Victor about Go Squad and whether he thinks they'd be for or against them as they're marching. This has the effect of both talking about necessary character stuff and introducing the concept of the go squad to new readers"

## 2026-12-29: Book 2 game, move 4 (e3) is Leta

**Joe, verbatim:** "Leta is fine--Tess only appears when the cops do. Or, she is there and she teleports away to get changed into her battlesuit to then engage with the combatants"

**Coded:** BOOKS B-0085. Move 4 is Leta's moment. Tess is open between two options Joe named: she appears only when the police do, or she is at the march and teleports away to change into her battlesuit and come back to fight.

## 2026-12-29: Geneva's speech is an anchor scene

**Joe, verbatim (on Geneva's speech before she is killed, as written in draft chapter 2 and 5_story_bibles/book_2/scenes/Geneva Speech.md):** "well that goes in."

**Coded:** BOOKS B-0086.

## 2026-12-29: Character arcs come before anchor scenes

**Joe, verbatim:** "we need each character's arcs. Those will determine anchor scenes"

**Coded:** BOOKS B-0087. Arcs as the 19 draft chapters have them were laid out for Joe in a document (not canon by themselves; draft source).

## 2026-12-29: A chapter holds a mini plot structure

**Joe, verbatim:** "I'm a firm believer that a chapter should contain a mini plot structure"

Context, his words the same morning about the draft's chapters 1 and 2 (about 8,700 and 10,900 words): "About 10k words in a single chapter is absurd"; "I bet there are currently chapters that are more than 4,000 words."

**Coded:** BOOKS B-0088.

## 2026-12-29: Book 2 chapter 1 is rewritten from Korede's perspective

**Joe, verbatim:** "Or reimagine how the plot is told. Let's rewrite the beginning. Ch 1. Korede's perspective. He's a fan of go squad, no idea who they are. That's just background. He's psyching himself up in the mirror, trying not to be scared, about the march."

**Coded:** BOOKS B-0089. Builds on B-0071 (opening = the people of Caledonia and the march; squad appears when the police assault the marchers).

## 2026-12-29: No drafting unless Joe says to draft

**Joe, verbatim:** "I don't want you to draft anything unless I specifically tell you to draft"

Working rule for collaborators (no ledger row). No prose drafts and no offers to draft.

## 2026-12-29: Book 2 chapter 1 is a vignette; its start and end

**Joe, verbatim:** "It's like a vignette. Chapter 1, a youth who is forced to do things for justice and rights. is terrified and really shouldn't even be in that position. And maybe this will give you a peek into how I think about things. The end of the chapter now is the next consideration. Bridging the gap is what the discovery in conversation is about. the Ghost Squad appears in the most dire moments where he feels like he's on his own and getting attacked, nearly killed by the police in riot gear."

("Ghost Squad" read as Go Squad; sent from his phone.)

How he works a chapter, from this: fix where it starts, then where it ends, then find the middle with him in conversation.

**Coded:** BOOKS B-0090, B-0091.

## 2026-12-29: Book 2 chapter 1, the bridge

**Joe, verbatim:** "The bridge is the important part here. It has to accurately take us through the terrifying moments before essentially going into battle. trying to negotiate with himself about not going. It's not his problem. But then we dropped the information that his sister is organizing it, which gives us exposition, but also motivation."

**Coded:** BOOKS B-0092.

## 2026-12-29: Idea (not ruled): Korede streams or records himself in chapter 1

**Joe, verbatim:** "who could be streaming or recording himself with his phone to broadcast. Maybe he does have followers. I don't know. It's something very Gen A thing to do. In the past, it might have seemed like virtue signaling, but for his generation, it's just what one does."

Logged as an idea ("could", "maybe", "I don't know"). No ledger row until he settles it.

## 2026-12-29: Book 2 chapter 1, the march itself

**Joe, verbatim:** "take him through the actual march, which would be hours starting from midday to the evening, where they are then confronted by the cops. About a mile before the incident, Lita, who is leading the march, told everyone now's your chance to leave. And most of everybody who followed in the march leaves, only a handful remain to continue the march, essentially knowing that the cops are going to detain them. They still have numbers, but not as nearly as much as when they started the march."

("Lita" = Leta; sent from his phone.)

**Coded:** BOOKS B-0093, B-0094.

## 2026-12-29: Book 2 chapter 1, the kettle and the pile

**Joe, verbatim:** "Cops use a kettling strategy to surround them. E is in the bottom of a pile of these cops and protesters, and he sees the sky but can't breathe, and we use that as imagery of essentially a light at the end of a tunnel. He thinks he's about to die, and then lo and behold, someone saves him. Guess who?"

("E is" read as "He is"; sent from his phone. Who saves him: Joe has not said yet.)

**Coded:** BOOKS B-0095.

## 2026-12-29: Book 2 chapter 1, Korede and Victor on the march; no telegraphing

**Joe, verbatim:** "He marches alongside Victor, though, before all that happens, who talks to him, and he says things about Go Squad, and Victor acts like he has no idea what he's talking about. Of course, if I don't mention it, you're going to telegraph it. So for the reader, Victor is just who he says he is. And the only people who would know he's Crimson Sable is people who read the first book. Otherwise, we just treat him as another npc."

This settles the idea logged earlier (Korede talking to Victor about the Go Squad while marching) as part of chapter 1.

**Coded:** BOOKS B-0096, B-0097.

## 2026-12-29: Book 2 chapter 1, two voices; Leta at the bathroom door

**Joe, verbatim:** "The way he talks on camera is different than the way he talks to Victor. Also, at this detail, after he strikes himself up in the mirror in the bathroom, he comes out and leads us waiting for him, and ready to go a little brother and cut to the march."

(Sent from his phone. Read as: after he psychs himself up in the bathroom mirror, he comes out and Leta is waiting for him, "Ready to go, little brother?", and cut to the march.)

**Coded:** BOOKS B-0098, B-0099.

## 2026-12-29: Book 2 chapter 1, the city on the march; Detroit as the stand-in

**Joe, verbatim:** "During the march, we describe the city, describe the worst developed parts of Detroit as the stand in, juxtaposed by the gentrified, which symbolizes the disparity in class."

**Coded:** BOOKS B-0100, LOCATIONS LC-0081.

## 2026-12-29: Korede's two voices in chapter 1 are code-switching

**Joe, verbatim (after Claude's evaluation called it "two registers"):** "You missed the code switching that he does."

Clarifies B-0098: the difference between how Korede talks on camera and how he talks to Victor is code-switching, and it is to be written as that.

## 2026-12-29: Book 2 chapter 1 ends on "No better place!"; chapter 2 opens on "no better time"

**Joe, verbatim:** "end the chapter with Coridi getting pulled out from the dog pile of people. He's disoriented, but hears someone yell, "No better place!" Chapter 2, start with the answer to that "no better time." That's the battle cry of the squad that is established in Book 1. And then we get immediately into describing the team coordination, powers being used, the myth coming to life in front of his eyes."

("Coridi" = Korede; sent from his phone.)

**Coded:** BOOKS B-0101, B-0102.

## 2026-12-29: Book 2 chapter 2 ending

**Joe, verbatim:** "Chapter 2 ends with the squad having completed their work and leaving the protesters able to escape detainment from the riot gear cops."

**Coded:** BOOKS B-0103.

## 2026-12-29: Book 2 chapters 1 and 2 together are move 1 of the game

**Joe, verbatim (after laying out chapters 1 and 2):** "And all that can still count as the opening move of the chess match."

So a move on the board is not one chapter; one move can span several chapters. Move 1 (d4, Ahdia unseen at the center, B-0081) covers chapter 1 (Korede, the march, the pile) and chapter 2 (the squad in action, the protesters get away).

**Coded:** BOOKS B-0104.

## 2026-12-29: Method: after a move's chapters are laid out, weigh the move

**Joe, verbatim:** "This is where we refer to the movement where we determine the importance of the move and how it impacts the overall. That is key to using this method."

Method step: once the scenes for a move are laid out, go back to the move on the board and determine its importance and how it affects the whole game.

**Coded:** BOOKS B-0105.

## 2026-12-29: The d-pawn can carry Korede's Book 2 arc; Korede is a developing character

Asked whether the d-pawn by itself (out first on move 1, stands 17 moves, acts once on move 18 and is captured, absent for the second half) could represent Korede's arc.

**Joe, verbatim:** "That's fine. He's not the main character. He's a developing one. He will eventually join the squad, not even in the next book. think by the time he's no longer on the board. And we can also fix that with the triangulation, the triplet pieces, that is. But even if we don't, his story, at least his part in it, can end there."

**Coded:** BOOKS B-0106, B-0107. (His other two triplet pieces are not chosen.)

## 2026-12-29: When Korede learns who the Go Squad are

**Joe, verbatim:** "He discovers who the go Squad are, at least who Tess is, when his sister dies in book 3. But that's the extent of his development as far as joining the team goes."

So through all of Book 2 Korede does not know who the Go Squad are, Tess included.

**Coded:** BOOKS B-0108.

## 2026-12-29: Method: understand each move's impact so it can be represented by metaphor

**Joe, verbatim:** "Back to the move list in the map of events. we need to understand the impact of every move so that we know to metaphorically represent it. The extent of the metaphor is unlimited. It just needs to reflexively impact the next move or the overall game. Kind of like studying the strategies of old civil wars or something and trying to tell a story about how this event eventually came back to bite them or allowed an opportunity to emerge or something. That's supposed to be what this method should naturally provide."

**Coded:** BOOKS B-0109.

## 2026-12-29: Book 2 as a whole: the beginning and the ending are the same struggle

**Joe, verbatim:** "Okay, so let's take how I approached chapter 1 and apply it to the whole book. We know what the beginning is now, and the ending is essentially the same struggle that Paridi is demonstrating, but Adia executes it to the fullest, beyond the fullest, because she goes to the extent of becoming the benevolent dictator, using her powers for good, but morally and ethically and philosophically dubious."

("Paridi" = Korede, "Adia" = Ahdia; sent from his phone.)

Whole-book method: fix the start (chapter 1), fix the end, then find the bridge in conversation.

**Coded:** BOOKS B-0110.

**Joe, verbatim, correcting Claude's summary of B-0110 ("someone who went all the way"):** "Doesn't go all the way. She goes way past it."

## 2026-12-29: Book 2 is partly a mystery box; Geneva's assassination by chapter 3 or 4

**Joe, verbatim:** "The book, in my mind, is also sort of a mystery box in that we don't know who assassinated Geneva, and so that has to happen fairly early. I think chapter 3, maybe chapter 4 at the latest."

**Coded:** BOOKS B-0111.

## 2026-12-29: Book 2: why CADENS cannot investigate Geneva's killing; Bourn comes to Ruth

**Joe, verbatim:** "This is how we also fold in cadence who can't investigate it themselves because of the hint that fairies' drones were used to teleport the shooter in and out of the scene. Director Harriet Bourne, also known as Overseer, approaches Ruth through back channels, asking her for the squad's help. He doesn't know who she can trust on the inside."

(Sent from his phone: "cadence" = CADENS, "fairies' drones" = FAERIS drones, "He" = Bourn, she/her.)

**Coded:** BOOKS B-0112, B-0113.

## 2026-12-29: Book 2 red herring: early suspicion falls on Tess

**Joe, verbatim:** "There's also a chance to introduce some red herrings. The squad member most likely to be considered a suspect is Tess because of her usage of the drones for teleportation. So if we can manage to initially draw some suspicion to her, that would be just fun to do. Also useful."

Red herring assigned by Joe.

**Coded:** BOOKS B-0114.

## 2026-12-29: Ben's Book 2 storyline: he investigates the assassination

**Joe, verbatim:** "Ben's storyline is supposedly about investigation. I think we've drifted from what the investigation is supposed to be about. He is investigating the assassination through his connections and methods, and it just happens to lead to situations where his political convictions are challenged."

**Coded:** BOOKS B-0115.

## 2026-12-29: Ben follows the money; the others may branch off to find who did it

**Joe, verbatim (after being shown that in the draft the shooting drops out of Ben's hands from chapter 6):** "He truly drops out of his hands, but he is following the money. So it tracks. It could just be the job of the other members of the squad to figure out who exactly it was, branching off into their own parts of the investigation."

Refines B-0115: Ben's part of the assassination investigation is the money trail, and the draft's direction for him stands. The split among the others is "could" (idea, not ruled).

**Coded:** BOOKS B-0116.

## 2026-12-29: The convergence of everyone's investigations is a moment Joe values

**Joe, verbatim:** "Moment everybody's investigations and character arcs merge to coalesce everything is one of the moments that I think were powerful in the early drafts."

In the draft this is chapter 16 ("Team Convergence"), set up by the near-misses in chapter 13. Logged as his assessment; he has not yet said "goes in," so no anchor row.

**Joe, verbatim, on that convergence as written in draft chapter 16:** "Yeah, but the way it's currently written is very telly, not showy, so we should reimagine that."

**Coded:** BOOKS B-0117.

## 2026-12-29: OPEN: who shot Geneva

**Joe, verbatim:** "Thing is, we don't know, or I haven't decided who the shooter actually is."

Open, his to decide. Do not assign a shooter in any plan, map or scene. (Per the files, a December 2025 session note has the shooter as an unknown who appears in every iteration and eludes even Bellatrix, with Joe quoted: "This works because it suggests whoever the shooter is, they too can elude someone as powerful as Bellatrix." That is a planning note, not a ruling.)

**Joe, verbatim, on that planning note and the shooter (ideas, kept open on purpose):** "I mean, that's a pretty cool platform that you can use. It can pay off. Probably Jericho, but he really knows. Maybe that's too obvious and the twist could be one of the audio timelines. I don't know. I really don't know. But it's good to keep open in that way."

(Sent from his phone. Read as: "Probably Jericho, but who really knows", and "one of the Ahdia timelines", meaning an Ahdia from another timeline. Readings, not confirmed.) No ledger row: undecided by his own word.

(Joe confirmed both readings with a thumbs-up, 2026-12-29: "who really knows" and "one of the Ahdia timelines".)

## 2026-12-29: Ruth's Book 2 arc: steps up, ultimately fails, is bailed out by the enemy's mistake

Shown the board's ending (her rook forced in at 29, the lead lost at 30, the last check only winning because Black blunders in reply):

**Joe, verbatim:** "So she steps up as a leader, but eventually, though, ultimately fails. And the only thing that bails her out is the enemy made a mistake. She feels doubt about her leadership, even though everybody still gives her credit for the success of the team. That can be how she enters Ahdia's room at the end of the book."

Adds to B-0075 (climax: Ruth accepts leadership and embodies it) and answers the open question under B-0068/69 (the state Ruth is in when she visits Ahdia).

**Coded:** BOOKS B-0118, B-0119.

## 2026-12-29: The unassigned moves are for side characters' side missions

**Joe, verbatim (shown the moves with nothing on them yet):** "That's why we have all of these side characters to give them side missions that are still load bearing."

**Coded:** BOOKS B-0120.

## 2026-12-29: Tess's Book 2 storyline; tied to Leta's and to Korede's

**Joe, verbatim:** "Tess's storyline takes us to the setup of the emotional loss for when Lita is murdered. So our story arc and Lita's are tied, and it's about also fleshing out the police chief Whitford stuff. Her storyline and koredes are also tied with the policeman's ball and information about government corruption. It's also uncovered through that undercover operation."

("Lita" = Leta, "our story arc" = her story arc; sent from his phone.)

**Coded:** BOOKS B-0121, B-0122.

## 2026-12-29: Victor and Leah; Leah in the riot where Leta is killed; idea for one of Ruth's hard choices

**Joe, verbatim:** "Victor and Leah's established romance. Leah is incapacitated in the riot that leta is killed, saving korede. Maybe that's one of Ruth's hard choices, save him or Leta, and chooses the younger boy."

Read as: Victor's and Leah's Book 2 line is their romance, established. In the riot where Leta is killed (Book 3, by his earlier words that Leta dies in Book 3), Leah is incapacitated saving Korede. The last sentence is "Maybe": an idea that Ruth has to choose between saving Korede and saving Leta, and chooses the boy. Not ruled.

**Coded:** BOOKS B-0123, B-0124.

## 2026-12-29: TENTATIVE assignment: the riot where Korede is saved and Leta is killed sits on moves 18 to 22

Told that Korede's pawn and Leta's pawn stand one behind the other, are taken by the same queen four moves apart (18 and 22), and that White never gets a move that saves both:

**Joe, verbatim:** "Well, then if it's on the board, then we may as well assign it. Everything is tentative, subject to change anyway."

Assigned, tentative: move 18 = Korede is taken out of the fight (saved, with Leah incapacitated saving him, B-0124); move 22 = Leta is lost; between them Ruth's hard choice (his "maybe"). Consequence to be confirmed by Joe: this places Leta's death in Book 2, where earlier the same day he said she dies in Book 3 (B-0108). Not superseded until he says so.

Standing note from the same message: everything on the map is tentative and subject to change.

**Coded:** BOOKS B-0125 (tentative).

## 2026-12-29: What is making people fear-driven is itself a mystery to be discovered

**Joe, verbatim:** "So maybe part of the investigation could be what is causing people to change and be so fear-driven. The answer shouldn't immediately be, oh, an alien entity. That's something that needs to get discovered. The question is how and who? Who doesn't have much to do in this? Victor and Leah, maybe?"

Ruled: the cause of the fear is not handed over at once as an entity; it has to be discovered. (So the draft's chapter 5, where Bourn names it the same day it is first met, does not stand as is.) "Victor and Leah, maybe" is an idea, not ruled.

**Coded:** BOOKS B-0126.

## 2026-12-29: The question that starts the fear investigation; Geneva needs one more scene

**Joe, verbatim:** "And the impetus of this could be, why are people voting for Spain when Geneva is so much better as a candidate for the presidency? So that could also be discussions had prior to the assassination. Geneva needs one more scene besides the convention to make her likable to the reader before she's killed."

("Spain" = Kain; sent from his phone.)

Ruled: Geneva gets one more scene, besides the convention, before she is killed, to make the reader like her. The impetus ("could be") is logged as an idea: people asking why anyone votes for Kain when Geneva is the better candidate, in conversations before the assassination.

**Coded:** BOOKS B-0127.

## 2026-12-29: Geneva is tied to Harriet Bourn; what Kain winning means for CADENS

**Joe, verbatim:** "I think it's only rational to tie Geneva to Harriet Bourne. Maybe they have a scene together, because the danger of Kain winning the presidency is dismantling Cadens, which ends up happening in future books."

Ruled: Geneva and Bourn are tied. Series fact stated: the danger of Kain winning is the dismantling of CADENS, and that happens in later books. A scene between the two is "maybe" (idea; it could be Geneva's extra scene, B-0127).

**Coded:** BOOKS B-0128, B-0129.

## 2026-12-29: Running thread: back to basics, and Firas

**Joe, verbatim:** "Another running plot thread is that Go Squad has to go back to basics, because Ahdia is out of commission--it's a chance to relearn what made them who they were before the powers and to reflect on a late character, Firas, who haunts Ruth specifically but it's not like the rest of the team aren't also grieving."

**Coded:** BOOKS B-0130.

## 2026-12-29: Ahdia's withdrawal after Geneva's death is a red herring

**Joe, verbatim (correcting Claude's "once Ahdia withdraws"):** "Withdrawing after Geneva's death is only a red herring because we find out in book 3, she was actually more motivated than ever after that, going on a global political cleansing crusade."

Red herring assigned by Joe. In notes and plans, write that she appears to withdraw; never state the withdrawal as the truth.

**Coded:** BOOKS B-0131.

## 2026-12-29: Tone: Book 2 plays like The Winter Soldier, Book 3 almost like Deadpool

**Joe, verbatim:** "Book 2 has to play like The Winter Soldier, while book 3 is almost like Deadpool."

**Coded:** BOOKS B-0132, B-0133.

## 2026-12-29: The Isaiah murder cannot be sidelined

**Joe, verbatim:** "We also can't sideline the Isaiah Bradley (correct?) murder"

(He asked whether the name was right. On the draft's pages the name is Isaiah Bennett; "Bradley" does not appear.)

**Coded:** BOOKS B-0134.

## 2026-12-29: Officer Webb killed Isaiah and is the one who kills Leta

**Joe, verbatim:** "The arc is that Officer Webb is the killer and he's the one who kills Leta. Does Leta die in book 2? Did I rule on that?"

Ruled: Webb's arc. Which book Leta dies in is NOT ruled; Joe asked. Standing statements: "when his sister dies in book 3" (B-0108) and the tentative board assignment that puts her loss at move 22 of Book 2's game (B-0125).

**Coded:** BOOKS B-0135.

## 2026-12-29: Leta dies in Book 3, not Book 2

**Joe, verbatim (asked which book Leta dies in):** "I think I'd prefer book 3 anyway so let's try to make that happen"

Ruled: Leta's death belongs to Book 3. This withdraws the tentative assignment of her loss to move 22 of Book 2's game (B-0125). The riot in which she is killed, Leah going down saving Korede (B-0124), and the idea of Ruth's hard choice between Korede and Leta go with her death to Book 3. Moves 19 to 22 of Book 2's game are unassigned again.

**Coded:** BOOKS B-0136.

## 2026-12-29: A second march, the day Webb is not indicted

**Joe, verbatim:** "So--there should be a second march/demonstration in the book, the day it's ruled that webb won't be indicted. Another riot--maybe this is the one where the mob turns on Victor. I know I had him doing a routine patrol, but that doesn't need to be the case."

Ruled: a second march or demonstration, on the day of the ruling that Webb will not be indicted; another riot. Idea ("maybe"): this is where the mob turns on Victor, in place of the routine patrol.

**Coded:** BOOKS B-0137.

## 2026-12-29: Eidolon's triplet in Book 2's game is the hidden one

Claude offered three Black pieces that work unseen: the dark bishop from f8 (never captures; pins at 8, watches from 11, taken at 16), the knight from g8 (sits on f6 from move 2 to 20, then takes White's queen at 26), and the a-pawn (one move at 13; White's bishop leaves its post to take it at 21).

**Joe, verbatim:** "hidden is better, no?" and then, asked whether to log the three as Eidolon's triplet: "do it"

**Coded:** BOOKS B-0138.

## 2026-12-29: The true hidden hand is Raz Jericho

**Joe, verbatim (right after Eidolon's hidden triplet was logged):** "but actually--the true hidden hand isn't eidolon, it's Raz Jericho. The reader will have no clue, but for the purpose of story structure, he's the invisible hand"

Ruled: Jericho is the invisible hand of Book 2's structure; the reader is given no clue. Whether the three pieces logged for Eidolon (B-0138) pass to Jericho or he gets pieces of his own is not said; asked.

**Coded:** BOOKS B-0139.

## 2026-12-29: Jericho plays both sides

**Joe, verbatim:** "Actually, he's playing both sides--he has no loyalty to Kain or Bellatrix. He's an opportunist, looking to become a god."

**Coded:** BOOKS B-0140.

## 2026-12-29: Jericho's pieces come from both sides of the board

Claude offered: a hand on each side. White's a-pawn (11.a3 looks helpful, chasing Eidolon's bishop, and is the move that lets the squad's winning position slip), and Black pieces that never act and are still standing at the end (the king, the b-pawn, the f-pawn).

**Joe, verbatim:** "yup, works for me. That will hopefully make his heel turn in future books less retrofit and improvised"

Claude's reading, to be confirmed: Jericho's three = White a-pawn, Black b-pawn, Black f-pawn (the Black king left free). Eidolon keeps B-0138.

**Coded:** BOOKS B-0141.

## 2026-12-29: Jericho still has to appear, in passing or as seeming help

**Joe, verbatim (about Jericho and his pieces):** "Okay, so they might still have to be mentioned in some passing way or overt and seemingly helpful act in the story at some point"

**Coded:** BOOKS B-0142.

## 2026-12-29: Eidolon is an agent of Bellatrix and Kain; Jericho may help uncover it

**Joe, verbatim:** "Nice, so, maybe he's also part of uncovering Eidolon, who is an agent of Bellatrix and Kain"

Stated as fact: Eidolon is an agent of Bellatrix and Kain. Idea ("maybe"): Jericho is part of uncovering Eidolon (his move 11 on the board).

**Coded:** BOOKS B-0143.

## 2026-12-29: Jericho is the one who explains Eidolon

**Joe, verbatim:** "Actually, it makes total sense--he knows stuff about the hyper seed and the temporalists from his field expertise, so he can be out brief exposition machine to describe Eidolon"

("out" read as "our".) This firms up the "maybe" of B-0143: Jericho is part of uncovering Eidolon, as the one who can describe what it is.

**Coded:** BOOKS B-0144.

## 2026-12-29: Background news of dictators disappearing

**Joe, verbatim:** "It's just set up, waiting for it's seam to fit into. So, I feel like we're hitting everything we need to. Make sure we have background information about the strange disappearance of dictators, maybe only from passing news "The Go Squad saved the protestors. In other news, Vladimir Putin hasn't been seen in several days..." turn off screen."

(First sentence is about Jericho explaining Eidolon, B-0144.) Ruled: the disappearances are in the background of Book 2. How ("maybe only from passing news", someone turning the screen off) and the example line are his illustration.

Earlier statement of his on the same subject, 2026-12-20, about dictators vanishing early in Book 2: "Instead of this early on, start smaller, like a regime army succumbing to a protest despite superior numbers." Not reconciled here; told to Joe.

**Coded:** BOOKS B-0145.

## 2026-12-29: How the disappearances are dropped: casually

**Joe, verbatim:** "Other methods. "It's trending. Alongside Kim Jong Un missing from normally attended events." "Who cares? He's probably surfing in Maui." Dismissed.
"Things are so weird these days! Caledonia is under daily siege from the cops and protestors, seemingly, [dictators going missing description], and the weather is just god awful." This one is probably later in the book after a bunch of these details have already been dropped. The more casual the drops of these information the better."

His sample lines are kept here as his own. The second is "probably later in the book".

**Coded:** BOOKS B-0146.

## 2026-12-29: Idea: a mission brief that mentions a missing dictator

**Joe, verbatim:** "Maybe a mission brief that an NPC (Howitzer? Greyhound?) reports includes a dictator going missing. Can you make a list of like 6-8 real life current dictators?"

Idea ("Maybe"), not ruled; no row. List given in the thread.

## 2026-12-29: Book 3 reveal: Ahdia tried to take Kain, and it was a decoy

**Joe, verbatim:** "And the reveal in book 3 being that Ahdia attempted to abscond Kain, but it turned out to be a decoy that melts into a puddle when taken to the island."

(Restates his 2026-12-25 statement of Ahdia's Book 3 arc. It is a Book 3 reveal: nothing of it shows in Book 2.)

**Coded:** BOOKS B-0147.

## 2026-12-29: Joe's answers on the to-do list: opening, fits, and the arcs of Leah, Victor, Leta, Ryu, Bourn, Kain, Geneva

**Joe, verbatim (his answers typed under Claude's list; the numbered list lines are Claude's):**

```
Start here: A. Finish the opening (move 1)

1. Who pulls Korede out of the pile.
   1. Tess
   2. It also kinda doesn’t matter.
2. Whether his phone and stream are in.
   1. I don’t understand this question. Yes?
3. The middle of chapter 2.
   1. What about it?
4. Whether move 1 still also reads as Ahdia, unseen at the center.
   1. I thought we said yes to this. Everything is subject to change but we need things to hold places. They may change or not.

B. Rule on the fits I proposed, one at a time
5. Move 6: Geneva shot.
6. Moves 9 and 10: Bourn comes to Ruth.
7. Move 11: suspicion on Tess. Jericho's seeming help now sits on this move too.
8. Moves 3, 14, 16: Ben follows the money.
9. Moves 13 to 16: the investigations merge.
10. Moves 12, 15, 17: Ahdia appears to go quiet.
11. Moves 23 and 30: Tess gets what she came for, then pays.
^ I don’t see why not. I suppose, since you’re asking, give me your justifications and reasons for doubt.
C. Empty moves that need a side mission
12. Moves 2, 4, 5: the build-up, including Geneva's extra scene.
13. Move 7.
14. Moves 19 to 22, empty again now that Leta lives.
15. Moves 24 to 28.
16. Moves 31 to 34.
I need to know what these moves do to change the board.
D. Arcs not yet stated
17. Leah, Victor, Leta, Ryu, Bourn, Kain, and Geneva with Bellatrix.

1. Leah
   1. Her biggest moment is sacrificing her body to save Korede, but I guess that’s in book 3 now if Leta is going to die in that scene.
   2. The romance with Victor
   3. Investigates the assassination.
      1. Part of uncovering Kain’s involvement.
2. Victor
   1. Romance with Leah
      1. This doesn’t have to be tacked on. I think we can make this something that is crowd pleasing. Tricky though.
3. Leta
   1. Primarily to set up the emotional toil of her death in book 3.
   2. Transwoman (representation, no tokenism)
   3. Leads the protests in Caledonia, making her a target. 
4. Ryu
   1. Ahdia support for the CR-7 treatments and intel on dictators. 
5. Bourn
   1. Serves as the personal or direct relationship with Geneva.
   2. Protecting the agency, the election is pivotal for them
      1. There’s a Secretary of Defense character, also present in book 1 that needs to have an interaction with Bourn to make the threat of the agency being shut down known. 
6. Kain
   1. On the election campaign, winning only because of Eidolon’s influence and other cheating measures.
7. Geneva with Bellatrix
   1. She dies but that’s just her human avatar. Bellatrix exists remotely simultaneously, mostly because that’s the only way to make it make sense.
   2. This isn’t made known in book 2.
   3. Geneva is mentioned as the “what if” that everyone laments, her policies being mentioned that would have changed the world, things that posthumously make her seem like a saint.
      1. All of this is part of her motivation to create utopias that are always doomed to fail.
      2. Does she know about the five timelines?
         1. She does
            1. Makes her motives that much more confusing but it makes sense given her extradimensional existence.
            2. She’s using Ahdias across the multiverse to protect her in that moment that always otherwise ends with her being assassinated.
               1. Even she doesn’t know who keeps doing it.
                  1. It’s probably Jericho but I don’t know how that fits yet.
         2. She doesn’t
            1. She believes blindly that her utopia is possible.
```

Notes: the fits in B are accepted as placeholders ("I don’t see why not"). Whether Bellatrix knows about the five timelines is left open by Joe (both branches written out). "toil" in Leta 1 read as "toll".

**Coded:** BOOKS B-0148 to B-0160.

## 2026-12-29: What Tess uncovers at the policeman's ball

**Joe, verbatim (after Claude's doubt about Tess at move 30):** "She uncovers the secdef and her father are in cahoots during the policeman's ball"

**Coded:** BOOKS B-0161.

## 2026-12-29: What Tess finds is part of the conspiracy the squad pieces together

**Joe, verbatim (about the Secretary of Defense and Chief Whitford, B-0161):** "It is part of the conspiracy that they coalesce"

**Coded:** BOOKS B-0162.

## 2026-12-29: The ball stays at move 23; the merge moves to 27 to 29

Claude recommended: leave the policeman's ball at move 23, move the merge of the investigations to moves 27 to 29 (29 = Ruth's rook's first move, the only legal move, the squad suddenly winning), and make moves 13 to 16 a first, partial coming-together in which the squad is confident too early.

**Joe, verbatim:** "I think that works. Once you do, evaluate whether the story feels cohesive thanks to the move map or does it still feel forced"

**Coded:** BOOKS B-0163.

## 2026-12-29: Isaiah designed and built the mini sun tech

**Joe, verbatim:** "Btw Isaiah is the engineer that did designed and built the mini sun tech pivotal in future books"

**Coded:** BOOKS B-0164.

## 2026-12-29: The second riot goes in the back third

**Joe, verbatim (after Claude said the back third carries almost no beats):** "The back third is where the second riot should go"

**Coded:** BOOKS B-0165.

## 2026-12-29: What Tess overhears at the ball clicks later when the team compares notes

**Joe, verbatim:** "I think that's part of the conversation that Tess overhears at the policeman's ball. It may be something said that almost sounds like nonsense and then when they're comparing notes as a team, Tess mentions it and it clicks with Ben or Leah or someone."

Claude's reading of "that": Isaiah's mini sun tech (B-0164). To be confirmed by Joe.

**Coded:** BOOKS B-0166.

## 2026-12-29: The enemy at Ruth's climax is the people, under Eidolon's influence

**Joe, verbatim:** "So, regarding Ruth's climax, she gets bailed out by dumb luck or an unforced error by the enemy. Who is the enemy in this case? It's the people, who by then it is uncovered that they are being influenced by Eidolon."

**Coded:** BOOKS B-0167.

## 2026-12-29: Eidolon is not gone in Book 2; neutralized only at Book 3's climax

**Joe, verbatim (correcting Claude, who said the fear's source "has already been removed" once Eidolon's pieces are captured):** "Eidolon is gone? No, his presence lingers. He only gets neutralized as a result of Ahdia's dictator show airing on all screens during the climax of book 3."

So the captures of Eidolon's pieces (moves 16, 21, 27) never mean Eidolon is removed. They have to be read as something else: found out, named, a hold broken.

**Coded:** BOOKS B-0168.

## 2026-12-29: Victor and Leah became a couple between Books 1 and 2

**Joe, verbatim (after Claude called fear of commitment weak "for an established couple"):** "Well, they're established but only between books 1 and 2. Book 1 is where their flirtation is depicted."

**Coded:** BOOKS B-0169.

## 2026-12-29: The Victor and Leah romance: fear of losing each other

**Joe, verbatim:** "The fear of commitment, not because they don't want to be tied down, but because in their line of work, they could lose each other in an instant. Leah should be the one who is skeptical about closer ties, and she's the one who gets incapacitated later, proving her right, which would devastate Victor, who's been pushing for deeper commitments, being romantic and caring and vulnerable with her. She wants it but is too practical to allow herself to indulge fully."

("Later" = her incapacitation, which now sits in Book 3 with Leta's death, B-0136/B-0152.)

**Coded:** BOOKS B-0170.

## 2026-12-29: Victor pulling toward the community, Leah's worth tied to being Battlea

**Joe, verbatim:** "It's possible that Victor is thinking long-term and his role as a community director has never been more crucial during this time of civil strife. He may be pulling slightly away from the vigilante life, while Leah derives her self-value in being Battlea; she has a day job as a barista and is on a roller derby team but also squats in Ahdia's penthouse (which Ahdia invites because it's a large residence but gives her self-esteem issues)."

Victor's part is offered as possible ("It's possible", "may be"). Leah's part is stated.

**Coded:** BOOKS B-0171, B-0172.

## 2026-12-29: Victor and Leah in a nutshell

**Joe, verbatim:** "She thinks it's casual sex. He wants more. In a nutshell."

**Coded:** BOOKS B-0173.

## 2026-12-29: A late-night scene between Leah and Ahdia; Ahdia needs a moment with each teammate

**Joe, verbatim:** "She and Ahdia are basically roommates so we can insert a scene between them, late night chit-chat, slice of life moment that is also load bearing in subtle ways. Don't know how yet, it's just a place for something like that to take place and more importantly, an opportunity for cross teammate interactions which Ahdia needs to have with each of them. She's clearly tied to Ruth, but Ahdia to the others is sort of sparse. And maybe that's the point, which is why she goes solo on her secret missions."

Last sentence is an idea ("maybe").

**Coded:** BOOKS B-0174, B-0175.

## 2026-12-29: Ahdia loves them but does not let it come back; she and Leah mirror

**Joe, verbatim:** "Part of Ahdia's growth is becoming personally involved and invested in them; she loves them because of who they are to her, but she doesn't allow that love to come back to her, another defense mechanism that she and Leah I suppose mirror."

**Coded:** BOOKS B-0176.

## 2026-12-29: Move 5 and move 6 set; brainstorm on move 7 and the shooting

**Joe, verbatim:** "Add Geneva's scene to move 5, that's fine. She dies at 6. 7 then is Ahdia using more of her powers than she has left to spare, causing her to begin her derailment/sidelining. Ahdia is present at the convention where Geneva is shot. She's in a position to save her but she doesn't. Breaking the 4th wall here for a second, this is where in the other timelines, Diana would have intervened to save Geneva. Diana chooses not to intervene in this timeline for reasons we reveal in book 3. So we have to bear that in mind. What the scene should contain, though, are hints that time travel could be possible. Only a seed, nothing overt, but since the key we discover for her is to attain a certain speed while slowing time, allowing her to go faster than the speed of light. Maybe this is a further development of her powers. In book 1, she discovers that she can not only slow time, she can speed it up--in book 2, motivated by her desire to save Geneva she manages to rewind time. She does and is in position to save her but Diana secretly intervenes. Okay, all this is rambling ideas so just treat it as brainstorming, not canon."

Coded: only the first two sentences (move 5, move 6). Everything from move 7 on is BRAINSTORM by his own word ("just treat it as brainstorming, not canon"): move 7 as Ahdia overspending her powers and beginning her sidelining; Ahdia present at the convention and in a position to save Geneva; Diana (Prime) declining to intervene in this timeline, reasons in Book 3; a seed that time travel could be possible; Ahdia rewinding time to save Geneva and Diana secretly intervening.

**Coded:** BOOKS B-0177, B-0178.

## 2026-12-29: Move 7 is Ahdia's rewind; what it costs her; Ryu explains

Claude said the board backs the move 7 idea (comes after the death at 6; spends and gains nothing; opens the queen's line for 12) on condition that White's c-pawn is one of Ahdia's three pieces (queen, b-pawn, c-pawn).

**Joe, verbatim:** "That's fine. So I guess that works. But that is no small plot detail. Her being able to rewind time is a bit out of nowhere--but it's useful because it may be something that readers will take as the thing that took its toll on her. Ryu can diagnose and exposit her biological impact and just all the medical reasons why Ahdia can't use her powers for the time being. Limit her ability to rewind time to her life force drain, which drains regardless of turning back time, which is a paradox that fascinates Ryu."

This lifts move 7 out of brainstorm into a placeholder. Still brainstorm from the earlier message: Diana's part (declining to intervene / secretly intervening) and the time-travel seed's exact form.

**Coded:** BOOKS B-0179, B-0180, B-0181.

## 2026-12-29: Idea: the diagnosis is how Ryu and Ahdia come to conspire; CR-8

**Joe, verbatim:** "It could be how Ryu and Ahdia come to conspire together, providing the perfect cover--maybe he has to develop a more effective CR treatment, CR-8, which looks like the word create."

Ideas ("could", "maybe"); no row.

## 2026-12-29: The crowd's mistake is the mistake of the hand that controls it

**Joe, verbatim:** ""The crowd's mistake" is a mistake from the hand that controls them: either Eidolon, Kain or both."

**Coded:** BOOKS B-0182.

## 2026-12-29: Idea: Kain's shield is what saves the people

**Joe, verbatim:** "Maybe the people were being threatened, they were all going to be killed somehow, but due to the need for shielding, Kain uses them as a shield, as you suggested, which effectively saves them all from harm."

Idea ("Maybe"); no row.

## 2026-12-29: The Kain who is checked at the climax is the real one

**Joe, verbatim:** "Plot device: Kain is an avatar clone--the Kain we're talking about, the check, needs to be the actual Kain, Kain-prime, the source-Kain."

**Coded:** BOOKS B-0183.

## 2026-12-29: Idea: the clone factory, Ruth's hand on a detonator, Kain draws people in

**Joe, verbatim:** "Maybe the Go Squad discover the clone factory that's the epilogue of book 1 and Ruth's hand is on a detonator of some kind. She could wipe him out. He prevents her from doing that by drawing people to his base."

Idea ("Maybe"); no row.

## 2026-12-29: Correction: the detonator is not Ruth's failure; Kain takes hostages

**Joe, verbatim (correcting Claude, who read the detonator as Ruth's failure as a leader):** "No, I think it's not a failure, I don't think she thought Kain would do that. She was going to end him and his clone factory in this possible outcome. He needed to just move but instead he does something she didn't choose or want, which is essentially take hostages."

Still inside the "possible outcome" (idea); no row. Do not read Ruth's readiness to destroy Kain and the factory as a moral failing.

## 2026-12-29: Idea, continued: without Ruth's threat the people can't all be saved

**Joe, verbatim:** "But without her threat, the people are in danger that she and the go squad have no way to save all of them."

Idea, continuing the possible ending; no row. Chain as Claude reads it: the people are in a danger the squad cannot fully save them from; Ruth goes at the source Kain and his clone factory; Kain, instead of simply moving, draws the people to him as hostages; that takes them out of the danger; Ruth cannot finish him; everyone lives and she gets the credit.

## 2026-12-29: Idea, continued: Kain pulling the people out undermines Eidolon

**Joe, verbatim:** "By pulling out people from wherever they are, whatever they're doing, it undermines Eidolon whose entire power is influencing people, individually and as mobs."

Idea, continuing the possible ending; no row. This is the unforced error: Kain, protecting himself, breaks his own side's hold on the crowd.

## 2026-12-29: The ending holds as a conclusion; next question is what Eidolon was doing with the people

**Joe, verbatim:** "So, that's complex enough but trackable as a conclusion. What we need to build is what Eidolon was doing with the people he was controlling. Attacking the Go Squad? by then, the GS have knowledge of Eidolon's existence and impact. Is this climactic scene a result of the bait they set a trap to try to eliminate Eidolon but fail?"

The ending he accepts as trackable (from his messages above, which were logged as ideas): the people are in a danger the squad cannot save all of them from; Ruth goes at the source Kain and his clone factory, hand on a detonator; Kain, who needed only to move, takes the people as hostages; that pulls them out of the danger and undermines Eidolon; Ruth cannot finish him. Held as the working conclusion. The questions in the second half are open.

**Coded:** BOOKS B-0184.

## 2026-12-29: The failed trap for Eidolon stands; to the reader it is not Jericho's fault

Claude laid out moves 31 to 35 as a trap for Eidolon that fails: 31 the plan, moved by Jericho's pawn (his second seeming help); 32 both sides commit; 33 the crowd wakes and wrecks it; 34 a line opens to the real Kain; 35 Ruth takes it. The mob is turned on the Go Squad.

**Joe, verbatim:** "Nice. I like that because to the reader, it's not Jericho's intention or fault."

**Coded:** BOOKS B-0185.

## 2026-12-29: Idea: the squad unmask to counter the fear; it works until Eidolon digs deeper

**Joe, verbatim:** "Maybe they theorize that the only way to counter their fear is if they unmask themselves. It seems to work, until it doesn't. When the squad unmask to the city, it seems to assuage until Eidolon digs deeper and stoke fears about their identities: "Is he an immigrant? Is she gay?""

Idea ("Maybe"); no row. It runs against his ruling of 2026-12-27 (B-0062): "You have them revealing their identities to the city?? That's a hard no." Told to Joe; his to decide whether this reverses it.

## 2026-12-29: The squad can unmask here; Eidolon's fear leaves people unable to remember who they are

**Joe, verbatim (told that unmasking runs against B-0062):** "Yeah, see they can unmask under these circumstances, but the fear that Eidolon induces floods people with so much cortisol, they're not able to remember who the Go Squad are after this event. Twist."

Ruled: an exception to B-0062 under these circumstances. The squad unmask to the city to counter the fear (see the idea logged just above: it seems to work, then Eidolon stokes fears about who they are). Afterwards the people cannot remember who the Go Squad are. So B-0062's effect holds: the city does not end up knowing their identities.

**Coded:** BOOKS B-0186.

## 2026-12-29: The unmasking has merit, works until Eidolon pivots, and sits near the climax

**Joe, verbatim:** "But it should be an idea that has merit and seems to work until Eidolon pivots in an unexpected way. Also, Ruth is Black so that racist fear is also part of it. I think it makes for an emotionally resonant pivotal scene near the climax and mirrors the first scene about dealing with fear of taking action."

"Near the climax" means Claude's pencilling of the unmasking at move 21 was wrong. It belongs with the trap for Eidolon in the back third (31 to 33). Move 21, the bait, is open again.

**Coded:** BOOKS B-0187.

## 2026-12-29: The squad is not immune to Eidolon; idea: Firas's fear training is why they function

**Joe, verbatim:** "Oh, 21 is Eidolon's trap for the squad, that's where I was confused. Well, may as well address something here: why are the go squad immune or resistant to Eidolon? They shouldn't be. They should be terrified but, and I'm just spit balling here, and it would need to be set up earlier, but Firas's training and fear management, the fear that requires overcoming to be a parkour master to the extent it becomes nearly a superpower, each of them have learned from him."

Ruled: the squad is not immune; they should be terrified. Spitball (his word), needing earlier setup: what lets them function is Firas's training in managing fear, which each of them learned from him.

**Coded:** BOOKS B-0188.

## 2026-12-29: Ideas: "fear as fuel"; what Eidolon's trap at 21 is

**Joe, verbatim:** "Fear as fuel. Maybe something like that. But yeah, Eidolon's trap is to turn them against one another (maybe) or get them to attack citizens on video (maybe)?"

Ideas ("maybe"); no row.

## 2026-12-29: At the bait, Victor is the one who goes through citizens, to save Leah

Claude had suggested Leah going through a civilian to reach Victor, on camera, as the bait at move 21.

**Joe, verbatim:** "I think it should flip between Victor and Leah on who saves who. Victor saving Leah by going through citizens is a cost that Victor, the community director, pays in an effort to prove to Leah that they won't lose each other. It eats him up afterward, which can follow him into book 3."

**Coded:** BOOKS B-0189.

## 2026-12-29: Firas's training has to come up organically, not as lessons about fear

**Joe, verbatim:** "Okay? So now we have the job of organically bringing up Firas's training, getting each of them to face their fears but those flashbacks can't be so obviously about fear management."

**Coded:** BOOKS B-0190.

## 2026-12-29: Firas's line on fear: fight, flight, freeze, all three as fuel

**Joe, verbatim:** "I think we can have a really poignant commentary about fear--it's fight, flight, or freeze. "Actually, it's all three and you can use it as fuel: when you're scared, freeze and breathe and stop thinking, you don't have time. Fight your way to flight or fly as your way of fighting." Something like that that in the beginning, sounds like fortune cookie nonsense but when it becomes useful in that moment, it's also emotionally resonant."

The quoted line is Joe's own wording ("Something like that"); keep it as his, do not rewrite it. Shape: it sounds like fortune-cookie nonsense when first heard and becomes useful, and moving, at the moment it is needed.

**Coded:** BOOKS B-0191.

## 2026-12-29: Working title for Book 2: Go Squad: Fear Response

**Joe, verbatim:** "fear response can be the name of book 2. Go Squad: Fear Response"

("can be": a working title, his to confirm.)

**Coded:** BOOKS B-0192.

## 2026-12-29: Older titles Joe remembers

**Joe, verbatim:** "I just remember one of them being "Paragon Anomaly". Book One was at one point called "The Last Temporalist" but I don't know about that one anymore"

Recollection, not a ruling; no row. Repo check: "BOOK 2: PARAGON ANOMALY" is the banner in 3_ttrpg/scripts/ttrpg_dm_v5.py (line 1393). "Last Temporalist" appears in planning files only as what Ahdia chooses to become at the end of the series, never as a book title.

## 2026-12-29: Idea: Book 1 could be "Paragon Anomaly"

**Joe, verbatim:** "I feel like book one could be "Paragon Anomaly""

Idea ("could be"); no row.

## 2026-12-29: Ahdia's one-on-one scenes: Ruth and Leah are enough for Book 2

**Joe, verbatim:** "One scene between Ahdia and each teammate can be book 2, where the spotlight returns to Ahdia. Ahdia and Ruth, Ahdia and Leah are enough for now, and the Ahdia and Leah conversation could highlight Ahdia keeping the squad at arm's length."

Claude's reading, to be confirmed: the first "book 2" is meant as Book 3, since that is where the spotlight returns to Ahdia. So the scenes with the other teammates wait for Book 3, and Book 2 carries only Ahdia with Ruth and Ahdia with Leah. This narrows B-0175.

**Coded:** BOOKS B-0193.

## 2026-12-29: Korede's last scene in Book 2 comes after the policeman's ball

**Joe, verbatim:** "Korede's last scene in book 2 as I imagine is after he serves as Tess's date to the Policeman's ball."

Map note: the ball is held at move 23; Korede's d-pawn leaves the board at 18 (B-0106 said his part "can end" there and that triplet pieces could extend it). Told to Joe.

**Coded:** BOOKS B-0194.

## 2026-12-29: Squaring Korede's last scene with the board

Claude gave two ways: (1) the ball is Tess's move and Korede is in the scene; (2) Korede gets a second piece still on the board then.

**Joe, verbatim:** "I think both are valid ways to square it"

Not chosen between. Held as (1), which needs no new assignment; (2) stays available when the triplets are set.

## 2026-12-29: The shooter investigation does not close in; Ruth as CADENS liaison

**Joe, verbatim:** "Track the investigation of the shooter identity--I don't actually see them closing in and it was probably a task that Bourne knew was a long shot given the clean entry and exit of the shooter. But her hope could lie on Ruth who serves as a CADENS liaison and gains access to the headquarters as a secret investigator, keeping an eye out for anyone who she suspects or any other leads she can uncover to provide the team."

**Coded:** BOOKS B-0195, B-0196.

## 2026-12-29: Leta is a utility character; nobody "finds" Eidolon at 16

**Joe, verbatim:** "Ben, right? Leta being thin is okay; she's a utility character, not a main one. But finding Eidolon is something I can't actually imagine, especially if Ben's just following the money. Remember, it's Jericho who shares the name of the entity and what is known about them."

So Claude's reading of move 16 as "Eidolon is found" (by the knight) does not stand. The naming and explaining is Jericho's, at 11. Move 16 needs a different reading.

**Coded:** BOOKS B-0197, B-0198.

## 2026-12-29: Ben's arc is set

Claude offered: at move 16 Ben's money trail produces hard evidence and he puts it out; Kain turns it at once into "conspiracy theory" (the draft's "Fear eats facts"); Ben is discredited; at the merge he is the one for whom Tess's overheard line clicks.

**Joe, verbatim:** "done, that's actually all that's needed from him--and we can include him in any fight scenes that make sense to include him."

**Coded:** BOOKS B-0199.

## 2026-12-29: Why Bourn trusts Jericho: she hired him after Book 1

**Joe, verbatim:** "Bourn hired Jericho after the end of Book 1 because he's an expert on the things they deal with: "cataclysms""

**Coded:** BOOKS B-0200.

## 2026-12-29: Moves 19 and 20 are Tess scenes

Claude reported: at 19 Tess's pawn lunges at the visible Kain and misses, opening the king's cover; at 20 Tess's rook leaves the king's side to cover what the lunge exposed.

**Joe, verbatim:** "Sounds like Tess scenes for 19 and 20, impulsive moves that cost the team"

**Coded:** BOOKS B-0201.

## 2026-12-29: Move 19: "Kain" there is, by extension, Chief Whitford

**Joe, verbatim (asked what Tess going at Kain means at 19):** "Kain, by extension Chief Whitford. She could be defying her father or attack him in some non-literal way that doesn't have the intended effect."

**Coded:** BOOKS B-0202.

## 2026-12-29: Moves 19 and 20, simpler: the invitation refused, then accepted

**Joe, verbatim:** "It can be something simpler--chief whitford misses his daughter and she wants nothing to do with him--he calls her or visits her or something inviting her to the policeman's ball and she dismisses him, ignores him, thinking that is somehow affecting him, which it doesn't. then, for move 20, after she, Leta, Korede discuss it, they view it as a chance to do some reconnaissance so she scrambles to accept the invite without seeming suspicious."

Replaces the looser reading in B-0202.

**Coded:** BOOKS B-0203, B-0204.

## 2026-12-29: Idea: why Tess accepting the invitation leaves the others exposed

**Joe, verbatim:** "how does accepting the invite from the police chief to the policeman's ball "thin the cover"? This isn't a challenge, it's a curiosity. I guess it means that it takes Tess out of the reason Victor and Tess are even being challenged by fear-induced citizens? Maybe they were out on patrol together and without Tess, they were without their teleportation ability to escape?"

Idea ("I guess", "Maybe"); no row. "Victor and Tess" read as Victor and Leah. Board fact behind it: at 20 Tess's rook leaves the king's side; the check at 21 lands on the square it had been covering.

## 2026-12-29: Idea: Ruth's safety was not having to decide; at 22 she tries to disband the squad

**Joe, verbatim:** "Maybe that safe thing is not having to make any decisions but after the Victor and Leah are attacked, Ruth is forced to... disband Go Squad? Or at least try to, for their safety."

Idea ("Maybe"); no row. Board fact behind it: the White king does not move between castling at 10 and the forced move at 22.

## 2026-12-29: Move 22 holds as Ruth forced to try to disband the squad

Claude showed the board backs Joe's idea (logged just above): the king does not move from 10 to 22; 22 is a forced move with one option, a retreat; the pawn tied to Leta falls; the stand-down does not hold (Tess goes to the ball at 23).

**Joe, verbatim:** "nice. Next?"

**Coded:** BOOKS B-0205.

## 2026-12-29: Idea: move 24, Bourn revokes Ruth's CADENS access for her protection

**Joe, verbatim:** "Maybe this could mean Overseer (bourn) revokes her CADENS access for her own protection because with the election campaign going the way it is, she doesn't have the same kind of pull she once did to shield her from potential dangers from within--or something, idk"

Idea ("Maybe", "idk"); no row. Read as: Bourn revokes Ruth's access; Bourn is the one whose pull has shrunk. Board facts behind it: at 24 the king is forced; Bourn's bishop has been on the far side of the board since 21 and cannot cover the king; the enemy has a forced win there and does not play it.

## 2026-12-29: Move 24 holds: Bourn removes Ruth, and the ball conversation alludes to it

**Joe, verbatim:** "I think it can track and be consistent with the conversation that is had between SecDef and Whitford--something they say alludes to the decision Bourn makes to remove Ruth."

**Coded:** BOOKS B-0206.

## 2026-12-29: Moves 25-26, Joe's reading: Ahdia's apparent mistake is a sacrifice play

**Joe, verbatim:** "Okay, so the way I read it, Ahdia looks like she messed up but actually, what it did was create a hail Mary esque diversion from defeat. Ruth could have been killed, maybe or whatever losing here means (which begs the question, are the stakes clear enough at this point? probably not if I can't think of how Ruth being checkmated loses; the argument? the city? Self?). Ahdia sets up a sacrifice play, a juicy opportunity for the enemy who can't resist, which brings her appearance back in the book some weight that's needed given her long absence."

**Coded:** BOOKS B-0207. Open, his question: what Ruth being checkmated would lose (the argument, the city, self). Not coded.

## 2026-12-29: The stakes of Ruth's checkmate: Eidolon makes her fear leadership

**Joe, verbatim:** "Eidolon's threat against Ruth is making her fear leadership, to the point of disbanding Go Squad for good--maybe even something as drastic as turning herself in to the police."

**Coded:** BOOKS B-0208 (the stakes). Turning herself in to the police is a "maybe"; logged, no row.

## 2026-12-29: Direction for 25-26: Ahdia freezes time and turns Ruth around

**Joe, verbatim:** "So, maybe, in a critical moment, right before she [fill in the action that would be final], time freezes, Ahdia appears, only visible to Ruth, Ahdia says something inspirational or poignant that turns things around for Ruth in that moment, probably something to do with Firas, and then unfreezing time, revealing herself to Kain and Eidolon--Kain orders Eidolon to go after Ahdia, who is sought after by Kain because of Bellatrix's interest in her. I don't know, this is a direction, not the specifics. See what you can modify to make it tigheter"

A direction, his word; no row. Claude's tightening suggestions were given in the thread and are not ratified.

## 2026-12-29: Ahdia can bring someone into stopped time (Book 1 time bubble)

Claude asked whether Ahdia can bring another person into frozen time with her.

**Joe, verbatim:** "She did it in book 1--time bubble"

No new row; this points at Book 1 pages (ch16 "You create the time bubble").

## 2026-12-29: Idea: moves 2, 3, 4 as flashbacks to the Go Squad's origins under Firas

**Joe, verbatim:** "What if we used 2, 3, and 4 as flashbacks for the Go Squad origins under Firas? Book 1 does a flashback in chapter 2. This one can too or somewhere near chapter 2"

Idea ("What if"); no row. If it holds, it replaces the march moments placed on 2, 3 and 4 (B-0082, B-0083, B-0085), which chapters 1-2 as move 1 already absorbed.

## 2026-12-29: Moves 2-4 hold as Firas flashbacks; scene order may be mixed

**Joe, verbatim:** "Sure. Okay, so now that we have those settled (more or less), this brings up the notion that I had been sitting on until we were done with all the moves. We can mix the order of each of these scenes in ways that book 1 played with time--the same events told from different perspectives, kinda thing. Not saying we should, just that it's allowed."

**Coded:** BOOKS B-0209 (moves 2, 3, 4 = flashbacks to the squad's origins under Firas; replaces the march moments B-0082, B-0083, B-0085 on those moves), B-0210 (the move order is not the telling order; allowed, not required).

## 2026-12-29: The conspiracy is named for planning only; the narrative shows the characters' blindness

Claude had said the conspiracy was heavier than the theme needs.

**Joe, verbatim:** "The conspiracy is heavy because we're naming it for planning, but the story isn't going to do that. The narrative won't reveal the machinations, just the blindness of the characters being put through it."

**Coded:** BOOKS B-0211.

## 2026-12-29: Ruth in Book 2 is doubt, failure, perseverance; she embodies leadership in Book 3

Claude had said Ruth's turn leans on other people and she could read as lucky.

**Joe, verbatim:** "She reads as lucky (Ruth) by the end of book2 is okay because she fully embodies leadership in book 3. In book 2, it's doubt, failure, and eventually perseverance"

**Coded:** BOOKS B-0212. Note: B-0075 (same day, earlier) says the Book 2 climax is that Ruth "accepts leadership and finally embodies it". Read together as: she accepts and keeps going in Book 2, and fully embodies it in Book 3. Joe to correct if that reading is wrong.

## 2026-12-29: The Firas flashbacks (moves 2, 3, 4) are placed where a flashback makes sense

**Joe, verbatim:** "So 2, 3, and 4 can get mixed in later on in the book, just so that it is said and clear. it should be placed in more organic spots where a flashback makes sense."

**Coded:** BOOKS B-0213.

**Joe, verbatim (same subject, next message):** "Also, I thought as well, we can have at least one flashback."

Read as: at least one of the Firas flashbacks can still sit early, near chapter 2 as Book 1 does, with the others placed later. No row; Joe to correct the reading.

**Joe, verbatim (confirming):** "I meant One of three there."

**Coded:** BOOKS B-0214: one of the three Firas flashbacks stays early, near chapter 2; the other two are placed later.

## 2026-12-29: Idea: moves 3 and 4 set up why the Go Squad is at the convention

**Joe, verbatim:** "What if number 3 and 4 is actually setting up why Go Squad is at the convention at all?"

Idea ("What if"); no row. If it holds, 3 and 4 are present-day and only move 2 is a Firas flashback on the map, which touches B-0209, B-0213 and B-0214 (three flashbacks, one early). Told Joe; his call.

## 2026-12-29 (evening): Joe asks for a fresh outline from the game

**Joe, verbatim:** "Rewrite the outline of the story, largely ignoring what we worked on. Use vague descriptions where you have no ideas to draw from. First, remap all setups and payoffs."

Earlier the same evening, verbatim: "Don't tell me what the board does. Tell me what it means." and, on Claude's proposals for 17 and 18: "That is not necessary and doesn't, like, if we took those moves out, the story would still function. I don't see how those are necessary. You have to go back to the chess game and tell me what it impacts, what future moves it forces or makes available."

Delivered (Claude's work, nothing in it ratified, no rows): "Book 2 game: a full analysis" https://claude.ai/artifact/ETwJ79ooXNHSirC9jCF2qZ and "Book 2 outline, rebuilt from the game" https://claude.ai/artifact/DcF7LNPg6WitPLMKsN4VA7. The earlier rulings B-0126..B-0214 stand until Joe says otherwise.

## 2026-12-29 (evening): Impulsiveness is not Tess's defining trait; some belongs to Ruth

Claude had written, proposing pieces: "Every impulsive move that costs the team is hers. That is how you described her."

**Joe, verbatim:** "I didn't mean as a defining characteristic. I think some impulsiveness belongs to ruth"

**Coded:** BOOKS B-0215.

## 2026-12-29 (evening): The reassigned pieces become the working set

Claude proposed a reassignment of pieces after the full game analysis, then (after B-0215) that the rook's move at 30 be made on Ruth's word.

**Joe, verbatim:** "Okay run with it. Regenerate the story scaffold"

**Coded:** BOOKS B-0216. Working set, replacing B-0138/B-0141/B-0179 where they differ:
White: king and h-pawn = Ruth; queen and c-pawn = Ahdia; b-pawn = Ryu acting for Ahdia; a1 rook = what Firas left them, used by Ruth from 29; f1 rook and f-pawn = Tess (the rook's move at 30 is made on Ruth's word); dark bishop = Victor; light bishop = Geneva; b1 knight = Ben; g1 knight = Leah; a-pawn = Jericho; d-pawn = Korede; e-pawn = Bourn and CADENS; g-pawn = Leta.
Black: king = the source Kain; queen = Kain's side; dark bishop, g8 knight, a-pawn = Eidolon; light bishop = the shooter; pawn on f5 = the shooter's trail; b8 knight = Webb and the police; king's rook = SecDef and Whitford; d5 pawn = their secret; a8 rook = the crowd; b7 and f7 pawns = Jericho.

## 2026-12-29 (evening): Move 12 needs a different metaphor

Claude had read move 12 as Ahdia's hidden strike at the source Kain and said its cause is invisible on the page.

**Joe, verbatim:** "Ahdia's strike at 12 just needs to be a different metaphor"

No row. The reading of 12 is open again.

**Joe, verbatim (reading Claude's list of what move 12 must carry):** "Sounds like she tried to kidnap him."

Reading, no row. It would place his earlier ruling B-0147 (Book 3 reveal: Ahdia attempted to abscond Kain and got a decoy that melts) at move 12 of Book 2, unseen. Board: the queen gives check and an enemy piece steps in between.

## 2026-12-29 (evening): Move 12: the kidnap attempt is withheld until Book 3; in Book 2 Kain just escalates

**Joe, verbatim:** "And we can actually withhold this detail until book 3. For book 2, kain is just suddenly escalating"

**Coded:** BOOKS B-0217.

## 2026-12-29 (evening): Idea: what Firas left them is his wisdom, the fortune cookie line

Claude had listed "what Firas left them" (the rook that never moves, decisive at 27) as the softest point of the new scaffold.

**Joe, verbatim:** "1. Wisdom. The fortune cookie message. Does that fit?"

A question, no row yet. Refers to Firas's line, B-0191.

## 2026-12-29 (evening): Leta is Black, of Nigerian descent

**Joe, verbatim:** "Leta is also black. Nigerian descent."

**Coded:** BOOKS B-0218.

## 2026-12-29 (evening): Moves 33-34: Leta stands between Ruth and the crowd (accepted)

Claude's reading: at the second march, after the unmasking and Eidolon's pivot, people in the crowd turn on Ruth; Leta, unmasked and without powers, steps in front of them (33) and they back off (34). After Joe's fact that Leta is Black (B-0218): the same fear is aimed at her, so she steps into it herself.

**Joe, verbatim:** "Makes her death that much more tragic in the next book. Ok"

**Coded:** BOOKS B-0219. How she stops them is not decided.

## 2026-12-29 (evening): What Firas left them is his line; the Eidolon offensive is the climax (31-36)

Joe had asked, about the climax: "Use the eidolon offensive we  devised? For the climax?" Claude mapped it onto the new pieces: 31 Jericho's plan (the unmasking) goes forward; 32 it seems to work; 33 the crowd wakes and Eidolon pivots, Leta steps in; 34 Leta turns them back and the line to source Kain opens; 35 Ruth goes at Kain, who hides behind the crowd; 36 the small step. Firas's line (B-0191) is the thing he left them: it holds at 27, where the enemy's finishing stroke must be a fear play made without the crowd, and the squad acts on it from 29 and at 33-36. Claude then said these two were not yet in the outline because Joe had not said yes.

**Joe, verbatim:** "Yes"

**Coded:** BOOKS B-0220 (Firas's line), B-0221 (climax).

## 2026-12-29 (evening): Question: another move for the ball

**Joe, verbatim:** "Can we find another move for the ball?"

A question, no row. The ball was placed at 23 (B-0161/0163). Claude offered 20 (ball) with 23 as the click when notes are compared, plus 15 and 24 as alternatives.

## 2026-12-29 (evening): The ball moves to 15

Claude offered three places for the policeman's ball: 20, 15 (the source Kain moves to safety beside the SecDef and Whitford; Tess does nothing on that move), 24.

**Joe, verbatim:** "I think 15"

**Coded:** BOOKS B-0222. Replaces the placement at 23 (B-0161/0163). Told to Joe: the invite and reconnaissance (19, 20; B-0203/0204) now fall after the ball, and Korede's last scene after the ball (B-0194) now falls before his move at 18; both need his word.

## 2026-12-29 (evening): Go with this scaffold; start beat structures; no more replay page updates

**Joe, verbatim:** "Stop updating the replay page in the future. Let's go with this and start with beat structures. We'll find the answers for the soft parts as we go. Ch1 still opens with korede, yes?"

**Coded:** BOOKS B-0223. The regenerated scaffold on the working piece set (B-0216) is the map to build from; soft spots get answered during the beat work. Replay page is frozen as of this evening.

## 2026-12-29 (evening): Chapter 1 beat structure ratified

Claude laid out chapter 1 as eleven shots from Joe's rulings (B-0089 to B-0101, B-0148, B-0149), with two additions marked as Claude's: the Go Squad talk also on Korede's stream, and the camera staying on Korede while the crowd thins. Filed at 5_story_bibles/book_2/structure/BEATS_FEAR_RESPONSE.md.

**Joe, verbatim:** "Ratify. Move on to Ch 2."

**Coded:** BOOKS B-0224.

## 2026-12-29 (evening): Chapter 2: use the Book 1 powers; the repertoire has grown

Claude's chapter 2 shots left each power unnamed.

**Joe, verbatim:** "You need to read up on their powers established in book 1. They would have added moves to their repertoire since then now that they openly collaborate with ahdia"

**Coded:** BOOKS B-0225. Read for it: Book 1 ch16 page (triggers, mechanism); other chapters from THREADS rows.

## 2026-12-29 (evening): Book 2 powers are signaled by a palm button on the battlesuits

**Joe, verbatim:** "For this book the powers are now signaled using a palm button they all have on their battle suits. All it is is a light that triggers on the monitor that indicates for ahdia to respond to by teleporting using a Faeris drone to their location and then back."

**Coded:** BOOKS B-0226. Stands beside T-0604/T-0605 (Ahdia works from the MCC; Tess works alone with her own FAERIS).

## 2026-12-29 (evening): Korede does not see Ahdia in chapter 2

Claude had proposed that Korede sees a sixth person appearing at squad members' shoulders.

**Joe, verbatim:** "No to korede seeing ahdia"

**Coded:** BOOKS B-0227.

## 2026-12-29 (evening): The palm button is invisible to onlookers

Claude had written the palm closing as something Korede and the reader watch.

**Joe, verbatim:** "No one can see that they close their palm. That's not something that anyone is going to clock. They just look like they have powers."

**Coded:** BOOKS B-0228.

## 2026-12-29 (evening): Super strength is not part of the squad's act

Claude's chapter 2 shot 6 had a hand closing on a rifle barrel and folding it, taken from Book 1 ch16 line 67 (rewrite pilot text).

**Joe, verbatim:** "Super strength isn't part of their act. At least not a hand closing on a barrel"

**Coded:** BOOKS B-0229. Told to Joe: the Book 1 ch16 page as it stands has that barrel fold and a six-hundred-pound machine torn off its bolts (16:65-67); not changed, his call.

## 2026-12-29 (evening): Chapter 2 ends on Korede's stream at a million views

**Joe, verbatim:** "End on korede checking to see a million views on his stream."

**Coded:** BOOKS B-0230. Adds the last shot after the squad leaves and the marchers get away (B-0103).

## 2026-12-29 (evening): Riot police carry no guns

Claude's chapter 2 shot 6 had guns clicking on nothing.

**Joe, verbatim:** "Guns wouldn't be issued during a riot"

**Coded:** BOOKS B-0231.

## 2026-12-29 (evening): Group codified rulings by category

Claude had reported the evening's rulings as a list of B-numbers.

**Joe, verbatim:** "this coding system doesn't make sense to me. It's just a bunch of numbers. You need to group by category."

Earlier, same evening: "Codify as we ratify. I forgot ch1"

**Done:** the evening's rulings (B-0218 to B-0231) were also filed under their categories: characters, character arcs, powers, items, organizations, chapters, mechanics. From here on each ratified point goes to its category ledger in the same turn, and reports to Joe are grouped by category with plain names.

## 2026-12-29 (evening): Codifying must adhere to the existing codex

**Joe, verbatim:** "I could swear I've asked for codifying before, and this shouldn't be new. It should actually adhere to the existing codex"

Restates the standing rule of 2026-12-26 (codify as we go, one code system). No new row.

## 2026-12-29 (evening): Backfill of the day's rulings into the category ledgers

**Joe, verbatim:** "It pisses me off how you plainly ignore resources I invested time building"

**Done:** of the 151 rulings B-0067 to B-0217 that sat only in BOOKS.jsonl, 125 were filed under existing codes in their category ledgers (153 rows, each carrying its B-id in `from`): CHARACTER_ARCS 100, CHAPTERS 20, MECHANICS 13, RELATIONSHIPS 7, ORGANIZATIONS 6, CHARACTER_FACTS 4, LOCATIONS 2, POWERS 1. The other 26 are book-level (method, game, tone, title, structure, whole-map placeholders) or superseded (B-0125, B-0201, B-0202) and stay in BOOKS. No new codes were created.

## 2026-12-29 (evening): The codex has to be future proof

**Joe, verbatim:** "This needs to be future proof. Think about how large this is going to get after 8 or 10 books"

Claude answered with where the present layout strains at that size and what would hold; nothing built, awaiting his word.

## 2026-12-29 (evening): Build the future-proofing now

**Joe, verbatim:** "Built now"

**Done:** `ledger/tools/rule.py` (add, now, history, supersede, check, categories); per-book decisions logs in `ledger/decisions/`; book-level rulings marked `scope: book`; replaced and amended rulings marked; book labels on ruling rows normalised; SUITE_PROTOCOL.md and CODIFY_AS_WE_GO.md updated. This is the last entry added to this file by hand; new rulings go through rule.py.
