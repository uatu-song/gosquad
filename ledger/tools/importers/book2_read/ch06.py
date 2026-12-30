"""Book 2 draft, chapter 6 "Rest and Recovery". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "06"

define("THREADS", "code", "THR-BEN-GRIEF-FOR-SARAH", "Ben's grief for Sarah and his faith in the system")
define("THREADS", "code", "THR-BEN-KAIN-INVESTIGATION", "Ben's case against Kain")
define("KNOWLEDGE", "secret", "SEC-LETA-IS-BEING-HARASSED", "Leta is getting coordinated threats")
define("KNOWLEDGE", "secret", "SEC-HOW-SARAH-DIED", "how Ben's wife Sarah died")
define("ITEMS", "code", "ITM-SARAH-PHOTO-IN-BEN-WALLET", "the candid photo of Sarah in Ben's wallet")
define("ITEMS", "code", "ITM-SARAH-TEA-AND-MUG", "Sarah's tea and mug in Ben's cabinet")
define("ITEMS", "code", "ITM-LETA-PHONE", "Leta's phone with the threats on it")
define("ITEMS", "code", "ITM-BEN-KAIN-FILES", "Ben's Kain investigation files")

POV("Tess scene 1; Ben scene 2 (close third, with narrator asides)", "past", "Tess unlocked the apartment door at 7 PM, still in her work clothes", "")
CHN("pov-scene", "Ben's apartment was everything a military man's home should be.", "Scene 2: Ben")
WHEN("\"Patrol went sideways yesterday. Mob attack.\"", "the day after the mob attack, 7 PM")
WHEN("No one had answered in eight months.", "eight months since Sarah died")
WHEN("\"Eighteen in two months. And he WANTS to help.\"", "Korede turns eighteen in two months")

T("THR-TESS-AND-LETA", "advances", "Tess's arm around Leta, Leta's head on her shoulder.", "An evening at home; Thai food; Korede joins. Leta asks about Go Squad openly.")
T("THR-LETA-TARGETED", "advances", "\"Three new burner accounts today.\" Korede said it before he could stop himself.", "Coordinated online harassment of Leta's organizing; Tess says document everything.")
T("THR-LETA-TARGETED", "advances", "Outside the apartment window, visible from the street, a figure watched. Phone in hand. Taking photos.", "Someone photographs the apartment.")
T("THR-BEN-GRIEF-FOR-SARAH", "opens", "He touched the mug and broke down properly.", "Eight months of avoidance crack; he knows the investigation is a way not to feel.")
T("THR-BEN-GRIEF-FOR-SARAH", "advances", "The system had killed his wife. The institutions had failed.", "His conservative faith in the system is failing; the reckoning is 'months away'.")
T("THR-BEN-KAIN-INVESTIGATION", "opens", "Kain investigation. Tank Kain massacre evidence. Timeline charts. Connection maps.", "He cross-references Kain events with riot locations.")
T("THR-TESS-FRAGILITY", "advances", "\"I'm always worried. It's kind of my thing.\"", "Tess's worry for Leta.")
T("THR-FEAR-AMPLIFIED-CROWDS", "advances", "Fear is a weapon. And someone just armed up.\"", "Tess links the harassment to the fear campaign.")

K("SEC-LETA-IS-BEING-HARASSED", "T", "learns", "\"Three TODAY?\"", "Korede lets it slip; Leta had kept it from her.")
K("SEC-LETA-IS-BEING-HARASSED", "KO", "knows", "\"I've been helping block them.\"", "He has been blocking accounts for her.")
K("SEC-TESS-IS-GLOOM-GIRL", "LT", "knows", "\"Speaking of paying attention—anything interesting with Go Squad?\"", "In this chapter Leta talks with Tess about Go Squad as known.")
K("SEC-TESS-IS-GLOOM-GIRL", "KO", "knows", "\"So Tess, Go Squad stuff still weird?\" Korede asked, mouth full.", "In this chapter Korede asks her about Go Squad at dinner.")
K("SEC-HOW-SARAH-DIED", "READER", "learns", "She tried to de-escalate. Got caught in the stampede.", "Draft: died in a stampede at a protest that turned violent, eight months ago, while Ben was across town. (CLAUDE.md canon warning: cause of death unspecified, never invent.)")
K("SEC-SOMETHING-AMPLIFIES-FEAR", "LT", "learns", "\"Someone's making people afraid. Weaponizing fear.\"", "Tess tells Leta and Korede.")

I("ITM-SARAH-PHOTO-IN-BEN-WALLET", "introduced", "Photo of Sarah. Not the wedding photo—too formal. A candid shot. Her laughing.", "Ben", "Hidden wallet compartment.")
I("ITM-SARAH-TEA-AND-MUG", "introduced", "Sarah's favorite tea was still there.", "Ben's kitchen", "He can't use it or throw it away.")
I("ITM-LETA-PHONE", "used", "Leta sighed but handed over her phone.", "Leta", "Slurs and threats from burner accounts.")
I("ITM-BEN-KAIN-FILES", "introduced", "His desk was buried in files.", "Ben", "Kain investigation on his bedroom desk.")

HL("B", "mental", "Not crying—gasping. Drowning. Eight months of suppressed grief hitting all at once.", "Breaks down on the kitchen floor; work as avoidance is failing")
HL("B", "exhaustion", "exhausted, broken, pretending to function", "Works until he passes out")
HL("T", "injury", "\"Bruised. Nothing serious. We got out.\"", "Bruised from the mob")
HL("SR", "death", "Died helping someone else escape.", "Draft: died in a protest stampede eight months ago. (CLAUDE.md: cause unspecified, never invent.)")
HL("LT", "mental", "I'm not stopping because some assholes discovered Twitter.\"", "Under coordinated harassment; refuses to stop")

CS("T", "Tess unlocked the apartment door at 7 PM, still in her work clothes", "Home from a day shift at a gentleman's club; dinner with Leta and Korede; learns of the harassment.", "tracking the harassment as a pattern", "their apartment")
CS("LT", "\"Define 'actual food.'\" Leta's voice came from the couch, laptop open on her knees.", "Building a coalition between sex worker rights and trans advocacy networks; hides the threats until Korede tells.", "being photographed from the street", "their apartment")
CS("KO", "Key in the door. Korede entering with his backpack.", "Helps Leta with outreach and blocks the accounts; tells Tess.", "", "their apartment")
CS("B", "He stood in the doorway after the CADENS debrief, still in tactical gear, and didn't want to enter.", "Works the Kain case three hours; sees a woman in riot footage who looks like Sarah; breaks down; goes back to work.", "knows the work is avoidance", "his apartment")
RL("T", "LT", "The kind that came from years of this", "Years together.")
RL("LT", "KO", "\"I'm not alone. Korede's been helping with outreach.\"", "Her brother helps with outreach.")
RL("B", "SR", "They disagreed on almost everything—he was conservative, she was activist—but they talked.", "She was changing him; he is 'half-changed, half-conservative, fully broken'.")
RL("B", "R", "Ruth checking in—she did that, noticed who was struggling.", "Ruth texts; he answers 'Processing. Talk tomorrow?'")
CF("T", "occupation", "the day shift dress code that marked her as professional rather than available", "Works day shifts at a gentleman's club; listens to what regulars let slip.")
CF("LT", "occupation", "Sex worker rights coalition connecting with trans advocacy networks.", "Organizer: mutual aid, de-escalation training, safe houses, legal support.")
CF("LT", "home", "The apartment was small but lived-in. Organizing posters on the walls", "Shares a small apartment with Tess.")
CF("KO", "age", "\"Eighteen in two months. And he WANTS to help.\"", "Seventeen; eighteen in two months.")
CF("B", "home", "Clean lines, everything in its place", "Lives alone; a single plate and mug; photos taken down.")
CF("B", "other", "Ben's conservative ideology had always said the system worked if you worked hard enough.", "Conservative; trusts institutions.")
CF("SR", "occupation", "Activist. Community organizer.", "Draft: activist, community organizer.")

H("GRIEF", "dramatized", "This was what he did instead of feeling anything.", "Work instead of grief.")
H("INST", "stated", "The system had killed his wife. The institutions had failed.", "Ben's faith.")
H("AV", "dramatized", "He knew it was avoidance. Knew it wouldn't work. Did it anyway", "Avoidance, known.")
H("FEAR", "stated", "Fear is a weapon. And someone just armed up.\"", "Tess.")
H("ORD", "dramatized", "\"So what, I should stop? Stay quiet?\"", "Leta.")
H("FIX", "stated", "I'm saying you don't have to do it alone.\"", "Tess to Leta.")

FC("b2d-korede-age", "Korede's age", "seventeen; eighteen in two months", "\"Eighteen in two months.")
FC("b2d-since-sarah", "Time since Sarah died", "eight months", "No one had answered in eight months.")
FC("b2d-burner-accounts", "Burner accounts harassing Leta", "three new ones in a day", "\"Three new burner accounts today.\"")

PR("b2d-figure-photographing-leta", "Someone photographs Tess and Leta's apartment from the street", "Outside the apartment window, visible from the street, a figure watched.")
PR("b2d-harassment-just-beginning", "The harassment of Leta will escalate", "The harassment was just beginning.")
PR("b2d-ben-reckoning-months-away", "Ben's reckoning with the system is still coming", "that reckoning was still coming, months away")
PR("b2d-if-evidence-cannot-catch-kain", "If perfect evidence can't catch Kain, Sarah's death is meaningless to Ben", "if perfect evidence couldn't catch Kain, then Sarah's death was truly meaningless")
PR("b2d-tess-club-intel", "Tess hears things from day-shift regulars", "Plus day shift regulars? They talk. I learn things.\"")

LABR(7, 227, "plain")
LAB("""7 warm S=T T=LT; 11 dry S=LT T=T; 15 teasing S=T T=LT; 17 joking S=LT T=T; 19 teasing S=T T=LT; 21 warm S=T T=LT; 23 flat S=LT T=T; 25 teasing S=T T=LT; 27 amused S=LT T=T;
31 warm S=T T=LT; 33 amused S=LT T=T; 35 fond S=T T=LT; 37 earnest S=LT T=T; 41 earnest S=LT T=T ORD; 43 worried S=T T=LT FIX; 45 defensive S=LT T=T; 47 gentle S=T T=LT FIX;
49 warm S=LT T=T; 51 asking S=T T=LT; 53 firm S=LT T=T; 55 worried S=T T=LT; 59 gentle S=LT T=T; 61 dry S=T T=LT; 63 reassuring S=LT T=T; 65 warning S=T T=LT IMP; 67 defiant S=LT T=T ORD;
69 tender S=T T=LT; 71 firm S=LT T=T; 73 tender S=T T=LT; 75 teasing S=LT T=T; 79 asking S=LT T=T; 81 weary S=T T=LT; 83 asking S=LT T=T; 85 dry S=T T=LT; 87 amused S=LT T=T;
89 joking S=T T=LT; 91 asking S=LT T=T; 93 dry S=T T=LT; 95 worried S=LT T=T; 97 briefing S=T T=LT; 99 plain S=LT T=T; 101 dry S=T T=LT; 103 asking S=LT T=T; 105 dry S=T T=LT SURV;
107 teasing S=LT T=T; 109 dry S=T T=LT; 111 asking S=LT T=T; 113 careful S=T T=LT; 115 worried S=LT T=T; 117 reassuring S=T T=LT; 119 asking S=LT T=T; 121 briefing S=T T=LT FEAR;
123 tense S=LT T=T FEAR; 125 briefing S=T T=LT FEAR; 127 tense S=LT T=T; 129 firm S=T T=LT; 133 joking S=KO; 135 teasing S=T T=KO; 137 teasing S=LT; 141 bright S=KO; 143 teasing S=LT T=KO;
145 joking S=KO T=LT; 149 asking S=KO T=T; 151 dry S=T T=KO; 153 asking S=KO T=T; 155 flat S=T T=KO FEAR; 157 shaken S=KO; 159 tense S=T FEAR; 163 asking S=T T=LT; 165 evasive S=LT T=T SECR;
167 worried S=KO T=LT; 169 sharp S=T; 171 evasive S=LT SECR; 173 confessing S=KO T=T; 175 sharp S=T; 177 sharp S=LT T=KO; 179 insistent S=KO T=LT; 181 commanding S=T T=LT;
185 tense S=T T=LT; 187 weary S=LT T=T; 189 firm S=T T=LT; 191 defiant S=LT T=T ORD; 193 careful S=T T=LT; 195 asking S=LT T=T; 197 tense S=T T=LT FEAR; 199 asking S=LT T=T;
201 tense S=T T=LT FEAR; 205 asking S=LT T=T; 207 briefing S=T T=LT; 209 asking S=LT T=T; 211 firm S=T T=LT; 213 teasing S=LT T=T; 215 dry S=T T=LT; 217 teasing S=LT T=T;
221 tender S=LT T=T; 223 tender S=T T=LT; 225 teasing S=LT T=T; 227 tender S=T T=LT WORTH; 245 flat S=B GRIEF; 281 grieving S=B GRIEF;
329 warm S=R T=B; 331 quoted S=B; 333 quoted S=B; 335 quoted S=B; 337 weary S=B T=R; 339 warm S=R T=B""")
sys.exit(1 if done() else 0)
