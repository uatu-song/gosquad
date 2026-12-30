"""Book 1 (v1.2) dialogue labels, chapters 21 to 30: mood, and speaker where the page shows it and the
importer could not tell. A reader's labels (read 2026-12-26), until Joe confirms. Run, then import_dialogue.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import LAB
b2.BOOK = 1


def ch(c, text):
    b2.CH = c
    LAB(text)


ch("21", """3 bright dry S=T ; 5 dry S=T ; 7 bright S=T ; 9 earnest S=T WORTH ; 11 dry S=T ; 13 worried S=T ; 15 briefing S=T ; 17 dry shaken S=T ; 19 dry S=T ;
27 briefing S=B T=TEAM ; 29 plain S=F T=L ; 31 firm S=L T=F ; 33 careful S=B T=L ; 35 firm S=L ; 37 firm S=V T=L ; 39 angry S=L ; 41 earnest S=F T=L ;
43 bitter S=L T=F ; 45 guilty S=F T=L ; 47 resigned firm S=L ; 49 plain S=F T=L ; 55 exasperated S=L ; 59 dry S=L ; 61 teasing S=T T=L ; 63 bitter S=L T=T ;
65 teasing S=T T=L ; 67 dry S=L T=T ; 69 teasing S=T T=L ; 71 bitter S=L T=T ; 73 earnest S=T T=L WORTH ; 75 dry S=L T=T ; 77 joking S=T T=L ;
79 surprised S=V T=L ; 81 sharp S=L T=V ; 83 awkward S=V T=L ; 85 sharp S=L T=V ; 87 warm S=V T=L ; 89 dry S=L ; 91 dry S=V T=L ; 93 surprised S=B ;
95 dry S=V T=B ; 97 sharp S=L ; 99 firm S=F T=L ; 101 dry S=L T=F ; 103 firm S=F T=TEAM ; 105 joking S=L ; 107 dry S=B T=L ; 109 teasing S=V T=L ;
111 commanding warm S=F T=TEAM ; 113 firm S=TEAM T=F ; 117 firm S=TEAM ; 125 quoted S=X HOPE ; 127 quoted S=X HOPE ; 129 quoted S=X HOPE ;
133 quoted S=X SURV ; 137 teasing S=T T=L ; 139 dry S=L T=T ; 141 teasing S=T T=L ; 143 dry S=L T=T ; 147 briefing S=B T=TEAM ; 149 briefing S=F ;
151 asking S=T T=F ; 153 plain S=F T=T ; 155 hushed S=V ; 157 dry S=B T=V ; 159 briefing S=B ; 161 reassuring S=V ; 163 hushed S=B ; 165 briefing S=F ;
167 asking S=V T=F ; 169 plain S=F T=V ; 171 urgent S=V ; 173 asking S=B ; 175 hushed S=V ; 177 firm S=B ; 179 joking awkward S=V ; 181 flat S=B ;
183 flat S=V ; 185 firm S=B ; 189 formal warm S=K T=L ; 191 acting bright S=L T=K ; 193 warm S=K T=L ; 195 hushed dry S=L ; 197 asking S=L T=F ;
199 briefing S=F T=L ; 201 dry S=L ; 203 joking S=T T=L ; 205 dry S=L T=T ; 207 acting S=L T=K ; 209 dry S=K T=L ; 211 hushed warning S=B T=L ;
213 acting S=L T=K ; 215 warm S=K T=L ; 217 surprised S=T ; 219 acting S=L T=K ; 221 clipped S=T ; 223 acting S=L T=K ; 225 plain S=K T=L ;
227 clipped S=B ; 229 commanding S=K T=J ; 231 worried S=J T=K ; 233 cold S=K T=J ; 235 worried S=J T=K ; 237 cold S=K T=J IMP ; 241 plain S=K T=L ;
243 acting asking S=L T=K ; 245 teaching S=K T=L ; 249 dry S=L T=K ; 251 surprised S=K ; 255 urgent bright S=B ; 257 uncertain S=V ; 259 commanding S=B T=V ;
261 angry S=K ; 263 dry S=V T=K ; 265 threatening S=K IMP ; 267 dry S=L T=K IMP ; 269 dry S=V T=K ; 271 clipped S=B INST ; 275 urgent S=V ;
277 urgent S=T ; 279 hushed S=B ; 281 tense S=L ; 283 asking S=V T=T ; 285 urgent S=T T=TEAM""")
ch("22", """3 commanding S=X ; 11 urgent S=B T=T ; 15 firm S=T T=B ; 63 urgent S=V T=L ; 67 asking S=L T=R ; 73 dry urgent S=L ; 97 asking S=B T=T ;
99 clipped S=T T=B ; 101 clipped S=B T=T ; 103 firm S=T ; 105 commanding S=X ; 109 urgent S=T ; 113 firm S=T T=B ; 123 shaken S=V ; 125 dry S=B T=V ;
127 shaken S=V ; 129 bright S=T ; 135 asking ; 137 dry S=B ; 139 asking ; 141 plain S=T ; 145 surprised S=X T=TEAM ; 149 bright warm S=X T=TEAM HOPE ;
151 awkward ; 153 pleading S=X T=TEAM HOPE ; 157 grateful S=X T=TEAM HOPE,ORD ; 161 dry S=V ; 163 warm S=T HOPE ; 165 urgent S=V ; 169 surprised S=T ;
173 urgent S=B ; 175 asking S=L T=B ; 177 bitter S=T INST ; 181 uncertain S=T ; 183 warm S=R T=T ; 189 urgent S=R T=T ; 193 dry S=R T=TEAM""")
ch("23", """1 commanding S=R T=TEAM ; 3 tense asking S=V T=R ; 5 plain S=R ; 7 firm S=B T=R ; 9 asking S=R T=TEAM ; 11 plain S=L T=R ; 13 flat S=R T=TEAM SECR ;
15 commanding S=V T=R ; 17 briefing S=R T=TEAM SECR ; 19 shaken S=B T=R ; 21 flat S=R T=TEAM ; 23 asking S=T T=R ; 25 careful S=R T=TEAM SECR,COST ;
27 sharp S=V T=R ; 29 firm S=R T=V ; 31 asking S=T T=R SURV ; 33 flat S=R T=T SURV ; 35 asking S=B T=R ; 37 briefing S=R T=TEAM ; 39 flat S=V ;
41 briefing S=R T=TEAM ; 43 asking S=L T=R ; 45 flat S=R ; 47 clipped S=X ; 49 asking S=B T=R ; 51 flat S=R ; 53 firm S=V ; 55 tense asking S=B T=R ;
57 evasive commanding S=R SECR ; 61 cold S=R T=J ; 63 afraid S=J T=R ; 65 cold S=R T=J ; 67 defensive S=J T=R ; 69 cold threatening S=R T=J ;
71 afraid asking S=J T=R ; 73 threatening S=R T=J ; 75 dry resigned S=J T=R ; 79 briefing S=J ; 81 asking S=R T=J ; 83 briefing S=J T=R ;
85 asking S=L T=J ; 87 briefing S=J ; 89 asking S=R T=J ; 91 briefing S=J T=R ; 93 flat S=V ; 95 briefing S=J ; 97 asking S=B T=J ; 99 briefing S=J T=B ;
101 firm asking S=B T=J ; 103 flat S=J T=B ; 105 asking S=V T=J ; 107 plain S=J T=V ; 111 flat S=V SECR ; 113 evasive S=R SECR ; 115 asking S=B T=R ;
117 careful S=R T=B COST ; 119 angry S=V T=R SECR ; 121 evasive S=R T=V SECR ; 123 firm S=V T=R ; 125 firm S=R T=V ; 127 angry SECR ; 129 firm S=V T=R ;
131 flat S=R T=V ; 133 flat S=V T=R SECR ; 135 flat S=R T=V ; 137 bitter S=V T=R SECR ; 141 hushed asking S=L T=R ; 143 asking S=R T=L ;
145 firm asking S=L T=R COST ; 147 flat S=R T=L COST ; 149 firm S=B WORTH ; 151 firm S=R T=B ; 153 clipped S=X ; 155 asking S=T T=R ; 157 commanding S=R T=TEAM ;
161 plain S=H T=R ; 163 asking S=R T=H ; 165 flat S=H T=R ; 167 asking S=R T=H COST ; 169 briefing S=H T=R COST ; 171 firm S=R T=H ; 173 asking S=H T=R ;
175 weary S=R T=H ; 179 surprised S=T SURV ; 181 dry SURV ; 183 formal S=H T=TEAM ; 185 flat S=B T=H ; 187 plain S=H T=B ; 189 asking S=B T=H ;
191 plain S=H T=B ; 193 asking S=B T=H ; 195 plain S=H T=B ; 197 dry S=V T=H ; 199 urgent S=X T=H ; 201 shaken S=B ; 203 clipped S=X INST ;
205 commanding S=M ; 207 careful S=X T=M INST ; 209 angry commanding S=M ; 211 firm S=R ORD ; 213 worried S=X ; 215 defiant S=T ; 217 warning S=H T=TEAM ;
219 firm S=B T=H WORTH,ORD ; 221 warning S=H ; 223 defiant S=V T=H ORD ; 225 warning S=H T=TEAM ; 227 defiant S=T T=H ORD,INST ; 229 warning S=H T=R ;
231 firm S=R T=H ; 233 hushed S=H T=R ; 235 firm S=R T=H""")
ch("24", """21 gentle S=A T=A AV ; 25 gentle S=A T=A AV ; 27 afraid S=A AV ; 29 gentle S=A T=A AV ; 39 cold commanding ; 45 reassuring S=Y T=A ; 49 worried S=Y T=A ;
51 asking S=A T=Y ; 53 careful S=Y T=A ; 55 asking S=A T=Y ; 59 firm asking S=A T=Y ; 61 evasive S=Y T=A ; 63 sharp asking S=A T=Y ; 67 shaken S=A ;
69 flat S=Y T=A ; 73 plain S=Y T=A ; 75 flat S=A ; 77 flat S=Y ; 79 shaken S=A ; 85 pleading S=Y T=A ; 87 commanding S=A T=Y COST ; 89 firm S=Y T=A ;
91 warning S=Y T=A COST ; 93 commanding S=A T=Y ; 97 warning S=H T=A COST ; 101 firm S=A T=H ; 103 briefing S=Y T=A ; 105 flat S=H ; 113 urgent ;
115 urgent ; 127 briefing S=Y COST ; 131 angry S=A ; 137 flat S=Y T=H COST ; 143 weak asking S=A ; 145 uncertain S=Y ; 147 asking S=H T=Y ;
149 uncertain S=Y T=H ; 153 firm ; 167 surprised S=B ; 169 hushed S=R""")
ch("25", """1 joking S=A ; 7 awkward joking S=A T=TEAM ; 11 afraid S=L ; 13 dry S=V T=L ; 15 sharp S=L T=V ; 17 teasing S=V T=L ; 21 worried asking S=R T=A ;
23 dry S=A T=R ; 25 dry S=R T=A ; 27 joking S=A SECR ; 31 surprised S=T T=A ; 33 joking S=A T=T ; 35 asking S=T T=A ; 37 joking S=A ; 41 angry S=T T=R SECR ;
43 angry SECR ; 45 angry SECR ; 47 angry SECR ; 49 shaken S=R ; 51 angry S=V T=R SECR ; 53 defensive S=A T=TEAM SECR ; 57 joking pleading S=A ;
59 sharp ; 61 firm S=A T=TEAM SECR ; 65 confessing S=A T=TEAM SECR,WORTH ; 69 confessing S=A T=TEAM WORTH ; 73 earnest S=A T=TEAM ORD,WORTH ;
77 earnest S=A T=TEAM WORTH,HOPE ; 79 bitter S=B T=R SECR ; 81 pleading S=R ; 83 sharp S=L T=R SECR ; 87 urgent S=V ; 89 weak dry S=A COST ;
93 asking ; 97 firm""")
ch("26", """5 quoted S=X ; 9 amused S=K T=A ; 11 dry S=A T=K ; 15 dry S=K T=A ; 19 joking S=A T=K ; 21 flat S=TK ; 23 cold S=K T=A ; 25 dry S=A T=K ;
27 cold S=K T=A ; 31 joking S=A T=K ; 33 flat S=K T=A ; 35 joking S=A T=K ; 37 cold S=K T=A WORTH ; 39 flat S=A T=K WORTH ; 49 cold S=K T=A WORTH ;
51 joking S=A T=K ; 55 defiant S=A T=K ; 81 surprised S=K ; 97 amused S=K T=A ; 103 weak S=A T=K ; 107 weak defiant S=A T=K ; 127 gentle S=F T=A ;
129 weak warm S=A T=F ; 133 worried S=F T=A ; 135 joking S=A T=F ; 137 guilty S=F T=A ; 139 gentle S=A T=F ; 143 careful S=A T=F ; 145 plain S=F T=A ;
147 plain S=A T=F ; 151 asking S=A T=F ; 153 awkward S=F T=A ; 155 fond S=A T=F ; 157 plain S=F T=A ; 161 firm S=F T=A ; 163 worried S=A T=F ;
165 firm S=F T=A WORTH ; 173 asking S=A T=F ; 175 briefing S=F T=A ; 177 plain S=A T=F ; 179 asking S=F T=A ; 181 plain S=A T=F ; 189 resolved S=A ;
193 commanding S=A T=TEAM""")
ch("27", """3 commanding S=TEAM ; 17 cold asking S=K T=A ; 33 urgent S=R ; 37 urgent S=R T=V ; 41 shaken NOKILL ; 47 cold amused S=K T=TEAM ; 51 cold S=K""")
ch("28", """7 urgent S=R T=A ; 11 urgent S=R T=A ; 23 commanding ; 25 commanding ; 31 urgent asking S=R T=A ; 35 urgent ; 37 urgent ; 43 afraid S=V ;
47 afraid S=V ; 51 afraid ; 55 afraid S=R T=L ; 59 weak S=V ; 61 weak ; 65 cold S=K ; 69 cold S=K T=TEAM IMP ; 87 clipped S=M T=H ; 89 clipped S=M T=H ;
93 clipped S=H T=M ; 95 flat S=M T=H ; 97 flat S=M T=H ; 101 flat S=M INST ; 103 bitter S=M INST ; 107 firm S=M T=H INST ; 115 plain S=X T=R ;
117 firm S=R T=X ; 121 worried asking S=R T=X ; 123 plain S=X T=R ; 125 plain S=X T=R ; 131 surprised ; 135 commanding S=M ; 139 commanding ;
143 asking S=A T=R ; 147 uncertain S=R T=A ; 151 urgent S=R T=A ; 157 urgent S=X ; 159 urgent S=X ; 163 urgent""")
ch("29", """9 commanding S=M ; 11 commanding S=M ; 17 urgent S=R T=A ; 25 firm S=A T=R ; 27 surprised S=R T=A ; 29 firm S=R T=A ; 31 commanding S=A T=R ;
35 commanding S=A T=R ; 37 pleading S=R T=A ; 41 urgent S=R ; 45 afraid S=R T=A ; 47 angry pleading S=R T=A ; 81 urgent S=F T=A GRIEF ; 87 afraid S=A T=F ;
89 afraid S=A T=F COST ; 93 pleading S=A T=F ; 95 pleading S=A T=F ; 97 firm S=F T=A ; 99 firm tender S=F T=A ; 109 pleading S=A T=F ; 151 afraid S=A ;
155 urgent ; 161 warm S=F T=A ; 163 tender S=F T=A WORTH ; 165 pleading S=A T=F GRIEF""")
ch("30", """5 gentle S=Y T=A ; 7 flat S=A T=Y ; 9 gentle S=Y T=A ; 11 flat S=A T=Y ; 15 plain S=Y T=A ; 17 asking S=A T=Y ; 19 briefing S=Y T=A ; 23 plain S=Y T=A ;
27 weary S=A ; 31 formal S=H T=A ; 35 asking S=H T=A ; 37 dry bitter S=A T=H GRIEF ; 39 plain S=H ; 41 formal S=H T=A GRIEF ; 43 flat S=A T=H ; 45 flat S=A T=H ;
49 plain S=H T=A ; 51 briefing S=H T=A ; 53 flat S=A T=H ; 55 firm S=A T=H ORD ; 57 plain S=H ; 59 briefing S=H T=A ; 61 dry S=A T=H ; 63 evasive S=A T=H ;
65 asking S=H T=A ; 69 dry evasive S=A T=H ; 71 plain S=H ; 73 flat S=A T=H ; 75 evasive S=A T=H ; 77 dry S=H T=A ; 79 sharp S=A T=H GRIEF ;
83 sharp S=A T=H GRIEF ; 89 plain S=H T=A ; 91 flat S=A T=H COST ; 93 formal S=H T=A WORTH ; 97 dry S=A T=H ; 99 joking S=A T=H AV ; 101 formal S=H T=A ;
103 dry S=A T=H SURV ; 105 formal S=H T=A SURV ; 109 formal S=A T=H ; 111 plain S=H T=A ; 113 asking S=H T=A COST ; 119 commanding S=H ; 121 plain S=X ;
125 formal S=CT ; 131 dry S=V ; 133 teasing S=L T=V ; 135 defensive S=V T=L ; 137 flat S=R ; 139 plain S=T ; 141 dry ; 145 flat S=R T=TEAM GRIEF ;
147 surprised S=T T=R ; 149 weary S=R ; 151 firm S=B INST ; 153 firm S=V IMP ; 155 plain IMP ; 157 asking S=R ; 159 bitter S=R T=TEAM IMP ;
161 firm S=B IMP ; 163 flat S=V IMP ; 165 asking S=T ; 167 worried ; 171 gentle S=L T=R ; 173 sharp S=R T=L ; 175 gentle S=L T=R ; 177 earnest S=L T=R ;
179 flat S=R T=L ; 181 weary S=R T=TEAM GRIEF ; 185 grieving S=R GRIEF ; 189 firm grieving S=R T=TEAM GRIEF ; 191 firm S=A T=R ;
199 formal S=H T=Y ; 201 asking S=H T=Y ; 203 awkward S=Y T=H ; 205 dry S=H T=Y ; 207 awkward S=Y T=H ; 209 plain S=H T=Y ; 213 firm S=H T=Y ;
215 asking S=Y T=H ; 217 flat S=H T=Y SECR ; 219 briefing S=H T=Y ; 221 flat S=Y T=H ; 225 briefing S=H T=Y COST ; 227 flat S=H T=Y ; 231 careful S=Y T=H ;
233 dry S=H T=Y ; 235 plain S=H T=Y ; 237 uncertain S=Y T=H ; 239 asking S=H T=Y ; 241 plain S=Y T=H ; 245 quoted formal S=K IMP ; 247 briefing S=H T=Y IMP ;
249 shaken S=Y ; 251 angry S=Y T=H IMP ; 253 flat S=H T=Y IMP ; 255 bitter IMP ; 259 bitter S=Y T=H INST ; 261 flat S=H T=Y INST ; 263 bitter S=H T=Y INST ;
265 cold S=Y T=H INST ; 267 flat S=H T=Y INST ; 269 bitter S=Y T=H IMP ; 271 asking S=Y T=H ; 273 firm S=H T=Y ; 275 asking S=Y T=H ; 277 firm S=H T=Y ;
281 firm S=H T=Y SURV ; 287 earnest S=A T=TEAM ; 289 earnest S=A T=TEAM ; 291 earnest S=A T=TEAM ; 293 earnest S=A T=TEAM WORTH,ORD ; 295 warm S=L ;
297 firm S=B ; 299 firm ORD ; 301 firm S=V ORD ; 303 firm S=T ORD ; 307 warm S=A T=R ; 311 firm S=R T=TEAM ; 313 firm S=R T=TEAM ; 317 teasing S=L ;
327 bright S=A T=TEAM ; 329 clipped S=R T=A ; 333 commanding earnest S=R T=TEAM GRIEF,ORD ; 337 commanding S=R T=TEAM ORD ; 339 firm S=TEAM T=R ;
341 asking S=R T=A ; 343 plain S=A T=R ; 355 warm S=R T=A ; 357 warm S=A T=R ; 367 formal S=K IMP ; 371 formal S=K IMP ; 373 formal S=K IMP,INST ;
377 formal S=K ; 381 clipped S=X ; 391 plain S=IN T=K ; 395 flat S=K T=IN ; 397 flat S=K T=IN ; 399 dry S=IN T=K ; 401 flat S=K T=IN ; 403 cold S=IN T=K ;
405 bitter S=K ; 407 cold S=IN T=K ; 409 cold S=IN T=K ; 411 asking S=K T=IN ; 413 briefing S=IN T=K ; 415 warning S=IN T=K ; 417 asking S=K T=IN ;
419 flat S=IN T=K ; 423 asking S=K T=IN ; 425 briefing S=IN T=K ; 427 flat ; 429 shaken S=K T=IN ; 431 cold S=IN T=K ; 435 briefing S=IN T=K ;
437 asking S=K T=IN ; 439 briefing S=IN T=K ; 441 firm S=IN T=K ; 445 flat S=K T=IN ; 447 cold S=IN T=K ; 449 commanding S=IN T=K""")
