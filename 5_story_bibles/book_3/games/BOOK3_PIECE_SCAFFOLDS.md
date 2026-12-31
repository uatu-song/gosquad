# Book 3: story scaffold for each piece (28-move game)

Made by running the game through the story engine in the repo (`Chess_Narrative_Engine_6.8.html`), science fiction setting, then sorting its output by piece. The engine's own plot points for this game: introduction through White's move 2; **conflict begins at 2... d4**; rising action from there; **climax at 26 Rb5+** (the last check before mate); conclusion to 28... Qe3#.

What is the engine's and what is not:

- **Category** and **trope choices** are the engine's, copied as it gave them. It offers three tropes per move; none is picked.
- **Engine check** is the Stockfish verdict from the game report, added so the two can be compared. The story engine labels moves by simple pattern rules and has no chess engine in it, so some labels are loose (it calls several ordinary captures a "sacrifice").
- **Asleep until / first move / takes / fate** come from the method's rules in `ENGINE_SPEC.md` section 3 (a piece's first move is its activation; sleeping is latency; capture count and lifespan are characterization; a pawn that does not promote is an arrested transformation; a captured piece is not a death).
- **Event** is blank on every line. No character is on any piece. Those are yours.
- The two kings are marked as flags per your ruling, not characters.

## White (the squad's side)

### White a1 rook

