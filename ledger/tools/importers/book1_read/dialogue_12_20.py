"""Book 1 (v1.2) dialogue labels, chapters 12 to 20: mood, and speaker where the page shows it and the
importer could not tell. A reader's labels (read 2026-12-26), until Joe confirms. Run, then import_dialogue.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import LAB
b2.BOOK = 1


def ch(c, text):
    b2.CH = c
    LAB(text)


ch("12", """3 joking bright S=B ; 7 bright S=B ; 9 earnest S=R T=F ; 11 urgent S=V ; 13 formal S=X ; 17 uncertain S=V ; 19 bright S=T ; 21 plain S=L ;
23 careful S=F ; 25 dry S=T ; 27 careful S=F T=TEAM ; 29 surprised S=B T=F ; 31 uncertain S=F T=TEAM ; 33 dry S=V T=F ORD ; 35 firm S=L T=F ORD ;
37 firm S=F T=TEAM ; 39 firm S=T T=F ORD ; 43 tense asking S=B ; 45 asking S=F T=B ; 47 tense S=B ; 51 defensive S=T ; 53 gentle S=R T=T SECR ;
55 flat S=T T=R ; 57 dry S=R T=T ; 59 dry S=B T=T ; 61 teasing S=V T=T ; 63 dry S=L T=T ; 67 gentle S=L T=T ; 69 dry bitter S=T ;
71 defensive S=T ; 73 firm S=F T=T SECR ; 75 bitter S=T ; 77 careful S=R T=T ; 79 shaken uncertain S=T ; 83 plain S=V SECR ; 87 plain S=L SECR ;
89 awkward S=B ; 91 teasing S=TEAM T=B ; 93 awkward S=B ; 95 warm S=R T=T ; 97 dry S=F ; 101 confessing S=T SECR,HOPE ; 103 careful S=F T=T ;
105 earnest S=T T=F HOPE ; 107 warm S=L T=T HOPE ; 109 worried S=B ; 111 firm S=R T=B HOPE ; 113 careful S=F T=T ; 115 earnest S=T T=F ;
119 careful asking S=R T=F ; 123 grieving S=F GRIEF ; 125 gentle S=B T=F ; 129 bitter grieving S=F GRIEF,WORTH ; 143 dry S=FA T=A SURV ;
145 surprised S=A ; 149 urgent S=A ; 157 sharp S=R T=F ; 161 cold S=R T=F WORTH ; 163 defensive S=F T=R ; 165 angry S=R T=F ; 167 pleading S=F T=R ;
169 bitter S=T T=F WORTH ; 171 defensive S=F T=T ; 173 sharp S=L T=F ; 175 pleading S=F GRIEF ; 177 firm S=B T=F ; 181 shaken S=F GRIEF ;
185 gentle firm S=R T=F GRIEF,WORTH""")
ch("13", """1 quoted S=X ; 11 formal S=H T=A ; 15 formal S=H T=A ; 17 shaken S=A T=H SURV ; 19 flat S=H T=A ; 21 flat S=A T=H SURV ; 23 flat S=H T=A ;
25 flat S=A T=H SURV ; 27 plain S=H T=A ; 29 worried asking S=A T=H ; 31 flat S=H T=A ; 33 quoted S=X ; 35 plain S=H T=A ; 37 quoted S=X SURV ;
39 dry S=M T=A ; 43 asking S=H T=A ; 45 dry S=A T=H ; 47 formal S=H T=A ; 49 dry S=A T=H ; 53 briefing S=H T=A ; 55 dry S=A T=H ; 57 dry S=H T=A ;
59 flat S=A T=H ; 61 plain S=H T=A ; 65 asking S=A ; 67 briefing S=H T=A ; 69 flat S=A SURV ; 71 dry S=M ; 73 cold S=H T=A SURV ;
77 commanding S=H T=FA ; 81 surprised S=A ; 83 dry S=M T=A ; 85 briefing S=H T=A ; 89 commanding S=H T=FA ; 91 briefing S=FA ; 93 flat S=M T=A ;
99 plain S=H ; 101 shaken S=A ; 103 commanding S=H T=FA ; 105 briefing S=FA ; 111 asking S=A T=H ; 113 uncertain S=H T=A ; 115 shaken S=A ;
117 shaken S=A ; 119 dry S=H T=A ; 121 shaken S=A ; 123 briefing S=H T=A ; 125 asking S=A T=H ; 127 briefing S=H T=A ; 131 plain S=M T=A NOKILL ;
135 dry S=A T=M NOKILL ; 139 briefing S=H T=A ; 143 asking S=A ; 145 commanding S=H T=FA ; 147 briefing S=FA ; 149 surprised S=A ; 151 plain S=M T=A ;
153 briefing S=H T=A SURV ; 155 bitter S=A T=H SURV ; 157 flat S=H T=A ; 161 dry S=H T=A ; 165 plain S=M T=A ; 167 earnest S=A COST ;
169 dry S=H ; 171 plain S=A ; 173 briefing S=H ; 175 briefing S=FA ; 177 surprised S=A ; 179 dry S=M T=A ; 181 dry S=M T=A ; 183 hushed S=A ;
185 briefing S=H T=A SURV ; 189 defensive S=A T=H WORTH ; 191 plain S=H T=A ; 193 asking S=A ; 195 commanding S=H T=FA ; 197 briefing S=FA ;
199 surprised S=A ; 201 briefing S=H T=A ; 205 flat bitter S=A T=H SURV ; 207 plain S=H T=A ; 209 flat S=A T=H ; 211 cold S=H T=A SURV ;
215 asking S=M T=A ; 217 plain S=A T=M ; 219 briefing S=H ; 221 insistent S=A NOKILL ; 225 gentle S=M T=A ; 227 earnest S=A WORTH ;
231 briefing S=H T=A ; 233 dry bitter S=A T=H SURV ; 235 plain S=H T=A ; 237 flat S=A T=H ; 239 firm S=H T=A WORTH ; 241 tense asking S=A T=H WORTH ;
243 plain S=H T=A ; 247 briefing S=H T=A""")
ch("14a", """1 asking S=A T=H ; 5 plain S=H T=A ; 7 flat S=A T=H ; 9 dry S=H T=A ; 13 flat asking S=A T=H ; 15 dry S=H T=A ; 19 dry S=A ; 21 dry S=M T=A ;
25 afraid S=A ; 27 dry S=H T=A ; 33 quoted S=X ; 37 clipped S=M ; 43 formal S=H T=A ; 45 dry S=A T=H ; 47 dry S=H T=A ; 51 plain S=M T=A ;
53 briefing S=H T=A ; 55 asking S=A T=H ; 57 plain S=H T=A ; 73 surprised S=A ; 77 commanding S=H T=FA ; 79 briefing S=FA ; 81 flat S=H ;
87 exasperated S=A ; 95 weak S=A ; 103 worried S=A T=F ; 107 afraid S=A T=F ; 113 exasperated S=A ; 117 pleading afraid S=A GRIEF""")
ch("14b", """3 hushed S=A ; 7 joking S=A ; 15 angry S=A ; 21 surprised S=A ; 25 shaken S=A ; 47 bright S=A ; 63 quoted S=X ; 69 joking S=A ;
83 surprised S=A ; 87 relieved S=A ; 91 dry S=A COST ; 97 plain S=M ; 99 asking S=A ; 101 commanding S=H T=FA ; 103 briefing S=FA ;
105 firm S=H T=A WORTH ; 111 briefing S=H T=A ; 115 flat S=M INST ; 117 plain S=H T=A ; 119 briefing S=H NOKILL ; 121 commanding S=M T=FA ;
123 briefing S=FA COST ; 127 shaken S=A COST ; 131 earnest S=A WORTH ; 133 gentle S=M T=A ; 135 flat S=H T=A COST ; 139 hushed S=M COST ;
141 flat S=H ; 147 shaken S=A COST ; 149 asking S=H T=A ; 151 shaken S=A COST ; 153 gentle S=M T=A ; 155 flat S=A COST ; 157 commanding S=H T=FA ;
159 briefing S=FA COST ; 161 flat S=A COST ; 169 flat S=H T=A AV ; 171 defensive S=A T=H AV ; 173 firm S=H T=A AV ; 177 careful asking S=A T=H ;
179 careful S=H T=A ; 181 shaken S=A GRIEF ; 183 plain S=M T=A ; 185 briefing S=H T=A ; 187 flat S=A ; 189 flat S=H ; 191 briefing S=H T=A ;
193 dry bitter S=A ; 197 plain S=H T=A COST ; 201 briefing S=H T=A COST ; 203 flat S=A COST ; 205 reassuring S=M T=A ; 207 firm S=H T=A ;
209 bitter S=A SURV ; 211 sharp S=H T=A ; 215 asking S=A T=H ; 217 firm S=H T=A COST ; 219 dry S=A ; 221 firm S=H T=A AV ; 223 asking S=A T=H ;
225 briefing S=H T=A ; 227 flat S=A T=H SURV ; 229 firm S=H T=A ; 231 firm S=M T=A ; 233 asking S=A ; 235 plain S=H T=A COST ; 239 resolved S=A ;
243 firm S=A""")
ch("15", """1 asking S=H T=A ; 5 earnest S=A T=H INST ; 7 formal S=H T=A ; 9 earnest S=A T=H HOPE,ORD ; 11 plain S=H T=A ; 13 earnest S=A T=H SECR,HOPE ;
15 dry S=H T=A SECR ; 17 firm S=A T=H ; 19 flat asking S=H T=A ; 21 firm S=A T=H HOPE ; 25 formal S=H T=A ; 27 uncertain S=A T=H ; 29 briefing S=H T=A ;
31 dry S=M ; 33 bitter S=A COST ; 37 plain S=H T=A ; 41 asking S=A T=H SURV ; 43 briefing S=H T=A SURV ; 45 asking S=A T=H ; 47 briefing S=H T=A ;
55 bright S=Y ; 57 awkward S=Y T=H ; 59 formal S=H T=Y ; 63 awkward bright S=Y T=A ; 65 dry S=A T=Y ; 67 awkward bright S=Y T=A ; 69 briefing S=H T=A ;
71 joking S=Y T=A ; 73 dry S=A T=Y ; 75 awkward bright S=Y ; 77 briefing S=H T=A ; 79 bright S=Y ; 81 commanding S=H T=Y ; 83 awkward S=Y T=H ;
85 plain S=Y T=A ; 91 bright S=Y T=A ; 93 asking S=A T=Y ; 95 bright S=Y T=A ; 97 dry S=A T=Y ; 99 reassuring S=Y T=A ; 103 gentle asking S=Y T=A ;
105 dry S=A T=Y ; 107 awkward S=Y T=A ; 109 flat S=A T=Y ; 111 uncertain S=Y ; 113 tense asking S=A T=Y ; 115 careful S=Y T=A COST ; 117 careful S=Y T=A COST ;
121 shaken asking S=A T=Y COST ; 123 careful S=Y T=A COST ; 125 flat S=A T=Y COST ; 127 careful S=Y T=A COST ; 129 asking S=A T=Y ; 131 uncertain S=Y T=A ;
135 earnest S=Y T=A ; 137 asking S=A T=Y ; 139 earnest S=Y T=A COST ; 147 briefing S=Y T=A ; 149 asking S=A T=Y ; 151 teaching S=Y T=A COST ;
153 asking S=A T=Y ; 155 uncertain S=Y T=A ; 159 bright S=Y T=A ; 163 dry S=A T=Y ; 165 bright S=Y T=A ; 167 surprised S=A T=Y ; 169 firm S=Y T=A ;
173 briefing S=Y T=A ; 175 asking S=A T=Y ; 177 plain S=Y T=A ; 181 briefing S=Y T=A ; 183 surprised S=A ; 185 bright S=Y T=A ; 191 teasing S=A T=Y ;
193 awkward S=Y T=A ; 195 teasing S=A T=Y ; 197 surprised S=Y T=A ; 199 dry S=A T=Y ; 203 dry S=A T=Y ; 205 teasing S=Y T=A ; 209 joking S=Y T=A ;
213 plain S=Y T=A ; 217 plain S=AR T=A ; 221 bright S=AR T=A ; 223 dry S=A T=AR ; 225 bright S=AR T=A ; 227 asking S=A T=AR ; 229 bright S=AR T=A ;
231 plain S=AR T=A ; 233 bright S=Y T=A ; 235 dry S=A T=Y ; 237 reassuring S=Y T=A ; 239 asking S=Y T=A ; 241 dry S=A T=Y ; 243 firm S=Y T=A ;
245 dry asking S=A T=Y ; 247 dry S=Y T=A ; 249 briefing S=Y T=A ; 251 asking S=A T=Y ; 253 awkward S=Y T=A ; 255 plain S=A T=Y ; 257 awkward S=Y T=A ;
259 firm S=A T=Y ; 261 dry S=A ; 263 warm S=Y T=A ; 265 asking S=A T=Y ; 267 plain S=Y T=A COST ; 271 teaching S=Y T=A ; 275 teaching S=Y T=A ;
279 bright S=Y T=A ; 281 earnest S=A T=Y ; 283 bright S=Y T=A COST ; 285 hopeful S=A T=Y ; 287 warm S=Y T=A ; 289 dry S=A T=Y ; 291 gentle S=Y T=A ;
293 asking S=A T=Y ; 295 plain S=Y T=A ; 297 joking defensive S=A T=Y ; 299 dry S=Y T=A ; 301 dry S=A T=Y ; 305 plain S=Y T=A ; 307 asking S=A T=Y ;
311 plain S=Y T=A ; 313 hushed S=A ; 315 awkward S=Y T=A ; 317 firm S=A T=Y WORTH ; 319 asking S=Y T=A ; 321 plain S=A T=Y ; 325 plain S=Y T=A ;
327 weary S=A T=Y ; 329 warm awkward S=Y T=A ; 331 defensive S=A T=Y ; 333 gentle S=Y T=A SURV""")
ch("16", """1 quoted S=X ; 7 quoted S=X ; 9 quoted S=X INST ; 15 quoted S=X ; 25 asking ; 31 surprised ; 33 bright S=Y T=A ; 35 dry S=A T=Y ;
37 asking S=Y T=A ; 39 dry S=A T=Y ; 51 quoted S=Y ; 61 plain S=Y ; 63 quoted S=Y ; 81 quoted S=Y ; 91 worried S=Y T=A COST ; 93 evasive S=A T=Y COST ;
95 firm S=Y T=A ; 97 briefing S=Y T=A COST ; 101 asking S=A T=Y COST ; 103 flat S=Y T=A COST ; 105 briefing S=Y T=A COST ; 109 flat S=Y T=A COST ;
113 asking S=A T=Y ; 115 weary S=Y T=A COST ; 117 firm S=A T=Y WORTH ; 119 resigned S=Y T=A ; 121 asking S=A T=Y ; 123 flat S=Y T=A ;
129 quoted S=Y ; 145 quoted S=Y ; 147 quoted S=Y COST ; 153 quoted S=T HOPE ; 155 earnest S=T HOPE""")
ch("17", """5 commanding S=K T=RD ; 7 briefing S=RD T=K ; 13 dry S=K T=WH ; 15 clipped S=WH T=K ; 17 commanding S=K T=WH ; 19 briefing S=WH T=K SURV ;
21 briefing S=WH T=K SURV ; 23 asking S=K T=WH ; 25 plain S=WH T=K ; 27 sharp S=K T=WH ; 29 plain S=WH T=K ; 31 briefing S=WH T=K ; 33 commanding S=K T=WH ;
35 briefing S=WH T=K ; 37 firm S=K T=WH ; 39 plain S=WH T=K ; 43 cold S=K T=WH ; 45 dry S=WH T=K ; 47 asking S=K T=WH ; 49 dry S=WH T=K ;
51 briefing S=WH T=K ; 53 flat S=K T=WH ; 55 dry S=WH T=K ; 59 briefing S=WH T=K ; 61 bitter S=WH T=K ; 63 cold S=K T=WH SURV ; 65 asking S=WH T=K ;
67 angry S=WH T=K INST ; 69 dry S=K T=WH ; 71 defensive S=WH T=K INST ; 75 plain S=K T=WH ; 77 plain S=WH T=K ; 79 briefing S=WH T=K ; 83 plain S=K ;
85 plain S=WH T=K ; 89 plain S=K T=RD ; 91 briefing S=RD T=K ; 93 plain S=K ; 95 plain S=K ; 97 asking S=K T=RD ; 99 briefing S=RD T=K INST ;
105 cold S=K ; 107 careful S=RD T=K ; 111 commanding S=K T=RD ; 113 asking S=RD T=K ; 115 commanding S=K T=RD IMP ; 117 careful S=RD T=K ;
119 cold S=K T=RD IMP ; 121 cold S=K T=RD ; 123 plain S=RD T=K ; 125 plain S=K ; 127 dry S=K INST ; 133 plain S=WH T=K ; 135 cold S=K T=WH ;
137 plain S=WH T=K ; 139 cold S=K T=WH FEAR ; 141 plain S=WH T=K ; 143 firm S=K T=WH ; 145 commanding S=K T=WH ; 147 plain S=WH T=K ;
149 plain S=K T=WH ; 151 careful S=WH T=K ; 153 asking S=K T=WH ; 155 uncertain S=WH T=K ; 157 uncertain S=WH T=K ; 159 uncertain S=WH T=K ;
161 plain S=K T=WH ; 165 firm S=K T=WH ; 167 asking S=WH T=K ; 169 commanding S=K ; 175 commanding S=K T=J ; 177 afraid S=J T=K ; 179 asking S=K T=J ;
181 plain S=J T=K ; 183 commanding S=K T=J ; 185 briefing S=J T=K ; 187 plain S=K ; 189 afraid S=J T=K ; 193 asking S=K T=J ; 195 afraid uncertain S=J T=K ;
197 plain S=K ; 199 afraid S=J T=K ; 201 commanding S=K T=J ; 203 surprised S=J T=K ; 205 commanding S=K T=J ; 207 cold S=K T=J ; 209 pleading S=J T=K ;
211 cold S=K T=J ; 213 afraid asking S=J T=K ; 215 cold S=K T=J ; 217 pleading S=J T=K ; 219 threatening S=K T=J ; 221 threatening S=K T=J ;
223 asking S=WH T=K ; 225 plain S=K T=WH ; 227 asking S=WH T=K ; 229 cold S=K T=WH ; 231 uncertain S=WH T=K ; 233 cold S=K T=WH IMP ;
235 dry S=WH T=K ; 237 cold S=K T=WH IMP ; 239 asking S=WH T=K ; 241 plain S=K T=WH ; 243 asking S=WH T=K ; 245 cold S=K T=WH ;
251 formal S=IN T=K ; 253 plain S=K T=IN ; 255 formal S=IN T=K ; 257 plain S=K T=IN ; 259 formal S=IN T=K ; 261 plain S=K T=IN ; 263 cold S=IN T=K ;
265 formal S=IN T=K ; 269 plain S=K T=IN ; 271 formal S=IN T=K ; 273 asking S=K T=IN ; 275 cold S=IN T=K ; 277 quoted S=X ; 279 asking S=K T=IN ;
281 cold S=IN T=K ; 285 asking S=K T=IN ; 287 formal S=IN T=K ; 291 plain S=K T=IN ; 293 formal S=IN T=K ; 295 formal S=IN T=K ; 297 asking S=K T=IN ;
299 cold S=IN T=K ; 301 cold S=IN T=K ; 303 careful S=K T=IN ; 305 cold S=IN T=K ; 307 plain S=K T=IN ; 309 formal S=IN T=K""")
ch("18", """3 briefing ; 5 asking S=R ; 7 briefing S=B T=R ; 9 briefing S=L ; 11 plain S=V ; 13 dry S=T ; 17 worried S=T ; 19 asking S=V T=T ; 21 worried S=B ;
23 worried S=L ; 25 sharp S=V T=T ; 27 defensive S=T ; 29 plain S=L ; 31 guilty S=T ; 33 dry S=R ; 35 dry S=T ; 41 commanding S=R T=TEAM ;
45 warm S=R T=TEAM ; 47 firm S=TEAM T=R ; 49 clipped S=V ; 51 clipped S=V ; 55 worried S=T ; 59 commanding S=R T=TEAM ; 61 flat S=B ;
65 commanding S=X INST ; 67 hushed S=L ; 69 commanding S=R T=TEAM ; 75 uncertain S=T ; 77 clipped S=V ; 79 shaken S=V ; 81 afraid S=L ;
85 firm S=R T=L WORTH ; 87 commanding S=R T=TEAM WORTH ; 91 urgent S=B ; 95 warning S=R T=TEAM ; 97 urgent S=V ; 101 afraid S=T T=V ;
107 commanding S=R T=TK ; 113 commanding S=R T=TEAM ; 115 pleading S=T T=R ; 117 commanding S=R T=T ; 121 urgent S=R T=TEAM ; 125 worried S=R ;
131 flat S=TK T=R ; 135 threatening S=TK T=R ; 137 tense asking S=R T=TK ; 139 flat S=TK T=R ; 145 threatening S=TK T=R IMP ; 149 plain S=R T=TK ;
151 dry S=TK T=R ; 155 asking S=R T=TK ; 157 cold S=TK T=R ; 159 threatening S=TK T=R ; 165 dry S=TK T=R""")
ch("19", """11 surprised S=R T=A ; 13 firm S=A T=R ; 19 weak warning S=A T=R ; 31 weak apologetic S=A T=R ; 35 weak S=A T=R ; 37 weak briefing S=A T=R ;
39 plain S=R T=A ; 41 plain S=A T=R ; 43 weak S=A ; 55 urgent S=R T=A ; 57 weak S=A T=R WORTH ; 69 hushed S=R T=A SECR ; 71 shaken S=R T=A SECR ;
73 weak S=A T=R SECR,HOPE ; 75 shaken S=R T=A COST ; 77 weak S=A T=R WORTH ; 79 worried S=R T=A ; 81 asking S=R T=A ; 83 weak S=A T=R ;
85 weak confessing S=A T=R WORTH ; 91 afraid S=R T=A ; 93 pleading S=R T=A ; 97 plain S=Y T=R ; 99 sharp asking S=R T=Y ; 101 plain S=Y T=R ;
103 sharp S=R T=Y WORTH ; 105 flat S=Y T=R ; 107 urgent S=Y T=R ; 109 sharp S=R T=Y ; 111 urgent S=Y T=R ; 115 firm S=R T=Y ; 117 plain S=Y T=R ;
121 commanding S=R ; 123 flat S=H T=R ; 125 asking S=R T=H ; 127 formal S=H T=R ; 131 formal S=H T=R ; 133 quoted S=X COST ; 135 quoted S=X COST ;
137 quoted S=X COST ; 139 quoted S=X COST ; 141 flat S=R COST ; 143 briefing S=H T=R COST ; 145 shaken S=R ; 147 flat S=H T=R ; 149 asking S=R T=H ;
151 dry S=H T=R ; 153 flat S=R T=H ; 155 plain S=H T=R ; 157 commanding S=H T=R ; 163 firm S=H T=R ; 165 bitter S=R T=H WORTH ;
167 briefing S=H T=R SECR ; 169 asking S=R T=H ; 171 plain S=H T=R ; 173 asking S=H T=R ; 175 careful S=R T=H ; 177 plain S=H T=R ;
179 flat S=R T=H SURV ; 181 plain S=H T=R SURV ; 183 bitter S=R T=H WORTH ; 185 plain S=H T=R ; 189 plain S=H T=R ; 191 asking S=R T=H ;
193 briefing S=H T=R SECR ; 195 bitter S=R T=H SECR ; 197 dry S=H T=R ; 199 firm S=R T=H ; 201 plain S=H T=R""")
ch("20", """1 quoted S=X ; 5 bright S=Y T=R ; 9 awkward S=Y T=R ; 13 awkward S=Y T=R ; 15 plain S=R T=Y ; 17 plain S=Y T=R ; 23 awkward S=Y T=R ; 25 firm S=R T=Y ;
29 plain S=R ; 31 careful S=Y T=R COST ; 35 firm S=R T=Y ; 37 bright S=Y T=R ; 41 plain S=R T=Y ; 43 warm S=Y T=R ; 45 bitter S=R T=Y INST ; 47 plain S=Y T=R ;
51 briefing S=R T=Y ; 53 bright S=Y T=R ; 55 surprised S=R T=Y ; 57 dry S=Y T=R INST ; 59 careful S=R T=Y COST ; 61 plain S=Y T=R ; 63 commanding S=R T=Y ;
65 plain S=Y T=R SURV ; 67 flat S=R T=Y SURV ; 69 plain S=Y T=R ; 71 bitter S=R T=Y WORTH ; 73 warm S=Y T=R WORTH ; 75 resolved S=R T=Y ; 81 plain S=R T=Y ;
83 asking S=Y T=R ; 85 flat S=R T=Y ; 87 asking S=Y T=R ; 89 flat S=R T=Y ; 91 firm S=R T=Y ; 93 asking S=Y T=R ; 95 briefing S=R T=Y ; 97 dry S=Y T=R ;
99 weary S=R T=Y ; 101 uncertain S=Y T=R ; 103 teaching S=R T=Y INST ; 105 surprised S=Y T=R ; 107 dry teaching S=R T=Y INST ; 109 plain S=Y T=R ;
111 firm asking S=R T=Y ; 113 briefing S=Y T=R ; 115 asking S=R T=Y ; 117 flat S=Y T=R ; 119 firm S=R T=Y WORTH ; 121 warm S=Y T=R ; 125 plain S=Y T=R ;
127 quoted S=X ; 129 plain S=Y ; 133 hushed S=Y T=R ; 135 surprised S=R T=Y ; 137 briefing S=Y T=R ; 139 asking S=R T=Y ; 141 briefing S=Y T=R ;
143 flat S=R T=Y ; 145 careful S=Y T=R ; 147 hushed S=R T=Y ; 149 uncertain S=Y T=R ; 151 asking S=R T=Y WORTH ; 153 uncertain S=Y T=R ; 155 flat S=R T=Y ;
157 flat S=Y T=R ; 159 asking S=R T=Y ; 161 plain S=Y T=R WORTH ; 163 flat S=R T=Y ; 165 asking S=Y T=R ; 167 flat S=R T=Y ORD ; 169 surprised S=Y ;
171 asking S=R T=Y ; 173 uncertain S=Y T=R ; 177 plain S=Y T=R ; 189 gentle S=R T=A ; 191 weak S=A T=R ; 195 weak S=A T=R ; 197 dry gentle S=R T=A ;
199 dry weak S=A T=R ; 201 plain S=R T=A COST ; 205 flat S=A T=R WORTH ; 207 surprised S=R T=A ; 209 flat S=A T=R WORTH ; 211 firm S=R T=A WORTH ;
213 flat S=A T=R ; 215 firm S=R T=A WORTH ; 217 flat S=A T=R WORTH ; 219 firm S=R T=A ; 223 hushed S=A T=R WORTH ; 227 confessing S=A T=R WORTH,AV ;
229 gentle asking S=R T=A ; 231 evasive S=A T=R ; 233 earnest S=R T=A WORTH ; 235 bitter S=A T=R SECR,WORTH ; 237 firm S=R T=A WORTH ;
239 flat S=A T=R WORTH ; 243 confessing S=R T=A WORTH,INST ; 245 asking S=A T=R ; 247 earnest S=R T=A WORTH ; 251 asking S=A T=R ; 253 hopeful S=R T=A HOPE ;
255 dry S=A T=R ; 257 plain S=R T=A ; 259 asking S=A T=R ; 261 firm S=R T=A WORTH ; 263 asking S=A T=R ; 265 tender firm S=R T=A WORTH ;
269 hushed S=A T=R WORTH ; 271 warm S=R T=A WORTH ; 273 asking S=A T=R ; 275 plain S=R T=A ; 277 flat S=A T=R ; 279 flat S=R T=A ; 283 hushed grateful S=A T=R ;
285 gentle S=R T=A ; 289 asking S=A T=R ; 293 pleading S=A T=R SECR""")
