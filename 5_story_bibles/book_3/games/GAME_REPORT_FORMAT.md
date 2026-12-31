# Game report format (Book 3 candidates)

One report per game, same layout, so the three can be read side by side. Board facts only. No characters are attached to pieces: Joe assigns pieces.

## Engine settings

- Stockfish 16 (the Debian package at /usr/games/stockfish), 4 threads, 256 MB hash.
- Depth 22 on every position, before and after each half-move. Scores are from White's side, in pawns.
- python-chess 2.1.0 for replay, legality, captures and checks.
- Script: /mnt/project-files/book3/engine/rep.py. Run `python3 rep.py gNN.pgn rNN.json`. PGNs are in the same folder (g28, g34, g26).
- Output JSON: `rows` (one per half-move: tag, side, san, plain description, score before, score after, verdict, material for each side, piece taken, check, loss), `tracks` (every starting piece's moves and where it was taken), `alive` (pieces left at the end and their squares).

Verdict words (loss = how much the mover's score dropped against the engine's first choice): best move; fine (under 0.3); small slip (0.3 to 0.7); mistake (0.7 to 1.5); serious mistake (1.5 to 3); BLUNDER (3 or more, or allows a forced mate); MISSED A FORCED MATE.

Material count: pawn 1, knight 3, bishop 3, rook 5, queen 9.

## Report layout

1. **The game in brief.** Who played, result, which side the squad would be, 5 to 8 plain sentences on the shape.
2. **The shape in phases.** Opening, middle, turn, end, with move ranges and what changes in each.
3. **Turning points.** Every blunder and missed mate, in order, each one line: move, who, what it cost, what was available.
4. **Move by move.** One entry per full move (White's half and Black's half). For each half: what the piece does in plain words, what it takes or threatens, the score before and after, the verdict, and one plain sentence on what the move changes.
5. **Score and material table.** One row per half-move.
6. **Every piece's journey.** Each of the 32 starting pieces: its moves in order, what it took, where and when it was taken or where it ends. Note pieces that never move.
7. **What is quiet and what is loud.** Captures per move range, checks, longest stretch with no capture.
8. **What the engine cannot tell you.** One short paragraph of limits.

No story readings beyond the plain shape. Plain words; chess notation only inside the move headings and the table.
