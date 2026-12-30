# Book 2 game: lines from earlier moves to later moves

Game: `book2_game.pgn` (36 moves, squad = White). Board facts only, computed from the game: which earlier move vacated the square, opened the path, or placed the piece that a later move uses or takes. No plot. Made 2026-12-29 at Joe's ask ("draw a literal line from earlier moves to later moves... setups and payoffs to try to reskin for the book").

W = White's move, B = Black's move.

## White's own moves that come back on White

| # | Setup | Payoff | The line |
|---|---|---|---|
| 1 | 1W d4 | 18W dxe5, 18B Qxe5 | The first piece out stands 17 moves, acts once, and is taken at once. Its going opens the center to the Black queen. |
| 2 | 2W c4, traded off 7W | 18 | The pawn beside it is swapped away early, so the first pawn has one guard left when it matters. |
| 3 | 4W e3 | 22B Qxe3 | The pawn that stood behind the d-pawn from move 4 is taken by the same queen, four moves after the pawn it guarded. |
| 4 | 14W Nb5, 15W b4 | 19B Qb2 | The knight leaves c3 and the b-pawn leaves b2. Five moves on, the Black queen walks through the first gap and lands in the second, behind White's lines. |
| 5 | 19W f4 | 21B Qf2+ | White pushes the f-pawn to chase the queen. The square it left is where she lands to check the king. |
| 6 | 20W Rfd1 | 21B Qf2+ | The rook leaves the king's side for the center. It was the rook guarding f2, the square beside the king. One move later the queen is there. |
| 7 | 21W Bxa5 | 21B Qf2+ | White's bishop goes off to take a loose pawn. It was the last piece standing on the rank the queen crosses to reach the king. The pawn is won and the door is opened by the same move. |
| 8 | 6W Bxf5 | 25B Nd3+ | The bishop left d3 at move 6 to make the first capture of the game. Nineteen moves later a Black knight lands on that empty square and wins the queen. |
| 9 | 12W Qa4+ | 17B Nxe5 | The queen's first move is a check. Black blocks it by bringing out a knight. That knight is the one that later takes White's outpost on e5. The check summoned the piece that undid White. |
| 10 | 12W Qa4+, 17W b5 | 25W Qb4, 26B Nxb4 | The queen goes out to the edge at 12 and never gets home. The b-pawn's advance clears b4, she steps onto it, and she is taken there. |
| 11 | 10W O-O | 22W Kh1, 24W Kg1, 26W Kh1 | The king is tucked into the corner for safety. That corner is where he is chased back and forth, with one legal move each time. |

## White's moves that pay off for White

| # | Setup | Payoff | The line |
|---|---|---|---|
| 12 | 2W c4 | 12W Qa4+ | The pawn offered on move 2 cleared the diagonal the queen uses ten moves later. |
| 13 | 1W d4 | 13W Ne5 | The knight can stand in enemy ground because the first pawn guards that square. |
| 14 | 14W Nb5 | 16W Nxd6 | The fork. It hits queen and bishop together and comes away with the bishop that had pinned White at move 8. |
| 15 | 15W b4, 17W b5, 32W b6 | end | One pawn walks up the board in three steps across 17 moves and is still standing at the end. |
| 16 | 3W Nc3, 9W Bd2, 23W Rxd5 | 29W Rxe1 | The a1 rook does not move for 28 moves. It can only get across the back rank because every piece between it and e1 has left. Its first move is forced. |
| 17 | 29W Rxe1 | 35W Rg1+ | That same rook, the one that sat out the whole fight, gives the last check of the game. |
| 18 | h-pawn never moves | 36W h3 | The last move of the game is the first move of a pawn that had stood still for 35 moves. Black resigns. |

## Black's moves that come back on Black

| # | Setup | Payoff | The line |
|---|---|---|---|
| 19 | 8B Bb4 | 11B Bd6, 16W Nxd6 | The bishop that pinned White early is chased back, and is the piece the fork takes. |
| 20 | 10B Qc7 | 14W Nb5 | Black's first real mistake puts the queen where the knight can hit her. White misses it at 11 and finds it at 14. |
| 21 | 13B a5 | 21W Bxa5 | A pawn pushed out on the edge is left loose and taken. (See line 7: taking it costs White more than it gains.) |
| 22 | 24B Rfe8 | 27B Qe1+ | Black has mate in three at 24 and plays a rook move instead, then misses it again. Three moves later Black throws the queen away on the square in front of that rook. |
| 23 | 6B exf5 | 30W Rxf5, 30B gxf5 | The pawn that landed on f5 in the first exchange is the pawn White gives a whole rook for at 30. |
| 24 | 29B g6, 30B gxf5 | 35W Rg1+ | To take that rook Black pulls the pawn off the g-file, in front of its own king. That open file is the one the last check comes down. |
| 25 | a8 rook never moves | 33B Rxa4, 34B Rxf4, 35B Rg4 | Black's far rook also sits out 32 moves. It comes out, takes two pawns, and on its third move steps in front of its own king, where it cannot move away. |

