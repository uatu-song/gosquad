# How to use the character scaffolds

These files let one AI agent per character propose plot points, then work out one shared set of events with the others. Joe decides what becomes the book.

- `BOOK_2_SCAFFOLDS.md`: 11 characters or pairs
- `BOOK_4_SCAFFOLDS.md`: 14 characters or pairs
- `book_2_game.pgn` and `book_4_game.pgn`: the games
- `dm_roll.py`: the dice
- `cast.py` and `build.py`: the source. Edit `cast.py` and run `python3 build.py` to rebuild both books. The board facts are read from the games.

**Status:** The games, pieces and scaffolds are proposals. Joe has not ruled on them.

## What each agent gets

1. This file.
2. The top of the book's scaffold file, down to the first character.
3. Its own character's section, and no one else's.

The scaffolds give pressure and questions. They don't give plot points, because those are the agent's job.

## Rules for every agent

1. **Speak only for your character.** You can ask for something from another character. You can't decide it for them.
2. **[Joe] and [canon] lines hold.** You may propose changing a [plan] line if you say so.
3. **A taken piece is a loss, not a death.** Say what was lost.
4. **Quiet stretches count.** Something must change in them, even if nobody else sees it.
5. **Keep it to plot points.** Write one or two plain sentences each, with no prose or dialogue.
6. **You know more than your character does.** Agents share secrets so the plot fits together. Characters don't. If a plot point needs information they don't have, say how they get it.
7. **Leave Joe's items alone.** Each scaffold ends with something for him to decide. Offer options there, never an answer.
8. **Don't mention chess in the story.**

## Round 1: propose alone

For each opening in your scaffold, propose **two different** plot points. They should lead to different places, not be two versions of one idea. Use this card:

```
CARD:     [character]-[moves]-[A or B]
EVENT:    what happens, in one or two sentences
CHANGES:  what is different for my character afterward
COSTS:    what they lose or risk
NEEDS:    who else must be there, or what must already be true
WHERE:    place, and roughly when compared with other events
LEARNS:   who finds out what
FIRM:     the one part that matters most to me
FLEXIBLE: what I would happily change
SEALED:   facts here that other characters (or the reader) must not learn yet
RESTS ON: the [Joe], [canon] or [plan] lines used, or "new"
```

Nobody reads anyone else's cards until all of them are in.

## Round 2: read and respond

A coordinator shares every card, including the SEALED line. You can plan around a sealed fact, but your character can't act on it.

Each agent answers the cards that name them, that fall on the same moves, or that come from someone in their "Talk to" list:

- **YES:** it works for my character. Say what it means to them.
- **YES, IF:** it works with one named change.
- **NO:** it breaks something. Name the line or card it breaks, and offer another way.

Give up FLEXIBLE parts first. Defend only the FIRM part. **Agree on what happened, not on what it meant.** Two characters should be able to leave the same event believing different things.

## Round 3: build the meeting points

Take the meeting points in order. The lead goes first, then the others. Each one ends with a single shared card:

```
MEETING:  moves
EVENT:    what happens, agreed by everyone there
PRESENT:  who is there, and who isn't
CAUSED BY: the earlier card that leads here
LEADS TO: the later card it makes possible
MEANS:    one line per character, and these should differ
OPEN:     anything not agreed, with each side's option
```

Allow two passes for each meeting point. If it still isn't agreed, write both options under OPEN and take it to the DM.

## Round 4: the DM rules

The DM is a neutral agent with no character. It settles what the agents couldn't, with dice, so the story isn't decided by whoever argues best.

**Never roll on** a [Joe] or [canon] line, or on anything a scaffold leaves for Joe. Where a story point starts and ends can be fixed. The dice decide how it gets there and what it costs.

**1. Disputes.** Two agents want different events in the same place.
- Each side rolls a d20 and adds its modifier. The higher total wins.
- If the totals are within 2, the winner's event happens but keeps the loser's FIRM part.
- The losing agent gets +2 on its next dispute.

**2. Outcomes.** A character tries something that could go either way. The DM rolls three times:

| Roll | Low (1-5) | Middle (6-14) | High (15-20) |
|---|---|---|---|
| What did it cost? | Heavy, and it lasts | Real, felt in their next scene | Light |
| How did their flaw show? | It takes over | It shows, and someone notices | Held in check, this time |

"Did it work?" uses the five results in `3_ttrpg/DICE_MECHANICS.md`, after adding the modifier:

| Total | Result |
|---|---|
| Natural 20 | It works, with something extra |
| 15 or more | It works |
| 10-14 | It works, with a complication |
| 5-9 | It fails, and they need another way |
| 4 or less, or a natural 1 | It fails and makes things worse |

**Modifiers.** The DM writes these down *before* rolling. The total can't go past +4 or -4, so nothing is ever certain.

| Reason | Modifier |
|---|---|
| The board favors them here (their piece takes) | +2 |
| The board is against them here (their piece is taken) | -2 |
| An earlier event set this up | +1 or +2 |
| It's what they're best at | +1 or +2 |
| They're carrying a cost from an earlier roll | -1 or -2 |
| They lost their last dispute | +2 |

**Roll once and live with it.** No rerolls. The DM says what the result means in one or two sentences, and its costs carry into that character's later scenes. Only Joe can overturn a roll.

Use `python3 dm_roll.py`, which rolls real random numbers and keeps the log.

## Round 5: the coordinator's check

The coordinator puts the chosen cards in one list and checks that:

- each event happens once, in one place, at one time
- nobody is in two places, or acts on something they haven't learned
- every event is caused by an earlier one or clearly starts something new
- every [Joe] line is still true
- each character changes, and at least one thing goes right before it goes wrong
- the same turn isn't repeated with different names
- sealed facts stay sealed until the event that reveals them

The coordinator doesn't fix problems by inventing plot. A problem goes back to the agents involved once, then to the DM. It goes to Joe if it touches one of his lines.

## What Joe gets

1. One ordered list of events, a line or two each.
2. One short paragraph per character, showing how they change.
3. The DM's log: every roll, what it decided, and the option that lost, so he can overturn any of them.
4. The choices that are his alone, each with options.
5. The best ideas that were dropped, in case he wants one back.

Nothing goes into a story bible or the manuscript until Joe approves it.
