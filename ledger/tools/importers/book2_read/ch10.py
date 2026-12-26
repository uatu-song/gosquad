"""Book 2 draft, chapter 10 "Language Shapes Thought". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "10"

define("THREADS", "code", "THR-LEAH-BUT-AND-LESSON", "Leah, 'but' and 'and': the white moderate pattern")
define("THREADS", "code", "THR-PROTESTING-KAIN-IN-CALEDONIA", "organizing against Kain's Caledonia campaign stop")
define("ITEMS", "code", "ITM-PROTEST-PLANNING-DOCUMENTS", "Victor's protest planning documents")
define("ITEMS", "code", "ITM-KAIN-FUSION-FLYER", "Kain's campaign flyer for the fusion announcement")

POV("Leah (close third), with a narrator's look ahead at the end", "past", "The penthouse felt almost normal in the afternoon light.", "")
WHEN("Month 2. Kain in Caledonia.", "Month 2, an afternoon")
WHEN("Month 5. Month 6. Month 7. Leta needing public support, harassment intensifying, Leah uncomfortable and choosing silence.", "looks ahead to Months 5 to 7")
LC("LOC-PENTHOUSE", "event", "Coffee brewing. Ruth in the corner reviewing patrol schedules. Tess and Leta on the couch", "Draft: the team, with Leta, works out of the penthouse in the afternoon.")

T("THR-LEAH-BUT-AND-LESSON", "opens", "\"I used 'but' three times.\"", "Victor has her repeat herself and hear the hierarchy in 'but'.")
T("THR-LEAH-BUT-AND-LESSON", "advances", "\"I want to support her AND I'm uncomfortable being public about trans issues.\"", "She applies it to Leta.")
T("THR-LEAH-BUT-AND-LESSON", "advances", "She'd fail to apply it anyway.", "Narrator: she will choose safety over solidarity later.")
T("THR-PROTESTING-KAIN-IN-CALEDONIA", "opens", "Leah sat across from him, studying the protest planning documents for Kain's upcoming campaign stop.", "Sit-ins, die-ins, traffic blocking, banner drops.")
T("THR-KAIN-FUSION-PROJECT", "advances", "\"Fusion is real. Kain's promise isn't.\"", "Victor on real science used to sell an impossible promise; construction is already doing damage.")
T("THR-LETA-TARGETED", "advances", "Month 2, early signs of coordinated targeting.", "Leah knows about the harassment.")
T("THR-LEAH-AND-VICTOR", "advances", "Both of them laughing at the recognition.", "Teacher and student, at ease.")

K("SEC-LETA-IS-BEING-HARASSED", "L", "knows", "\"Leta. The harassment she's facing.\"", "Leah raises it.")
K("SEC-TESS-IS-GLOOM-GIRL", "LT", "knows", "Leta on the couch, laughing at something Tess showed her on her phone.", "Leta is in the penthouse with the team in this chapter.")

I("ITM-PROTEST-PLANNING-DOCUMENTS", "introduced", "tactics lists, logistics plans, volunteer coordination sheets", "Victor", "")
I("ITM-KAIN-FUSION-FLYER", "introduced", "He picked up a campaign flyer from the materials.", "Victor", "American Energy Independence Act; artificial sun prototype.")

CS("L", "Leah sat across from him, studying the protest planning documents", "Objects to traffic blocking, hears her own 'but', tries 'and' on Leta and on the tactics, commits to noticing.", "sees her discomfort as her own work", "penthouse")
CS("V", "Victor at the main table, organizing materials spread out in front of him", "Plans the protest; teaches Leah the both/and lesson.", "", "penthouse")
CS("LT", "Leta on the couch, laughing at something Tess showed her on her phone.", "At the penthouse with Tess.", "", "penthouse")
CS("R", "Ruth in the corner reviewing patrol schedules.", "Reviewing patrol schedules.", "", "penthouse")
RL("V", "L", "\"Everyone starts here,\" Victor said. \"I did too. This is about learning, not judging.", "He teaches without judging; she trusts him with her discomfort.")
RL("L", "LT", "\"I want to support her AND I'm uncomfortable being public about trans issues.\"", "Wants to support Leta and is uncomfortable doing it in public.")
CF("L", "other", "She'd read Letter from Birmingham Jail.", "Has read Letter from Birmingham Jail.")
CF("V", "occupation", "\"Organizers train this specifically because it shapes thinking.", "Organizer; has trained both/and speech for years.")
CF("K", "other", "\"Kain opposed traditional solar for years. Called solar panels 'liberal energy.' Wind turbines 'eyesores.'", "Opposed solar and wind before backing fusion.")
KS("L", "believes", "\"So feeling uncomfortable doesn't excuse inaction.\"", "Discomfort does not excuse inaction (stated; narrator says she will fail it).")
AR("L", "Seed planted now. Painful growth ahead.", "Month 2: learns the lesson. Months 5 to 7: stays silent as Leta is targeted. Remembers 'too late. After.'")

H("BOTH", "stated", "\"And 'and' thinking is complex. Both/and. Holding tension.\"", "The lesson in a line.")
H("BOTH", "stated", "\"Fusion is real. Kain's promise isn't.\"", "Support the research and oppose the approach.")
H("BOTH", "dramatized", "Victor smiled. \"It is, and that's the work.\"", "He does it; she catches it.")
H("ORD", "stated", "Discomfort isn't excuse for silence.", "Acting while uncomfortable.")
H("AV", "stated", "Safety over solidarity. Her comfort over Leta's need.", "The comfortable choice, ahead.")

FC("b2d-ch10-month", "When chapter 10 happens", "Month 2", "Month 2. Kain in Caledonia.")
FC("b2d-leah-but-count", "Times Leah says 'but'", "three in thirty seconds", "\"I used 'but' three times.\"")
FC("b2d-fusion-timeline-ch10", "Fusion timeline per Victor", "three years minimum; Kain says ten months", "ten-month timeline when scientists say three years minimum")

PR("b2d-leah-will-stay-silent", "Leah will choose silence in Months 5 to 7", "Month 5. Month 6. Month 7. Leta needing public support, harassment intensifying, Leah uncomfortable and choosing silence.")
PR("b2d-lesson-will-haunt-leah", "The lesson will haunt her, too late", "She'd remember this conversation. Too late. After.")
PR("b2d-kain-caledonia-stop", "Kain's Caledonia rally and the protest plan", "studying the protest planning documents for Kain's upcoming campaign stop")
PR("b2d-reactor-construction-damage", "Reactor construction is poisoning the region", "Habitat destruction, groundwater contamination, waste dumping.")

LAB("""13 reading S=L; 17 careful S=L T=V; 19 warm S=V T=L; 21 careful S=L T=V BOTH; 23 asking S=V T=L; 25 earnest S=L T=V; 29 earnest S=L T=V; 31 warm S=V T=L; 35 uncertain S=L T=V;
37 firm S=V T=L; 39 asking S=L T=V; 41 firm S=V T=L BOTH; 45 teaching S=V T=L; 47 plain S=L T=V; 49 teaching S=V T=L BOTH; 51 asking S=L T=V BOTH; 53 firm S=V T=L BOTH;
55 uncertain S=L T=V; 57 teaching S=V T=L; 59 plain S=L T=V; 61 teaching S=V T=L; 63 plain S=L T=V; 65 firm S=V T=L; 67 dry S=L T=V BOTH; 69 amused S=V T=L BOTH; 71 plain S=L T=V BOTH;
73 warm S=V T=L; 75 uncertain S=L T=V; 77 asking S=V T=L; 79 asking S=L T=V; 81 plain S=V T=L; 85 careful S=L T=V BOTH; 87 asking S=V T=L; 91 hushed S=L T=V BOTH;
93 warm S=V T=L BOTH; 99 teaching S=V T=L BOTH; 101 asking S=L T=V; 103 teaching S=V T=L BOTH; 105 defensive S=L T=V; 107 teaching S=V T=L BOTH; 109 hushed S=L T=V;
111 teaching S=V T=L BOTH; 115 firm S=V T=L BOTH; 117 asking S=L T=V; 119 teaching S=V T=L BOTH; 121 uncertain S=L T=V BOTH; 123 asking S=V T=L; 125 uncertain S=L T=V BOTH;
127 warm S=V T=L; 129 teaching S=V T=L BOTH; 131 teaching S=V T=L BOTH; 133 plain S=L T=V; 135 teaching S=V T=L BOTH; 139 teaching S=V T=L BOTH; 141 plain S=L T=V BOTH;
143 teaching S=V T=L BOTH; 145 hushed S=L T=V BOTH; 147 gentle S=V T=L BOTH; 151 gentle S=V T=L; 153 asking S=L T=V; 155 teaching S=V T=L BOTH; 157 dry S=L T=V; 159 amused S=V T=L BOTH;
167 uncertain S=L T=V BOTH; 169 warm S=V T=L; 171 uncertain S=L T=V BOTH; 173 warm S=V T=L BOTH; 175 plain S=L T=V BOTH; 177 teaching S=V T=L ORD; 179 plain S=L T=V ORD;
181 firm S=V T=L ORD,BOTH; 183 weary S=L T=V; 185 firm S=V T=L ORD; 187 asking S=L T=V; 189 teaching S=V T=L BOTH; 193 hushed S=L T=V BOTH; 195 teaching S=V T=L BOTH;
203 careful S=L T=V BOTH; 205 asking S=V T=L; 207 uncertain S=L T=V BOTH; 209 teaching S=V T=L BOTH; 211 plain S=L T=V BOTH; 213 teaching S=V T=L BOTH; 217 dry S=L T=V;
219 warm S=V T=L BOTH; 221 asking S=L T=V; 223 teaching S=V T=L BOTH; 225 plain S=L T=V; 227 teaching S=V T=L; 235 firm S=L T=V BOTH; 237 warm S=V T=L; 239 dry S=L T=V;
241 warm S=V T=L; 243 dry S=L T=V; 245 amused S=V T=L BOTH""")
sys.exit(1 if done() else 0)
