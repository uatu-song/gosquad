# Second outside read of the Chess and Dice manual (v0.2)

Same reader as the first read, 2026-12-31, given only the revised manual. The reader's words. Percentages are computed from the two-d10 distribution and the stated rules; items marked "estimate" are the reader's judgement.

1. **Earlier problems.**
   - **Weights dictating the read: fixed.** An unmodified factor clears the bar 12% of the time, 20% at weight 2 and 30% at weight 3. That is a nudge. The problem returns through addition, though (see 2).
   - **Every move extreme: fixed.** A solo owner with an average card gets a quiet move 36% of the time, 28% with two people and 22% with three.
   - **Value tilt: fixed by removal.** The cost is that a 60-point blunder and a routine move now roll identically; the board supplies only who and good or bad.
   - **Meters not binding: not fixed in practice.** Cost has no stat, so it reads high 6% of the time. Nobody falls from 10 to 5 in one game (estimate), so the penalties never fire.
   - **Romance: mostly fixed.** An unmarked pair at standing 0 becomes a possibility 0.15% of the time per roll, and 1.4% at standing +5.
   - **Unowned moves: fixed,** but the owner is a random side member acting alone.
   - **Undefined terms: about half fixed** (see 3).

2. **New problems.**
   - **Standing is a one-way ratchet.** Standing is added to the roll that changes standing. At +3 a low reading is impossible and a high one comes 21% of the time; at +5, 36%. The same holds in the negative direction, so "broken" can never mend, which contradicts "nothing is permanent".
   - **Pairs at 0 barely move.** They change 12% of the time per shared roll, in a random direction, so over a few shared moves they stay put (estimate). The author's starting numbers therefore decide where pairs end up.
   - **Any modifier of plus or minus 3 removes one direction.** A stat of 7 can never read low. The claim that dice can still overturn values fails there.
   - **Chemistry stacks on top.** Chemistry +4 with Fighting 6 gives Skill a high reading 45% of the time and never a low one. Chemistry does not feed itself; it inherits the standing ratchet.
   - **Card changes are close to inert.** They need a "very" result (6%) on a move worth 10 or more, perhaps a fifth of moves (estimate), and then a second or third such move in company. Where they do fire, high stats rise and low stats fall.
   - **Weights are gained more easily than lost.** "Three of a person's moves" has no time window.
   - **The worked move disagrees with the rules.** A value of plus 30 should lift the whole side's Morale, the owner's Confidence is never addressed, and chemistry lands on exactly minus 0.5 with no rounding rule.

3. **Still cannot carry out.**
   - Confidence feeds no factor.
   - The Power stat is "one line", yet it is added and halved, and its threshold differs from the other meters.
   - "Swing" is not distinguished from value.
   - Unclear whether opposing holders of a captured piece get Regard and Trust rolls, chemistry or meter changes.
   - Nothing says which three people are in the scene if more hold the piece, or who pays Cost.
   - "Second qualifying move" does not say whether it means the same stat or the same group.
   - The roll check has no stated procedure.
   - "Crosses the middle" and the effect of a captured piece remain undefined.
   - Piece plus/minus feeds no rule.
   - Part 6 still says the door opens on "the top three factors".

4. **By hand?** No. A 56-turn game is roughly 550 results, or 1,100 dice (estimate), plus a pair matrix, counters and group logs. One slip corrupts everything after it. It should run as a program with a printed log.

5. **Next three changes.**
   - **Break the ratchet.** Roll standing changes without adding the standing (or add half), and cap the total modifier on any roll at plus or minus 2 so both directions stay possible.
   - **Build the program and simulate a few hundred games before tuning by feel.** Then rescale Cost, meters and card changes so they fire within one game, or state plainly that they only matter across several stories.
   - **Wire up or cut the dead parts** (Confidence, plus/minus, captured pieces, the balance check), and let the size of the move's value do something that leaves direction alone, such as lowering the bar on big swings.
