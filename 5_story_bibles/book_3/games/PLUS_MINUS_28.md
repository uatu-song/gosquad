# 28-move game: plus/minus by piece

Per piece until people are assigned; a person's line is the sum of their pieces.

**How it is counted.** For each move: the engine's score for that piece's side after the move, minus the score after that side's previous move. So if the other side errs and you play the right answer, you bank the gain. If you err, you bank the loss. A good move from behind that brings the score back toward level is a plus. Checkmate counts as 20; scores are capped at 20 either way.

Stockfish 16, depth 22, same run as the game report.

## White (side total -20.0)

| Piece | Moves | Plus/minus | Best move | Worst move |
|---|---|---|---|---|
| e1 king (flag) | 4 | +5.6 | 25 Kd2 (+6.8) | 17 Kf2 (-1.2) |
| a2 pawn | 4 | +3.6 | 15 axb6 (+1.5) | 13 a4 (+0.4) |
| a1 rook | 5 | +3.4 | 20 Rxb7+ (+3.7) | 26 Rb5+ (-4.8) |
| b1 knight | 2 | +1.8 | 11 Nf3 (+1.5) | 8 Nd2 (+0.4) |
| b2 pawn | 1 | +0.1 | 6 b4 (+0.1) | 6 b4 (+0.1) |
| d2 pawn | 1 | +0.1 | 7 d3 (+0.1) | 7 d3 (+0.1) |
| c1 bishop | 0 | 0.0 | | |
| c2 pawn | 0 | 0.0 | | |
| f1 bishop | 0 | 0.0 | | |
| h2 pawn | 0 | 0.0 | | |
| g1 knight | 1 | -0.4 | 4 Nh3 (-0.4) | 4 Nh3 (-0.4) |
| g2 pawn | 2 | -1.3 | 3 g3 (-0.0) | 10 gxf4 (-1.3) |
| f2 pawn | 2 | -1.5 | 9 f4 (-0.5) | 2 f3 (-1.0) |
| d1 queen | 1 | -2.1 | 27 Qf1 (-2.1) | 27 Qf1 (-2.1) |
| h1 rook | 1 | -2.6 | 12 Rg1 (-2.6) | 12 Rg1 (-2.6) |
| e2 pawn | 4 | -26.7 | 23 e5+ (+4.3) | 28 d7 (-32.6) |

## Black (side total +20.0)

| Piece | Moves | Plus/minus | Best move | Worst move |
|---|---|---|---|---|
| d8 queen | 4 | +38.8 | 28... Qe3# (+40.0) | 11... Qd7 (-0.8) |
| e7 pawn | 2 | +1.3 | 9... exf4 (+0.6) | 3... e5 (+0.6) |
| a8 rook | 1 | +0.3 | 21... Rd6 (+0.3) | 21... Rd6 (+0.3) |
| c7 pawn | 1 | +0.2 | 15... cxb6 (+0.2) | 15... cxb6 (+0.2) |
| d7 pawn | 2 | +0.2 | 2... d4 (+0.8) | 1... d5 (-0.7) |
| a7 pawn | 0 | 0.0 | | |
| b7 pawn | 0 | 0.0 | | |
| f7 pawn | 0 | 0.0 | | |
| g7 pawn | 0 | 0.0 | | |
| h7 pawn | 0 | 0.0 | | |
| c8 bishop | 3 | -0.3 | 13... Bxh3 (+1.3) | 14... Bxf1 (-1.5) |
| f8 bishop | 3 | -0.4 | 5... Ba5 (-0.0) | 4... Bb4 (-0.2) |
| b8 knight | 2 | -1.4 | 7... Nc6 (-0.4) | 18... Nxb4 (-1.0) |
| h8 rook | 1 | -2.8 | 24... Re8+ (-2.8) | 24... Re8+ (-2.8) |
| g8 knight | 3 | -3.6 | 17... Ng4+ (+1.5) | 25... Nf2 (-4.9) |
| e8 king (flag) | 6 | -12.2 | 12... O-O-O (+0.5) | 20... Ke6 (-5.3) |
