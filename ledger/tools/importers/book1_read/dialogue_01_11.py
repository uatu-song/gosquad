"""Book 1 (v1.2) dialogue labels, chapters 1 to 11: mood, and speaker where the page shows it and the
importer could not tell. A reader's labels (read 2026-12-26), until Joe confirms. Run, then import_dialogue.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import LAB
b2.BOOK = 1


def ch(c, text):
    b2.CH = c
    LAB(text)


ch("01", """6 formal S=CT ; 8 formal S=CT ; 13 quoted S=X ORD ; 15 firm S=F SECR ; 16 formal S=CT ; 18 clipped ; 19 clipped ; 21 clipped S=F ;
22 briefing ; 23 bright S=F ; 28 clipped S=F ; 29 teasing S=R T=F ; 30 evasive S=F T=R ; 31 reassuring S=R T=F ; 32 asking S=F T=R ;
33 teasing S=R T=F ; 34 evasive S=F T=R ; 38 afraid S=X ; 40 urgent clipped S=F T=R ; 41 warm S=R T=F ; 43 threatening S=X T=X ;
46 threatening S=X T=X ; 48 joking S=F T=X ; 50 surprised S=X T=F ; 51 awkward S=F T=X ; 53 grateful S=X T=F ; 54 awkward S=F T=X ;
55 uncertain S=X T=F ; 56 evasive S=F T=X ; 60 clipped S=R T=F ; 61 bright S=F T=R ; 62 clipped asking S=R T=F ; 63 joking S=F T=R ;
64 amused S=R T=F ; 65 insistent S=F T=R ; 66 teasing S=R T=F ; 67 defensive S=F T=R ; 69 amused S=R T=F ; 70 bright S=F T=R ;
71 joking S=R T=F ; 72 warm S=F T=R ; 73 warm S=R T=F ; 74 exasperated S=F T=R ; 75 teasing S=R T=F ; 76 awkward S=F T=R ;
77 warm S=R T=F ; 78 warm S=F T=R""")
ch("02", """7 quoted S=X ; 11 teaching S=FZ ; 12 teasing S=NM ; 13 warm S=FZ ; 14 asking S=A T=FZ ; 15 teaching S=FZ T=A ; 16 gentle S=NM T=FZ ;
17 joking S=FZ T=NM ; 18 teasing S=NM ; 20 amused S=FZ ; 22 bright S=FZ ; 24 bright S=NM ; 25 bright S=F ; 26 bright S=A ; 27 teasing S=FZ ;
29 bright S=NM ; 32 quoted S=X ; 33 bright S=F ; 35 warm S=NM T=F ; 36 bright S=F T=NM ; 37 gentle S=NM T=A FIX ; 38 defensive S=A T=NM FIX ;
39 gentle teaching S=NM T=A FIX ; 40 uncertain S=A T=NM FIX ; 41 gentle S=NM T=A FIX ; 42 worried S=A T=NM FIX ; 43 tender S=NM T=A FIX ;
44 asking S=A T=NM FIX ; 45 tender S=NM T=A FIX,WORTH ; 48 warm S=FZ T=F ; 51 teaching S=FZ ; 53 asking S=A T=FZ ; 54 teaching S=FZ ;
55 surprised S=F T=FZ ; 56 teaching S=FZ T=F ; 57 asking S=A T=FZ ; 58 teaching S=FZ T=A ; 60 asking S=A T=FZ ; 62 teaching S=FZ T=A ;
63 asking S=A T=FZ ; 64 teasing S=NM T=A ; 65 joking teaching S=FZ ; 66 asking S=A T=FZ ; 67 teaching S=FZ T=A ; 68 earnest S=A ;
70 teasing S=F ; 71 warm teaching ; 72 gentle S=FZ ; 73 pleading S=A T=FZ ; 74 asking S=A T=FZ ; 75 gentle S=FZ T=A ; 76 earnest S=A T=FZ ;
77 teasing S=FZ T=A ; 78 hushed S=A T=FZ ; 79 tender S=FZ T=A ; 81 bright S=A T=F ; 84 bright S=A T=F ; 86 afraid S=A T=F ;
90 teasing S=F T=A ; 95 sharp S=F T=A ; 96 defensive S=A T=F ; 97 afraid S=F T=A""")
ch("03", """6 quoted S=X ; 9 quoted S=X AV ; 11 warm S=R T=A ; 12 flat S=A T=R ; 14 asking S=A T=R ; 15 plain S=R T=A ; 16 dry S=A T=R ;
17 uncertain S=R T=A ; 18 worried S=A T=R ; 19 reassuring S=R T=A ; 21 reassuring S=A T=R ; 22 uncertain S=R T=A ; 29 afraid S=A T=F ;
31 weak S=F T=A ; 32 shaken S=A T=F ; 34 shaken S=A T=F ; 35 weak pleading S=F T=A ; 36 urgent S=A T=F ; 37 pleading S=F T=A ;
38 afraid S=A T=F ; 39 weak pleading S=F T=A ; 41 afraid S=A T=F ; 46 worried S=R T=A ; 47 urgent pleading S=A T=R ; 53 commanding S=R T=A ;
56 flat S=R T=A ; 57 quoted S=X ; 59 asking S=A T=R ; 60 careful S=R T=A ; 61 surprised S=A T=R ; 62 briefing S=R T=A ; 63 worried asking S=A T=R ;
64 careful S=R T=A ; 65 flat S=A T=R ; 66 flat S=R T=A ; 68 hushed S=R T=A ; 70 asking S=A T=R ; 71 briefing S=R T=A ; 72 asking S=A T=R ;
73 bitter S=R T=A ; 75 asking S=A T=R ; 76 weary S=R T=A ; 83 worried asking S=A T=R ; 84 weary briefing S=R T=A ; 85 hopeful S=A T=R ;
86 weary S=R T=A""")
ch("04", """9 weak S=F T=A ; 10 dry S=A T=F ; 11 weak dry S=F T=A ; 12 dry S=A T=F ; 13 tender S=R T=F ; 14 warm S=F T=R ; 15 dry asking S=A T=R ;
16 reassuring S=R T=F ; 17 weak S=F T=A ; 18 angry S=A T=F ; 19 plain S=F T=A ; 21 briefing S=R ; 22 asking S=A T=R ; 23 briefing S=R T=A COST ;
24 urgent S=F T=R ; 25 firm S=R T=F ; 26 urgent S=F T=R ; 27 firm S=R T=F ; 30 gentle S=A T=F ; 31 quoted S=X ; 33 asking S=A T=R ;
34 earnest S=R T=A ; 35 asking S=A T=R ; 36 flat S=R T=A ; 37 quoted S=X ; 39 careful asking S=A T=F ; 40 evasive S=F T=A SECR ;
41 tense asking S=A T=F SECR ; 42 gentle S=R T=A ; 43 gentle S=F T=R SECR ; 45 worried S=A ; 46 weary S=F T=R ; 47 warm S=R T=F ;
50 teasing S=R T=F ; 51 teasing S=F T=R""")
ch("05", """5 insistent S=A T=R ; 6 briefing S=R T=A ; 7 sharp S=A T=F ; 8 awkward S=F T=A ; 9 dry bitter S=A T=F ; 10 earnest S=F T=A GRIEF ;
12 confessing S=F ; 13 dry S=A T=F ; 14 joking briefing S=F ; 16 shaken S=R T=F ; 17 guilty S=F T=R ; 18 sharp S=R T=F ; 19 angry S=A ;
20 guilty S=F ; 21 angry S=R T=F ; 22 apologetic S=F T=R ; 23 tense S=R T=F ; 24 briefing S=F ; 25 angry S=R T=F ; 27 briefing S=F ;
28 surprised S=A T=F ; 29 plain S=F T=A ; 31 asking S=R ; 32 briefing uncertain S=F ; 33 gentle S=R T=F ; 34 uncertain S=F ; 35 asking S=A T=F ;
36 uncertain S=F T=A ; 37 briefing worried S=R T=F ; 39 asking S=F T=R ; 40 briefing S=R T=F COST ; 41 worried S=F T=R ; 42 weary S=R T=F ;
43 asking S=F T=R ; 44 plain S=R T=F ; 45 worried S=F T=R ; 46 reassuring S=R T=F ; 48 asking S=F T=R ; 49 weary S=R T=F ;
51 hushed guilty S=R T=F ; 52 tender S=F T=R ; 55 reassuring S=F T=R ; 57 angry S=A ; 58 angry S=A ; 59 pleading S=F T=A ;
60 angry S=A T=R ; 61 sharp S=R T=A ; 62 angry S=A T=R ; 63 angry S=F T=A AV ; 64 bitter S=A T=F ; 65 angry S=F T=A AV ;
66 angry S=A T=F ; 67 angry S=F T=A AV,GRIEF ; 68 angry S=A T=F ; 69 pleading S=R ; 71 bitter S=A ; 72 sharp S=F T=A ; 73 angry S=A T=F ;
80 defiant S=A AV""")
ch("06", """10 teasing S=R T=A ; 11 sharp S=A T=R ; 12 dry S=R T=A ; 13 defensive S=A T=R ; 14 urgent warning S=R T=A ; 15 uncertain S=A T=R ;
19 asking S=A T=R ; 20 teasing S=R T=A ; 24 surprised S=A T=R ; 25 teasing S=R T=A ; 29 bright S=R T=A ; 31 hushed S=R T=A ;
33 hushed S=R T=A ; 36 hushed S=R T=A ; 38 quoted S=X ; 39 hushed S=R T=A ; 40 quoted S=X ; 41 commanding S=X ; 43 commanding S=X""")
ch("07", """6 commanding S=X ; 8 dry S=R T=X ; 9 dry S=X T=R ; 10 clipped S=X ; 24 weak S=R T=A ; 25 shaken weak S=A T=R ; 27 urgent S=R T=A ;
29 afraid S=R T=A ; 31 remembered S=NM T=A ; 32 uncertain S=A T=NM ; 34 remembered S=NM T=A ; 41 amused S=K ; 44 defiant S=R T=K ;
45 threatening S=K T=R ; 48 defiant S=R T=K IMP ; 49 threatening S=K T=R IMP ; 52 threatening S=K T=R ; 53 surprised S=K ;
54 commanding S=B ; 56 commanding S=TEAM ; 58 warm S=B T=R ; 59 relieved S=R T=B ; 68 urgent S=R ; 69 defiant S=K ; 70 commanding S=R T=TEAM""")
ch("08", """19 shaken S=L ; 22 asking S=V T=R ; 23 commanding S=B T=V ; 25 afraid S=T T=R ; 27 afraid S=R ; 29 shaken S=L T=R ;
30 urgent S=R ; 31 firm S=B T=R ; 32 pleading S=R T=B ; 34 hushed S=T T=R ; 36 hushed firm S=B ; 38 firm S=L T=R""")
ch("09", """8 formal S=CT ; 10 formal S=CT IMP ; 12 formal S=CT IMP ; 13 quoted S=X INST ; 14 formal S=CT ; 15 quoted S=X INST ; 16 formal S=CT FEAR ;
21 sharp asking S=L T=R ; 22 weary S=R T=L ; 23 dry S=L T=R ; 25 asking S=R T=T ; 26 plain S=T T=R ; 27 plain S=R ; 31 gentle asking S=L T=R ;
32 evasive S=R T=L ; 33 gentle S=L T=R ; 34 evasive S=R T=L ; 35 gentle S=T T=R ; 36 plain S=R T=T ; 37 firm S=L T=R ; 38 defensive S=R T=L ;
39 firm S=L T=R ; 40 confessing S=R ; 42 flat S=L T=R ; 43 asking S=R ; 44 evasive S=T T=R AV ; 45 apologetic S=R T=T ; 46 warm S=L T=T ;
47 earnest S=R AV ; 49 tense S=T AV ; 50 sharp S=L T=R ; 51 weary S=R T=L ; 52 firm S=L T=R ; 53 worried S=R T=L ; 54 asking S=L T=R ;
55 shaken S=R T=L ; 56 careful S=L T=R ; 57 shaken S=R T=L ; 59 clipped S=T T=R ; 61 joking S=L T=R ; 62 commanding S=R T=T ; 63 clipped S=T T=R ;
65 tense S=L T=R ; 67 asking S=R T=T ; 68 clipped S=T T=R ; 70 commanding S=X T=X ; 71 plain S=X T=X ; 72 commanding S=X T=X ; 73 plain S=X T=X ;
74 threatening S=X T=X INST ; 75 asking S=X T=X ; 76 commanding S=X T=X ; 78 defiant S=X T=X INST ; 79 threatening S=X T=X INST ; 80 defiant S=X T=X INST""")
ch("10", """6 commanding S=X T=X INST ; 8 urgent S=T T=R ; 9 commanding S=R T=T ; 11 commanding S=X T=X ; 12 afraid S=X ; 13 pleading S=X T=X INST ;
14 commanding S=X T=X ; 16 angry S=T ; 17 calm firm S=R T=T ; 19 afraid S=X T=X INST ; 21 angry S=T ORD ; 22 commanding S=R T=T ; 23 angry S=L ORD ;
29 urgent commanding S=R T=TEAM ; 31 commanding S=X ; 32 asking S=L T=T ; 33 urgent S=T T=L ; 35 urgent S=L T=R ; 36 urgent S=R T=L ; 39 urgent S=L ;
41 urgent S=R T=B ; 42 urgent S=B T=R ; 43 worried S=R T=B ; 44 joking urgent S=B T=R ; 45 asking S=R ; 46 calm S=V T=R ; 47 dry S=R T=V ;
48 dry S=V T=R ; 49 commanding S=R T=TEAM ; 50 quoted S=X ; 55 commanding S=X T=T ; 57 commanding S=X T=T ; 59 commanding S=X T=T ; 61 afraid S=R""")
ch("11", """16 commanding S=X ; 18 commanding S=X ; 19 commanding S=X ; 27 urgent S=L T=V ; 29 warm S=V T=L ; 30 urgent S=L T=V ; 31 plain S=V T=L ;
34 teasing S=V T=L ; 35 teasing S=L T=V ; 36 teasing S=V T=L ; 37 commanding S=X ; 38 exasperated S=V ; 40 commanding S=X T=V ;
42 commanding S=X T=V ; 48 commanding S=X ; 51 shaken S=L T=V ; 52 joking bright S=V""")
