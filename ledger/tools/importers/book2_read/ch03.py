"""Book 2 draft, chapter 3 "The Gaps". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "03"

define("THREADS", "code", "THR-AHDIA-USES-RYU", "Ahdia gets CADENS access through Ryu")
define("THREADS", "code", "THR-RUTH-GRIEF-FOR-FIRAS", "Ruth's grief for Firas")
define("THREADS", "code", "THR-CADENS-TRACKS-AHDIA", "CADENS registers every use of her power")
define("KNOWLEDGE", "secret", "SEC-FIRAS-MEANT-TO-PROPOSE", "Firas had a ring for Ruth")
define("KNOWLEDGE", "secret", "SEC-CADENS-TRACKS-TEMPORAL-SIGNATURES", "CADENS can locate Ahdia whenever she uses her power")
define("ITEMS", "code", "ITM-FIRAS-RING", "the ring in Firas's sock drawer")
define("ITEMS", "code", "ITM-RYU-MEDICAL-CASE", "Ryu's house-call treatment case")

POV("Ahdia (close third) scenes 1-2; Ruth scene 3", "past", "The penthouse felt different in daylight. Smaller, somehow.", "Scene 3 ends with a narrator's look ahead at what Ahdia will hide.")
CHN("pov-scene", "The kettle wasn't boiling because Ruth hadn't turned it on.", "Scene 3: Ruth")
WHEN("eighteen hours later", "eighteen hours after the shooting: the team debrief")
WHEN("The microwave clock said 2:17 AM.", "2:17 AM that night: Ruth and Ahdia in the kitchen")
WHEN("Eight months of walking past his jacket on the chair.", "eight months since Firas was lost")

T("THR-GENEVA-ASSASSINATION", "advances", "\"Sniper nest on the parking structure. Roof access through a standard maintenance hatch—no forced entry.", "Ben's debrief: dust circle, tripod imprint, 7.62 NATO brass, ozone.")
T("THR-GENEVA-ASSASSINATION", "advances", "Ruth stopped pacing. \"Translocation signature.\"", "Ruth names it.")
T("THR-GENEVA-ASSASSINATION", "advances", "\"We're not going to CADENS with this.\"", "Ruth: investigate quietly, tip nobody off.")
T("THR-KAIN-NARRATIVE-MACHINE", "advances", "But the funding trail dead-ends at shell companies.", "Tess needs financial forensics she can't do from a laptop.")
T("THR-AHDIA-USES-RYU", "opens", "Ryu had both.", "Ahdia works out that Ryu has the translocation logs and the financial access the team lacks.")
T("THR-AHDIA-USES-RYU", "advances", "\"I could look into a few things.\" His voice was careful. \"Off the record.\"", "She asks; he agrees off the record. (Joe, 2026-12-25: she gets CR-7 and intel by 'basically extorting Ryu'.)")
T("THR-AHDIA-DECLINE-AND-TREATMENT", "advances", "\"That's extending your cellular viability by approximately 18-24 months.\"", "House-call treatment: scan, injection, monitoring, twenty minutes.")
T("THR-AHDIA-DECLINE-AND-TREATMENT", "advances", "\"Degradation and death are not always synonymous.\"", "Ryu's odd phrasing; he will not meet her eyes.")
T("THR-CADENS-TRACKS-AHDIA", "opens", "\"A flare we can triangulate to within ten meters.", "Every use registers; anyone with the tech can find her.")
T("THR-AHDIA-ISOLATION-AND-WORTH", "advances", "She can't matter without burning the life she needs treatment to extend.", "The cage: tracked, dependent, isolated.")
T("THR-WORLD-NEWS-SEEDS", "opens", "a newscaster was saying something about a dictator in Eastern Europe. Some strongman vanishing without explanation.", "First background seed on the draft page.")
T("THR-RUTH-GRIEF-FOR-FIRAS", "opens", "\"I found a ring. In his sock drawer.\"", "Ruth tries to clear his things for the first time, finds the ring, cries for the first time since.")
T("THR-AHDIA-AND-RUTH", "advances", "\"You're allowed to fall apart.\" Ahdia's voice was awkward, uncertain", "Ahdia witnesses it and stays.")
T("THR-AHDIA-SECRET-CAMPAIGN", "advances", "She didn't know that the woman standing in her kitchen right now was lying about everything except this moment.", "Narrator looks ahead: Ahdia hides something for months while Ruth covers her absences.")
T("THR-CADENS-RETAINER", "advances", "\"We're contractors,\" Ruth said. \"Not family.\"", "No access to CADENS logs.")

K("SEC-FIRAS-MEANT-TO-PROPOSE", "R", "learns", "She'd known what it was before she opened it.", "Finds the velvet box under his wool socks.")
K("SEC-FIRAS-MEANT-TO-PROPOSE", "A", "learns", "\"He was going to propose.\"", "Ruth tells her at 2:17 AM.")
K("SEC-CADENS-TRACKS-TEMPORAL-SIGNATURES", "A", "learns", "\"We're tracking temporal anomalies. Yours happen to be... distinctive.\"", "Ryu tells her during the house call.")
K("SEC-SHOOTER-USED-TRANSLOCATION", "TEAM", "learns", "\"That's my guess. The shooter was there, took the shot, and then—\"", "Ben briefs the whole team.")
K("SEC-BOTS-PRIMED-BEFORE-THE-SHOT", "TEAM", "learns", "\"It pivoted in under a minute.", "Tess briefs the team.")
K("SEC-AHDIA-SECRET-CAMPAIGN", "R", "does-not-know", "She didn't know yet what that trust would cost her.", "Ruth trusts her; the narrator says Ahdia is already hiding things.")
K("SEC-AHDIA-SECRET-CAMPAIGN", "READER", "suspects", "She didn't notice it yet.", "The vanished strongman and 'But she would.'")
K("SEC-AHDIA-DYING", "A", "suspects", "Ahdia caught it. Weird phrasing. \"What does THAT mean?\"", "Ryu separates degradation from death and will not explain.")

I("ITM-FIRAS-RING", "introduced", "Simple ring. Silver band. Small diamond.", "Firas's sock drawer", "Velvet box under wool socks; Ruth puts it back.")
I("ITM-RYU-MEDICAL-CASE", "introduced", "portable synthesis device, scanner, vials that glowed faintly", "Ryu", "Scan, injection, monitoring.")
I("ITM-AHDIA-HUD-VISOR", "described", "\"Your HUD functions in normal time,\" Ryu continued. \"Thermal overlay, electromagnetic scanning, trajectory mapping", "Ahdia", "The HUD works without a freeze.")
I("ITM-AHDIA-PENTHOUSE", "used", "takeout containers stacked on the counter, evidence of someone who hadn't left these rooms in days", "Ahdia", "Debrief and house call.")

MC("MEC-TIME-POWER", "limit", "*Time manipulation doesn't work on dead people.*", "It cannot undo a death.")
MC("MEC-TIME-POWER", "cost", "Each use costs lifespan. Therefore, each use requires justification.", "Ryu's economics.")
MC("MEC-BASELINE", "what", "\"Your human cellular structure is degrading from temporal stress. The treatment counteracts this degradation.\"", "What the number measures: her human cellular structure.")
MC("MEC-CR7", "what", "\"Dr. Carter's breakthrough required adapting isotope delivery systems.", "Draft: Ruth's treatment, delivered by isotope systems; an injection that feels cold, then warm, then nothing.")
MC("MEC-CR7", "limit", "\"I know. Eleven days. You told me.\"", "Draft: without treatment she has eleven days.")
MC("MEC-FAERIS-TELEPORT", "what", "They track translocation signatures globally—who's authorized, when it's deployed, where it pings.", "CADENS logs every translocation.")
PW("A", "MEC-TIME-POWER", "limit", "\"A flare we can triangulate to within ten meters.", "Each use is a locatable flare.")

HL("A", "baseline", "\"Baseline at 71%,\" Ryu said. \"Down from 78% last week.\"", "71%, down from 78% last week (this chapter's numbers)", 71)
HL("A", "treatment", "\"That's extending your cellular viability by approximately 18-24 months.\"", "Treatment extends viability about 18 to 24 months")
HL("A", "treatment", "\"I know. Eleven days. You told me.\"", "Eleven days without treatment")
HL("A", "mental", "\"Isolation exacerbates depression,\" Ryu said quietly. \"Depression exacerbates risk-assessment impairment.\"", "Depressed, isolated; has not left the apartment for non-essentials in a long time")
HL("A", "exhaustion", "Every joint ached—the deep-tissue exhaustion that came from burning frozen time.", "Deep exhaustion after the freezes")
HL("R", "mental", "She was crying. First time since Firas died.", "First tears in eight months; hands shaking")

CS("A", "Ahdia pulled her knees up to her chest.", "Silent through the debrief; works out Ryu has what the team needs; treated at home; asks Ryu for help; stays with Ruth in the kitchen.", "knows CADENS tracks her; has Ryu looking into things off the record", "penthouse")
CS("R", "watching Ruth pace in front of the windows like a general without a map", "Runs the debrief; rules out going to CADENS; finds Firas's ring; breaks down in front of Ahdia.", "has told someone", "penthouse")
CS("B", "Ben straightened from his lean against the counter.", "Briefs the nest evidence.", "", "penthouse")
CS("T", "Tess looked up from her laptop.", "Briefs the bot pivot; needs financial forensics.", "", "penthouse")
CS("Y", "Ryu stood there with a medical case that probably cost more than her first car.", "House call; tells her CADENS tracks her; agrees to look into things off the record.", "has agreed to help outside channels", "penthouse")
RL("R", "F", "\"I was going to tell him I loved him.\"", "Ruth never said it; he had a ring.")
RL("A", "Y", "\"I studied how you think. You process reality through narrative frameworks.", "He studied her media history to talk to her; calls her Ms. Bacchus, then Ahdia at the door.")
RL("A", "R", "Someone she trusted.", "Ruth trusts Ahdia with the ring.")
RL("Y", "R", "Ahdia noticed: Ryu respected Ruth's work.", "Ryu respects Dr. Carter's work.")
CF("B", "occupation", "Former military intelligence", "Draft: former military intelligence.")
CF("Y", "age", "late twenties, maybe early thirties, with the kind of face that looked perpetually concerned", "Late twenties, maybe early thirties.")
CF("R", "home", "His books still stacked on the nightstand in their bedroom—her bedroom now", "Shared a bedroom with Firas; his things are still there.")
KS("A", "knows", "Ben needed translocation logs.", "What the team lacks and that Ryu has it.")

H("FIX", "stated", "\"You're allowed to fall apart.\" Ahdia's voice was awkward, uncertain", "Fall apart and lead, both.")
H("BOTH", "stated", "\"And lead. Both things.\"", "Both things.")
H("COST", "stated", "\"Dr. Carter and I can extend your timeline. But you determine how much timeline we have to work with.\"", "The economics of her power.")
H("WORTH", "dramatized", "She'd used powers to feel useful, not because they were necessary.", "Useful versus worthy.")
H("SURV", "stated", "\"This is not surveillance,\" Ryu said. \"This is protection.", "Tracked for her own good.")
H("GRIEF", "dramatized", "\"And then there wasn't one.\"", "The right moment that never came.")
H("SECR", "stated", "lying about everything except this moment", "What Ahdia's secret will cost Ruth.")

FC("b2d-ch3-baseline", "Ahdia's baseline at the house call", "71%, down from 78% last week", "\"Baseline at 71%,\" Ryu said. \"Down from 78% last week.\"")
FC("b2d-ch3-burn", "Time burned in three days", "fifty minutes; 7% for the crime-scene look", "\"You burned fifty minutes in three days.\"")
FC("b2d-ch3-freeze-length", "Freeze at the memorial as recalled in ch3", "three minutes", "Three minutes frozen yesterday.")
FC("b2d-ch3-nest", "Sniper nest as briefed in ch3", "the parking structure roof; 7.62 NATO; eight hundred meters", "\"Sniper nest on the parking structure.")
FC("b2d-treatment-extension", "What one treatment buys", "about 18 to 24 months of cellular viability", "approximately 18-24 months")
FC("b2d-no-treatment-days", "Survival without treatment", "eleven days", "\"I know. Eleven days. You told me.\"")
FC("b2d-tracking-precision", "CADENS tracking precision", "within ten meters", "triangulate to within ten meters")
FC("b2d-since-firas", "Time since Firas was lost", "eight months", "Eight months of walking past his jacket on the chair.")
FC("b2d-treatment-length", "Length of a house-call treatment", "about twenty minutes", "\"This will take approximately twenty minutes.")

PR("b2d-degradation-not-death", "Ryu: degradation and death are not always synonymous", "\"Degradation and death are not always synonymous.\"", "He will not explain. 'keeping her human for another few weeks' later in the scene.")
PR("b2d-ryu-off-the-record", "Ryu will look into CADENS data for her, off the record", "\"I could look into a few things.\"")
PR("b2d-strongman-vanishes", "A strongman in Eastern Europe vanishes; 'She didn't notice it yet. But she would.'", "Some strongman vanishing without explanation.")
PR("b2d-what-trust-will-cost-ruth", "Narrator: Ahdia will hide things for months while Ruth defends her absences", "What Ahdia was already hiding, would keep hiding, would hide for months")
PR("b2d-firas-ring", "The ring stays in the drawer", "The ring was still there, hidden under wool socks he'd never wear.")
PR("b2d-others-can-track-her", "If CADENS can track her power, others can", "\"Others can too.\"")

LAB("""17 commanding S=R; 21 briefing S=B; 23 plain; 25 briefing S=B; 29 briefing S=B; 31 tense S=R; 33 briefing S=B; 35 asking; 37 bitter S=B; 39 dry; 41 plain S=B;
45 briefing S=T; 47 asking; 49 briefing S=T SURV; 53 shaken S=L; 55 briefing S=T SURV; 57 asking S=V; 59 briefing S=T; 61 tense S=R; 63 weary S=T; 67 briefing S=R; 69 bitter S=B;
71 firm S=R SECR; 73 asking S=B T=R; 75 commanding S=R T=B; 87 gentle S=V T=A; 91 evasive S=A T=V; 93 worried S=R T=A; 95 flat S=A T=R;
121 formal S=Y T=A; 123 dry S=A T=Y; 125 careful S=Y T=A; 127 bitter S=A T=Y; 131 careful S=Y T=A; 133 evasive S=A T=Y; 139 gentle S=Y T=A; 141 dry S=A T=Y; 143 joking S=A T=Y;
145 briefing S=Y T=A; 147 dry S=A T=Y; 149 briefing S=Y T=A; 155 briefing S=Y T=A COST; 157 defensive S=A T=Y; 159 plain S=Y T=A COST; 161 defensive S=A T=Y; 163 careful S=Y T=A COST;
165 defensive S=A T=Y; 167 firm S=Y T=A COST; 171 briefing S=Y T=A; 173 bitter S=A T=Y WORTH; 175 careful S=Y T=A COST; 177 joking S=A T=Y; 179 plain S=Y T=A; 181 joking S=A T=Y COST;
183 dry S=Y T=A; 185 amused S=A T=Y; 187 dry S=Y T=A SURV; 189 shaken S=A T=Y; 191 careful S=Y T=A; 195 gentle S=Y T=A; 201 asking S=A T=Y; 203 briefing S=Y T=A; 205 dry S=A T=Y;
207 formal S=Y T=A; 209 flat S=A T=Y COST; 213 careful S=Y T=A; 215 dry S=A T=Y; 217 evasive S=Y T=A SECR; 219 sharp S=A T=Y; 221 evasive S=Y T=A SECR; 225 careful S=Y T=A SURV;
227 sharp S=A T=Y SURV; 229 careful S=Y T=A; 233 reassuring S=Y T=A SURV; 235 flat S=A T=Y; 237 warning S=Y T=A; 241 gentle S=Y T=A; 245 firm S=Y T=A WORTH; 249 careful S=Y T=A;
251 dry S=A T=Y; 253 gentle S=Y T=A; 257 gentle S=Y T=A; 259 defensive S=A T=Y; 261 firm S=Y T=A COST; 265 firm S=Y T=A COST; 276 careful S=A T=Y; 278 plain S=Y T=A; 280 asking S=A T=Y;
284 evasive S=Y T=A; 286 insistent S=A T=Y; 288 careful S=Y T=A; 290 weary S=A T=Y WORTH; 292 firm S=Y T=A; 294 flat S=A T=Y; 298 grieving S=A T=Y; 300 gentle S=Y T=A;
302 bitter S=A T=Y WORTH; 306 weary S=A T=Y WORTH; 308 reassuring S=Y T=A; 310 flat S=A T=Y WORTH; 314 careful S=Y T=A SECR; 316 hopeful S=A T=Y; 318 careful S=Y T=A; 320 hopeful S=A T=Y;
322 plain S=Y T=A; 326 gentle S=Y T=A; 368 hushed S=A T=R; 372 hushed S=R T=A; 374 plain S=A T=R; 382 flat S=R T=A GRIEF; 386 flat S=R T=A GRIEF; 390 flat S=R T=A; 394 grieving S=R T=A GRIEF;
398 grieving S=R T=A GRIEF; 402 grieving S=R T=A; 404 gentle S=A T=R; 406 grieving S=R T=A GRIEF; 410 pleading S=R T=A; 412 firm S=A T=R; 414 pleading S=R T=A; 416 gentle S=A T=R;
422 grieving S=R T=A GRIEF; 432 apologetic S=R T=A; 434 firm S=A T=R; 438 awkward S=A T=R FIX,BOTH; 440 amused S=R T=A BOTH; 444 gentle S=A T=R FIX; 446 weary S=R T=A; 448 firm S=A T=R; 452 dry S=A T=R""")
sys.exit(1 if done() else 0)
