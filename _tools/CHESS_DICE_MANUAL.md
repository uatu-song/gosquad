# The Chess and Dice Story Method: a manual

Version 0.2. A working draft of a process, written so it can be used on any story and any cast.

## What it is for

It turns one finished chess game into the event skeleton of a story, and uses dice to discover what each event was like for the people in it. The game decides **what happens and how it comes out**. The dice decide **why, how, at what cost, and between whom**. The author decides **what it means**, and sets the tone.

It produces a report of a story, not prose. Writing comes after.

## What you need

1. One complete chess game, move by move. A messy amateur game works better than a clean master game, because mistakes are where stories turn.
2. A chess engine to score every position.
3. A cast: the people of the story, sorted onto the two sides.
4. A handful of anchor moments the author already knows must happen.
5. Dice: twenty-sided, and a way to log every roll.

## Part 1. Read the game before touching the story

**1.1 Score every move.** Run the engine on the position after each move. Convert each score to a chance of winning from 0 to 100 with a standard curve, so that a lead of ten pawns and a lead of twenty both read as "nearly certain".

**1.2 Trace every move forward.** For each move write one or two plain sentences on what it later causes, allows or costs. A pawn pushed on move 2 that guards the mating square on move 28 is a thread. The threads are the story's cause and effect.

**1.3 Give every move a value.** A move's value is the mover's side's winning chance after it, minus that side's chance after its own previous move. Punishing the other side's error earns a plus. Making an error earns a minus. Nothing is added for checkmate; the final position simply counts as what it is.

**1.4 Add up by piece.** Each piece's plus/minus is the sum of its moves' values. This shows which pieces carried the result and which gave it away.

**1.5 The kings are flags.** A king is not a person. Each king is the thing the other side is trying to take. Each person may read their own side's flag as something different: what they personally stand to lose.

**1.6 The introduction rule.** Until the first piece crosses the middle of the board, both sides are still in exposition.

## Part 2. Build the cast

**2.1 Three pieces each.** Every person holds three pieces from their own side. Pieces may be shared by several people. A captured piece is a part of a person spent, not a death. The three can be assigned by the author or drawn at random. A person's plus/minus is the sum of their three pieces.

**2.2 A card for each person.** Eleven stats rated 1 to 7, where 4 is an ordinary capable adult:

- Body: Strength, Speed, Agility, Durability, Fighting
- Mind: Intelligence, Wisdom, Charisma, Nerve, Confidence
- Power: one line for whatever is special about them

**2.3 Weights.** For each person, one or two factors that matter most to them, rated 2 or 3. A weight does not push a result up or down. It lowers the bar that factor must clear to be read (4.4), so it is noticed more easily in either direction.

**2.4 Standing between every two people.** Two signed numbers from minus 5 to plus 5: Regard (do they favor each other) and Trust (would they rely on each other). Most pairs start at 0. Start others from what is already established, and mark each as established or guessed. Also mark each pair's romantic status: a couple, a possibility, or neither.

**2.5 Three meters each.** Health, Morale and Power, each from 0 to 10, starting at 10. At 5 or below a meter takes 1 off the rolls it touches; at 2 or below, 2. At 0 that person cannot own the next move. Optional: one meter for a whole group, for how hunted they are.

**2.6 Nothing on a card or between two people is permanent.** See Part 5.

## Part 3. Before each move: fix what cannot change

Write these down before any die is rolled. They are the guardrails that keep a result readable.

