"""Book 2 draft, chapter 12 "Triage". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "12"

define("THREADS", "code", "THR-VICTOR-ALERT-NETWORK", "Victor's early warning network for organizers")
define("ITEMS", "code", "ITM-PROVOCATEUR-KNIFE", "the provocateur's knife, bagged as evidence")

POV("Ruth scene 1; Ben scene 2; ensemble scenes 3 to 5; Ruth scene 6 and the close (close third)", "past", "Ruth breathed.", "")
CHN("pov-scene", "Ben's arms were burning.", "Scene 2: Ben")
WHEN("One second of paralysis.", "continues the same night as chapter 11; ends 'Night over.'")
LC("LOC-RIVERSIDE", "event", "The provocateur was cornered against a chain-link fence", "Leah and Ben take the knife man at the east exit; EMTs reach the victim.")
LC("LOC-COMMUNITY-CENTER", "event", "Victor was in a holding area near the parking lot. Flex-cuffs on his wrists.", "Tess's anonymous tip gets Victor released.")
LC("LOC-ACADEMY", "event", "The parkour academy's back room had seen better nights.", "Debrief in the back room: folding chairs, masks off.")

T("THR-RUTH-COMMAND-AND-TRIAGE", "advances", "\"I know.\" Ruth's voice didn't waver. \"We can't save everyone.\"", "She pulls Tess and Leah off the university to riverside and leaves Victor in custody.")
T("THR-RUTH-COMMAND-AND-TRIAGE", "resolves", "But it felt shareable now. Distributed across the team instead of crushing her alone.", "The team backs her call; the weight is shared.")
T("THR-FOUR-SITE-NIGHT", "resolves", "\"Seven injuries across four sites is better than dozens dead,\" Ben said.", "Knife man caught, victim alive, Victor freed; seven injured in all.")
T("THR-TEAM-TRUST-IN-RUTH", "advances", "Tess met Ruth's eyes. \"I trust you, Ruth. Even when your calls hurt.\"", "The team says it trusts her.")
T("THR-PAID-PROVOCATEURS", "advances", "\"TRIOMF,\" Victor said. \"Has to be. Professional provocateurs on payroll.\"", "The team names TRIOMF and the election motive.")
T("THR-BEN-KAIN-INVESTIGATION", "advances", "\"Same pattern as the Tank Kain investigation.\" Ben nodded. \"I've been tracking this. Tonight confirms it.\"", "Ben tells the team he has been tracking it.")
T("THR-EIDOLON", "advances", "\"Eidolon,\" Ben said. The name landed heavy. \"Same thing from the Isaiah riot. Fear manipulation at scale.\"", "All three sites felt amplified.")
T("THR-VICTOR-ALERT-NETWORK", "opens", "\"Need a different strategy. Early warning systems. Alert networks for organizers.\"", "Victor will formalize his community contacts into a warning network.")
T("THR-LEAH-AND-VICTOR", "advances", "\"Both/and,\" Victor said.", "The lesson returns as the team's language.")

K("SEC-KAIN-STAGES-THE-RIOTS", "TEAM", "learns", "\"Every broken window is a campaign ad,\" Ben confirmed.", "Ben lays out the motive at the debrief.")
K("SEC-PROVOCATEURS-ARE-COORDINATED-ACROSS-SITES", "TEAM", "knows", "Four sites tonight. Same tactics, same timing, same professional gear.", "")
K("SEC-EIDOLON", "TEAM", "suspects", "\"Something to investigate.\" Ruth filed it away.", "They name Eidolon and set it aside.")
K("SEC-KAIN-STAGES-THE-RIOTS", "CCPD", "learns", "Checked the professional-grade equipment hidden in the pockets.", "An officer sees the provocateur's gear.")

I("ITM-PROVOCATEUR-KNIFE", "introduced", "\"Knife secured.\" Leah picked up the blade with gloved hands. Evidence.", "Leah, then Tess", "Kicked from his hand; later in an evidence bag.")
I("ITM-PROVOCATEUR-EARPIECE-AND-GEAR", "used", "Same earpiece. Same tactical vest. Same professional equipment.", "team; police", "The gear frees Victor and sets the pattern.")
I("ITM-TESS-PHONE", "used", "Tess pulled out her phone and dialed.", "Tess", "Anonymous tip to police.")

OG("ORG-GO-SQUAD", "rule", "\"Careful.\" Ruth's voice. \"Non-lethal. We need him talking.\"", "Non-lethal; take them talking.")
OG("ORG-TRIOMF", "what", "That's not random agitators. That's training. Resources. Command structure.\"", "The team's read: professional provocateurs on TRIOMF payroll, making riot footage for Kain.")
OG("ORG-CCPD", "event", "\"Don't interfere with police operations,\" the officer warned him.", "Release Victor with a warning once they see the gear.")
PW("L", "MEC-TEAM-TRIGGERS", "what", "Roller derby training translated into explosive acceleration that Ben couldn't match.", "Leah is the faster one; reads a weight shift and kicks the knife away.")

HL("B", "body", "Twenty minutes of continuous pressure on the wound.", "Arms burning, fingers cramped")
HL("R", "mental", "The weight was still there—she could feel it pressing on her shoulders.", "Carries the calls; steadier once the team shares them")
HL("TEAM", "exhaustion", "The team collapsing into seats with the bonelessness of complete exhaustion.", "Spent")
CS("R", "Ruth keyed her comms.", "Makes the triage call, guides the pursuit, has Tess tip police, leads the debrief, takes responsibility, thanks the team.", "trusted in command", "rooftops; academy back room")
CS("B", "Ben's arms were burning.", "Holds pressure twenty minutes, hands off to Tess, tackles the knife man, tells the team about his tracking.", "the team now knows he is tracking TRIOMF", "riverside; academy")
CS("L", "Leah was faster. She'd always been faster.", "Leaves the injured at the university on Ruth's order, disarms the knife man, asks whether it mattered.", "", "riverside; academy")
CS("T", "Tess arrived first, dropping to her knees beside him.", "Takes over first aid; phones in the tip that frees Victor.", "", "riverside; community center; academy")
CS("V", "Victor was in a holding area near the parking lot.", "Released; backs Ruth; proposes the alert network.", "will build the warning network", "community center; academy")
RL("R", "V", "Victor lingered.", "He stays after the others to tell her the calls mattered.")
RL("T", "R", "Tess met Ruth's eyes. \"I trust you, Ruth. Even when your calls hurt.\"", "Trust, said aloud.")
RL("T", "L", "Tess and Leah leaving together, supporting each other through proximity.", "Leave together.")
CF("R", "backstory", "The protocols she'd learned as a field medic, before Go Squad, before any of this.", "Draft: was a field medic before Go Squad.")
CF("L", "skill", "roller derby reflexes reading his weight shift before he completed it", "Roller derby speed and reflexes.")
KS("TEAM", "believes", "\"TRIOMF,\" Victor said. \"Has to be.", "TRIOMF runs the provocateurs for Kain's campaign.")
AR("R", "She'd made the call.", "From frozen (end of chapter 11) to choosing, owning the cost, and being trusted for it.")

H("BOTH", "stated", "Both things are true. We saved some and couldn't save all.\"", "Ruth uses Victor's lesson.")
H("FIX", "stated", "\"We can't save everyone.\"", "The triage line.")
H("ORD", "stated", "\"We're not superheroes,\" Victor said. \"Just people making impossible choices with incomplete information.\"", "")
H("FEAR", "stated", "We're not just fighting provocateurs. We're fighting the atmosphere.\"", "Eidolon.")
H("HOPE", "dramatized", "A few were watching Go Squad with something that might have been hope.", "The crowd.")
H("IMP", "stated", "\"Every broken window is a campaign ad,\" Ben confirmed.", "Riots as campaign material.")

FC("b2d-total-injured", "Injured across the four sites", "seven (six at the university, one stabbing at riverside)", "\"Seven.\" Ben's voice was flat. \"Riverside stabbing victim makes seven.\"")
FC("b2d-pressure-minutes", "How long Ben held the wound", "twenty minutes", "Twenty minutes of continuous pressure on the wound.")
FC("b2d-victor-release", "Time from tip to release", "five minutes", "Five minutes later, Victor was being uncuffed.")

PAID("b2d-ruth-must-choose", "\"Battlea, Gloom Girl—leave university. Get to Riverside. Now.\"", "She sends both to riverside.")
PAID("b2d-knife-loose", "The knife clattered across concrete.", "Leah kicks it free; Ben tackles him.")
PAID("b2d-victor-detained", "Five minutes later, Victor was being uncuffed.", "Tess's anonymous tip.")
PR("b2d-next-time-ready", "Next time they coordinate, the team will be ready", "\"Next time they coordinate,\" she said, \"we'll be ready.\"")
PR("b2d-alert-network", "Victor will build an early warning network", "\"Already have most of it. Community connections. Just need to formalize it.\"")
PR("b2d-gear-will-talk", "The provocateurs' gear will say who pays them", "\"That's fine. Your gear will talk for you.\"")
PR("b2d-eidolon-to-investigate", "Eidolon at the protests is 'something to investigate'", "\"Something to investigate.\" Ruth filed it away.")

LAB("""23 commanding S=R FIX; 25 pleading S=L T=R; 27 firm S=R T=L FIX; 31 clipped S=T T=R; 33 resigned S=L T=R; 35 commanding S=R T=V; 37 steady S=V T=R; 39 commanding S=R T=B;
41 clipped S=B T=R; 57 reassuring S=B T=X; 65 clipped S=T T=B; 69 urgent S=L T=B; 71 briefing S=R T=B; 75 clipped S=B; 85 commanding S=R NOKILL; 99 clipped S=L; 103 clipped S=T;
105 briefing S=R; 109 firm S=B T=X; 113 dry S=B T=X; 125 dry S=R; 127 acting S=T T=X; 137 formal S=X T=V INST; 139 defensive S=V T=X; 141 formal S=X T=V INST; 147 asking S=R;
149 clipped S=T T=R; 151 commanding S=R; 179 hollow S=L FIX; 181 firm S=R T=L; 183 hushed S=T; 185 flat S=B; 189 careful S=V; 191 flat S=B; 193 asking S=L; 195 weary S=R BOTH;
197 plain S=V BOTH; 199 plain S=R BOTH; 201 weary S=T T=R; 203 warm S=V; 205 guilty S=R T=V; 207 gentle S=V T=R; 209 plain S=B; 211 earnest S=L; 213 guilty S=B; 215 firm S=R T=B;
219 firm S=V; 221 firm S=T HOPE; 223 asking S=L; 233 commanding S=R; 235 briefing S=B; 237 firm S=V; 239 briefing S=B; 241 asking S=T; 243 bitter S=B IMP; 245 plain S=R; 247 bitter S=B IMP;
249 earnest S=L HOPE; 251 plain S=V; 253 asking S=R T=V; 255 plain S=V T=R; 257 briefing S=B; 259 careful S=L FEAR; 261 firm S=T FEAR; 263 tense S=R FEAR; 265 flat S=B FEAR;
267 worried S=V FEAR; 269 firm S=R; 271 plain S=B HOPE; 273 plain S=L HOPE; 275 warm S=T HOPE; 283 careful S=R; 287 guilty S=R; 289 steady S=L T=R; 291 warm S=V T=R; 293 plain S=B T=R;
295 earnest S=T T=R; 299 plain S=V ORD; 301 weary S=L FIX; 303 flat S=B; 305 firm S=T; 307 plain S=V; 309 weary S=R; 313 firm S=R; 317 warm S=V; 321 grateful S=R; 323 warm S=L T=R;
339 gentle S=V T=R; 341 uncertain S=R T=V; 343 gentle S=V T=R; 345 weary S=R T=V; 347 gentle S=V T=R; 349 plain S=R T=V BOTH; 351 plain S=V T=R BOTH; 355 firm S=R T=V; 357 firm S=V T=R""")
sys.exit(1 if done() else 0)
