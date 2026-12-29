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
