# 28-move game: plus/minus by piece (neutral scale)

Replaces the first version, which counted checkmate as 20 pawns.

**Scale.** The engine's score is turned into a chance of winning from 0 to 100, with the standard curve chess sites use. Level is 50. A piece's plus/minus for a move is its side's chance after the move minus its side's chance after that side's previous move. Nothing is added for checkmate.

**Two columns, because the ending has to be handled one way or the other.**

- **Match only**: stops at the last position that is not a forced mate. The mate and the move that allowed it count for nothing. This is the margin the play itself produced.
- **With the ending**: the same, but a position that is mate in one counts as a 0 in 100 chance for the side about to be mated. No bonus; that is just what the position is worth.

**Material** is points taken minus own value if captured (pawn 1, knight 3, bishop 3, rook 5, queen 9).

## White (the squad's side)

Side totals: match only +47.0, with the ending -52.0, material +5.

| Piece | Moves | Match only | With the ending | Material |
|---|---|---|---|---|
| a1 rook | 5 | +53.1 | +53.1 | +6 |
| a2 pawn | 4 | +30.7 | +30.7 | +2 |
| b1 knight | 2 | +16.3 | +16.3 | -3 |
| e2 pawn | 4 | +6.5 | -92.5 | +5 |
| b2 pawn | 1 | +1.0 | +1.0 | -1 |
| d2 pawn | 1 | +0.6 | +0.6 | +0 |
| c1 bishop | 0 | +0.0 | +0.0 | +0 |
| c2 pawn | 0 | +0.0 | +0.0 | +0 |
| f1 bishop | 0 | +0.0 | +0.0 | -3 |
| h2 pawn | 0 | +0.0 | +0.0 | +0 |
| d1 queen | 1 | -0.5 | -0.5 | +0 |
| g1 knight | 1 | -3.9 | -3.9 | -3 |
| e1 king (flag) | 4 | -10.1 | -10.1 | +3 |
| g2 pawn | 2 | -11.8 | -11.8 | +0 |
| f2 pawn | 2 | -13.5 | -13.5 | -1 |
| h1 rook | 1 | -21.4 | -21.4 | +0 |

## Black (the enemy's side)

Side totals: match only -48.1, with the ending +51.9, material -5.

| Piece | Moves | Match only | With the ending | Material |
|---|---|---|---|---|
| e7 pawn | 2 | +11.8 | +11.8 | +0 |
| g8 knight | 3 | +11.3 | +10.9 | +0 |
| d7 pawn | 2 | +3.3 | +3.3 | +0 |
| c7 pawn | 1 | +1.6 | +1.6 | +0 |
| a8 rook | 1 | +0.3 | +0.3 | -5 |
| a7 pawn | 0 | +0.0 | +0.0 | -1 |
| b7 pawn | 0 | +0.0 | +0.0 | -1 |
| f7 pawn | 0 | +0.0 | +0.0 | +0 |
| g7 pawn | 0 | +0.0 | +0.0 | +0 |
| h7 pawn | 0 | +0.0 | +0.0 | +0 |
| h8 rook | 1 | -0.7 | -0.7 | +0 |
| c8 bishop | 3 | -3.0 | -3.0 | +3 |
| f8 bishop | 3 | -3.3 | -3.3 | -3 |
| d8 queen | 4 | -11.2 | +89.2 | +3 |
| b8 knight | 2 | -12.9 | -12.9 | -2 |
| e8 king (flag) | 6 | -45.3 | -45.3 | +1 |
