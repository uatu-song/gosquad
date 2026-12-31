# The 34-move game, move by move

A candidate for Book 3. Board facts only: no game is chosen and no pieces are assigned.

Source: `5_story_bibles/agent_scaffolds/book_2_game.pgn`. Scores are from White's side, in pawns: plus means White is better, minus means Black is better. Engine: Stockfish 16, depth 22, same script as the other two reports.

## 1. The game in brief

- **Played by:** MONCHIE05 (White) and jssong3 (Black) on Chess.com. Per the project notes, jssong3 is Joe.
- **Result:** White wins, 34 moves. No checkmate. The file does not say whether Black resigned or ran out of time.
- **Which side the squad would be:** not decided. Black is the side that loses, so a losing squad would be Black here. In the 28-move game the losing side is White.

Nobody controls this game for long. It stays fairly close for seven moves, then the lead changes hands again and again. There are nine blunders, five by Black and four by White. Each of the first four times Black blunders, White blunders it back on the very next move. Black wins White's queen at move 26 and is far ahead by move 28. At move 29 Black puts their own queen where a knight can take her, and this time White takes. The last five moves are White finishing a won game.

## 2. The shape in phases

- **Opening, moves 1 to 7.** One pawn each comes off. Black's queen is out from move 2 and keeps moving. The score stays within about a pawn and a half either way.
- **First scramble, moves 8 to 12.** Black leaves a bishop to be taken, White misses it and leaves a piece in danger, and Black misses that. It ends with a bishop-for-knight trade and a level game.
- **The lull, moves 13 to 15.** Both sides finish setting up. The kings castle to opposite sides. No threats land.
- **Black presses, moves 16 to 23.** Black's knight and bishop push White's queen around. White moves her five times in six moves (17, 18, 20, 21, 22). Two chances for White to win go by, and nothing is captured.
- **The break, moves 24 to 28.** The center opens. Black gives a rook, then wins the queen with a knight check. Black's lead reaches its peak.
- **The turn, moves 29 and 30.** Black's queen steps onto a square a knight attacks and is taken.
- **The end, moves 31 to 34.** Rooks are traded, then White traps a bishop against the king.

## 3. Turning points

No forced mate was missed by either side. The blunders, in order:

1. **8... Qc5** (Black): cost about 4.7, from +0.5 to +5.2. Available: taking the f3 knight, for an even trade.
2. **9. Bg5** (White): cost about 6.8, from +5.2 to -1.6. Available: taking the g4 bishop with the h-pawn.
3. **19... Nb3** (Black): cost about 5.4, from -1.7 to +3.7. Available: taking the c3 knight and winning a pawn.
4. **20. Qe3** (White): cost about 4.3, from +3.7 to -0.5. Available: taking the b4 bishop with the a-pawn.
5. **21... Nd4** (Black): cost about 5.4, from -0.4 to +5.0. Available: the queen to a6, guarding the b-pawn.
6. **22. Qg3** (White): cost about 7.8, from +5.0 to -2.8. Available: the queen taking the b-pawn with check.
7. **24... Rxe4** (Black): cost about 4.2, from -0.4 to +3.9. Available: the bishop to h5, attacking the d1 rook.
8. **25. Nxe4** (White): cost about 7.1, from +3.9 to -3.2. Available: taking the rook with the g2 bishop, so the c3 knight keeps guarding e2.
9. **29... Qf6** (Black): cost about 11.6, from -5.9 to +5.7. Available: the bishop check on e5.

Every blunder after the first moves the lead from one side to the other. Smaller mistakes do it a few more times. After move 29 it stays with White.

## 4. Move by move

### Move 1: e4 d5

**White, e4:** The pawn goes from e2 to e4 (its first move). The king's pawn takes space in the center and lets the queen and king's bishop out.
*Score +0.3 to +0.2. Best move.*

**Black, d5:** The pawn goes from d7 to d5 (its first move). Black's queen's pawn meets it head on; each pawn can now take the other.
*Score +0.2 to +0.8. Small slip, 0.6 (engine wanted e5).*

### Move 2: exd5 Qxd5

**White, exd5:** The pawn goes from e4 to d5 and takes a pawn. White takes first and is a pawn up for one half-move.
*Score +0.8 to +0.7. Best move.*

**Black, Qxd5:** The queen goes from d8 to d5 (its first move) and takes a pawn. The queen takes back, so material is level. She is out in the open on Black's second move.
*Score +0.7 to +0.8. Best move.*

### Move 3: Nf3 Nf6

**White, Nf3:** The knight goes from g1 to f3 (its first move). The knight comes out, guards the center and gets ready for castling. The engine wanted the other knight out first, with an attack on the queen.
*Score +0.8 to +0.3. Small slip, 0.5 (engine wanted Nc3).*

**Black, Nf6:** The knight goes from g8 to f6 (its first move). Black's knight comes out and backs up the queen.
*Score +0.3 to +0.7. Small slip, 0.4 (engine wanted Bg4).*

### Move 4: c4 Qe4+

**White, c4:** The pawn goes from c2 to c4 (its first move). The pawn attacks the queen and forces her to move.
*Score +0.7 to +0.1. Small slip, 0.6 (engine wanted Nc3).*

