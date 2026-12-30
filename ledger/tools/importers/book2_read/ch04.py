"""Book 2 draft, chapter 4 "Dependencies". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "04"

define("THREADS", "code", "THR-CADENS-OVERSIGHT-FIGHT", "Patterson's push to bring CADENS under oversight")
define("THREADS", "code", "THR-FEAR-AMPLIFIED-CROWDS", "crowds turned by amplified fear")
define("THREADS", "code", "THR-BOURN-COURTS-RUTH", "Bourn's offer of partnership to Ruth")
define("KNOWLEDGE", "secret", "SEC-SOMETHING-AMPLIFIES-FEAR", "something is amplifying people's fear")
define("KNOWLEDGE", "secret", "SEC-BOURN-OFFER-TO-RUTH", "Bourn has offered Ruth a private partnership")
define("ITEMS", "code", "ITM-BOURN-DIRECT-LINE-CARD", "the card with Bourn's direct line")
define("THEMES", "code", "THM-POWER-WITHOUT-OVERSIGHT", "who checks the one who holds the power", status="candidate")

POV("Bourn scene 1; Victor scene 2; Ruth scene 3 (all close third)", "past", "The hologram room was designed for secrets.", "")
CHN("pov-scene", "Victor had been doing this work for fifteen years.", "Scene 2: Victor")
CHN("pov-scene", "Ruth had been to CADENS headquarters exactly once", "Scene 3: Ruth")
WHEN("The streets were quieter than usual for a Thursday.", "a Thursday night, some days after Geneva's death")
WHEN("The polls had Kain up eight points since Geneva's death.", "after Geneva's death; Kain up eight points")
LC("LOC-CADENS-HQ", "what", "Soundproofed walls, signal encryption that would take a quantum computer decades to crack, no windows, no witnesses.", "The hologram room.")
LC("LOC-FIFTH-AND-MORRISON", "event", "\"Victor, you're near Fifth and Morrison.\"", "The alley behind the bodega where a crowd turns on Victor.")
LC("LOC-RODRIGUEZ-BODEGA", "event", "The alley behind the bodega was dark", "The alley behind the bodega.")
define("THREADS", "code", "THR-PUBLIC-TURNS-ON-THE-TEAM", "the public turns on the Go Squad")

T("THR-CADENS-OVERSIGHT-FIGHT", "opens", "\"I'm recommending CADENS reform to Kain's transition team,\" Patterson said.", "The Secretary of Defense has been monitoring CADENS and backs oversight under Kain.")
T("THR-CADENS-OVERSIGHT-FIGHT", "advances", "The system she designed to prevent catastrophe could be weaponized by whoever controlled the Presidency.", "Bourn sees that a President Kain would control everything she built.")
T("THR-FEAR-AMPLIFIED-CROWDS", "opens", "\"Something's amplifying their fear,\" he said into comms. \"This isn't natural.\"", "A woman Victor is helping screams that he is one of the vigilantes; neighbors attack; it fades and they do not remember why.")
T("THR-PUBLIC-TURNS-ON-THE-TEAM", "opens", "\"You people are the problem! You brought this on us! The riots, the violence—\"", "First time civilians treat a team member as the threat.")
T("THR-BOURN-COURTS-RUTH", "opens", "\"This is an offer. A partnership.\"", "Bourn meets Ruth alone on 'neutral ground' and gives her a direct line.")
T("THR-BOURN-COURTS-RUTH", "advances", "\"I'll think about it.\"", "Ruth takes the card.")
T("THR-KAIN-RISE-AND-PLANS", "advances", "The polls had Kain up eight points since Geneva's death.", "Kain leads; Patterson is hedging toward him.")
T("THR-RUTH-GRIEF-FOR-FIRAS", "advances", "*Be careful*, a voice in her head said. It sounded like Firas.", "She hears him as she leaves with the card.")

K("SEC-SOMETHING-AMPLIFIES-FEAR", "V", "suspects", "They were all afraid. Desperately, irrationally afraid.", "Victor reads the crowd's faces: fear, not anger.")
K("SEC-SOMETHING-AMPLIFIES-FEAR", "R", "learns", "Something turned those people. Something made them afraid of me.", "Victor reports it on comms.")
K("SEC-BOURN-OFFER-TO-RUTH", "TEAM", "does-not-know", "\"Why me?\" she asked. \"Why not approach the whole team?\"", "The offer is made to Ruth alone.")
K("SEC-CADENS-WATCHING-TEAM", "R", "learns", "Ruth went still. \"You've been observing us?\"", "Bourn admits CADENS monitors them.")
K("SEC-KAIN-FUSED-WITH-THE-TAMOIS-HEART", "H", "knows", "a man who'd integrated a cosmic artifact into his chest and become a kaiju", "Bourn knows what Kain did downtown.")
K("SEC-CADENS", "Patterson", "knows", "\"You had CADENS assets investigating her assassination.\"", "The Secretary of Defense monitors CADENS activity.")

I("ITM-BOURN-DIRECT-LINE-CARD", "introduced", "Plain, just a phone number. No name, no title.", "Ruth", "In Ruth's pocket.")
OG("ORG-CADENS", "rule", "\"Our charter is Presidential. That's been the arrangement for forty years.\"", "Answers only to the President; Bourn has sole authority on threat classification; forty years.")
OG("ORG-CADENS", "what", "CADENS operations, enhanced individuals program, translocation tech, cataclysm research", "What CADENS holds.")
OG("ORG-CADENS", "holds", "This was a satellite facility, a converted warehouse on the edge of the industrial district.", "A satellite facility used as 'neutral ground'.")
MC("MEC-EIDOLON-FEAR", "what", "Whatever had gripped them was fading—he could see it in their faces, the fear flickering to bewilderment.", "Draft: a crowd gripped by fear attacks someone they know, then wakes confused and will not remember why. Eidolon is not named.")

HL("V", "mental", "Fifteen years of building trust. One night of whatever that was.", "Shaken; hands shaking; remembers every face")
HL("V", "injury", "another fist caught his shoulder", "Punched in the shoulder; palms cut on a rusted ladder")
HL("R", "exhaustion", "But she was so tired. And Bourn was right about the weight.", "Worn down by carrying the team")
HL("H", "mental", "The cage became visible. Different from the one holding Ahdia Bacchus. Same bars.", "Doubts the unchecked power she built")

CS("H", "Today she stood alone, waiting for a call she'd been dreading for weeks.", "Takes Patterson's call; sees the danger of a Kain presidency; courts Ruth privately.", "has offered Ruth a partnership", "CADENS hologram room; satellite facility")
CS("V", "Just a Black man walking through his own neighborhood", "Answers a mugging call in civilian clothes; the victim and neighbors turn on him; escapes up a fire escape.", "the neighborhood has turned on him once", "Fifth and Morrison")
CS("R", "This wasn't headquarters. This was a satellite facility", "Dispatches Victor; meets Bourn alone; takes her card.", "holds Bourn's direct line; has not told the team", "satellite facility")
RL("H", "R", "\"Because I see something in you that I recognize.", "Bourn flatters and recruits; Ruth sees the manipulation and is tempted anyway.")
RL("H", "Patterson", "\"Trust is earned, Director. And you haven't earned mine.\"", "Patterson distrusts her and is moving against her autonomy.")
CF("H", "body", "late fifties, silver hair cut short, the kind of stillness that came from decades of power", "Late fifties, short silver hair.")
CF("H", "occupation", "\"I've been that person for forty years,\" Bourn continued.", "Forty years leading CADENS.")
CF("V", "occupation", "Victor had been doing this work for fifteen years.", "Fifteen years of organizing (this chapter).")
CF("V", "identity", "Just a Black man walking through his own neighborhood", "A Black man; taught de-escalation workshops at the community center.")
KS("H", "knows", "who'd caused forty-seven deaths and blamed the victims", "Kain caused forty-seven deaths.")

H("THM-POWER-WITHOUT-OVERSIGHT", "stated", "Tell me, Director—how is that different from dictatorship?\"", "Patterson to Bourn.")
H("FEAR", "dramatized", "Fear that had nowhere to go except out.", "The crowd's fear turned on a neighbor.")
H("SURV", "stated", "\"CADENS monitors enhanced individuals. It's not surveillance—it's protection.", "Second time someone at CADENS says it.")
H("FIX", "dramatized", "And Ruth was so tired of carrying everything by herself.", "Why she takes the card.")
H("ORD", "dramatized", "This was the work. Someone needed help. You showed up.", "Victor.")

FC("b2d-kain-poll-lead", "Kain's lead after Geneva's death", "eight points", "The polls had Kain up eight points since Geneva's death.")
FC("b2d-cadens-charter-age", "Age of the CADENS charter", "forty years, Presidential", "That's been the arrangement for forty years.")
FC("b2d-kain-deaths", "Deaths Bourn attributes to Kain", "forty-seven", "who'd caused forty-seven deaths and blamed the victims")
FC("b2d-victor-years", "Victor's years of organizing", "fifteen (chapter 4)", "Victor had been doing this work for fifteen years.")
FC("b2d-alley-crowd", "Crowd that turned on Victor", "about fifteen, then twenty or more", "The crowd was maybe fifteen people now")

PR("b2d-patterson-oversight", "Patterson will recommend CADENS reform to Kain's transition team", "\"I'm recommending CADENS reform to Kain's transition team,\" Patterson said.")
PR("b2d-kain-controls-cadens", "If Kain wins he controls CADENS", "She'd designed it for defense. Kain could use it for offense.")
PR("b2d-bourn-card", "Ruth holds Bourn's direct line", "\"No intermediaries. Call me when you're ready to talk more.\"")
PR("b2d-fear-amplifier", "Something amplifies fear and turns crowds", "\"Something's amplifying their fear,\" he said into comms.")
PR("b2d-victor-remembers-faces", "Victor will remember every face", "But he would remember their faces. Every single one.")

LAB("""13 formal S=PT T=H; 15 formal S=H T=PT; 17 sharp S=PT T=H; 21 cold S=PT T=H; 23 evasive S=H T=PT; 25 cold S=PT T=H; 29 cold S=PT T=H; 31 firm S=H T=PT; 33 threatening S=PT T=H;
37 careful S=H T=PT; 39 threatening S=PT T=H; 43 threatening S=PT T=H; 45 sharp S=H T=PT; 47 cold S=PT T=H; 49 firm S=H T=PT; 51 dry S=PT T=H; 53 firm S=H T=PT; 55 sharp S=PT T=H;
59 sharp S=PT T=H; 61 firm S=H T=PT; 63 sharp S=PT T=H; 67 bitter S=PT T=H; 69 firm S=H T=PT; 71 cold S=PT T=H; 75 formal S=PT T=H; 77 warning S=H T=PT; 79 cold S=PT T=H;
81 firm S=H T=PT; 83 cold S=PT T=H; 85 firm S=H T=PT; 87 cold S=PT T=H; 129 briefing S=R T=V; 131 plain S=V T=R; 137 calm S=V; 141 sharp S=X T=V; 143 calm S=V; 147 firm S=V;
151 afraid S=X T=V; 153 calm S=V ORD; 161 afraid S=X; 165 calm S=V; 167 afraid S=X T=V FEAR; 169 defensive S=V; 173 afraid S=X; 175 angry S=X; 181 afraid S=X FEAR; 191 urgent S=V T=R; 193 shaken S=R T=V;
195 urgent S=V T=R FEAR; 207 urgent S=V T=R FEAR; 209 briefing S=R T=V; 211 dry S=V T=R; 221 shaken S=X; 229 shaken S=V T=R FEAR; 231 firm S=R T=V;
251 warm S=H T=R; 253 careful S=R T=H; 255 warm S=H T=R; 259 warm S=H T=R; 261 dry S=R T=H; 263 warm S=H T=R; 267 careful S=H T=R; 269 sharp S=R T=H SURV; 271 reassuring S=H T=R SURV;
273 dry S=R T=H; 275 warm S=H T=R; 279 firm S=R T=H; 281 warm S=H T=R; 283 asking S=R T=H; 285 earnest S=H T=R; 287 asking S=R T=H; 289 careful S=H T=R; 295 asking S=R T=H;
297 earnest S=H T=R FIX; 301 earnest S=H T=R FIX; 303 dry S=R T=H; 305 earnest S=H T=R; 311 weary S=R T=H; 313 plain S=H T=R""")
sys.exit(1 if done() else 0)
