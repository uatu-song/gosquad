# The 26-move game: every move traced forward

What each move later causes, allows or costs. "Flag" means the king. Board facts only; no characters on pieces. Captures, squares and move numbers are from the replay; "the engine wanted" is Stockfish 16 at depth 22. The scored move-by-move report is GAME_26_MOVES.md in the same folder.

- **1 e4** (White; fine): This pawn is taken at 7.
- **1... e6** (Black; fine): This pawn steps again at 11 and is traded at 18.
- **2 Bc4** (White; mistake): The bishop comes out to a square where a pawn can trap it. It is taken there at 4, never having moved again.
- **2... c6** (Black; small slip): This pawn is taken at 10 by the knight that then squats on its square for seven moves.
- **3 Nc3** (White; fine): This knight becomes White's most-moved piece: seven moves, one capture, and it is taken at 24.
- **3... b5** (Black; fine): This pawn attacks the bishop. It goes on to take twice, at 4 and 5, and is taken at 6.
- **4 d3** (White; BLUNDER): Leaves the bishop to be taken. From this move White is behind for the rest of the game, right up to the last move.
- **4... bxc4** (Black; best move): Takes the bishop.
- **5 Nf3** (White; small slip): White does not take the pawn back. This knight jumps forward at 7, takes at 10, and is taken at 17.
- **5... cxd3** (Black; best move): The same pawn takes again. Three moves, two captures.
- **6 cxd3** (White; fine): Takes it at last. This pawn becomes White's centre pawn, steps to d4 at 8, and is traded at 18.
- **6... d5** (Black; fine): This pawn takes at 7 and at 13 before it is taken at 14. Black's pawns do the early damage.
- **7 Ne5** (White; serious mistake): The knight jumps into Black's half. It stays in there for ten moves.
- **7... dxe4** (Black; mistake): Takes White's first pawn of the game.
- **8 d4** (White; fine): Props up the forward knight.
- **8... Nd7** (Black; fine): This knight never moves again. It is the piece taken on the last move, with mate.
- **9 f3** (White; mistake): Opens the squares beside White's own flag. The pawn is taken at 13 and the line it opens is the one the enemy bishop comes down at 19 and 20.
- **9... f6** (Black; mistake): Black opens the squares beside its own flag too. This pawn leaves f7 for good, and f7 is one of the squares the flag cannot run to at the end.
- **10 Nxc6** (White; small slip): The knight takes a pawn and sits on c6, deep in Black's side, until it is taken at 17.
- **10... Qc7** (Black; small slip): Black's queen comes out. It moves six times and is on the board at the end, one move from winning.
- **11 Qa4** (White; serious mistake): White's queen comes out. It moves six times, circling the same corner of the board, and delivers mate.
- **11... e5** (Black; serious mistake): Pushes on White's centre. Traded at 18.
- **12 Nd5** (White; fine): The second knight comes forward beside the first.
- **12... Qd6** (Black; best move): The queen steps to d6, in front of its own flag. It stays there nine moves. When it leaves at 21 the line to the flag's neighbour square is open.
- **13 Qb5** (White; mistake): The queen shifts one square. Its third of six small moves.
- **13... exf3** (Black; fine): Takes the pawn beside White's flag.
- **14 gxf3** (White; small slip): Takes back. This pawn is taken at 19.
- **14... a6** (Black; best move): Pushes the queen away.
- **15 Qc4** (White; best move): The queen steps back to c4.
- **15... Bb7** (Black; best move): This bishop wakes here and takes three times in four moves: a knight at 17, a pawn at 19, a rook at 20. It is taken at 21.
- **16 Ndb4** (White; fine): The knight starts retreating. It keeps retreating all the way to the corner by 21.
- **16... a5** (Black; fine): Pushes the knight again.
- **17 Nd3** (White; mistake): Steps back and leaves the forward knight to be taken.
- **17... Bxc6** (Black; best move): Takes the knight that has sat on c6 since 10.
- **18 dxe5** (White; small slip): The centre pawns come off.
- **18... fxe5** (Black; best move): Retakes. This pawn ends the game on e5.
- **19 Qc3** (White; small slip): The queen steps back to c3. From here it reaches c6 in one move, at 25.
- **19... Bxf3** (Black; best move): Takes the pawn beside White's flag and attacks the corner rook.
- **20 Nf2** (White; BLUNDER): The knight retreats again instead of saving the rook.
- **20... Bxh1** (Black; best move): Takes a rook that never moved.
- **21 Nxh1** (White; mistake): The knight takes the bishop in the corner. White is now far behind.
- **21... Qd4** (Black; BLUNDER): Black's queen leaves d6 for the first time since 12. A blunder by the engine: it offers a queen trade White could have taken, and it unblocks the line in front of Black's own flag.
- **22 Be3** (White; serious mistake): White's last sleeping piece wakes. It declines the queen trade. At 25 the engine's winning move for Black was to take this bishop with check, and Black did not.
- **22... Qh4+** (Black; serious mistake): Check. The queen goes hunting on the far side of the board from its own flag.
- **23 Ng3** (White; BLUNDER): Blocks with the knight, which is taken next move.
- **23... Qxh2** (Black; serious mistake): Takes a pawn. The queen is now as far from its own flag as it can be.
- **24 O-O-O** (White; serious mistake): White's flag goes behind cover on the far side, and the rook that comes with it lands on the open line pointing at d7. That rook is what makes the mate stand.
- **24... Qxg3** (Black; best move): Takes the knight. Black is ahead 32 to 19.
- **25 Qc6** (White; serious mistake): The queen steps to c6, attacking the knight in front of Black's flag. This is a threat of mate in one.
- **25... Rb8** (Black; BLUNDER): Black moves a rook that has never moved, and does not answer the threat. It had a check that kept a won game.
- **26 Qxd7#** (White; best move): Mate. The queen takes the knight from move 8, guarded by the rook from move 24. Black's flag never moved, and neither did the three pieces next to it.

## The long threads

- **Move 4 to move 26.** White gives away a bishop at 4 and is losing on every move after, until the last one.
- **Moves 3 to 6 and 6 to 14.** Two Black pawns take five times between them. The early damage is all done by pawns.
- **Moves 7 to 17.** A White knight sits deep in Black's side for ten moves, doing nothing but being there, and is taken.
- **Move 8 to move 26.** The Black knight that steps in front of its flag at 8 never moves again and is the piece taken with mate.
- **Move 12 to 21.** Black's queen guards the flag for nine moves, leaves to go hunting, and takes two things on the far side while the mate is set up behind it.
- **Moves 11 to 26.** White's queen makes five small moves around one corner, never taking anything, then takes once.
- **Move 24 to move 26.** White's flag runs for cover, and the rook carried along with it is what makes the mate stand.
- **Black's king side.** Flag, bishop, knight and rook never move. Black wins everything on the board except the game.
