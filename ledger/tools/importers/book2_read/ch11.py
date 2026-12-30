"""Book 2 draft, chapter 11 "Coordinated". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "11"

define("THREADS", "code", "THR-FOUR-SITE-NIGHT", "the coordinated four-site provocateur night")
define("THREADS", "code", "THR-RUTH-COMMAND-AND-TRIAGE", "Ruth in command: triage and its weight")
define("KNOWLEDGE", "secret", "SEC-PROVOCATEURS-ARE-COORDINATED-ACROSS-SITES", "the provocateur teams run several sites at once on one channel")
define("ITEMS", "code", "ITM-PROVOCATEUR-EARPIECE-AND-GEAR", "the provocateurs' earpieces, tactical vests and gear")
define("ITEMS", "code", "ITM-RUTH-OVERWATCH-LAPTOP", "Ruth's overwatch laptop and city map")
define("ITEMS", "code", "ITM-SMOKE-GRENADES", "the team's smoke grenades")
define("LOCATIONS", "code", "LOC-UNIVERSITY-PLAZA", "the university plaza")
define("LOCATIONS", "code", "LOC-COMMUNITY-CENTER", "the community center")
define("LOCATIONS", "code", "LOC-WATERSHED-PROTEST-SITE", "the environmental justice protest site (first site)")

POV("Ruth (close third) on overwatch throughout", "past", "Ruth settled into position behind the HVAC unit, binoculars steady", "Ends on a cliffhanger; 'Continues in Chapter 12'.")
WHEN("Signs bobbing in the evening light.", "one evening; four protests at once")
LC("LOC-WATERSHED-PROTEST-SITE", "event", "Environmental justice protest. Mining exploitation in the watershed.", "About two hundred people; three provocateurs caught; nobody hurt.")
LC("LOC-UNIVERSITY-PLAZA", "event", "The first site to crack was university plaza.", "At least four provocateurs; police charge; six injured.")
LC("LOC-COMMUNITY-CENTER", "event", "Community center: Victor detained. Violence continuing. No Go Squad presence.", "Victor stops a provocateur and is cuffed by police.")
LC("LOC-RIVERSIDE", "event", "Riverside: one civilian stabbed. Knife-wielding provocateur escaped. Ben pinned with victim.", "Riverside park: strongest fear; a protester slashed.")

T("THR-FOUR-SITE-NIGHT", "opens", "\"At least three more. University plaza. Community center. Riverside park.\"", "A live earpiece shows the same attack at three more protests.")
T("THR-FOUR-SITE-NIGHT", "advances", "\"We're splitting up.\"", "Ben to riverside, Leah and Tess to the university, Victor to the community center, Ruth on overwatch.")
T("THR-FOUR-SITE-NIGHT", "advances", "Three sites. Three disasters. One of her.", "All three go wrong at once.")
T("THR-RUTH-COMMAND-AND-TRIAGE", "opens", "She had to choose who to save.", "Ruth freezes with her hand on the earpiece.")
T("THR-PAID-PROVOCATEURS", "advances", "Three down. Evidence secured. Earpieces, tactical vests, professional gear.", "Provocateurs caught with gear at the first site.")
T("THR-EIDOLON", "advances", "\"Eidolon?\" Tess's voice was flat. Not a question—a recognition.", "The team reads the crowd's heat as Eidolon; strongest at riverside.")
T("THR-PUBLIC-TURNS-ON-THE-TEAM", "advances", "Ruth, they think I started it.\"", "Police detain Victor.")

K("SEC-PROVOCATEURS-ARE-COORDINATED-ACROSS-SITES", "B", "learns", "\"Their earpiece is still active,\" Ben said. \"I'm hearing coordinated chatter. Multiple teams.\"", "")
K("SEC-PROVOCATEURS-ARE-COORDINATED-ACROSS-SITES", "TEAM", "learns", "\"This was a coordinated multi-site operation. And we walked into exactly one piece of it.\"", "")
K("SEC-EIDOLON", "TEAM", "suspects", "\"Can't confirm,\" Ruth said. \"But assume hostile influence.", "They assume it without proof.")

I("ITM-PROVOCATEUR-EARPIECE-AND-GEAR", "introduced", "crouched over one of the secured provocateurs, holding something to his ear", "Ben", "Live channel naming three more sites.")
I("ITM-SMOKE-GRENADES", "used", "Tess and Victor deployed smoke grenades—calculated positions, dispersal corridors opening through the haze", "team", "Open exit corridors at the first site; fail at the university.")
I("ITM-RUTH-OVERWATCH-LAPTOP", "introduced", "Laptop open, city map glowing, three sites marked in red.", "Ruth", "")

OG("ORG-GO-SQUAD", "rule", "\"Check in every two minutes. No heroics. If a site is lost, you extract and we regroup.\"", "Ruth's standing orders on the split.")
OG("ORG-GO-SQUAD", "name", "\"Night Knight, stay near the officers.", "Field names in this chapter: Night Knight (Ben), Crimson Sable (Victor), Gloom Girl (Tess), Battlea (Leah).")
OG("ORG-CCPD", "event", "\"Police are charging,\" Tess said. Flat. Clinical. \"They're not waiting for dispersal.\"", "Police charge the university crowd and detain Victor.")
MC("MEC-EIDOLON-FEAR", "what", "\"Smallest crowd but someone's pushing fear hard. Eidolon influence is strong here.\"", "Felt as crowds 'amped higher' than the cause; terror at riverside.")

HL("R", "mental", "Ruth's hands were shaking. She steadied them against the laptop.", "Shaking; frozen at the decision")
HL("V", "detained", "I'm being cuffed.\"", "Detained by police")
CS("R", "Ruth stayed on overwatch.", "Runs the first site cleanly, orders the split, then faces three calls for help at once and cannot speak.", "frozen at the triage call", "rooftops")
CS("B", "Ben was tracking the first provocateur through the crowd.", "Tackles one provocateur, finds the live earpiece, goes to riverside alone, chooses the bleeding victim over the knife.", "pinned with a victim", "first site; riverside park")
CS("V", "\"They're detaining me.\" Victor's voice was calm but urgent.", "Deploys smoke, goes to the community center, stops a provocateur, is cuffed.", "in police custody", "community center")
CS("T", "\"There's a family in the charge path. Kids. I'm diverting.\"", "Takes down the third provocateur; at the university breaks off pursuit to shield a family.", "", "first site; university plaza")
CS("L", "Leah flanked the second agitator, cutting off his escape route.", "Disarms a provocateur; at the university secures one and counts six injured.", "", "first site; university plaza")
RL("R", "TEAM", "Everyone waiting for her call.", "The team waits on her word.")
KS("TEAM", "believes", "\"One person's better than zero.\"", "Splitting up is the only way to cover the sites.")

H("FIX", "dramatized", "She had to choose who to save.", "You cannot save everyone.")
H("NOKILL", "dramatized", "\"I'm applying pressure to the wound. Knife's getting away.", "Ben chooses the victim.")
H("FEAR", "dramatized", "And somewhere invisible, something kept pushing.", "Amplified crowd.")
H("INST", "dramatized", "\"They're not interested in explanations. I'm being cuffed.\"", "Police detain the helper.")
H("ORD", "dramatized", "\"One person's better than zero.\"", "Tess.")

FC("b2d-first-site-crowd", "First site crowd", "about two hundred", "\"Crowd's about two hundred. Families, students, some union folks.")
FC("b2d-site-count", "Sites attacked that night", "four (the first plus three)", "\"At least three more. University plaza. Community center. Riverside park.\"")
FC("b2d-university-injured", "Injured at the university", "six", "\"Six. At least six injured.\"")
FC("b2d-check-in-interval", "Check-in interval on the split", "every two minutes", "\"Check in every two minutes.")
FC("b2d-first-site-provocateurs", "Provocateurs caught at the first site", "three", "Three down. Evidence secured.")

PR("b2d-ruth-must-choose", "Ruth must choose which site to save", "Ruth opened her mouth to speak.")
PR("b2d-knife-loose", "A provocateur with a knife is loose at riverside", "Knife-wielding provocateur escaped.")
PR("b2d-victor-detained", "Victor is in police custody", "Community center: Victor detained.")
PR("b2d-who-runs-the-provocateurs", "Who commands the multi-site provocateur teams", "\"I'm hearing coordinated chatter. Multiple teams.\"")

LAB("""7 commanding S=R; 9 clipped S=B; 11 steady S=L; 13 briefing S=V; 15 briefing S=T; 25 tense S=R; 29 tense S=B T=R; 41 careful S=V; 45 careful S=V; 49 tense S=B; 55 tense S=L FEAR;
57 flat S=T FEAR; 61 commanding S=R; 65 commanding S=R T=B; 67 clipped S=B T=R; 69 commanding S=R T=V; 71 clipped S=V T=R; 73 commanding S=R; 75 clipped S=T T=R; 91 briefing S=R;
97 briefing S=B; 101 urgent S=V; 103 commanding S=R; 113 clipped S=T; 121 commanding S=R; 123 clipped S=B; 125 clipped S=L; 127 clipped S=T; 129 relieved S=V; 141 tense S=B T=R;
145 tense S=B T=R; 149 urgent S=R T=B; 151 tense S=B T=R; 153 tense S=V; 161 angry S=T; 165 urgent S=R T=B; 167 tense S=B T=R; 175 commanding S=R; 177 firm S=T T=R ORD; 179 worried S=R T=T;
181 firm S=T T=R ORD; 191 commanding S=R FIX; 195 commanding S=R T=B; 197 clipped S=B T=R; 199 commanding S=R; 201 clipped S=L T=R; 203 commanding S=R T=V; 205 clipped S=V T=R;
207 asking S=L T=R; 209 commanding S=R; 215 commanding S=R; 235 urgent S=L T=R; 239 urgent S=R T=L; 241 urgent S=L T=R; 243 clipped S=T; 245 urgent S=L; 249 flat S=T INST;
251 urgent S=R T=T; 253 firm S=T T=R ORD; 257 shaken S=L T=R; 263 tense S=V T=R; 265 urgent S=R T=V; 267 tense S=V T=R INST; 271 urgent S=V T=R INST; 273 urgent S=R T=V;
275 resigned S=V T=R INST; 283 tense S=B T=R FEAR; 285 urgent S=R T=B; 287 tense S=B T=R; 291 urgent S=B T=R FEAR; 293 urgent S=R T=B; 295 urgent S=B T=R; 297 sharp S=B T=R;
299 urgent S=R T=B; 301 shaken S=B T=R; 303 asking S=R T=B; 305 guilty S=B T=R NOKILL; 317 pleading S=L T=R; 319 pleading S=V T=R; 321 pleading S=B T=R; 341 pleading S=L T=R;
343 pleading S=V T=R; 345 pleading S=B T=R; 381 title S=NARR""")
sys.exit(1 if done() else 0)
