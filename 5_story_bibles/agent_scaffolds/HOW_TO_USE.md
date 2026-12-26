# How to use the character scaffolds

These files let one AI agent per character propose plot points, then work out one shared set of events with the others. Joe decides what becomes the book.

- `BOOK_2_SCAFFOLDS.md`: 11 characters or pairs
- `BOOK_4_SCAFFOLDS.md`: 14 characters or pairs
- `book_2_game.pgn` and `book_4_game.pgn`: the games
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

Allow two passes for each meeting point. If it still isn't agreed, write both options under OPEN and move on.

## Round 4: the coordinator's check

The coordinator puts the chosen cards in one list and checks that:

- each event happens once, in one place, at one time
- nobody is in two places, or acts on something they haven't learned
- every event is caused by an earlier one or clearly starts something new
- every [Joe] line is still true
- each character changes, and at least one thing goes right before it goes wrong
- the same turn isn't repeated with different names
- sealed facts stay sealed until the event that reveals them

The coordinator doesn't fix problems by inventing plot. A problem goes back to the agents involved once, then to Joe.

## What Joe gets

1. One ordered list of events, a line or two each.
2. One short paragraph per character, showing how they change.
3. The choices the agents couldn't settle, each with two options and what each one leads to.
4. The best ideas that were dropped, in case he wants one back.

Nothing goes into a story bible or the manuscript until Joe approves it.