From the board:
- The outcome: good or bad for the mover, and by how much (the move's value)
- Who is in it: everyone holding the moving piece. Holders of a piece it takes are in it on the other side.
- What it must leave possible later (the forward trace)
- What is already spent (captured pieces)
- The stage of the story

From the story:
- Setting: where and when
- Who is physically present, and who cannot be
- What each person knows by now
- What they have with them, and what condition they are in (the meters)
- Any anchor moment pinned to this move
- Which earlier scene this one depends on
- The author's standing rules

Tone is never rolled.

## Part 4. Roll the move

Every die is logged the moment it is rolled, and the log is checked after every roll for tampering and for balance.

**4.1 Who is in it, and who owns it.** Everyone holding the moving piece is in the scene. Each rolls a d20; highest owns the move, ties reroll. A move by a king, or by a piece nobody holds, belongs to the side: everyone on that side rolls and the highest owns it.

**4.2 The factors.** Eight for the owner, and two more for each other person in the scene (up to three people).

| Factor | High means | Low means | Takes from the card |
|---|---|---|---|
| Skill | done cleanly | botched | Fighting, Agility, Power or Intelligence, fixed in Part 3 by what the move is |
| Nerve | courage | fear | Nerve |
| Insight | understood it | missed it | Wisdom |
| Charisma | others came with them | others pulled away | Charisma |
| Luck | chance helped | chance hurt | none |
| Timing | early or on time | late | Speed |
| Notice | widely seen | unseen | none |
| Cost | heavy price | light price | none |
| Regard (per person) | warmth | friction | the pair's Regard standing |
| Trust (per person) | relied on | doubted | the pair's Trust standing |

**4.3 One result.** Roll two d10 and add them (2 to 20, middle 11). Add the card: each stat point above 4 adds one, each below takes one off. Add the pair's standing for Regard and Trust. Subtract for low meters: Health touches Skill and Timing, Morale touches Nerve and Trust, and a Power meter at 3 or below halves the Power stat. So values bias results in proportion to their size, and the dice can still overturn them.

**4.4 The bar.** A result is read only if it lands at least 7 away from 11. For a factor weighted 2 the bar is 6; weighted 3, the bar is 5. Of what clears the bar, at most the three furthest from 11 are read. A move may produce three notable things, one, or none. A move with none is a quiet move.

**4.5 Chemistry.** Worked out, never rolled. For the people in this move: the average of Regard plus Trust standing across every pair among them, divided by 2 and rounded, added to Skill and Timing.
- One person: no chemistry. They act on their own card.
- Two people: that pair's standing.
- Three or more: the average of all pairs; plus 1 more if every pair is positive, minus 1 more if any pair is broken (Trust at minus 3 or worse).
A team's overall Chemistry is the average over all its pairs, and is reported, not used in rolls.

**4.6 The move's value is not added to any roll.** The outcome is already fixed by the board. The value only moves Morale (5.1). This keeps the rolls free to disagree with the outcome.

**4.7 Romance.** A notable high Regard reads as romantic for a couple. For a marked possibility it raises standing as usual, and the pair becomes a couple when Regard standing reaches plus 3. For any other pair, a very high Regard (8 or more above 11) calls for one d20, and on a 20 the pair becomes a marked possibility. Unlikely results are kept, not struck.

## Part 5. After the move: what changes

Only results that cleared the bar change anything. "Very" means 8 or more from 11.

**5.1 Meters.** A notable high Cost takes 1 (very high: 2) from Health if the move was physical, from Power if the Power stat was used, otherwise from Morale. Morale also moves with the move's value for everyone in the scene: up 1 for a value of plus 15 or more, down 1 for minus 15 or worse, and for the whole side on a swing of 25 or more.

**5.2 Standing between two people.** Notable high Regard or Trust with someone: plus 1 to that standing (very high: plus 2). Notable low: minus 1 (very low: minus 2). Trust at minus 3 marks the pair as broken.

**5.3 Weights.** A factor that clears the bar in three of a person's moves gains a weight point (to 3 at most). A weighted factor that stays quiet for that person's next five owned moves loses one.

**5.4 The card.** A very high result on a move whose value is minus 10 or worse: that stat goes up one. A very low result on a move whose value is 10 or more either way: that stat goes down one. Confidence goes up one after owning a move worth plus 15 or more, down one after minus 15 or worse.

**5.5 How credit and blame divide.** These changes apply in full to a person acting alone. With two in the scene, card and Confidence changes need a second qualifying move before they apply. With three or more, a third. Standing changes always apply in full.

**5.6 Groups keep a record.** Each distinct set of people who share a move has its results logged under that grouping, so a pair or trio that keeps succeeding or failing together can be seen.

**5.7 Everything is logged per move.** Where everyone stands at the end is the finding, and is where they start the next story.

## Part 5b. Reading a result

The outcome is fixed, so the rolls can only explain it. When they agree with the outcome, the move is plain. When they disagree, there is a reason to find, and that reason is plot nobody planned:

- Bad outcome, high Skill, low Luck: done right, went wrong anyway
- Bad outcome, low Insight, high Nerve: charged in blind
- Good outcome, low Skill, high Luck: a fluke
- Good outcome, low Trust: it worked and it cost them with their own side

## Part 6. Two ways to play it

- **Run it through.** Roll the whole game with nothing struck, then read the log.
- **Behind the door.** Roll in secret. For each move the author is told only what is fixed and whose move it is, chooses the setting and what that person is trying to do, and then the door opens on the top three factors.

## What the dice never touch

The outcome of a move, who wins, the anchor moments, the tone, and the author's standing rules.

## A worked move

Move: a rook takes a pawn. The board scores it plus 30 for the mover's side. Two people hold the rook, A and B. Setting and the rest of Part 3 are fixed. The move is physical, so Skill takes Fighting.

- Ownership: A rolls 14, B rolls 9. A owns it; B is in the scene.
- A's card: Fighting 6, Nerve 3, Wisdom 4, Charisma 4, Speed 5. A's weight: Nerve 2. A and B stand at Regard plus 1, Trust minus 2. Meters full.
- Chemistry for the pair: (1 + minus 2) divided by 2, rounded, is 0. Nothing added.
- Rolls (two d10 each): Skill 13 plus 2 for Fighting is 15, which is 4 above 11: not read. Nerve 6 minus 1 is 5, which is 6 below: weighted, bar 6, read as low. Insight 12: not read. Charisma 9: not read. Luck 19, 8 above: read as very high. Timing 10 plus 1: not read. Notice 11: not read. Cost 16, 5 above: not read. Regard with B 12 plus 1: not read. Trust with B 4 minus 2 is 2, 9 below: read as very low.
- The read: Luck very high, Trust with B very low, Nerve low.
- Inside a fixed good outcome: A took it scared and got lucky, and B saw it.
- Changes: Trust between A and B drops 2, to minus 4, which marks the pair as broken. Morale up 1 for both from the value. No card change: Nerve was low, not very low.

## What changed from version 0.1

Two dice added together replace a single d20. A bar must be cleared for a result to be read, so quiet moves exist. Weights lower the bar and no longer multiply. Values bias results by addition, in proportion. The move's value no longer tilts the rolls. Every move has an owner. Meters have a scale and bind at zero. Cards, weights and standing all change with results. Chemistry is computed for whoever is in the move. Romance is earned over several moves. Every roll is logged and checked.

## Known weak points in this version

- The thresholds (the bar, the standing limits, the values of 10, 15 and 25) are first guesses.
- Version 0.2 has not been run on a full game.
- Screen time still follows how often a person's pieces move.
- The cards, weights and starting standing are only as good as whoever fills them in.
- One move can still outweigh all the others in the plus/minus when a game is lost from a winning position.
