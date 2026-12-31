# The 26-move game, move by move

A Book 3 candidate. No game is chosen yet, and no characters are attached to pieces here.

Scores are in pawns from White's side: a minus means Black is ahead. Material counts pawn 1, knight 3, bishop 3, rook 5, queen 9.

## 1. The game in brief

- **Source:** `_archive/pre_restructure_duplicates/chess_engine_context/book2_chess_game.md`, the old Book 2 game. The file does not name the players or the date.
- **Result:** White wins by checkmate on move 26.
- **Squad side:** the old file puts Ahdia's side as White, the winner. That is the old file's label, not a ruling for Book 3.

White loses a bishop on move 4 and is behind for the next 21 moves. From then on White is never ahead until Black's last move. Both white knights go deep into Black's half, and White's queen spends the middle of the game guarding them. One knight falls on 17, a rook on 20 and the other knight on 24. By then White is thirteen points of material down. On move 25 White's queen threatens mate, and Black moves a rook out of attack instead of stopping it. White mates on the next move while still ten points down. Black's king, one rook, one knight and one bishop never moved.

## 2. The shape in phases

| Phase | Moves | Score at the end of it | What changes |
|---|---|---|---|
| Opening | 1 to 4 | -3.5 | Level for three moves, then White leaves a bishop to be taken. |
| Middle | 5 to 16 | -6.2 | White's knights go forward while the deficit grows slowly. White loses only pawns here. |
| Collapse | 17 to 21 | -8.1 | A knight and a rook go. White gets one bishop back. The low point inside this stretch is -12.5. |
| The black queen's hunt | 22 to 24 | -11.5 | Black's queen gives check, then takes a pawn and White's last knight. White castles. |
| The end | 25 to 26 | Checkmate | White threatens mate, Black misses it, White mates. |

## 3. Turning points

The engine marks five blunders. Nobody missed a forced mate.

- **Move 4, White (d3).** Cost about 3.4. White leaves the c4 bishop to be taken. Moving it to b3 kept the game level.
- **Move 20, White (Nf2).** Cost about 3.2. White guards the h1 rook with a knight instead of moving it to f1, and loses it for a bishop.
- **Move 21, Black (Qd4).** Cost about 4.3. Black offers a queen trade instead of attacking the loose knight from d5. White does not take the offer.
- **Move 23, White (Ng3).** Cost about 3.2. White blocks a check with a knight that is then lost. The king could have stepped to f1.
- **Move 25, Black (Rb8).** Cost the game. Black moves the rook and allows mate. Taking on e3 with check kept Black far ahead.

One step below those are 8 serious mistakes: 7 White (Ne5), 11 White (Qa4), 11 Black (e5), 22 White (Be3), 22 Black (Qh4+), 23 Black (Qxh2), 24 White (O-O-O), 25 White (Qc6).

Only the first and the last blunder change who is winning. The three between them move the size of Black's lead.

## 4. Move by move

### Move 1: e4, e6

