"""Book 2 draft, chapter 7 "Concerns and Shared Trauma". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "07"

define("KNOWLEDGE", "secret", "SEC-RUTH-READ-THE-CADENS-FILES-ON-MONTANA", "Ruth knows more about Ahdia's parents than she has told her")
define("KNOWLEDGE", "secret", "SEC-AHDIA-NUMBERS-DO-NOT-ADD-UP", "Ahdia's degradation is worse than her story allows")
define("ITEMS", "code", "ITM-RUTH-MEDICAL-BAG", "Ruth's medical bag and portable synthesis kit")
define("THREADS", "code", "THR-RUTH-PARKOUR", "Ruth's rooftop running")

POV("Ruth (close third), both scenes", "past", "Ruth didn't call ahead.", "Ahdia is seen only from outside.")
WHEN("Three days since the mob attack. Three days of Ahdia not answering texts.", "three days after the mob attack, afternoon; the run is that night")
LC("LOC-PENTHOUSE", "what", "TV paused mid-show, takeout containers on every surface", "Ahdia's penthouse: intercom, stairs, clutter, Ryu's kit on the coffee table.")
LC("LOC-CALEDONIA", "event", "Three floors up, she vaulted the railing and caught the drainage pipe", "Ruth runs the rooftops home: water tower, rooftop garden, three more miles.")

T("THR-WHERE-IS-AHDIA", "advances", "Ruth heard the lie. Not a complete lie", "Unannounced visit; Ahdia says treatment knocked her out; Ruth hears the lie and lets it go.")
T("THR-AHDIA-SECRET-CAMPAIGN", "advances", "Two days post-treatment should show cellular repair still active, not this level of temporal stress.", "Her numbers show power use she denies.")
T("THR-AHDIA-AND-RUTH", "advances", "\"I love you, you know. Not romantically. But you're important to me. You matter.\"", "They trade griefs; Ruth says she loves her; Ahdia lies twice.")
T("THR-RUTH-GRIEF-FOR-FIRAS", "advances", "\"He was going to propose,\" Ruth said. \"Did I tell you that? I found a ring. In his sock drawer. After.\"", "First time she tells anyone about the ring.")
T("THR-AHDIA-ISOLATION-AND-WORTH", "advances", "\"Sometimes I think I'm just... performing connection.", "Ahdia on faking connection since her parents vanished.")
T("THR-AHDIA-DECLINE-AND-TREATMENT", "advances", "Ruth watched the readout improve, but not as much as it should have.", "Ruth tops off the treatment at the penthouse.")
T("THR-RUTH-PARKOUR", "opens", "Ruth hit the fire escape at a dead sprint.", "She runs rooftops to think; decides to wait, watch, and check with Ryu.")
T("THR-AHDIA-USES-RYU", "advances", "She'd check with Ryu tomorrow. Compare notes.", "Ruth means to compare notes with Ryu.")

K("SEC-AHDIA-SECRET-CAMPAIGN", "R", "suspects", "Something was happening with Ahdia that went beyond depression.", "The numbers and the practiced evasions.")
K("SEC-AHDIA-NUMBERS-DO-NOT-ADD-UP", "R", "learns", "The readings made her frown.", "Scanner shows temporal stress two days after treatment.")
K("SEC-AHDIA-POWER-IS-LIVE", "R", "suspects", "Ahdia was either burning through power she wasn't admitting to, or something else entirely was happening.", "On the run home.")
K("SEC-FIRAS-MEANT-TO-PROPOSE", "A", "learns", "\"You didn't tell me.\"", "Ruth tells her about the ring.")
K("SEC-RUTH-READ-THE-CADENS-FILES-ON-MONTANA", "R", "knows", "Knew more than she'd ever told Ahdia she knew—CADENS files were thorough.", "")
K("SEC-RUTH-READ-THE-CADENS-FILES-ON-MONTANA", "A", "does-not-know", "Knew more than she'd ever told Ahdia she knew—CADENS files were thorough.", "")

I("ITM-RYU-MEDICAL-CASE", "described", "Ryu's portable synthesis setup, vial empty.", "Ahdia's coffee table", "Left from a visit a day or two before.")
I("ITM-CADENS-MEDICAL-SCANNER", "used", "pulling out her portable scanner—the same tech Ryu used, compact and civilian-approved", "Ruth", "")
I("ITM-RUTH-MEDICAL-BAG", "introduced", "medical bag in hand", "Ruth", "Scanner and portable synthesis equipment.")
I("ITM-FIRAS-RING", "described", "the ring she'd found in his sock drawer", "Ruth's apartment", "")

HL("A", "mental", "\"Depressed. Isolated. The usual.\"", "Depressed and isolated by her own account; the depression is real")
HL("A", "body", "pallor slightly off, micro-tremors in Ahdia's hands, the way she was positioning herself to minimize movement", "Pallor, hand tremors, guarding movement; same clothes for three days")
HL("A", "treatment", "The cold spread first, then warmth. Cellular repair accelerating.", "Treated by Ryu two days ago and topped off by Ruth; improves less than it should")
HL("A", "body", "The injection site was familiar, slightly bruised from recent treatments.", "Bruised injection site")
HL("R", "mental", "*Why couldn't I save him?*", "Grief for Firas; carrying every role")
HL("R", "body", "lungs burning, heart pounding, the good kind of pain that reminded her she was alive", "Fit enough for miles of rooftop running")
PW("R", "MEC-TEAM-TRIGGERS", "what", "swinging her momentum into a wall run that carried her to the adjacent rooftop", "Draft: wall runs, gap jumps, mantles; a route she mapped years ago.")

CS("R", "Ruth stood outside the building in the afternoon sun, medical bag in hand", "Visits Ahdia unannounced, scans her, shares her grief, treats her, runs home across the rooftops.", "knows Ahdia is lying; chooses to wait", "penthouse; rooftops")
CS("A", "Ahdia was on the couch, wearing the same clothes Ruth had seen her in three days ago.", "On the couch; says she slept through the mob attack; says it is just the depression.", "has lied to Ruth's face twice", "penthouse")
RL("R", "A", "\"Because you already know what falling apart looks like.\"", "Ruth can fall apart with her; says 'I love you... not romantically'; stays even when lied to.")
RL("R", "F", "his laugh, his terrible cooking experiments that somehow always tasted better than they looked", "Firas lived in Ruth's apartment; he was going to propose.")
RL("A", "TEAM", "\"Did I?\" Ahdia looked genuinely uncertain.", "Ahdia doubts she ever let the team in.")
CF("R", "home", "The empty apartment waited for her. The one Firas used to fill with his presence", "Lives alone in the apartment Firas shared.")
CF("A", "backstory", "\"Losing them made me stop trusting people,\" Ahdia continued.", "Losing her parents made her a hermit.")
CF("R", "habit", "back when running was about joy instead of escape", "Runs rooftops; has since she moved to the city.")
KS("R", "believes", "For now, she'd trust. But she'd verify.", "Ahdia is hiding something beyond depression.")

H("SECR", "dramatized", "Another lie. Ruth heard it clearly this time.", "Ahdia lies; Ruth lets it stand.")
H("GRIEF", "stated", "\"Because you already know what falling apart looks like.\"", "Shared grief.")
H("WORTH", "stated", "\"We're not performing,\" Ruth said. \"This, right now? This is real.", "Connection as real, not performed.")
H("FIX", "dramatized", "Every role piling up, none of them fitting right.", "Ruth carrying everyone.")
H("COST", "dramatized", "every second I freeze costs me something", "Ahdia on the price of her power.")

FC("b2d-days-since-mob", "Ruth's visit", "three days after the mob attack", "Three days since the mob attack.")
FC("b2d-ahdia-last-treatment-ch7", "Ahdia's last treatment before Ruth's visit", "two days earlier, by Ryu", "\"Two days ago. Ryu came by.\"")
FC("b2d-ahdia-missed-messages", "Messages Ahdia says she woke to", "forty", "Woke up to forty messages and a blood pressure I didn't want to measure.")
FC("b2d-ruth-run-distance", "Ruth's run home", "three more miles from the vent unit", "She had three more miles to home.")

PR("b2d-ruth-will-verify", "Ruth will trust but verify, and compare notes with Ryu", "She'd check with Ryu tomorrow. Compare notes.")
PR("b2d-ahdia-promises-to-reach-out", "Ahdia promises to reach out before it gets worse", "\"I promise.\"")
PR("b2d-numbers-worse-than-they-should-be", "Ahdia's numbers are worse than treatment explains", "The numbers didn't add up. The evasions were too practiced.")
PR("b2d-ruth-knows-montana-files", "Ruth knows more about the parents than she has said", "Knew more than she'd ever told Ahdia she knew")

LAB("""11 weary S=A T=R; 13 firm S=R T=A; 15 surprised S=A T=R; 17 dry S=R T=A; 27 evasive S=A T=R; 29 dry S=R T=A; 31 evasive S=A T=R SECR; 35 careful S=R T=A; 37 joking S=A T=R;
39 dry S=R T=A; 41 weary S=A T=R; 47 asking S=R T=A; 49 plain S=A T=R; 53 asking S=R T=A; 55 evasive S=A T=R SECR; 59 gentle S=R T=A; 63 weary S=A T=R COST; 65 asking S=R T=A;
69 hushed S=A T=R; 71 sharp S=R T=A SURV; 73 guilty S=A T=R; 75 asking S=R T=A; 77 evasive S=A T=R SECR; 83 gentle S=R T=A; 85 flat S=A T=R; 87 firm S=R T=A; 89 flat S=A T=R;
91 firm S=R T=A; 93 bitter S=A T=R COST; 99 grieving S=R T=A GRIEF; 101 surprised S=A T=R; 103 grieving S=R T=A GRIEF; 105 gentle S=A T=R; 107 grieving S=R T=A FIX;
111 grieving S=R T=A GRIEF; 113 gentle S=A T=R; 115 grieving S=R T=A GRIEF; 117 gentle S=A T=R; 119 tender S=R T=A GRIEF; 123 hushed S=A T=R GRIEF; 127 weary S=A T=R GRIEF;
129 gentle S=R T=A; 131 uncertain S=A T=R WORTH; 133 firm S=R T=A; 135 asking S=A T=R; 139 earnest S=R T=A WORTH; 143 gentle S=R T=A SECR; 147 evasive S=A T=R SECR;
153 plain S=R T=A; 155 relieved S=A T=R; 163 earnest S=R T=A; 165 flat S=A T=R; 167 firm S=R T=A; 169 evasive S=A T=R; 171 pleading S=R T=A; 175 evasive S=A T=R SECR;
181 tender S=R T=A WORTH; 185 tender S=A T=R WORTH; 209 remembered S=A SECR; 225 remembered S=F""")
sys.exit(1 if done() else 0)