**Black, Qe4+:** The queen goes from d5 to e4 and gives check. She gives check instead of stepping back. It looks active, but White can block and get pieces out while she stands in the open.
*Score +0.1 to +1.4. Mistake, costs about 1.3 (engine wanted Qa5).*

### Move 5: Qe2 Bg4

**White, Qe2:** The queen goes from d1 to e2 (its first move). The queen blocks the check and offers a queen trade. A bishop block would have kept White clearly ahead; this one lets Black off.
*Score +1.4 to -0.3. Serious mistake, costs about 1.7 (engine wanted Be2).*

**Black, Bg4:** The bishop goes from c8 to g4 (its first move). The bishop comes out and leans on the f3 knight, which stands in front of White's queen. The queen trade is still on offer.
*Score -0.3 to 0.0. Small slip, 0.3 (engine wanted Nc6).*

### Move 6: d3 Qf5

**White, d3:** The pawn goes from d2 to d3 (its first move). The pawn attacks the queen again. White passes up the trade.
*Score 0.0 to -0.3. Small slip, 0.3 (engine wanted Qxe4).*

**Black, Qf5:** The queen goes from e4 to f5. The queen steps back to safety, still beside her bishop.
*Score -0.3 to -0.2. Fine (engine's first choice was Bxf3).*

### Move 7: h3 Qa5+

**White, h3:** The pawn goes from h2 to h3 (its first move). The pawn attacks the g4 bishop. Black could take the knight and come out a little ahead.
*Score -0.2 to -0.7. Small slip, 0.4 (engine wanted Nbd2).*

**Black, Qa5+:** The queen goes from f5 to a5 and gives check. The queen gives a second check and leaves the bishop under attack from the pawn.
*Score -0.7 to +0.5. Mistake, costs about 1.1 (engine wanted Bxf3).*

### Move 8: Bd2 Qc5

**White, Bd2:** The bishop goes from c1 to d2 (its first move). The bishop blocks the check and attacks the queen. Now two Black pieces are attacked at once.
*Score +0.5 to +0.5. Best move.*

**Black, Qc5:** The queen goes from a5 to c5. The queen saves herself and leaves the bishop to be taken. The way out was to take the f3 knight, which leads to an even trade of queens. First blunder of the game.
*Score +0.5 to +5.2. BLUNDER, costs about 4.7 (engine wanted Bxf3).*

### Move 9: Bg5 Qa5+

**White, Bg5:** The bishop goes from d2 to g5. White does not take the bishop. White's own bishop goes to a square the queen can reach, held only by the f3 knight. If Black takes that knight, White loses a piece. Second blunder, straight after the first.
*Score +5.2 to -1.6. BLUNDER, costs about 6.8 (engine wanted hxg4).*

**Black, Qa5+:** The queen goes from c5 to a5 and gives check. Black does not take the knight either, and gives a third check. The chance to win a piece is gone.
*Score -1.6 to +0.5. Serious mistake, costs about 2.1 (engine wanted Bxf3).*

### Move 10: Nc3 Bh5

**White, Nc3:** The knight goes from b1 to c3 (its first move). The knight blocks the check. The g4 bishop is still under attack.
*Score +0.5 to 0.0. Small slip, 0.5 (engine wanted Qd2).*

**Black, Bh5:** The bishop goes from g4 to h5. The bishop finally backs away. It should have taken the knight; now White can chase it.
*Score 0.0 to +1.8. Serious mistake, costs about 1.8 (engine wanted Bxf3).*

### Move 11: g4 Bg6

**White, g4:** The pawn goes from g2 to g4 (its first move). The pawn chases the bishop again and takes space on the king's side.
*Score +1.8 to +1.8. Best move.*

**Black, Bg6:** The bishop goes from h5 to g6. The bishop drops back to its only good square. White is clearly better here.
*Score +1.8 to +2.0. Best move.*

### Move 12: Bxf6 gxf6

**White, Bxf6:** The bishop goes from g5 to f6 and takes the knight. White trades bishop for knight. That gives away most of the lead; the engine wanted the bishop back on d2, lined up behind the knight against the queen.
*Score +2.0 to +0.3. Serious mistake, costs about 1.8 (engine wanted Bd2).*

**Black, gxf6:** The pawn goes from g7 to f6 (its first move) and takes the bishop. The pawn takes back. Material is level, Black has doubled pawns, and the g-line is open.
*Score +0.3 to +0.3. Best move.*

### Move 13: Bg2 Nc6

**White, Bg2:** The bishop goes from f1 to g2 (its first move). The bishop takes the long diagonal and clears the way to castle.
*Score +0.3 to +0.3. Fine (engine's first choice was d4).*

**Black, Nc6:** The knight goes from b8 to c6 (its first move). Black's last knight comes out and clears the way to castle on the queen's side.
*Score +0.3 to +0.4. Fine (engine's first choice was Nd7).*

### Move 14: O-O O-O-O

**White, O-O:** Castles kingside: the king goes to g1 and the h1 rook comes to f1. White's king goes to the right-hand side, behind pawns that have already moved forward.
*Score +0.4 to +0.5. Best move.*

**Black, O-O-O:** Castles queenside: the king goes to c8 and the a8 rook comes to d8. Black's king goes to the left-hand side. The kings now sit on opposite wings, and Black's rook faces down the d-line.
*Score +0.5 to +0.4. Best move.*

### Move 15: Rad1 e5

**White, Rad1:** The rook goes from a1 to d1 (its first move). The rook comes to the d-line. It leaves the a-pawn with only the c3 knight to guard it, so White's small edge goes.
*Score +0.4 to -0.1. Small slip, 0.5 (engine wanted Rfd1).*

**Black, e5:** The pawn goes from e7 to e5 (its first move). The pawn takes the center and prepares a home for the knight on d4. The game is level.
*Score -0.1 to -0.1. Best move.*

### Move 16: Nh4 Nd4

**White, Nh4:** The knight goes from f3 to h4. The knight goes to the edge to attack the g6 bishop, and uncovers the g2 bishop's diagonal. It also stops guarding d4, which Black wants.
*Score -0.1 to -1.1. Mistake, costs about 0.9 (engine wanted Nd5).*

**Black, Nd4:** The knight goes from c6 to d4. Black's knight takes the central square and attacks the queen. Black is better for the first time in a lasting way.
*Score -1.1 to -1.2. Best move.*

### Move 17: Qe3 Bc5

**White, Qe3:** The queen goes from e2 to e3. The queen steps aside and attacks the knight, which the e-pawn guards.
*Score -1.2 to -1.2. Best move.*

**Black, Bc5:** The bishop goes from f8 to c5 (its first move). The bishop guards the knight and lines up on the queen behind it: if the knight moves, the bishop attacks her.
*Score -1.2 to -0.8. Small slip, 0.4 (engine wanted c6).*

### Move 18: Qd2 Bb4

**White, Qd2:** The queen goes from e3 to d2. The queen steps out of that line. The engine preferred a pawn push on the left and letting her stay.
*Score -0.8 to -1.6. Mistake, costs about 0.8 (engine wanted a3).*

**Black, Bb4:** The bishop goes from c5 to b4. The bishop moves on to press the c3 knight, together with the queen behind it.
*Score -1.6 to -1.2. Small slip, 0.4 (engine wanted Ne6).*

### Move 19: a3 Nb3

**White, a3:** The pawn goes from a2 to a3 (its first move). The pawn attacks the bishop. Black can take the c3 knight and win a pawn.
*Score -1.2 to -1.7. Small slip, 0.5 (engine wanted Rfe1).*

**Black, Nb3:** The knight goes from d4 to b3. The knight jumps in to attack the queen and leaves the b4 bishop to be taken. If the pawn takes it, that pawn also attacks Black's queen. Third blunder.
*Score -1.7 to +3.7. BLUNDER, costs about 5.4 (engine wanted Bxc3).*

### Move 20: Qe3 Bc5

**White, Qe3:** The queen goes from d2 to e3. White moves the queen and does not take the bishop. Fourth blunder; Black is slightly better again.
*Score +3.7 to -0.5. BLUNDER, costs about 4.3 (engine wanted axb4).*

**Black, Bc5:** The bishop goes from b4 to c5. The bishop escapes and attacks the queen as it goes.
*Score -0.5 to -0.4. Best move.*

### Move 21: Qf3 Nd4

**White, Qf3:** The queen goes from e3 to f3. The queen steps away and points at the b-pawn beside Black's king.
*Score -0.4 to -0.4. Best move.*

**Black, Nd4:** The knight goes from b3 to d4. The knight goes back to d4 and attacks the queen, but nothing guards the b-pawn. The queen can take it with check and White is winning. Fifth blunder.
*Score -0.4 to +5.0. BLUNDER, costs about 5.4 (engine wanted Qa6).*

### Move 22: Qg3 Rhe8

**White, Qg3:** The queen goes from f3 to g3. White retreats the queen instead of taking with check. Sixth blunder, and the costliest White move of the game. Black can now give up the queen for the c3 knight and win White's queen back with a knight check.
*Score +5.0 to -2.8. BLUNDER, costs about 7.8 (engine wanted Qxb7+).*

**Black, Rhe8:** The rook goes from h8 to e8 (its first move). Black does not play it and brings the last rook to the center. That still leaves the knight check in the position.
*Score -2.8 to -0.6. Serious mistake, costs about 2.2 (engine wanted Qxc3).*

### Move 23: g5 e4

**White, g5:** The pawn goes from g4 to g5. The pawn pushes at Black's f-pawn. The engine wanted the king off the square where the knight check would hit him.
*Score -0.6 to -2.3. Serious mistake, costs about 1.8 (engine wanted Kh1).*

**Black, e4:** The pawn goes from e5 to e4. The pawn pushes into the center. This opens a line for White's queen toward Black's king, and most of Black's lead goes.
*Score -2.3 to -0.5. Serious mistake, costs about 1.8 (engine wanted f5).*

### Move 24: dxe4 Rxe4

**White, dxe4:** The pawn goes from d3 to e4 and takes a pawn. White takes the pawn, the first capture since move 12. The d1 rook now faces the d4 knight.
*Score -0.5 to -0.4. Best move.*

**Black, Rxe4:** The rook goes from e8 to e4 and takes a pawn. The rook takes back on a square where White can take it with knight or bishop. Seventh blunder on the engine's count, but there is a trap in it: the c3 knight is what guards e2.
*Score -0.4 to +3.9. BLUNDER, costs about 4.2 (engine wanted Bh5).*

### Move 25: Nxe4 Ne2+

**White, Nxe4:** The knight goes from c3 to e4 and takes the rook. The knight takes the rook and walks into the trap, because e2 is now unguarded. Taking with the bishop was safe. Eighth blunder. White is a rook ahead for one half-move and losing.
*Score +3.9 to -3.2. BLUNDER, costs about 7.1 (engine wanted Bxe4).*

**Black, Ne2+:** The knight goes from d4 to e2 and gives check. The knight attacks king and queen together, with check.
*Score -3.2 to -3.4. Best move.*

### Move 26: Kh2 Nxg3

**White, Kh2:** The king goes from g1 to h2. The king has to move. The queen cannot be saved.
*Score -3.4 to -3.5. Best move.*

**Black, Nxg3:** The knight goes from e2 to g3 and takes the queen. The knight takes White's queen.
*Score -3.5 to -3.6. Best move.*

### Move 27: Kxg3 Bd4

**White, Kxg3:** The king goes from h2 to g3 and takes the knight. The king takes the knight himself and stands in the open. The engine wanted the rooks traded with check first.
*Score -3.6 to -5.2. Serious mistake, costs about 1.6 (engine wanted Rxd8+).*

**Black, Bd4:** The bishop goes from c5 to d4. The bishop leaves the e4 knight's attack and blocks the line between the rooks. Black is still winning; taking the knight was stronger.
*Score -5.2 to -3.8. Mistake, costs about 1.4 (engine wanted Bxe4).*

### Move 28: Nxf6 Qxg5+

**White, Nxf6:** The knight goes from e4 to f6 and takes a pawn. The knight takes a pawn and lands where the d4 bishop can take it. The engine wanted the other knight to take the g6 bishop.
*Score -3.8 to -5.9. Serious mistake, costs about 2.2 (engine wanted Nxg6).*

**Black, Qxg5+:** The queen goes from a5 to g5, takes a pawn and gives check. The queen takes a pawn with check. This is Black's high point: queen and bishops around a king with little cover.
*Score -5.9 to -5.8. Best move.*

### Move 29: Ng4 Qf6

**White, Ng4:** The knight goes from f6 to g4. The knight drops back to block the check. It is White's best move, and it leaves the knight aimed at f6.
*Score -5.8 to -5.9. Best move.*

**Black, Qf6:** The queen goes from g5 to f6. The queen moves to f6, where that knight can take her. A bishop check on e5 kept Black winning. Ninth and last blunder, and the biggest swing of the game.
*Score -5.9 to +5.7. BLUNDER, costs about 11.6 (engine wanted Be5+).*

### Move 30: Nxf6 Bxf6

**White, Nxf6:** The knight goes from g4 to f6 and takes the queen. The knight takes the queen. For the first time White answers a blunder with the best move.
*Score +5.7 to +5.6. Best move.*

**Black, Bxf6:** The bishop goes from d4 to f6 and takes the knight. The bishop takes the knight. It leaves d4, so the line between the rooks opens. The bishop also attacks the h4 knight.
*Score +5.6 to +5.6. Fine (engine's first choice was Be5+).*

### Move 31: Rxd8+ Kxd8

**White, Rxd8+:** The rook goes from d1 to d8, takes the rook and gives check. White trades rooks with check.
*Score +5.6 to +5.6. Best move.*

**Black, Kxd8:** The king goes from c8 to d8 and takes the rook. The king takes back. White has rook, bishop and knight against two bishops.
*Score +5.6 to +5.6. Best move.*

### Move 32: Nf3 Bd3

**White, Nf3:** The knight goes from h4 to f3. The knight steps back from the bishop's attack to f3. Taking the g6 bishop was stronger; White is still winning.
*Score +5.6 to +4.9. Small slip, 0.7 (engine wanted Nxg6).*

**Black, Bd3:** The bishop goes from g6 to d3. The bishop attacks the rook. It also steps onto the same line as its own king with nothing guarding it.
*Score +4.9 to +6.4. Serious mistake, costs about 1.5 (engine wanted Bxb2).*

### Move 33: Re1 Bxb2

**White, Re1:** The rook goes from f1 to e1. The rook steps away. Going to d1 at once would have pinned the bishop to the king.
*Score +6.4 to +5.4. Mistake, costs about 1.0 (engine wanted Rd1).*

**Black, Bxb2:** The bishop goes from f6 to b2 and takes a pawn. The other bishop takes a pawn. The d3 bishop is still in danger.
*Score +5.4 to +6.1. Small slip, 0.7 (engine wanted Bxc4).*

### Move 34: Rd1

**White, Rd1:** The rook goes from e1 to d1. The rook goes to d1 after all. The bishop cannot leave the line without exposing the king, and nothing guards it, so White wins it next. The game ends here.
*Score +6.1 to +6.1. Best move.*

## Each move traced forward

What each move later causes, allows or costs. "Flag" means the king. Board facts only; no pieces are assigned.

- **1 e4** (White): This pawn is traded off at once, at 2. Its leaving opens the middle line that both queens end up fighting on.
- **1... d5** (Black): Offered to be taken, and is, next move.
- **2 exd5** (White): Takes and is retaken. First blood, an even trade, over by move 2.
- **2... Qxd5** (Black): Brings Black's queen out on its second move. It then moves five more times by move 9, chased or checking. Only a knight and a bishop join it in that time.
- **3 Nf3** (White): This knight goes to the edge at 16, comes back at 32, and is one of the few pieces standing at the end, on this same square.
- **3... Nf6** (Black): This knight is taken on this square at 12, and the pawn that retakes leaves a hole a White knight lands in twice, at 28 and 30.
- **4 c4** (White): The pawn stays on c4 to the end. Its push invites the queen check that follows.
- **4... Qe4+** (Black): Check. It draws White's queen out to e2, where the two queens face each other.
- **5 Qe2** (White): White's queen blocks and then sits on e2 for twelve moves.
- **5... Bg4** (Black): This bishop is left where a pawn can take it from 7 onward. White never does. It backs away at 10 and 11 and is still on the board at the end, pinned.
- **6 d3** (White): This pawn holds the middle until 24, when it takes on e4 and sets off a run of swings.
- **6... Qf5** (Black): The queen backs away, the third of its early moves.
- **7 h3** (White): Attacks the bishop. It stays under attack for three moves, but White has only one turn free to take it, at 9. On 8 and 10 White has to answer a check.
- **7... Qa5+** (Black): Check instead of dealing with the bishop. White has to block, so the bishop is safe for a turn.
- **8 Bd2** (White): Blocks. This bishop moves again at 9 and is traded at 12.
- **8... Qc5** (Black): Leaves the bishop to be taken, this time with no check to protect it. By the engine Black's costliest move of the opening.
- **9 Bg5** (White): White does not take the bishop, on the one turn it could, and moves its own instead. The single largest miss of the first half.
- **9... Qa5+** (Black): Another check. The bishop is still under attack, but White has to answer the check first.
- **10 Nc3** (White): This knight becomes the busiest White piece of the ending: it takes the rook at 25 and a pawn at 28, blocks a check at 29, takes the queen at 30, and is taken at 30.
- **10... Bh5** (Black): The bishop finally steps back. It is pushed once more at 11.
- **11 g4** (White): Chases the bishop again. This pawn goes on to g5 at 23 and is taken there with check at 28.
- **11... Bg6** (Black): The bishop settles on g6 and does not move again until 32. It ends the game on the board.
- **12 Bxf6** (White): Trades bishop for knight. It breaks up the pawns in front of where Black's king side would be, and leaves f6 as a weak square.
- **12... gxf6** (Black): Retakes. This pawn is the one taken on f6 at 28.
- **13 Bg2** (White): The bishop goes to g2 and never moves again. At 25 the engine wanted this bishop to do the taking; a knight did instead and it cost the queen.
- **13... Nc6** (Black): This knight is the piece that wins White's queen: d4 at 16, a detour to b3 and back, then the fork at 25.
- **14 O-O** (White): The flag goes behind cover. It is drawn out at 26 and stands in the open on g3 at the end.
- **14... O-O-O** (Black): The flag goes to the far side. It moves only once more, to take a rook at 31.
- **15 Rad1** (White): Lines this rook up on the d-file. Sixteen moves later it takes the rook facing it and is taken back.
- **15... e5** (Black): This pawn pushes again at 23 and is traded at 24, the trade that sets off the swing.
- **16 Nh4** (White): The knight goes to the edge and sits out the whole middle of the game. It returns at 32.
- **16... Nd4** (Black): The knight takes the middle square. From here it is the forking piece waiting for its moment.
- **17 Qe3** (White): The first of five queen moves in six turns (17, 18, 20, 21, 22). The queen ends on g3, the square it is taken on.
- **17... Bc5** (Black): This bishop shuffles too, three moves between c5 and b4, then goes to d4 at 27 and becomes the piece that takes the knight at 30 and a pawn at 33. It is on the board at the end.
- **18 Qd2** (White): Queen steps back.
- **18... Bb4** (Black): The bishop steps to where a pawn can attack it.
- **19 a3** (White): Attacks the bishop. The pawn also stops guarding b3, where the knight lands next.
- **19... Nb3** (Black): Attacks the queen but leaves the bishop to be taken. Taking it also hits Black's queen, so the queens come off and White ends up ahead.
- **20 Qe3** (White): White does not take the bishop. Second time in the game White passes on winning one.
- **20... Bc5** (Black): The bishop steps back to safety and attacks the queen as it goes.
- **21 Qf3** (White): The queen slides toward the king side, one step from g3.
- **21... Nd4** (Black): The knight returns to the middle. It leaves a pawn beside Black's flag free to be taken with check.
- **22 Qg3** (White): White does not take it and puts the queen on g3 instead. By the engine White's largest single miss in the game. The queen is now on the square where the fork will find it.
- **22... Rhe8** (Black): The last Black piece to join. This rook takes on e4 at 24 and is taken at 25.
- **23 g5** (White): Pushes the pawn that will be taken with check at 28.
- **23... e4** (Black): Offers the trade in the middle.
- **24 dxe4** (White): Takes. This pawn is taken back at once.
- **24... Rxe4** (Black): The rook takes back where two pieces can take it. Taken the right way, it would have cost Black a rook for a pawn.
- **25 Nxe4** (White): White takes the rook with the wrong piece. The knight leaving c3 uncovers the square the fork lands on. Costs the queen.
- **25... Ne2+** (Black): The fork: check to the flag and an attack on the queen.
- **26 Kh2** (White): The flag steps out. It never gets back behind cover.
- **26... Nxg3** (Black): Takes the queen. The knight that has circled since 13 is spent doing it.
- **27 Kxg3** (White): The flag itself takes the knight and now stands in the open on g3.
- **27... Bd4** (Black): Passes on taking a knight. That knight takes a pawn at 28 and the queen at 30.
- **28 Nxf6** (White): The knight lands on the weak square made at 12.
- **28... Qxg5+** (Black): Takes the pushed pawn with check. Black has been clearly ahead since 25, and this is the peak.
- **29 Ng4** (White): The knight blocks the check, and from here it attacks f6.
- **29... Qf6** (Black): Black's queen steps onto a square the knight attacks. The game's largest blunder. It turns a won game into a lost one in a single move.
- **30 Nxf6** (White): Takes the queen.
- **30... Bxf6** (Black): Takes the knight back. Both queens are now gone.
- **31 Rxd8+** (White): The rooks lined up since 15 come off.
- **31... Kxd8** (Black): The flag takes back, its only step since move 14.
- **32 Nf3** (White): The edge knight comes back in after sixteen moves away.
- **32... Bd3** (Black): The bishop from move 5 moves for the first time since 11. It attacks the rook, but it stands in front of its own flag on the d-file with nothing guarding it.
- **33 Re1** (White): White's last rook steps out of the attack. Black gets one move to save the bishop.
- **33... Bxb2** (Black): Takes a pawn that never moved, and leaves the other bishop where it is.
- **34 Rd1** (White): The last move played. It pins the d3 bishop to the flag, so White takes it next. There is no mate on the board. White is ahead 15 to 11 and the game stops here; the file does not say why.

### The long threads

- **Moves 2 to 9.** Black's queen makes six of Black's moves from 2 to 9. One knight and one bishop are the only other pieces out before 13.
- **Moves 7 to 10.** A Black bishop is under attack for three moves. White has one turn free to take it, at 9, and does not.
- **Moves 19 to 20.** The other bishop can be taken too, at 20, and is not.
- **Move 12 to 28 to 30.** The trade at 12 makes a weak square. A White knight lands on it twice, and the second time it takes the queen.
- **Moves 13 to 26.** One Black knight circles for thirteen moves and wins White's queen with a fork.
- **Moves 17 to 22 to 26.** White's queen moves five times in six turns and ends on the exact square the fork reaches.
- **Move 15 to 31.** Two rooks face each other for sixteen moves before they come off.
- **Moves 24 to 30.** Three blunders in six moves: Black, White, Black. The lead changes hands three times. The last one, at 29, decides it.
- **The flags.** Neither is ever caught. White's ends in the open; Black's is safe. The game stops with no mate.

## 5. Score and material table

Material: pawn 1, knight 3, bishop 3, rook 5, queen 9.

| Move | Side | Played | Before | After | Verdict | White has | Black has | Taken |
|---|---|---|---|---|---|---|---|---|
| 1. | White | e4 | +0.3 | +0.2 | best move | 39 | 39 |  |
| 1... | Black | d5 | +0.2 | +0.8 | small slip, 0.6 | 39 | 39 |  |
| 2. | White | exd5 | +0.8 | +0.7 | best move | 39 | 38 | pawn |
| 2... | Black | Qxd5 | +0.7 | +0.8 | best move | 38 | 38 | pawn |
| 3. | White | Nf3 | +0.8 | +0.3 | small slip, 0.5 | 38 | 38 |  |
| 3... | Black | Nf6 | +0.3 | +0.7 | small slip, 0.4 | 38 | 38 |  |
| 4. | White | c4 | +0.7 | +0.1 | small slip, 0.6 | 38 | 38 |  |
| 4... | Black | Qe4+ | +0.1 | +1.4 | mistake | 38 | 38 |  |
| 5. | White | Qe2 | +1.4 | -0.3 | serious mistake | 38 | 38 |  |
| 5... | Black | Bg4 | -0.3 | 0.0 | small slip, 0.3 | 38 | 38 |  |
| 6. | White | d3 | 0.0 | -0.3 | small slip, 0.3 | 38 | 38 |  |
| 6... | Black | Qf5 | -0.3 | -0.2 | fine | 38 | 38 |  |
| 7. | White | h3 | -0.2 | -0.7 | small slip, 0.4 | 38 | 38 |  |
| 7... | Black | Qa5+ | -0.7 | +0.5 | mistake | 38 | 38 |  |
| 8. | White | Bd2 | +0.5 | +0.5 | best move | 38 | 38 |  |
| 8... | Black | Qc5 | +0.5 | +5.2 | BLUNDER | 38 | 38 |  |
| 9. | White | Bg5 | +5.2 | -1.6 | BLUNDER | 38 | 38 |  |
| 9... | Black | Qa5+ | -1.6 | +0.5 | serious mistake | 38 | 38 |  |
| 10. | White | Nc3 | +0.5 | 0.0 | small slip, 0.5 | 38 | 38 |  |
| 10... | Black | Bh5 | 0.0 | +1.8 | serious mistake | 38 | 38 |  |
| 11. | White | g4 | +1.8 | +1.8 | best move | 38 | 38 |  |
| 11... | Black | Bg6 | +1.8 | +2.0 | best move | 38 | 38 |  |
| 12. | White | Bxf6 | +2.0 | +0.3 | serious mistake | 38 | 35 | knight |
| 12... | Black | gxf6 | +0.3 | +0.3 | best move | 35 | 35 | bishop |
| 13. | White | Bg2 | +0.3 | +0.3 | fine | 35 | 35 |  |
| 13... | Black | Nc6 | +0.3 | +0.4 | fine | 35 | 35 |  |
| 14. | White | O-O | +0.4 | +0.5 | best move | 35 | 35 |  |
| 14... | Black | O-O-O | +0.5 | +0.4 | best move | 35 | 35 |  |
| 15. | White | Rad1 | +0.4 | -0.1 | small slip, 0.5 | 35 | 35 |  |
| 15... | Black | e5 | -0.1 | -0.1 | best move | 35 | 35 |  |
| 16. | White | Nh4 | -0.1 | -1.1 | mistake | 35 | 35 |  |
| 16... | Black | Nd4 | -1.1 | -1.2 | best move | 35 | 35 |  |
| 17. | White | Qe3 | -1.2 | -1.2 | best move | 35 | 35 |  |
| 17... | Black | Bc5 | -1.2 | -0.8 | small slip, 0.4 | 35 | 35 |  |
| 18. | White | Qd2 | -0.8 | -1.6 | mistake | 35 | 35 |  |
| 18... | Black | Bb4 | -1.6 | -1.2 | small slip, 0.4 | 35 | 35 |  |
| 19. | White | a3 | -1.2 | -1.7 | small slip, 0.5 | 35 | 35 |  |
| 19... | Black | Nb3 | -1.7 | +3.7 | BLUNDER | 35 | 35 |  |
| 20. | White | Qe3 | +3.7 | -0.5 | BLUNDER | 35 | 35 |  |
| 20... | Black | Bc5 | -0.5 | -0.4 | best move | 35 | 35 |  |
| 21. | White | Qf3 | -0.4 | -0.4 | best move | 35 | 35 |  |
| 21... | Black | Nd4 | -0.4 | +5.0 | BLUNDER | 35 | 35 |  |
| 22. | White | Qg3 | +5.0 | -2.8 | BLUNDER | 35 | 35 |  |
| 22... | Black | Rhe8 | -2.8 | -0.6 | serious mistake | 35 | 35 |  |
| 23. | White | g5 | -0.6 | -2.3 | serious mistake | 35 | 35 |  |
| 23... | Black | e4 | -2.3 | -0.5 | serious mistake | 35 | 35 |  |
| 24. | White | dxe4 | -0.5 | -0.4 | best move | 35 | 34 | pawn |
| 24... | Black | Rxe4 | -0.4 | +3.9 | BLUNDER | 34 | 34 | pawn |
| 25. | White | Nxe4 | +3.9 | -3.2 | BLUNDER | 34 | 29 | rook |
| 25... | Black | Ne2+ | -3.2 | -3.4 | best move | 34 | 29 |  |
| 26. | White | Kh2 | -3.4 | -3.5 | best move | 34 | 29 |  |
| 26... | Black | Nxg3 | -3.5 | -3.6 | best move | 25 | 29 | queen |
| 27. | White | Kxg3 | -3.6 | -5.2 | serious mistake | 25 | 26 | knight |
| 27... | Black | Bd4 | -5.2 | -3.8 | mistake | 25 | 26 |  |
| 28. | White | Nxf6 | -3.8 | -5.9 | serious mistake | 25 | 25 | pawn |
| 28... | Black | Qxg5+ | -5.9 | -5.8 | best move | 24 | 25 | pawn |
| 29. | White | Ng4 | -5.8 | -5.9 | best move | 24 | 25 |  |
| 29... | Black | Qf6 | -5.9 | +5.7 | BLUNDER | 24 | 25 |  |
| 30. | White | Nxf6 | +5.7 | +5.6 | best move | 24 | 16 | queen |
| 30... | Black | Bxf6 | +5.6 | +5.6 | fine | 21 | 16 | knight |
| 31. | White | Rxd8+ | +5.6 | +5.6 | best move | 21 | 11 | rook |
| 31... | Black | Kxd8 | +5.6 | +5.6 | best move | 16 | 11 | rook |
| 32. | White | Nf3 | +5.6 | +4.9 | small slip, 0.7 | 16 | 11 |  |
| 32... | Black | Bd3 | +4.9 | +6.4 | serious mistake | 16 | 11 |  |
| 33. | White | Re1 | +6.4 | +5.4 | mistake | 16 | 11 |  |
| 33... | Black | Bxb2 | +5.4 | +6.1 | small slip, 0.7 | 15 | 11 | pawn |
| 34. | White | Rd1 | +6.1 | +6.1 | best move | 15 | 11 |  |

## 6. Every piece's journey

Named by starting square.

**White**

- **e1 king:** 14. O-O, 26. Kh2, 27. Kxg3. Takes the knight (move 27). Ends on g3.
- **d1 queen:** 5. Qe2, 17. Qe3, 18. Qd2, 20. Qe3, 21. Qf3, 22. Qg3. Taken on g3 at move 26 by the b8 knight.
- **a1 rook:** 15. Rad1, 31. Rxd8+. Takes the rook (move 31). Taken on d8 at move 31 by the e8 king.
- **h1 rook:** 14. castles to f1, 33. Re1, 34. Rd1. Ends on d1.
- **c1 bishop:** 8. Bd2, 9. Bg5, 12. Bxf6. Takes the knight (move 12). Taken on f6 at move 12 by the g7 pawn.
- **f1 bishop:** 13. Bg2. Ends on g2.
- **b1 knight:** 10. Nc3, 25. Nxe4, 28. Nxf6, 29. Ng4, 30. Nxf6. Takes the rook (move 25), a pawn (move 28), the queen (move 30). Taken on f6 at move 30 by the f8 bishop.
- **g1 knight:** 3. Nf3, 16. Nh4, 32. Nf3. Ends on f3.
- **a2 pawn:** 19. a3. Ends on a3.
- **b2 pawn:** never moves. Taken on b2 at move 33 by the f8 bishop.
- **c2 pawn:** 4. c4. Ends on c4.
- **d2 pawn:** 6. d3, 24. dxe4. Takes a pawn (move 24). Taken on e4 at move 24 by the h8 rook.
- **e2 pawn:** 1. e4, 2. exd5. Takes a pawn (move 2). Taken on d5 at move 2 by the d8 queen.
- **f2 pawn:** never moves. Ends on f2.
- **g2 pawn:** 11. g4, 23. g5. Taken on g5 at move 28 by the d8 queen.
- **h2 pawn:** 7. h3. Ends on h3.

**Black**

- **e8 king:** 14... O-O-O, 31... Kxd8. Takes the rook (move 31). Ends on d8.
- **d8 queen:** 2... Qxd5, 4... Qe4+, 6... Qf5, 7... Qa5+, 8... Qc5, 9... Qa5+, 28... Qxg5+, 29... Qf6. Takes a pawn (move 2), a pawn (move 28). Taken on f6 at move 30 by the b1 knight.
- **a8 rook:** 14... castles to d8. Taken on d8 at move 31 by the a1 rook.
- **h8 rook:** 22... Rhe8, 24... Rxe4. Takes a pawn (move 24). Taken on e4 at move 25 by the b1 knight.
- **c8 bishop:** 5... Bg4, 10... Bh5, 11... Bg6, 32... Bd3. Ends on d3.
- **f8 bishop:** 17... Bc5, 18... Bb4, 20... Bc5, 27... Bd4, 30... Bxf6, 33... Bxb2. Takes the knight (move 30), a pawn (move 33). Ends on b2.
- **b8 knight:** 13... Nc6, 16... Nd4, 19... Nb3, 21... Nd4, 25... Ne2+, 26... Nxg3. Takes the queen (move 26). Taken on g3 at move 27 by the e1 king.
- **g8 knight:** 3... Nf6. Taken on f6 at move 12 by the c1 bishop.
- **a7 pawn:** never moves. Ends on a7.
- **b7 pawn:** never moves. Ends on b7.
- **c7 pawn:** never moves. Ends on c7.
- **d7 pawn:** 1... d5. Taken on d5 at move 2 by the e2 pawn.
- **e7 pawn:** 15... e5, 23... e4. Taken on e4 at move 24 by the d2 pawn.
- **f7 pawn:** never moves. Ends on f7.
- **g7 pawn:** 12... gxf6. Takes the bishop (move 12). Taken on f6 at move 28 by the b1 knight.
- **h7 pawn:** never moves. Ends on h7.

White's queen makes six moves and never takes anything. Black's queen makes eight and takes two pawns. The b8 knight makes six moves and takes only the queen. White's b1 knight takes the most: a rook, a pawn and the queen.

## 7. What is quiet and what is loud

- **Captures:** 16 in all. Moves 1 to 7: 2. Moves 8 to 12: 2. Moves 13 to 23: 0. Moves 24 to 28: 7. Moves 29 to 34: 5.
- **Checks:** 6, at 4 (Black), 7 (Black), 9 (Black), 25 (Black), 28 (Black), 31 (White). White's only check is the rook trade.
- **Longest stretch with no capture:** 22 half-moves, from 13. Bg2 to 23...e4. It is not calm: four of the nine blunders fall inside it.
- **Loudest stretch:** moves 24 to 28, where both sides capture and White's queen falls.

## 8. What the engine cannot tell you

The engine scores each position as if both sides then play perfectly, so a big swing shows what was available and not what either player saw. It cannot say why a move was played, whether a trap was meant, or how the game ended off the board. Scores can shift by a few tenths between runs, so verdicts near a cutoff (a small slip against a mistake, for example) are approximate. The plain-word explanations are Claude's reading of the board and the engine's lines.