**White, e4.** White e2 pawn goes e2 to e4 (its first move). White opens with the king's pawn and claims space in the centre.  
Score +0.3 to +0.2. Fine (engine's first choice was d4).

**Black, e6.** Black e7 pawn goes e7 to e6 (its first move). Black answers one square instead of two. It guards the d5 square and shuts in Black's own c8 bishop for the time being.  
Score +0.2 to +0.4. Fine (engine's first choice was e5).

### Move 2: Bc4, c6

**White, Bc4.** White f1 bishop goes f1 to c4 (its first move). The bishop comes out aiming at e6, which is well guarded. Black can now push a pawn at it and gain time.  
Score +0.4 to -0.3. Mistake, costs about 0.7 (engine wanted Nc3).

**Black, c6.** Black c7 pawn goes c7 to c6 (its first move). Prepares to push pawns at the bishop. The engine wanted the push straight away.  
Score -0.3 to 0.0. Small slip, 0.3 (engine wanted d5).

### Move 3: Nc3, b5

**White, Nc3.** White b1 knight goes b1 to c3 (its first move). The knight comes out and guards e4. It leaves the bishop where Black's pawns can reach it.  
Score 0.0 to -0.1. Fine (engine's first choice was Bb3).

**Black, b5.** Black b7 pawn goes b7 to b5 (its first move). The pawn attacks the bishop on c4. The bishop has to move or be lost.  
Score -0.1 to 0.0. Fine (engine's first choice was d5).

### Move 4: d3, bxc4

**White, d3.** White d2 pawn goes d2 to d3 (its first move). White leaves the bishop where it is and guards it with a pawn. A bishop for a pawn is still a bad trade, so the bishop is lost. The game was level before this move, and White is behind from here until the last move.  
Score 0.0 to -3.4. BLUNDER, costs about 3.4 (engine wanted Bb3).

**Black, bxc4.** Black b7 pawn goes b5 to c4, takes the White f1 bishop. Black takes the bishop. First capture of the game.  
Score -3.4 to -3.5. Best move.

### Move 5: Nf3, cxd3

**White, Nf3.** White g1 knight goes g1 to f3 (its first move). White could have taken the c4 pawn back and brings out a knight instead.  
Score -3.5 to -4.2. Small slip, 0.7 (engine wanted dxc4).

**Black, cxd3.** Black b7 pawn goes c4 to d3, takes the White d2 pawn. The same pawn takes again. It has now won a bishop and a pawn.  
Score -4.2 to -4.2. Best move.

### Move 6: cxd3, d5

**White, cxd3.** White c2 pawn goes c2 to d3 (its first move), takes the Black b7 pawn. White finally removes that pawn. White is a bishop down.  
Score -4.2 to -4.2. Fine (engine's first choice was O-O).

**Black, d5.** Black d7 pawn goes d7 to d5 (its first move). Black pushes into the centre and attacks the e4 pawn.  
Score -4.2 to -4.0. Fine (engine's first choice was Bb4).

### Move 7: Ne5, dxe4

**White, Ne5.** White g1 knight goes f3 to e5. The knight goes deep into Black's half and attacks c6 and f7. It has no guard there. Black could have pushed d5 to d4 at the other knight. If that knight moved off, a queen check on a5 would have picked up this one.  
Score -4.0 to -5.6. Serious mistake, costs about 1.6 (engine wanted O-O).

**Black, dxe4.** Black d7 pawn goes d5 to e4, takes the White e2 pawn. Black takes the pawn and lets the chance on d4 go. Black is still far ahead.  
Score -5.6 to -4.2. Mistake, costs about 1.4 (engine wanted d4).

### Move 8: d4, Nd7

**White, d4.** White c2 pawn goes d3 to d4. White guards the e5 knight with a pawn. The black pawn on e4 is unguarded and the c3 knight could take it, but White leaves it.  
Score -4.2 to -4.4. Fine (engine's first choice was Bf4).

**Black, Nd7.** Black b8 knight goes b8 to d7 (its first move). Attacks the e5 knight. The move also takes away the only guard on c6.  
Score -4.4 to -4.5. Fine (engine's first choice was Nf6).

### Move 9: f3, f6

**White, f3.** White f2 pawn goes f2 to f3 (its first move). White attacks the e4 pawn again and leaves the e5 knight to be exchanged. Black could have traded knights and then queens and stayed well ahead.  
Score -4.5 to -5.7. Mistake, costs about 1.2 (engine wanted O-O).

**Black, f6.** Black f7 pawn goes f7 to f6 (its first move). Black attacks the knight with a pawn instead of taking it. That gives the knight time to move.  
Score -5.7 to -4.5. Mistake, costs about 1.3 (engine wanted Nxe5).

### Move 10: Nxc6, Qc7

**White, Nxc6.** White g1 knight goes e5 to c6, takes the Black c7 pawn. The knight takes the unguarded pawn on c6 and attacks the black queen.  
Score -4.5 to -5.0. Small slip, 0.5 (engine wanted Nxd7).

**Black, Qc7.** Black d8 queen goes d8 to c7 (its first move). The queen steps away and attacks the knight, which has no guard. If Black had ignored the threat and taken on f3, White would have won the queen and the lead.  
Score -5.0 to -4.5. Small slip, 0.4 (engine wanted Qb6).

### Move 11: Qa4, e5

**White, Qa4.** White d1 queen goes d1 to a4 (its first move). White's queen moves for the first time, to guard the knight on c6. It is now tied to that job.  
Score -4.5 to -6.2. Serious mistake, costs about 1.6 (engine wanted d5).

**Black, e5.** Black e7 pawn goes e6 to e5. Black opens the centre and attacks d4. The engine wanted a knight to chase the queen away from its guard duty. White gets some of the lost ground back.  
Score -6.2 to -3.8. Serious mistake, costs about 2.4 (engine wanted Nb6).

### Move 12: Nd5, Qd6

**White, Nd5.** White b1 knight goes c3 to d5. The second knight jumps in and attacks the black queen. Both white knights are now deep in Black's half.  
Score -3.8 to -4.0. Fine (engine's first choice was Na5).

**Black, Qd6.** Black d8 queen goes c7 to d6. The queen steps aside and attacks both knights at once.  
Score -4.0 to -4.1. Best move.

### Move 13: Qb5, exf3

**White, Qb5.** White d1 queen goes a4 to b5. The white queen moves to a square where it guards both knights. The engine wanted a pawn capture on e4, which would have guarded one of them with a pawn.  
Score -4.1 to -5.3. Mistake, costs about 1.2 (engine wanted fxe4).

**Black, exf3.** Black d7 pawn goes e4 to f3, takes the White f2 pawn. The pawn that White never took now takes on f3.  
Score -5.3 to -5.3. Fine (engine's first choice was a6).

### Move 14: gxf3, a6

**White, gxf3.** White g2 pawn goes g2 to f3 (its first move), takes the Black d7 pawn. White takes that pawn back. White has not castled, and the pawns on the king's side are thinned out.  
Score -5.3 to -5.9. Small slip, 0.6 (engine wanted O-O).

**Black, a6.** Black a7 pawn goes a7 to a6 (its first move). Attacks the queen that is holding both knights.  
Score -5.9 to -5.9. Best move.

### Move 15: Qc4, Bb7

**White, Qc4.** White d1 queen goes b5 to c4. The queen finds the one square the engine rated best. It still guards both knights.  
Score -5.9 to -6.0. Best move.

**Black, Bb7.** Black c8 bishop goes c8 to b7 (its first move). The bishop's first move. The c6 knight now has two attackers and one guard.  
Score -6.0 to -6.0. Best move.

### Move 16: Ndb4, a5

**White, Ndb4.** White b1 knight goes d5 to b4. One knight goes back to guard the other. The c6 knight now has two attackers and two guards.  
Score -6.0 to -6.0. Fine (engine's first choice was Nce7).

**Black, a5.** Black a7 pawn goes a6 to a5. The pawn attacks the knight that just became a guard.  
Score -6.0 to -6.2. Fine (engine's first choice was Rc8).

### Move 17: Nd3, Bxc6

**White, Nd3.** White b1 knight goes b4 to d3. That knight retreats and gives up guarding c6. The c6 knight is left with the queen as its only guard against two attackers.  
Score -6.2 to -7.3. Mistake, costs about 1.0 (engine wanted Qb5).

**Black, Bxc6.** Black c8 bishop goes b7 to c6, takes the White g1 knight. Black takes the knight. White cannot take back without losing the queen. White is six points of material down.  
Score -7.3 to -7.2. Best move.

### Move 18: dxe5, fxe5

**White, dxe5.** White c2 pawn goes d4 to e5, takes the Black e7 pawn. The pawn takes and attacks the black queen.  
Score -7.2 to -7.5. Small slip, 0.3 (engine wanted O-O).

**Black, fxe5.** Black f7 pawn goes f6 to e5, takes the White c2 pawn. Black takes back. White has two pawns left on the king's side, on f3 and h2.  
Score -7.5 to -7.6. Best move.

### Move 19: Qc3, Bxf3

**White, Qc3.** White d1 queen goes c4 to c3. The queen attacks the pawns on e5 and a5. The f3 pawn is left with no guard while the bishop is aimed at it.  
Score -7.6 to -8.1. Small slip, 0.4 (engine wanted Bg5).

**Black, Bxf3.** Black c8 bishop goes c6 to f3, takes the White g2 pawn. The bishop takes the pawn and attacks the rook in the corner.  
Score -8.1 to -8.0. Best move.

### Move 20: Nf2, Bxh1

**White, Nf2.** White b1 knight goes d3 to f2. The knight guards the rook and opens the queen's line to the bishop. A guard does not save the rook, because Black is glad to give a bishop for it. Moving the rook would have kept it.  
Score -8.0 to -11.2. BLUNDER, costs about 3.2 (engine wanted Rf1).

**Black, Bxh1.** Black c8 bishop goes f3 to h1, takes the White h1 rook. The bishop takes the rook, which never moved. It is the biggest single loss of the game.  
Score -11.2 to -11.4. Best move.

### Move 21: Nxh1, Qd4

**White, Nxh1.** White b1 knight goes f2 to h1, takes the Black c8 bishop. The knight takes the bishop and lands in the corner, far from everything and with no guard. That bishop had taken a knight, a pawn and a rook.  
Score -11.4 to -12.5. Mistake, costs about 1.1 (engine wanted Bg5).

**Black, Qd4.** Black d8 queen goes d6 to d4. Black offers to trade queens. The engine wanted the queen one square short of there, on d5, attacking the knight in the corner. White could now have traded queens and cut the deficit, though still losing.  
Score -12.5 to -8.1. BLUNDER, costs about 4.3 (engine wanted Qd5).

### Move 22: Be3, Qh4+

**White, Be3.** White c1 bishop goes c1 to e3 (its first move). White turns the queen trade down and attacks the black queen with a bishop that had not moved until now.  
Score -8.1 to -10.2. Serious mistake, costs about 2.0 (engine wanted Qxd4).

**Black, Qh4+.** Black d8 queen goes d4 to h4, gives check. First check of the game. The black queen goes after the white king. The engine wanted d5 again.  
Score -10.2 to -8.4. Serious mistake, costs about 1.7 (engine wanted Qd5).

### Move 23: Ng3, Qxh2

**White, Ng3.** White b1 knight goes h1 to g3. The knight comes back from the corner to block the check. It is stuck there: if it moves, the king is in check. The engine wanted the king to step aside. Black could now have pinned the white queen to its king with the f8 bishop.  
Score -8.4 to -11.6. BLUNDER, costs about 3.2 (engine wanted Kf1).

**Black, Qxh2.** Black d8 queen goes h4 to h2, takes the White h2 pawn. The queen takes a pawn, which was the knight's only guard. The better move, bringing out the f8 bishop, is passed over, and that bishop never moves.  
Score -11.6 to -9.8. Serious mistake, costs about 1.8 (engine wanted Bb4).

### Move 24: O-O-O, Qxg3

**White, O-O-O.** White castles queenside: the king goes to c1 and the a1 rook comes to d1. The king goes to the queen's side and the a1 rook, which had not moved, comes to the d-file facing the d7 knight. The g3 knight is left to be taken. The engine marks this down, but it puts in place the rook that supports the mate.  
Score -9.8 to -11.4. Serious mistake, costs about 1.6 (engine wanted Bd2).

**Black, Qxg3.** Black d8 queen goes h2 to g3, takes the White b1 knight. The queen takes the knight. White is thirteen points of material down, the most in the game. The black queen is now a long way from its own king.  
Score -11.4 to -11.5. Best move.

### Move 25: Qc6, Rb8

**White, Qc6.** White d1 queen goes c3 to c6. The queen goes to c6, attacking the a8 rook and the d7 knight, which cannot move without exposing its king. It threatens mate on the next move. It leaves the e3 bishop unguarded. By the engine's count this is White's worst position of the whole game, if Black answers correctly.  
Score -11.5 to -14.4. Serious mistake, costs about 2.9 (engine wanted Kb1).

**Black, Rb8.** Black a8 rook goes a8 to b8 (its first move). The rook steps out of the queen's attack and the mate threat is left alone. Taking the bishop on e3 with check kept Black winning. In all, 15 of Black's 35 possible moves stop the mate.  
Score -14.4 to White mates in 1. BLUNDER: allows a forced mate in 1 (engine wanted Qxe3+).

### Move 26: Qxd7#

**White, Qxd7#.** White d1 queen goes c6 to d7, takes the Black b8 knight, checkmate. The queen takes the knight, guarded by the rook on d1. The black king has never moved. The queen covers every square it could run to, and its own bishop and knight stand beside it unmoved. The game is over.  
Score White mates in 1 to checkmate. Best move.

## 5. Each move traced forward

What each move later causes, allows or costs. "Flag" means the king. Board facts only, with no engine labels.

- **1 e4** (White): This pawn is taken on e4 at 7. The enemy pawn that takes it goes on to f3 at 13 and starts the damage in front of White's corner rook.
- **1... e6** (Black): Opens the door for the f8 bishop, which never uses it. The pawn steps to e5 at 11 and is taken there at 18, in the trade that clears the d-file.
- **2 Bc4** (White): Puts the bishop where a pawn can chase it. It is hit at 3 and gone at 4, and White is behind from there to the last move.
- **2... c6** (Black): Guards b5 so the next pawn can go there. It also empties c7, where the black queen steps at 10. The pawn itself is taken on c6 at 10.
- **3 Nc3** (White): This knight moves seven times, more than any other piece. It ends up as the last thing the black queen takes, at 24.
- **3... b5** (Black): Starts the run that wins a bishop and a pawn. It also takes away one of the two pawns that guarded c6, where White's knight lands at 10. It empties b7, the square Black's bishop starts from at 15.
- **4 d3** (White): Gives up the bishop. It also opens the way out for the c1 bishop, which waits until 22 to use it.
- **4... bxc4** (Black): Takes the bishop. The pawn goes one square further at 5 and is taken at 6.
- **5 Nf3** (White): Leaves the c4 pawn alone, so it takes again. This knight goes to e5 at 7 and c6 at 10, deep in Black's half, until it falls at 17.
- **5... cxd3** (Black): Pulls White's c-pawn over to the d-file, the pawn whose capture at 18 opens that file.
- **6 cxd3** (White): This pawn steps to d4 at 8 to hold up the e5 knight, then takes on e5 at 18. Once it leaves, nothing of White's blocks the d-file but its own knight, which goes at 20.
- **6... d5** (Black): Starts the d-pawn's run to e4 and f3, and takes away the other pawn that guarded c6. It leaves the d-file with no black pawn on it, and it empties d7, where the black knight goes at 8 and is mated through at 26.
- **7 Ne5** (White): Draws two answers that matter at the end: the black knight comes to d7 at 8 and the f-pawn leaves f7 at 9.
- **7... dxe4** (Black): Puts the pawn on e4, where White has six turns to take it and never does. It takes on f3 at 13.
- **8 d4** (White): Holds up the e5 knight, which is why it is still there to take on c6 at 10. The pawn leaves this file for good at 18.
- **8... Nd7** (Black): The knight never moves again and is the piece the mating queen takes at 26. Leaving b8 also drops the last guard on c6, and White takes there at 10.
- **9 f3** (White): Hits the e4 pawn but gives it something to take at 13. It also empties f2. The black queen's check at 22 comes in through that gap.
- **9... f6** (Black): Leaves f7 bare beside the black flag, one of the exits the queen covers in the mate. The pawn takes back on e5 at 18 and stands there to the end.
- **10 Nxc6** (White): Clears Black's pawn off c6. That is the square White's queen lands on at 25 to threaten mate. The knight stays on it for seven moves and ties White's queen to guarding it.
- **10... Qc7** (Black): The black queen's first step. It makes six moves, and the last four take it away from its own flag.
- **11 Qa4** (White): Leaves d1, the square the rook needs at 24. From here to 17 the queen's job is to hold the c6 knight.
- **11... e5** (Black): Puts a pawn on e5 for White to take at 18. That trade clears the d-file.
- **12 Nd5** (White): Gives the queen a second knight to hold. This one has to go back at 16 to help the first.
- **12... Qd6** (Black): Hits both knights and forces the queen to b5. The queen stays on d6 until 21, in front of its own flag and guarding d7.
- **13 Qb5** (White): Holds both knights, on a square where the a-pawn can hit it next.
- **13... exf3** (Black): The pawn from move 6 makes its last capture. It draws White's g-pawn off g2.
- **14 gxf3** (White): The g-pawn was the last thing shielding the corner rook from a bishop on the long diagonal. On f3 it is taken at 19, and the rook goes at 20.
- **14... a6** (Black): Pushes the queen to c4. The same pawn hits the b4 knight at 16.
- **15 Qc4** (White): Puts the queen on the c-file. It goes down that file to c3 at 19 and up it to c6 at 25.
- **15... Bb7** (Black): Starts four moves in which this bishop takes a knight, a pawn and a rook. It also leaves c8, from where it guarded d7.
- **16 Ndb4** (White): Steps back to help the c6 knight and walks into the a-pawn.
- **16... a5** (Black): Chases that helper away. The c6 knight falls on the next move.
- **17 Nd3** (White): Lets the c6 knight go. This knight is now headed for the king's side: f2 at 20, h1 at 21, g3 at 23.
- **17... Bxc6** (Black): Takes the knight that had held c6 since 10. For two moves the bishop stands on c6 itself, blocking the square and guarding d7. Then it leaves for the pawn on f3.
- **18 dxe5** (White): Clears the last white pawn off the d-file. The rook that arrives on d1 at 24 looks straight down it.
- **18... fxe5** (Black): Finishes the clearing. This pawn ends the game on e5, standing between the black queen on g3 and the way home.
- **19 Qc3** (White): Leaves f3 to be taken, which draws the bishop off c6 and opens the file in front of White's queen. That is the road to c6 at 25.
- **19... Bxf3** (Black): Attacks the corner rook, which goes next move. The bishop has now left both c6 and the guard of d7, and it never gets back.
- **20 Nf2** (White): Settles for a bishop in return for the rook. It also sends the knight on its way to the corner.
- **20... Bxh1** (Black): Takes the rook that never moved. With it goes the h2 pawn's only guard, and the queen takes that pawn at 23. The bishop is lost here.
- **21 Nxh1** (White): Takes the knight off f2, so nothing stands between h4 and White's flag. The check comes next move.
- **21... Qd4** (Black): The queen leaves d6. White's bishop hits it on d4 at 22 and it moves off to the far side.
- **22 Be3** (White): The bishop's only move, and it clears c1 so White can castle at 24. It also makes the bishop the piece Black could have taken with check at 25.
- **22... Qh4+** (Black): The check takes the queen off the d-file. From here only the black flag guards d7. The queen never comes back.
- **23 Ng3** (White): Blocks the check without moving the flag. If the flag had stepped aside, White could not have castled at 24. The knight pays for it one move later and draws the queen further off.
- **23... Qxh2** (Black): Takes a pawn and leaves the f8 bishop and g8 knight at home again. They are still there at 26, and the bishop fills one of the flag's exits.
- **24 O-O-O** (White): The one move that brings the last rook in. It faces the d7 knight from d1 and holds up the queen when she takes there at 26. Without it the black flag could simply take the queen.
- **24... Qxg3** (Black): Takes White's last knight and leaves d7 as it is. The queen is now aimed at the e3 bishop but gets no use from it.
- **25 Qc6** (White): Uses the square the first knight cleared at 10 and the file the bishop unblocked at 19. It hits the corner rook and the d7 knight together, and threatens mate on d7.
- **25... Rb8** (Black): The rook's only move. Black answers the threat to the rook, misses the threat of mate, and leaves the knight that has stood on d7 since 8.
- **26 Qxd7#** (White): Mate, on the d7 knight from move 8, held up by the rook from move 24. Black's own bishop on f8 blocks one exit and the queen covers the rest.

### The long threads

- **Move 8 to move 26.** Black's knight goes to d7, never moves again, and is the piece White's queen takes to give mate.
- **Move 10 to 17, 19 and 25.** White's knight clears c6 and dies there. The bishop that takes it moves on, and White's queen lands on the empty square to threaten mate.
- **Moves 6, 11 and 18 to move 24.** The pawns come off the d-file one after another, and White's last rook arrives on it in time to hold up the mating queen.
- **Moves 11, 22 and 23 to move 24.** The queen leaves d1, the bishop leaves c1, and a knight takes the check so the flag stays put. All three are needed for White to castle.
- **Move 9 to 13, 14, 19 and 20.** White's f-pawn offers a trade, the g-pawn is pulled out of place, and the corner rook is lost down the opened line.
- **Moves 15, 19 and 22.** The d7 knight's guards leave: the bishop at 15 (and again at 19), then the queen at 22. After that only the flag is left.
- **Moves 4 to 13.** Two Black pawns make Black's first four captures between them: a bishop and three pawns.
- **Moves 17 to 24.** Black takes a knight, a rook and the other knight. The two pieces doing the taking are the two that stop guarding d7.
- **Move 1 to move 26.** Black's f8 bishop, g8 knight, h8 rook and flag never move, and the bishop blocks one of the flag's exits in the mate.

## 6. Score and material table

| Move | Side | Played | Score after | White material | Black material | Taken | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | White | e4 | +0.2 | 39 | 39 |  | fine |
| 1... | Black | e6 | +0.4 | 39 | 39 |  | fine |
| 2 | White | Bc4 | -0.3 | 39 | 39 |  | mistake |
| 2... | Black | c6 | 0.0 | 39 | 39 |  | small slip |
| 3 | White | Nc3 | -0.1 | 39 | 39 |  | fine |
| 3... | Black | b5 | 0.0 | 39 | 39 |  | fine |
| 4 | White | d3 | -3.4 | 39 | 39 |  | BLUNDER |
| 4... | Black | bxc4 | -3.5 | 36 | 39 | f1 bishop | best move |
| 5 | White | Nf3 | -4.2 | 36 | 39 |  | small slip |
| 5... | Black | cxd3 | -4.2 | 35 | 39 | d2 pawn | best move |
| 6 | White | cxd3 | -4.2 | 35 | 38 | b7 pawn | fine |
| 6... | Black | d5 | -4.0 | 35 | 38 |  | fine |
| 7 | White | Ne5 | -5.6 | 35 | 38 |  | serious mistake |
| 7... | Black | dxe4 | -4.2 | 34 | 38 | e2 pawn | mistake |
| 8 | White | d4 | -4.4 | 34 | 38 |  | fine |
| 8... | Black | Nd7 | -4.5 | 34 | 38 |  | fine |
| 9 | White | f3 | -5.7 | 34 | 38 |  | mistake |
| 9... | Black | f6 | -4.5 | 34 | 38 |  | mistake |
| 10 | White | Nxc6 | -5.0 | 34 | 37 | c7 pawn | small slip |
| 10... | Black | Qc7 | -4.5 | 34 | 37 |  | small slip |
| 11 | White | Qa4 | -6.2 | 34 | 37 |  | serious mistake |
| 11... | Black | e5 | -3.8 | 34 | 37 |  | serious mistake |
| 12 | White | Nd5 | -4.0 | 34 | 37 |  | fine |
| 12... | Black | Qd6 | -4.1 | 34 | 37 |  | best move |
| 13 | White | Qb5 | -5.3 | 34 | 37 |  | mistake |
| 13... | Black | exf3 | -5.3 | 33 | 37 | f2 pawn | fine |
| 14 | White | gxf3 | -5.9 | 33 | 36 | d7 pawn | small slip |
| 14... | Black | a6 | -5.9 | 33 | 36 |  | best move |
| 15 | White | Qc4 | -6.0 | 33 | 36 |  | best move |
| 15... | Black | Bb7 | -6.0 | 33 | 36 |  | best move |
| 16 | White | Ndb4 | -6.0 | 33 | 36 |  | fine |
| 16... | Black | a5 | -6.2 | 33 | 36 |  | fine |
| 17 | White | Nd3 | -7.3 | 33 | 36 |  | mistake |
| 17... | Black | Bxc6 | -7.2 | 30 | 36 | g1 knight | best move |
| 18 | White | dxe5 | -7.5 | 30 | 35 | e7 pawn | small slip |
| 18... | Black | fxe5 | -7.6 | 29 | 35 | c2 pawn | best move |
| 19 | White | Qc3 | -8.1 | 29 | 35 |  | small slip |
| 19... | Black | Bxf3 | -8.0 | 28 | 35 | g2 pawn | best move |
| 20 | White | Nf2 | -11.2 | 28 | 35 |  | BLUNDER |
| 20... | Black | Bxh1 | -11.4 | 23 | 35 | h1 rook | best move |
| 21 | White | Nxh1 | -12.5 | 23 | 32 | c8 bishop | mistake |
| 21... | Black | Qd4 | -8.1 | 23 | 32 |  | BLUNDER |
| 22 | White | Be3 | -10.2 | 23 | 32 |  | serious mistake |
| 22... | Black | Qh4+ | -8.4 | 23 | 32 |  | serious mistake |
| 23 | White | Ng3 | -11.6 | 23 | 32 |  | BLUNDER |
| 23... | Black | Qxh2 | -9.8 | 22 | 32 | h2 pawn | serious mistake |
| 24 | White | O-O-O | -11.4 | 22 | 32 |  | serious mistake |
| 24... | Black | Qxg3 | -11.5 | 19 | 32 | b1 knight | best move |
| 25 | White | Qc6 | -14.4 | 19 | 32 |  | serious mistake |
| 25... | Black | Rb8 | White mates in 1 | 19 | 32 |  | BLUNDER |
| 26 | White | Qxd7# | checkmate | 19 | 29 | b8 knight | best move |

## 7. Every piece's journey

Each piece is named by the square it started on.

### White

- **h2 pawn:** never moves. Taken on move 23 on h2 by the d8 queen.
- **g2 pawn:** 14 gxf3. Took the d7 pawn (14). Taken on move 19 on f3 by the c8 bishop.
- **f2 pawn:** 9 f3. Taken on move 13 on f3 by the d7 pawn.
- **e2 pawn:** 1 e4. Taken on move 7 on e4 by the d7 pawn.
- **d2 pawn:** 4 d3. Taken on move 5 on d3 by the b7 pawn.
- **c2 pawn:** 6 cxd3, 8 d4, 18 dxe5. Took the b7 pawn (6), the e7 pawn (18). Taken on move 18 on e5 by the f7 pawn.
- **b2 pawn:** never moves. Ends on b2.
- **a2 pawn:** never moves. Ends on a2.
- **h1 rook:** never moves. Taken on move 20 on h1 by the c8 bishop.
- **g1 knight:** 5 Nf3, 7 Ne5, 10 Nxc6. Took the c7 pawn (10). Taken on move 17 on c6 by the c8 bishop.
- **f1 bishop:** 2 Bc4. Taken on move 4 on c4 by the b7 pawn.
- **e1 king:** 24 O-O-O. Ends on c1.
- **d1 queen:** 11 Qa4, 13 Qb5, 15 Qc4, 19 Qc3, 25 Qc6, 26 Qxd7#. Took the b8 knight (26). Ends on d7.
- **c1 bishop:** 22 Be3. Ends on e3.
- **b1 knight:** 3 Nc3, 12 Nd5, 16 Ndb4, 17 Nd3, 20 Nf2, 21 Nxh1, 23 Ng3. Took the c8 bishop (21). Taken on move 24 on g3 by the d8 queen.
- **a1 rook:** 24 castles to d1. Ends on d1.

### Black

- **h8 rook:** never moves. Ends on h8.
- **g8 knight:** never moves. Ends on g8.
- **f8 bishop:** never moves. Ends on f8.
- **e8 king:** never moves. Ends on e8.
- **d8 queen:** 10... Qc7, 12... Qd6, 21... Qd4, 22... Qh4+, 23... Qxh2, 24... Qxg3. Took the h2 pawn (23), the b1 knight (24). Ends on g3.
- **c8 bishop:** 15... Bb7, 17... Bxc6, 19... Bxf3, 20... Bxh1. Took the g1 knight (17), the g2 pawn (19), the h1 rook (20). Taken on move 21 on h1 by the b1 knight.
- **b8 knight:** 8... Nd7. Taken on move 26 on d7 by the d1 queen.
- **a8 rook:** 25... Rb8. Ends on b8.
- **h7 pawn:** never moves. Ends on h7.
- **g7 pawn:** never moves. Ends on g7.
- **f7 pawn:** 9... f6, 18... fxe5. Took the c2 pawn (18). Ends on e5.
- **e7 pawn:** 1... e6, 11... e5. Taken on move 18 on e5 by the c2 pawn.
- **d7 pawn:** 6... d5, 7... dxe4, 13... exf3. Took the e2 pawn (7), the f2 pawn (13). Taken on move 14 on f3 by the g2 pawn.
- **c7 pawn:** 2... c6. Taken on move 10 on c6 by the g1 knight.
- **b7 pawn:** 3... b5, 4... bxc4, 5... cxd3. Took the f1 bishop (4), the d2 pawn (5). Taken on move 6 on d3 by the c2 pawn.
- **a7 pawn:** 14... a6, 16... a5. Ends on a5.

## 8. What is quiet and what is loud

| Moves | White takes | Black takes |
|---|---|---|
| 1 to 4 | 0 | 1 |
| 5 to 10 | 2 | 2 |
| 11 to 16 | 1 | 1 |
| 17 to 21 | 2 | 4 |
| 22 to 26 | 1 | 2 |

- **Captures:** 16 in all, 6 by White and 10 by Black.
- **Checks:** two. Black's on move 22, and the checkmate on 26.
- **Longest stretch with no capture:** the first seven half-moves, up to Black's capture on move 4. After that, two stretches of six half-moves each: from Black's 10th to White's 13th, and from Black's 14th to White's 17th.
- **Loudest stretch:** from Black's 17th to White's 21st, with six captures in eight half-moves.

## 9. What the engine cannot tell you

The scores assume perfect play from both sides afterwards. They say nothing about what either player saw, meant or felt. When one side is this far ahead, the exact numbers wobble from run to run. A second run at the same depth put White's moves 20 and 23 at about 2.7 each, just under the blunder line, and agreed on the other three blunders. The engine also marks White's moves 24 and 25 as serious mistakes, because Black had good answers to both. Those same two moves are what made the mate possible.

*Checked with Stockfish 16 at depth 22, using the shared settings in GAME_REPORT_FORMAT.md. Engine output: engine/r26.json.*
