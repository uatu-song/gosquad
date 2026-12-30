"""Book 2 draft, chapter 5 "Where Is Ahdia?". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "05"

define("THREADS", "code", "THR-EIDOLON", "Eidolon, the fear-class entity")
define("THREADS", "code", "THR-WEBB-AND-ISAIAH-BENNETT", "Officer Webb, Isaiah Bennett and the grand jury")
define("THREADS", "code", "THR-WHERE-IS-AHDIA", "Ahdia's absences and the team's questions")
define("THREADS", "code", "THR-LETA-TARGETED", "Leta as a target")
define("KNOWLEDGE", "secret", "SEC-EIDOLON", "Eidolon exists and amplifies fear")
define("KNOWLEDGE", "secret", "SEC-TESS-AND-LETA-ARE-TOGETHER", "Tess is Leta's girlfriend")

POV("Ruth (scenes 1-4, close third, with narrator asides); Ahdia briefly in scene 5; an unnamed older Ahdia on the roof; scene 6 ensemble/Tess", "past", "The command center hummed with its usual low-grade anxiety.", "Ends on a montage and a title card.")
WHEN("Morning after the mob attack.", "the grand jury decision comes the morning after the mob attack")
WHEN("**Title card: 9 months until Leta's death.**", "nine months before Leta's death")
WHEN("\"That's the third time this week.\"", "Ahdia has missed three team outings this week")
LC("LOC-CADENS-HQ", "event", "Translocation to CADENS. Now.", "The team is extracted to the CADENS medical bay after the mob.")

T("THR-WHERE-IS-AHDIA", "opens", "\"She said she'd catch up. Treatment ran long.\"", "Third absence this week; Ruth covers for her.")
T("THR-WHERE-IS-AHDIA", "advances", "Korede spoke for the first time since they'd arrived. \"Where was she, though? Really?\"", "The team asks; everyone looks at Ruth.")
T("THR-AHDIA-SECRET-CAMPAIGN", "advances", "Not without revealing where she'd actually gone. What she'd actually done.", "She was somewhere else doing something secret and burned power to get home in time.")
T("THR-AHDIA-SECRET-CAMPAIGN", "advances", "The news ticker at the bottom of her screen showed something about an arms deal falling through in Southeast Asia.", "Her work shows up as news nobody connects to her.")
T("THR-AHDIA-ITERATIONS", "advances", "She looked like Ahdia. Older. Tired in ways that had nothing to do with sleep.", "An older Ahdia watches from the roof: 'I did the same thing. It doesn't work.'")
T("THR-FEAR-AMPLIFIED-CROWDS", "advances", "Fear response amplification. Fifty-meter radius. Centered on their position.", "On patrol the street turns; a fan from last month backs away; a mob of thirty to forty attacks.")
T("THR-EIDOLON", "opens", "\"Conclave designation: Eidolon. Fear-class entity.\"", "Bourn and Ryu name it from Conclave archives: sentient, feeds on fear, amplifies it.")
T("THR-PUBLIC-TURNS-ON-THE-TEAM", "advances", "\"She died BECAUSE of them. They brought this on us.\"", "The crowd blames the team for Geneva's death.")
T("THR-WEBB-AND-ISAIAH-BENNETT", "opens", "\"After thorough review, the grand jury declines to indict Officer Marcus Webb in the death of Isaiah Bennett.\"", "No indictment; Webb back on duty next week.")
T("THR-TESS-AND-HER-FATHER", "advances", "\"That's my father.\" Her voice was hollow. \"His department. His statement.\"", "Chief Whitford defends Webb on TV.")
T("THR-LETA-TARGETED", "opens", "\"You're everything they target.\"", "Tess fears for Leta once Webb is cleared.")
T("THR-TESS-AND-LETA", "advances", "\"Please. I love you. I need you to be safe.\"", "Phone call after the verdict.")
T("THR-FAERIS-DRONES-LEARNING-AHDIA-POWER", "advances", "FAERIS was evolving. Ten percent autonomous and growing.", "The drones develop autonomous support patterns without Ahdia directing them.")

K("SEC-EIDOLON", "TEAM", "learns", "\"Sentient. Feeds on fear, amplifies fear, creates feedback loops.\"", "Bourn briefs them in the medical bay.")
K("SEC-EIDOLON", "R", "learns", "\"Not making them afraid.\" Ruth felt the pieces clicking together. \"Amplifying existing fear.\"", "Ruth works out the mechanism on the street.")
K("SEC-AHDIA-SECRET-CAMPAIGN", "TEAM", "does-not-know", "None of them knew what their hero was really doing.", "Narrator.")
K("SEC-AHDIA-SECRET-CAMPAIGN", "R", "suspects", "The words sounded hollow, even to her.", "Ruth covers with 'treatment' and no longer believes it.")
kr = K("SEC-AHDIA-SECRET-CAMPAIGN", "READER", "learns", "\"They wouldn't understand.\" She said it to the empty room. \"They'd try to stop me.\"", "The reader is shown she is doing something secret (not what).")
over(kr, "K-0491 (ruled: the reader is tricked into thinking she is down and out); K-0493 (the reveal is how Book 2 ends)")
kp = K("SEC-AHDIA-PRIME-EXISTS", "READER", "learns", "\"I did the same thing.\" Her voice was barely a whisper. \"It doesn't work. It never works.\"", "An older Ahdia on the rooftop.")
over(kp, "ruling 2026-12-25: Prime is revealed at the end of Book 3")
K("SEC-AHDIA-PRIME-EXISTS", "A", "does-not-know", "The window stayed dark.", "Ahdia does not see her.")
K("SEC-TESS-AND-LETA-ARE-TOGETHER", "KO", "does-not-know", "He didn't know yet that Tess was his sister's girlfriend.", "Narrator, as Korede watches Tess on the phone.")
K("SEC-FAERIS-DRONES-ARE-BECOMING-AWARE", "TEAM", "does-not-know", "The team didn't realize what that meant", "The drones now decide for themselves when to help.")

MC("MEC-EIDOLON-FEAR", "rule", "\"This thing—whatever it is—takes existing fear and cranks it to eleven.\"", "Amplifies fear that is already there.")
MC("MEC-EIDOLON-FEAR", "what", "Fear response amplification. Fifty-meter radius. Centered on their position.", "Shows as an EM signature; fifty-meter radius; two hundred percent of baseline at the mob.")
MC("MEC-EIDOLON-FEAR", "what", "Every action you take, it'll twist into proof you're dangerous.\"", "Defense becomes proof of danger.")
MC("MEC-FAERIS-TELEPORT", "what", "The translocation activated. Blue flash. The team disappeared.", "Ryu translocates the whole team to CADENS in thirty seconds; blue flash.")
OG("ORG-CONCLAVE", "holds", "But the pattern matches something from Conclave archives.", "CADENS has 'Conclave archives' that classify fear entities.")
OG("ORG-GO-SQUAD", "member", "Tess kept her voice low, but Korede heard it anyway.", "Draft: Korede is with the team on patrol and at the safe house.")
OG("ORG-CCPD", "event", "\"Officer Webb will return to active duty next week.\"", "Webb cleared and returned to duty; Chief Whitford defends him.")

HL("L", "injury", "A rock caught Leah on the forehead. Blood ran down into her eye.", "Forehead cut, stitched")
HL("B", "injury", "Leah's forehead was stitched. Ben's ribs were bruised.", "Bruised ribs; a pipe to the forearm")
HL("A", "mental", "She sat on the couch, hollow-eyed, sweating despite the cold.", "Hollow-eyed, sweating, alone; cannot answer the team")
HL("A", "exhaustion", "always cold now, after what she'd burned to get home in time to not answer their calls", "The Seed is always cold; she burned power to get home")
HL("CHR-DIANA", "exhaustion", "Tired in ways that had nothing to do with sleep.", "The older Ahdia: tired")

CS("A", "Ruth looked at the empty chair where Ahdia usually sat during briefings.", "Absent from briefing, patrol and debrief; home in the dark watching the patrol footage; ignoring calls.", "the team is asking where she is", "her apartment")
CS("R", "Ruth stood at the holo-map, tracing their patrol route through downtown Caledonia.", "Leads the patrol; calls the retreat; covers for Ahdia.", "her cover story is wearing thin", "command center; downtown; CADENS medical; safe house")
CS("KO", "\"We should leave.\" Korede's voice was quiet. \"We're making it worse.\"", "On patrol with the team; asks where Ahdia really was; sees Tess afraid for someone.", "", "downtown; CADENS; safe house")
CS("T", "Tess hadn't spoken. She was staring at the screen where her father—Chief Whitford—was giving his statement.", "Furious after the mob; watches her father defend Webb; begs Leta to be careful.", "afraid for Leta", "safe house")
CS("CHR-DIANA", "She looked like Ahdia. Older.", "Watches Ahdia's window from the roof across the street, speaks to herself, leaves.", "", "rooftop across from the penthouse")
CS("W", "Officer Marcus Webb at the podium—white, mid-thirties, tactical unit.", "Not indicted; says he feared for his life; returns to duty.", "free, armed", "courthouse")
RL("T", "LT", "\"I love you too. I'll be safe.\"", "They say I love you.")
RL("T", "WH", "But it IS his department. He CHOSE to protect Webb.\"", "Her father protected Webb.")
RL("R", "A", "A tightness in her chest that had started appearing whenever Ahdia's name came up.", "Ruth covers Ahdia's absences and is starting to doubt.")
CF("W", "identity", "Officer Marcus Webb at the podium—white, mid-thirties, tactical unit.", "White, mid-thirties, tactical unit.")
CF("LT", "identity", "\"Webb is back on duty. Community knows he killed Isaiah. You're visible. Trans activist. Sex worker organizer. You organize protests.\"", "Trans activist, sex worker organizer, protest organizer.")
CF("IS", "identity", "\"He shot an unarmed man at a peaceful protest.\"", "Unarmed, shot by Webb at a peaceful protest; engineering research; mother and a sister, Kiana.")
CF("WH", "occupation", "her father—Chief Whitford—was giving his statement", "Still police chief in the Book 2 draft.")

H("FEAR", "stated", "\"Both justified by fear.\" Ben saw it too. \"Both protected by systems.\"", "The mob and the verdict.")
H("INST", "stated", "\"Evidence doesn't matter if the system won't use it.\"", "The grand jury.")
H("IMP", "dramatized", "\"Officer Webb will return to active duty next week.\"", "Webb walks.")
H("NOKILL", "dramatized", "\"We can't fight civilians.\" Tess was furious, but holding back.", "Defensive only against a mob.")
H("SECR", "dramatized", "Ahdia was alone with a secret she couldn't share.", "The cost of hiding.")
H("WHATIF", "stated", "\"But you won't listen until you've failed completely. None of us do.\"", "The older Ahdia.")

FC("b2d-poll-enhanced-threat", "Poll: enhanced individuals as the greatest threat", "47% of respondents", "according to 47% of respondents")
FC("b2d-eidolon-radius", "Fear amplification radius on patrol", "fifty meters; EM at two hundred percent of baseline at the mob", "Fear response amplification. Fifty-meter radius.")
FC("b2d-mob-size", "Mob at the patrol", "thirty to forty", "Thirty people, maybe forty.")
FC("b2d-faeris-autonomy", "FAERIS autonomy", "ten percent and growing", "Ten percent autonomous and growing.")
FC("b2d-leta-death-countdown", "Title card", "nine months until Leta's death", "**Title card: 9 months until Leta's death.**")
FC("b2d-ruth-missed-calls", "Calls and messages Ahdia ignored", "six calls, fifteen messages", "Six missed calls. Fifteen messages in the team chat.")

PR("b2d-older-ahdia-on-the-roof", "An older Ahdia watches and says she did the same thing and it never works", "\"I did the same thing.\" Her voice was barely a whisper.", "Joe 2026-12-25: Prime is revealed at the end of Book 3.")
PR("b2d-leta-death-title-card", "A title card promises Leta's death in nine months", "**Title card: 9 months until Leta's death.**")
PR("b2d-webb-back-on-patrol", "Webb, cleared, back on patrol 'waiting'", "Final image: Officer Marcus Webb in uniform. Back on patrol. Weapon holstered. Waiting.")
PR("b2d-where-was-ahdia", "Where was Ahdia really", "\"Where was she, though? Really?\"")
PR("b2d-arms-deal-collapses", "An arms deal in Southeast Asia collapses on 'inexplicable evidence'", "Inexplicable evidence discovery. Officials declining to comment.")
PR("b2d-faeris-evolving", "FAERIS drones are acting on their own", "They've been developing autonomous support patterns.")
PR("b2d-eidolon-impossible-to-fight", "How do you fight something that makes people afraid of you", "\"How do we fight something that makes people afraid of us?\"")

LAB("""11 asking S=V T=R; 15 evasive S=R T=V SECR; 17 bitter S=T; 19 plain S=B; 21 plain S=R; 23 briefing S=R; 25 afraid S=L; 27 firm S=V; 29 bitter S=T; 31 commanding S=R;
33 briefing S=Y; 35 asking S=R T=Y; 37 briefing S=Y T=R; 43 commanding S=R; 53 dry S=B; 55 teasing S=X T=B; 57 amused S=B; 63 tense S=L FEAR; 67 briefing S=B; 71 briefing S=FA;
73 asking S=R T=Y; 75 careful S=Y T=R; 79 shaken S=V FEAR; 87 warm S=V; 93 gentle S=V; 95 afraid S=X T=V FEAR; 97 shaken S=V; 99 afraid S=X FEAR; 105 shaken S=T; 107 briefing S=B T=Y;
109 briefing S=Y; 111 asking S=T; 113 tense S=R FEAR; 115 insistent S=L; 117 briefing S=R FEAR; 121 hushed S=KO; 133 afraid S=X FEAR; 135 angry S=X FEAR; 137 angry S=X FEAR;
141 flat S=V FEAR; 143 commanding S=R; 147 commanding S=B NOKILL; 151 afraid S=L; 153 commanding S=R; 157 angry S=T NOKILL; 159 tense S=R; 161 angry S=V; 167 angry S=X FEAR;
171 commanding S=R; 173 bitter S=L T=V; 175 sharp S=V T=L; 181 afraid S=L; 183 commanding S=R T=L; 185 urgent S=R T=Y; 187 briefing S=Y T=R; 191 afraid S=KO; 193 firm S=V T=KO FEAR;
199 shaken S=X; 211 angry S=T; 213 shaken S=L; 215 flat S=V FEAR; 219 calm S=H; 221 asking S=R T=H; 223 briefing S=H T=R FEAR; 225 sharp S=B T=H; 227 plain S=H T=B; 229 briefing S=Y;
231 briefing S=H; 233 afraid S=R T=H; 235 briefing S=H T=R FEAR; 237 dry S=T; 239 briefing S=H; 241 asking S=L; 243 flat S=V; 245 tense S=R; 247 flat S=H T=R; 249 weary S=R; 251 flat S=H;
255 weary S=R; 257 bitter S=T T=R; 259 evasive S=R T=T SECR; 261 suspicious S=V T=R; 263 evasive S=R T=V SECR; 265 bitter S=L; 267 flat S=B; 269 sharp S=R; 271 weary S=T;
273 suspicious S=KO T=R; 277 evasive S=R SECR; 287 evasive S=R SECR; 289 warm S=V T=R; 291 evasive S=R T=V SECR; 293 bitter S=T T=R; 295 pleading S=R T=T; 307 weary S=A SECR;
321 defiant S=A SECR; 335 weary S=DN WHATIF; 339 weary S=DN WHATIF; 351 formal S=X; 355 formal S=X INST; 359 formal S=X INST; 361 angry S=V INST; 363 angry S=B INST; 365 bitter S=R INST;
369 grieving S=X INST,GRIEF; 373 grieving S=X INST; 377 formal S=W IMP; 381 formal S=X IMP; 383 shaken S=B IMP; 385 bitter S=L; 387 bitter S=V IMP; 389 tense S=R FEAR; 391 flat S=B FEAR;
393 bitter S=V FEAR,INST; 397 formal S=WH IMP; 399 flat S=T; 401 gentle S=V T=T; 403 angry S=T T=V; 409 worried S=LT T=T; 411 bitter S=T T=LT; 413 gentle S=LT T=T; 415 urgent S=T T=LT;
417 asking S=LT T=T; 419 afraid S=T T=LT; 421 defiant S=LT T=T; 423 angry S=T T=LT IMP; 425 plain S=LT T=T; 427 afraid S=T T=LT; 431 reassuring S=LT T=T; 433 pleading S=T T=LT; 435 warm S=LT T=T""")
sys.exit(1 if done() else 0)