- Asleep until: 19 (its first move, in the engine's rising action). Moves 5 times.
- Takes: Black a7 pawn at 19, Black b7 pawn at 20, Black c7 pawn at 21, Black b8 knight at 22
- Fate: on the board at the end, on b5.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 19 Rxa7 | Rising action | Sacrifice | **Ramming Speed**: Using the ship as a weapon; **Buying Time**: One ship holds the line; **Self-Destruct Initiated**: Taking them with us | best move | |
| 20 Rxb7+ | Rising action | Check (also skewer, sacrifice) | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | small slip | |
| 21 Rxb6+ | Rising action | Check (also fork, sacrifice) | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | BLUNDER | |
| 22 Rxb4 | Rising action | Retreat | **Tactical Withdrawal**: Pulling back to regroup; **Emergency Warp**: Desperate escape; **Fall Back to the Fleet**: Seeking reinforcements | serious mistake | |
| 26 Rb5+ | Climax | Check | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | MISSED A FORCED MATE | |

### White a2 pawn

- Asleep until: 5 (its first move, in the engine's rising action). Moves 4 times.
- Takes: Black f8 bishop at 15
- Fate: taken on b6 at 15... by the Black c7 pawn.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 5 a3 | Rising action | Threat | **Weapons Lock**: Target acquired; **Charging Main Cannon**: Preparing to fire; **In Firing Range**: Close enough to strike | best move | |
| 13 a4 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | serious mistake | |
| 14 a5 | Rising action | Threat | **Weapons Lock**: Target acquired; **Charging Main Cannon**: Preparing to fire; **In Firing Range**: Close enough to strike | best move | |
| 15 axb6 | Rising action | Winning Capture | **Direct Hit!**: Critical damage dealt; **Ship Disabled**: Enemy vessel neutralized; **Boarding Successful**: Taking the enemy ship | best move | |

### White b1 knight

- Asleep until: 8 (its first move, in the engine's rising action). Moves 2 times.
- Takes: nothing.
- Fate: taken on f3 at 27... by the Black d8 queen.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 8 Nd2 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | fine (engine's first choice was Bg2) | |
| 11 Nf3 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | best move | |

### White b2 pawn

- Asleep until: 6 (its first move, in the engine's rising action). Moves 1 time.
- Takes: nothing.
- Fate: taken on b4 at 18... by the Black b8 knight.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 6 b4 | Rising action | Threat | **Weapons Lock**: Target acquired; **Charging Main Cannon**: Preparing to fire; **In Firing Range**: Close enough to strike | fine (engine's first choice was Nf2) | |

### White c1 bishop

- Never moves.
- Takes: nothing.
- Fate: on the board at the end, on c1.

### White c2 pawn

- Never moves.
- Takes: nothing.
- Fate: on the board at the end, on c2.

### White d1 queen

- Asleep until: 27 (its first move, in the engine's conclusion). Moves 1 time.
- Takes: nothing.
- Fate: on the board at the end, on f1.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 27 Qf1 | Conclusion | Fork | **Multiple Targets**: Weapons tracking several ships; **Split Their Forces**: Making them divide; **Two Threats, One Defense**: Can't protect both | MISSED A FORCED MATE | |

### White d2 pawn

- Asleep until: 7 (its first move, in the engine's rising action). Moves 1 time.
- Takes: nothing.
- Fate: on the board at the end, on d3.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 7 d3 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | fine (engine's first choice was Nf2) | |

### White e1 king — FLAG (what the enemy is after)

- Asleep until: 16 (its first move, in the engine's rising action). Moves 4 times.
- Takes: Black c8 bishop at 16
- Fate: on the board at the end, on d2. Checkmated there.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 16 Kxf1 | Rising action | Sacrifice | **Ramming Speed**: Using the ship as a weapon; **Buying Time**: One ship holds the line; **Self-Destruct Initiated**: Taking them with us | best move | |
| 17 Kf2 | Rising action | Defense | **Shields Up**: Activating protection; **Evasive Maneuvers**: Avoiding incoming fire; **Point Defense Active**: Intercepting threats | serious mistake | |
| 18 Ke2 | Rising action | Defense | **Shields Up**: Activating protection; **Evasive Maneuvers**: Avoiding incoming fire; **Point Defense Active**: Intercepting threats | fine (engine's first choice was Ke1) | |
| 25 Kd2 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | best move | |

### White e2 pawn

- Asleep until: 1 (its first move, in the engine's introduction). Moves 4 times.
- Takes: Black a8 rook at 24
- Fate: on the board at the end, on d7. One step from promoting when the game ends.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 1 e4 | Introduction | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | best move | |
| 23 e5+ | Rising action | Check (also fork) | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | best move | |
| 24 exd6 | Rising action | Winning Capture | **Direct Hit!**: Critical damage dealt; **Ship Disabled**: Enemy vessel neutralized; **Boarding Successful**: Taking the enemy ship | best move | |
| 28 d7 | Conclusion | Threat | **Weapons Lock**: Target acquired; **Charging Main Cannon**: Preparing to fire; **In Firing Range**: Close enough to strike | BLUNDER | |

### White f1 bishop

- Never moves.
- Takes: nothing.
- Fate: taken on f1 at 14... by the Black c8 bishop. Never moved.

### White f2 pawn

- Asleep until: 2 (its first move, in the engine's introduction). Moves 2 times.
- Takes: nothing.
- Fate: taken on f4 at 9... by the Black e7 pawn.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 2 f3 | Introduction | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | mistake | |
| 9 f4 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | small slip | |

### White g1 knight

- Asleep until: 4 (its first move, in the engine's rising action). Moves 1 time.
- Takes: nothing.
- Fate: taken on h3 at 13... by the Black c8 bishop.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 4 Nh3 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | small slip | |

### White g2 pawn

- Asleep until: 3 (its first move, in the engine's rising action). Moves 2 times.
- Takes: Black e7 pawn at 10
- Fate: taken on f4 at 26... by the Black e8 king.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 3 g3 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | small slip | |
| 10 gxf4 | Rising action | Exchange | **Mutual Damage**: Both ships hit; **Trading Fire**: Back and forth combat; **Stalemate Broken**: Someone gains advantage | mistake | |

### White h1 rook

- Asleep until: 12 (its first move, in the engine's rising action). Moves 1 time.
- Takes: nothing.
- Fate: on the board at the end, on g1.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 12 Rg1 | Rising action | Threat | **Weapons Lock**: Target acquired; **Charging Main Cannon**: Preparing to fire; **In Firing Range**: Close enough to strike | BLUNDER | |

### White h2 pawn

- Never moves.
- Takes: nothing.
- Fate: on the board at the end, on h2.

## Black (the enemy's side)

### Black a7 pawn

- Never moves.
- Takes: nothing.
- Fate: taken on a7 at 19 by the White a1 rook. Never moved.

### Black a8 rook

- Carried to d8 by castling at 12.... Asleep until: 21... (its first move of its own, in the engine's rising action). Moves 1 time.
- Takes: nothing.
- Fate: taken on d6 at 24 by the White e2 pawn.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 12... | Rising action | carried by castling | | | |
| 21... Rd6 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | serious mistake | |

### Black b7 pawn

- Never moves.
- Takes: nothing.
- Fate: taken on b7 at 20 by the White a1 rook. Never moved.

### Black b8 knight

- Asleep until: 7... (its first move, in the engine's rising action). Moves 2 times.
- Takes: White b2 pawn at 18...
- Fate: taken on b4 at 22 by the White a1 rook.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 7... Nc6 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | small slip | |
| 18... Nxb4 | Rising action | Advance | **Approaching Target**: Moving into range; **Entering Enemy Space**: Crossing into hostile territory; **Full Speed Ahead**: Aggressive approach | mistake | |

### Black c7 pawn

- Asleep until: 15... (its first move, in the engine's rising action). Moves 1 time.
- Takes: White a2 pawn at 15...
- Fate: taken on b6 at 21 by the White a1 rook.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 15... cxb6 | Rising action | Exchange | **Mutual Damage**: Both ships hit; **Trading Fire**: Back and forth combat; **Stalemate Broken**: Someone gains advantage | best move | |

### Black c8 bishop

- Asleep until: 10... (its first move, in the engine's rising action). Moves 3 times.
- Takes: White g1 knight at 13..., White f1 bishop at 14...
- Fate: taken on f1 at 16 by the White e1 king.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 10... Bg4 | Rising action | Fork | **Multiple Targets**: Weapons tracking several ships; **Split Their Forces**: Making them divide; **Two Threats, One Defense**: Can't protect both | mistake | |
| 13... Bxh3 | Rising action | Exchange | **Mutual Damage**: Both ships hit; **Trading Fire**: Back and forth combat; **Stalemate Broken**: Someone gains advantage | mistake | |
| 14... Bxf1 | Rising action | Exchange | **Mutual Damage**: Both ships hit; **Trading Fire**: Back and forth combat; **Stalemate Broken**: Someone gains advantage | serious mistake | |

### Black d7 pawn

- Asleep until: 1... (its first move, in the engine's introduction). Moves 2 times.
- Takes: nothing.
- Fate: on the board at the end, on d4.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 1... d5 | Introduction | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | small slip | |
| 2... d4 | Conflict begins | Advance | **Approaching Target**: Moving into range; **Entering Enemy Space**: Crossing into hostile territory; **Full Speed Ahead**: Aggressive approach | small slip | |

### Black d8 queen

- Asleep until: 11... (its first move, in the engine's rising action). Moves 4 times.
- Takes: White b1 knight at 27...
- Fate: on the board at the end, on e3.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 11... Qd7 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | mistake | |
| 16... Qh3+ | Rising action | Check (also fork) | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | small slip | |
| 27... Qxf3 | Conclusion | Sacrifice | **Ramming Speed**: Using the ship as a weapon; **Buying Time**: One ship holds the line; **Self-Destruct Initiated**: Taking them with us | best move | |
| 28... Qe3# | Conclusion | Checkmate | **Enemy Destroyed**: Total victory; **Core Breach**: Flagship explodes; **The War Ends**: Final decisive battle | best move | |

### Black e7 pawn

- Asleep until: 3... (its first move, in the engine's rising action). Moves 2 times.
- Takes: White f2 pawn at 9...
- Fate: taken on f4 at 10 by the White g2 pawn.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 3... e5 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | best move | |
| 9... exf4 | Rising action | Exchange | **Mutual Damage**: Both ships hit; **Trading Fire**: Back and forth combat; **Stalemate Broken**: Someone gains advantage | best move | |

### Black e8 king — FLAG (what the squad are after)

- Asleep until: 12... (its first move, in the engine's rising action). Moves 6 times.
- Takes: White g2 pawn at 26...
- Fate: on the board at the end, on f4.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 12... O-O-O | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | serious mistake | |
| 19... Kd7 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | BLUNDER | |
| 20... Ke6 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | BLUNDER | |
| 22... Kf6 | Rising action | Reposition | **New Vector**: Changing approach angle; **Flanking Maneuver**: Coming around the side; **Adjusting Orbit**: Better tactical position | BLUNDER | |
| 23... Kf5 | Rising action | Defense | **Shields Up**: Activating protection; **Evasive Maneuvers**: Avoiding incoming fire; **Point Defense Active**: Intercepting threats | best move | |
| 26... Kxf4 | Conclusion | Sacrifice | **Ramming Speed**: Using the ship as a weapon; **Buying Time**: One ship holds the line; **Self-Destruct Initiated**: Taking them with us | BLUNDER | |

### Black f7 pawn

- Never moves.
- Takes: nothing.
- Fate: on the board at the end, on f7.

### Black f8 bishop

- Asleep until: 4... (its first move, in the engine's rising action). Moves 3 times.
- Takes: nothing.
- Fate: taken on b6 at 15 by the White a2 pawn.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 4... Bb4 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | small slip | |
| 5... Ba5 | Rising action | Retreat | **Tactical Withdrawal**: Pulling back to regroup; **Emergency Warp**: Desperate escape; **Fall Back to the Fleet**: Seeking reinforcements | fine (engine's first choice was Bd6) | |
| 6... Bb6 | Rising action | Retreat | **Tactical Withdrawal**: Pulling back to regroup; **Emergency Warp**: Desperate escape; **Fall Back to the Fleet**: Seeking reinforcements | best move | |

### Black g7 pawn

- Never moves.
- Takes: nothing.
- Fate: on the board at the end, on g7.

### Black g8 knight

- Asleep until: 8... (its first move, in the engine's rising action). Moves 3 times.
- Takes: nothing.
- Fate: on the board at the end, on f2.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 8... Nf6 | Rising action | Development | **Systems Online**: New technology activated; **Reinforcements Warp In**: Additional ships arrive; **Scanning Complete**: New information gathered | fine (engine's first choice was a5) | |
| 17... Ng4+ | Rising action | Check | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | best move | |
| 25... Nf2 | Rising action | Threat | **Weapons Lock**: Target acquired; **Charging Main Cannon**: Preparing to fire; **In Firing Range**: Close enough to strike | BLUNDER | |

### Black h7 pawn

- Never moves.
- Takes: nothing.
- Fate: on the board at the end, on h7.

### Black h8 rook

- Asleep until: 24... (its first move, in the engine's rising action). Moves 1 time.
- Takes: nothing.
- Fate: on the board at the end, on e8.

| Move | Stage | Category | Trope choices | Engine check | Event |
|---|---|---|---|---|---|
| 24... Re8+ | Rising action | Check | **Targeting the Bridge**: Attack on command center; **Captain in Danger**: Leadership threatened; **Hull Breach!**: Critical systems hit | serious mistake | |
