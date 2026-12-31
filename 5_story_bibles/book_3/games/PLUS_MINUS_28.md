# 28-move game: plus/minus by piece (first pass)

Per piece until people are assigned; a person's line is the sum of their pieces.

- **Took**: points of what it captured (pawn 1, knight 3, bishop 3, rook 5, queen 9).
- **Lost**: its own value, if it was captured.
- **Gave away**: how much the engine says its moves cost its side, in pawns. One move is capped at 10 so a missed mate doesn't swamp the column.
- **Net**: Took minus Lost minus Gave away.
- **Costly moves**: its moves the engine rates a serious mistake or worse.

The engine only ever subtracts: it measures each move against the best one available, so a good move scores zero, not plus. Credit shows up only as captures. The mating move itself earns nothing in this column.

## White (the squad's side, loses)

| Piece | Moves | Took | Lost | Gave away | Net | Costly moves |
|---|---|---|---|---|---|---|
| e1 king (flag) | 4 | 3 | 0 | 1.5 | +1.5 | 17 |
| h2 pawn | 0 | 0 | 0 | 0.0 | +0.0 |  |
| d2 pawn | 1 | 0 | 0 | 0.0 | +0.0 |  |
| c2 pawn | 0 | 0 | 0 | 0.0 | +0.0 |  |
| c1 bishop | 0 | 0 | 0 | 0.0 | +0.0 |  |
| a2 pawn | 4 | 3 | 1 | 2.6 | -0.6 | 13 |
| b2 pawn | 1 | 0 | 1 | 0.0 | -1.0 |  |
| g2 pawn | 2 | 1 | 1 | 1.9 | -1.9 |  |
| f1 bishop | 0 | 0 | 3 | 0.0 | -3.0 |  |
| b1 knight | 2 | 0 | 3 | 0.0 | -3.0 |  |
| f2 pawn | 2 | 0 | 1 | 2.1 | -3.1 |  |
| h1 rook | 1 | 0 | 0 | 3.3 | -3.3 | 12 |
| g1 knight | 1 | 0 | 3 | 0.4 | -3.4 |  |
| e2 pawn | 4 | 5 | 0 | 10.2 | -5.2 | 28 |
| a1 rook | 5 | 6 | 0 | 15.3 | -9.3 | 21, 22, 26 |
| d1 queen | 1 | 0 | 0 | 10.0 | -10.0 | 27 |

## Black (the enemy's side, wins)

| Piece | Moves | Took | Lost | Gave away | Net | Costly moves |
|---|---|---|---|---|---|---|
| h7 pawn | 0 | 0 | 0 | 0.0 | +0.0 |  |
| g7 pawn | 0 | 0 | 0 | 0.0 | +0.0 |  |
| f7 pawn | 0 | 0 | 0 | 0.0 | +0.0 |  |
| c7 pawn | 1 | 1 | 1 | 0.0 | +0.0 |  |
| e7 pawn | 2 | 1 | 1 | 0.0 | -0.0 |  |
| d7 pawn | 2 | 0 | 0 | 1.0 | -1.0 |  |
| b7 pawn | 0 | 0 | 1 | 0.0 | -1.0 |  |
| a7 pawn | 0 | 0 | 1 | 0.0 | -1.0 |  |
| c8 bishop | 3 | 6 | 3 | 4.1 | -1.1 | 14... |
| h8 rook | 1 | 0 | 0 | 2.3 | -2.3 | 24... |
| b8 knight | 2 | 1 | 3 | 1.4 | -3.4 |  |
| f8 bishop | 3 | 0 | 3 | 0.6 | -3.6 |  |
| a8 rook | 1 | 0 | 5 | 2.9 | -7.9 | 21... |
| d8 queen | 4 | 3 | 0 | 11.1 | -8.1 | 27... |
| g8 knight | 3 | 0 | 0 | 10.2 | -10.2 | 25... |
| e8 king (flag) | 6 | 1 | 0 | 27.6 | -26.6 | 12..., 19..., 20..., 22..., 26... |
