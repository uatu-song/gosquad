#!/bin/bash
# usage: pub.sh "message" [pin]   pin = build against the run fills of db7195a
cd /home/user/gosquad/ledger/serial
F=../../5_story_bibles/book_3/games/run1_fills.json
[ "$2" = pin ] && { cp $F /tmp/fills_new.json; git show db7195a:5_story_bibles/book_3/games/run1_fills.json > $F; }
(python3 build_book.py 2 --setups-read; for n in 3 4 5 6 7; do python3 build_book.py $n; done; python3 testrun.py --read; python3 pair.py --all --read; python3 find.py) 2>&1 | grep "^!\|^new\|^ratif\|^pairs\|^find\|^election\|rror\|note:"
[ "$2" = pin ] && cp /tmp/fills_new.json $F
git status --short ../../5_story_bibles | head -3
git add -A .; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01StTiRys2MCdn52Rg6ovosj"; git push -q origin claude/project-thread-gb1rtk; git rev-parse --short HEAD; git ls-remote origin claude/project-thread-gb1rtk
P=/mnt/project-files/codex; L="out_book2:book2 out_book3:book3 out_book4:book4 out_book5:book5 out_book6:book6 out_book7:book7 out_pairs:pairs out_timeline:timeline out_find:."; for x in $L; do cp -r ${x%:*}/. $P/${x#*:}/; done; sleep 12; mkdir -p $P/book1; cp -r out/. $P/book1/; cp CONVENTIONS.md $P/book1/; for x in $L; do [ ${x#*:} = . ] || diff -rq ${x%:*} $P/${x#*:}; done; diff -rq out $P/book1 | grep -v "book1: "; cmp out_find/FIND.md $P/FIND.md; cmp out_find/START_HERE.md $P/START_HERE.md; echo published
