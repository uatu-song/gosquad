#!/usr/bin/env python3
"""Roll a whole game and seal it:  python3 roll_run.py BOOK.xlsx OUT.json   Prints no results. Refuses to overwrite a run."""
import sys, os, json, dice, play_game, sheet
if os.path.exists(sys.argv[2]): sys.exit("that run already exists; not rolled")
c = sheet.load(sys.argv[1]); first = len(dice._rows()) + 1
st, log = play_game.play(c)
end = {k: st[k] for k in ("cards", "meters", "standing", "weights")}
json.dump(dict(note="Book 3, the actual run. SEALED: open one move at a time with door.py.", rolls=[first, len(dice._rows())], **{k: c[k] for k in ("pieces", "sides", "only", "until", "apart")}, log=log, end=end), open(sys.argv[2], "w"))
print(f"sealed: {len(log)} moves, rolls {first} to {len(dice._rows())}")