## The two long shapes

- **The Black queen's walk (18 to 28):** e5, b2, f2, e3, e1. Every square she uses was emptied by a White move (lines 1, 4, 5, 6, 7). She takes the d-pawn, then the e-pawn, forces the king three times, and is given away at 27.
- **The two rooks that waited:** White's a1 rook and Black's a8 rook both sit untouched until the end. White's delivers the last check. Black's walks into the pin that ends the game.

## Engine notes used in the fits below (Stockfish, depth 16)

- Move 11: White is winning (+3.4). The winning move is the queen check Qa4+. White plays a3 instead and the edge is nearly gone (+0.7). The queen comes one move late, at 12.
- Move 13: Nb5 was best; Ne5 gives back the edge. Move 14: Nb5 is found, a move late (+2.0).
- Move 15: b4 throws away most of the edge (best Nxd6+). Move 17: b5 throws away the rest (best Nxc6). Both are the b-pawn's steps.
- Move 19: f4 is a mistake (-1.3). Move 21: Bxa5 is the blunder (-5.5).
- Move 30: Rxf5 throws a winning position (+5.7) back to nearly even (+0.5).

## PROPOSAL (2026-12-29, not ratified): Joe's identified scenes against the lines

Asked by Joe: "We have the beginning, we have the end, and we have some necessary plot points to put somewhere on the board. See if you can identify payoffs that fit the bill." Piece-to-character links below are Claude's earlier proposals except the d-pawn (Korede, ruled) and the e-pawn's move 4 (Leta, ruled).

| Scene | Moves | Why the board fits |
|---|---|---|
| Opening: Korede, the march, the squad lands | 1 | Ruled. |
| Geneva shot | 6 | First piece White loses: the f1 bishop, traded. The Black pawn that takes it then sits on f5 in plain sight for 24 moves (lines 8, 23). |
| The mystery of who did it | 6 to 30 | White finally takes that pawn at move 30 and pays a whole rook to do it; that capture opens the file the last check comes down (lines 23, 24). |
| Bourn comes to Ruth by back channels | 9, then 10 | The c1 bishop's first move, stepping in to break a pin. Next move the king castles. That bishop later opens the door to the king (21), then takes the knight that took the queen (27), takes the Black queen (28) and is lost doing it. |
| Red herring: suspicion on Tess | 11 | White has a winning shot and spends the move chasing the wrong piece. The real chance is found three moves late (line 20). |
| Ben follows the money, convictions tested | 3, 14, 16 | The b1 knight goes c3, b5, d6: deep into the enemy camp, wins a piece with the fork, and is taken. Its leaving c3 opens the road the Black queen uses to get behind White (line 4). |
| Everyone's investigations merge | 13 to 16 | The only stretch where White's pieces work together across the middle: both knights and the queen. White's high point, right before the turn at 17. |
| Ahdia gone quiet, secret campaign | 12; 15, 17, 32 | The queen leaves home at 12, goes to the edge and never returns (line 10). The b-pawn walks alone up the far side; its first two steps are the two moves that throw away White's edge; it is still standing at the end (line 15). |
| Tess, her father, the gala with Korede | 18, 19, 20 | Korede's pawn makes its one move into enemy ground and is taken (18). The f-pawn pushes at the Black queen (19). The f1 rook leaves the king's side (20). Those two moves open the square beside the king (lines 5, 6). |
| What the gala costs | 21 to 26 | The king is chased three times; the e-pawn (Leta's move 4) is taken at 22; the queen is lost at 26. |
| Tess gets what she came for | 23, 30 | The same rook wins the center pawn at 23, a prize that comes too late, and at 30 gives itself up to take the pawn that took the bishop at move 6. |
| Climax: Ruth accepts leadership and embodies it | 29, 35 | The a1 rook sits out 28 moves, is forced in at 29, and gives the last check (lines 16, 17). |
| Ending: Ruth finds Ahdia asleep | 36 | The last move is a quiet one-square step by a pawn that never moved. Black resigns (line 18). |

Not yet tied to any scene: Black has a forced mate at 24 and does not play it, then gives the queen away at 27 (line 22). This is why White survives.

Pacing fact: move 1 is chapters 1 and 2, and Geneva is shot by chapter 3 or 4. If her death is move 6, moves 2 to 5 fall in the short gap between.
