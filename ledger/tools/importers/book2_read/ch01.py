"""Book 2 draft, chapter 1 "The Riot". Read in full 2026-12-26. Every row cites its page line."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "01"

define("THREADS", "code", "THR-ISAIAH-BENNETT-PROTESTS", "the Isaiah Bennett protests and the riot")
define("THREADS", "code", "THR-PAID-PROVOCATEURS", "who paid the professional agitators")
define("THREADS", "code", "THR-EM-ANOMALY-GENEVA-AND-KAIN", "the EM readings when Geneva and Kain are in one room")
define("THREADS", "code", "THR-CADENS-RETAINER", "the Go Squad on retainer for CADENS")
define("THREADS", "code", "THR-DANIEL-FARAH", "Daniel Farah, the one who died")
define("THREADS", "code", "THR-WATCHER-ON-THE-ROOFTOP", "the figure in purple light on the rooftop")
define("THREADS", "code", "THR-ACADEMY-REOPENING", "what becomes of Firas's academy")
define("THREADS", "code", "THR-AR-RYU-AND-THE-UPLOAD", "AR-Ryu and what real Ryu receives")
define("KNOWLEDGE", "secret", "SEC-RIOT-WAS-ORCHESTRATED", "the riot was started by paid professionals")
define("KNOWLEDGE", "secret", "SEC-RYU-GETS-AR-RYU-UPLOADS", "real Ryu receives everything AR-Ryu witnessed")
define("KNOWLEDGE", "secret", "SEC-WATCHER-ON-THE-ROOFTOP", "someone in purple light watches the penthouse")
define("KNOWLEDGE", "secret", "SEC-WHY-LEAH-TOOK-SELF-DEFENSE", "why Leah came to Firas's self-defense classes")
define("ITEMS", "code", "ITM-TEAM-HUD-FEEDS", "the team's HUD and drone feeds")
define("ITEMS", "code", "ITM-CADENS-GEAR-ON-THE-TEAM", "CADENS gear the team wears (mag-lock boots, medical sensors)")
define("ITEMS", "code", "ITM-TESS-EM-DETECTOR", "Tess's home-modded EM device")
define("ITEMS", "code", "ITM-AUTOINJECTOR", "the treatment autoinjector")
define("THEMES", "code", "THM-BOTH-AND", "Both/And: holding two true things at once", status="candidate")

POV("Ahdia (close third) for scenes 1-3 and 4; Leah (close third) for scene 3.5", "past", "Ahdia shifted in her chair, pulling her hoodie tighter around herself.", "Draft gives Ahdia interior scenes. Scene 3.5 is Leah's.")
CHN("pov-scene", "Leah had been sitting in the release area for three hours.", "Scene 3.5: Leah")
WHEN("6:47 PM.", "evening of the Isaiah Bennett protest; trouble starts 6:47 PM")
WHEN("You've been out about four hours.", "same night, about four hours after the freeze")
WHEN("what else was she supposed to do with her brain at 7 AM in county lockup?", "morning after the riot, 7 AM")
WHEN("The memorial's in three days", "the memorial is three days after the morning after")
WHEN("There's a debate in three days. Geneva versus Kain.", "a Geneva/Kain debate three days after the penthouse meeting")
WHEN("they'd stolen their gear from six months ago", "the team took CADENS gear six months before this chapter")

# places
LC("LOC-PENTHOUSE", "event", "The penthouse was cold—she kept it that way, easier to stay awake", "Draft: Ahdia runs comms from the penthouse, four drone feeds on a wall of screens. (Ruling of 2026-12-26 moves this to the MCC.)")
LC("LOC-PENTHOUSE", "what", "Best view in Caledonia. Her parents had paid for it", "Floor-to-ceiling balcony doors; best view in Caledonia; paid for by her parents.")
LC("LOC-PENTHOUSE", "event", "\"Use the penthouse,\" she'd said, like a person who has people over.", "Draft: the team meets here at her invitation.")
LC("LOC-CADENS-HQ", "event", "\"Hey. You're at CADENS.\"", "Ahdia wakes in CADENS medical four hours after the freeze.")
LC("LOC-ACADEMY", "what", "The Bacchus Academy of Movement Arts looked wrong in daylight.", "Draft name: the Bacchus Academy of Movement Arts.")
LC("LOC-ACADEMY", "event", "A handwritten sign that said CLOSED UNTIL FURTHER NOTICE in Ruth's careful handwriting.", "Closed, chained, sign in Ruth's handwriting.")
LC("LOC-ACADEMY", "what", "Tuesday and Thursday evenings, 7 to 9, Firas's self-defense classes in the back studio", "Firas taught self-defense Tue/Thu 7 to 9 in the back studio; let Victor use the community room free.")

# threads
T("THR-ISAIAH-BENNETT-PROTESTS", "opens", "Signs bobbing like a sea of cardboard: *Justice for Isaiah. Say His Name. Black Lives Matter.*", "Two thousand people at a peaceful protest; the team is there as protective presence.")
T("THR-ISAIAH-BENNETT-PROTESTS", "turns", "Then the line charged.", "After a thrown bottle the police line charges with no warning.")
T("THR-ISAIAH-BENNETT-PROTESTS", "advances", "what we saw tonight was the failure of leadership to protect our citizens", "Kain campaigns on the riot the same night.")
T("THR-PAID-PROVOCATEURS", "opens", "\"Because they're not protesters.\" Ben's crosshairs tracked one of them. \"Professional agitators. I've seen this before.\"", "Black bloc figures move in coordination; military-grade smoke.")
T("THR-PAID-PROVOCATEURS", "advances", "same boots on four different guys. Tactical footwear, not protest gear.", "Ben's evidence: same boots, formation, access to police response schedules.")
T("THR-PAID-PROVOCATEURS", "advances", "Ben—keep pulling on the provocateur thread. I want names, funding sources", "Ruth assigns: Ben provocateurs, Tess social media bots, Leah activist networks.")
T("THR-EM-ANOMALY-GENEVA-AND-KAIN", "opens", "I'm getting weird EM interference. The whole plaza.", "Tess's device chirps just before the bottle is thrown.")
T("THR-EM-ANOMALY-GENEVA-AND-KAIN", "advances", "CADENS has been logging anomalous EM readings every time they're in the same room.", "Bourn's reason for hiring the team: readings whenever Geneva and Kain intersect.")
T("THR-EM-ANOMALY-GENEVA-AND-KAIN", "advances", "My Seed reacts to whatever's causing those readings. That's why Bourn wants me there.", "Ahdia is to be the sensor at the debate.")
T("THR-CADENS-RETAINER", "opens", "Instead she's offering repairs. Upgrades. Legitimacy.", "Bourn could have called the gear theft; offers contract work instead.")
T("THR-CADENS-RETAINER", "advances", "we're now on retainer for an organization that operates in the shadows", "The team stays independent and picks its jobs; Ahdia's treatment is part of the deal.")
T("THR-DANIEL-FARAH", "opens", "\"Daniel Farah. Thirty-one. Accountant. He was there with his girlfriend—she's in surgery, but she'll make it.\"", "The one death; trampled near the south barricade before she reached that section.")
T("THR-DANIEL-FARAH", "advances", "Daniel Farah. Thirty-one. Accountant.", "Ahdia repeats it to herself for the rest of the chapter.")
T("THR-WATCHER-ON-THE-ROOFTOP", "opens", "Purple light. Flickering around the figure like lightning that forgot to strike.", "A figure on the roof across the plaza, looking at the penthouse; gone when she looks back.")
T("THR-ACADEMY-REOPENING", "opens", "\"Someone should do something with this place,\" she said.", "Leah and Victor outside the shuttered academy: \"Not yet. But maybe. Someday.\"")
T("THR-AR-RYU-AND-THE-UPLOAD", "opens", "AR-Ryu flickered into existence beside her", "Her HUD projects him in the freeze; she waves a hand through him.")
T("THR-AR-RYU-AND-THE-UPLOAD", "turns", "\"I received the full temporal suspension record, yes. All forty-seven minutes of it.\"", "Real Ryu received the upload and remembers it as himself.")
T("THR-AHDIA-AND-FIRAS", "advances", "She was the reason he wasn't. The reason he couldn't be.", "Guilt: she thinks of herself as his bad replacement.")
T("THR-AHDIA-AND-FIRAS", "advances", "His lips moving over the roar: *Oh hey. I knew you were in there somewhere.*", "The autoinjector's click and hiss throws her back to the singularity.")
T("THR-AHDIA-DECLINE-AND-TREATMENT", "advances", "\"Your baseline dropped to sixty-seven percent.", "89 to 67 in one freeze of forty-seven minutes.")
T("THR-AHDIA-DECLINE-AND-TREATMENT", "advances", "She'll need daily treatments for the next week instead of the usual three-day interval.", "Stabilizing at 68; daily treatment for a week; 0800.")
T("THR-AHDIA-AND-RYU", "advances", "Ryu finally turned. His eyes were red-rimmed. Too bright.", "He watched her nearly kill herself and told her to stop fourteen times.")
T("THR-AHDIA-AND-RUTH", "advances", "You made a deal with the devil to keep me alive. I'm not going to make you feel bad about it.", "Ahdia accepts the price of Ruth's deal.")
T("THR-LEAH-AND-VICTOR", "advances", "Victor's hand found hers on the gear shift. Squeezed.", "Leah waits three hours at lockup, takes his weight, drives him; hands held twice.")
T("THR-POLICE-VS-THE-GO-SQUAD", "advances", "Boot to the chest. He went down hard, phone skittering across concrete.", "Victor, in civilian gear, is beaten by four officers and arrested.")
T("THR-KAIN-RISE-AND-PLANS", "advances", "\"He's campaigning.\" Ben's voice was flat. \"He's literally campaigning on a riot he orchestrated.\"", "Kain's press conference; the team assumes he is behind the riot.")
T("THR-TEAM-WITHOUT-FIRAS", "advances", "The same place she'd been avoiding since Firas disappeared.", "Draft wording for his loss: disappeared, gone.")
T("THR-GO-SQUAD-RULES", "advances", "Ruth's voice in her memory: *Protect civilians. All of them.*", "In the freeze she repositions a protester and a cop so both walk away.")

# knowledge
K("SEC-AHDIA-POWER-IS-LIVE", "TEAM", "knows", "A pause. Ruth knew what that meant. They all did now.", "The whole team knows the power works and what it costs.")
K("SEC-AHDIA-POWER-IS-LIVE", "READER", "learns", "The Seed flaring, frost spreading through her ribs", "First use on the page: she slows time around Leah while FAERIS pushes.")
K("SEC-RIOT-WAS-ORCHESTRATED", "TEAM", "learns", "this was coordinated.", "Ben lays out the evidence in the penthouse.")
K("SEC-RIOT-WAS-ORCHESTRATED", "V", "knows", "\"They did. Professional job. I've seen it before—agent provocateurs, coordinated escalation.", "Victor recognizes the playbook from five years of organizing.")
K("SEC-RYU-GETS-AR-RYU-UPLOADS", "A", "learns", "\"I got the upload.\"", "She had not thought about what real Ryu receives.")
K("SEC-RYU-GETS-AR-RYU-UPLOADS", "Y", "knows", "I told you *fourteen times*, I counted", "He received all forty-seven minutes.")
K("SEC-FIRAS-S-FATE", "Y", "learns", "\"I didn't know,\" he said. \"About Firas. What he did. The upload, it—I saw it. The memory.\"", "Ryu sees her memory of Firas at the singularity through the upload.")
K("SEC-WATCHER-ON-THE-ROOFTOP", "A", "suspects", "She was seeing things.", "She sees the figure and decides she is hallucinating; tells Ruth she is tired.")
K("SEC-WATCHER-ON-THE-ROOFTOP", "TEAM", "does-not-know", "\"Yeah.\" Her voice came out almost normal. \"Just... tired.\"", "She does not tell them.")
K("SEC-WHY-LEAH-TOOK-SELF-DEFENSE", "V", "does-not-know", "Victor didn't push. Didn't ask what \"city safety\" meant", "Leah says only 'city safety'; Firas never asked twice either.")
K("SEC-CADENS", "TEAM", "knows", "CADENS. Director Bourn. The shadow organization they'd stolen their gear from six months ago", "The team knows CADENS and Bourn; they took the gear.")
K("SEC-KAIN-S-DEATH-DOWNTOWN", "T", "believes-false", "\"I swear,\" Tess said, \"I thought we murdered that guy.\"", "The team believed Kain died downtown; he is on TV.")

# items
I("ITM-TEAM-HUD-FEEDS", "introduced", "Four drone feeds tiled across the main display", "Ahdia", "North approach, south approach, main plaza, crowd density; plus each member's HUD feed and a vitals overlay.")
I("ITM-CADENS-GEAR-ON-THE-TEAM", "introduced", "\"Mag-lock soles take adjustment. Give it another week.\"", "team", "Leah has wall-climbing mag-lock boots, Ruth medical sensors.")
I("ITM-CADENS-GEAR-ON-THE-TEAM", "changes", "\"New gear is already on the way,\" she said. \"CADENS-issued. Better than what we stole.", "team", "New issued gear due before the debate.")
I("ITM-TESS-EM-DETECTOR", "introduced", "bulky, home-modded, covered in electrical tape and solder points", "Tess", "Handheld device on her utility belt; chirps at EM interference.")
I("ITM-AUTOINJECTOR", "used", "Picked up the autoinjector—sleek, medical-grade, the click-hiss kind.", "Ruth", "The click and hiss trigger Ahdia's memory of Firas.")
I("ITM-FAERIS-DRONE", "used", "The FAERIS drone pulsed once—reading her iris, calculating depth—and Tess was just *gone*.", "FAERIS", "Reads Tess's wink to place her.")
I("ITM-ACADEMY", "changes", "Dark windows. Chain on the door.", "closed", "Shuttered since Firas was lost.")
I("ITM-AHDIA-PENTHOUSE", "used", "Ruth was in *her* spot on the couch", "Ahdia", "Team meeting; four screens; Kain's press conference on one.")

# powers and mechanics
PW("L", "MEC-TEAM-TRIGGERS", "trigger", "The battle cry came through comms half a second before Ahdia felt the cold hit her chest.", "Leah's trigger is a battle cry. Ahdia slows time around her and FAERIS pushes: sixty feet in about two seconds.")
PW("B", "MEC-TEAM-TRIGGERS", "trigger", "That coiled, athletic stance that said *I'm about to do something physics doesn't approve of*.", "Ben's trigger is the crouch; he clears a forty-foot gap.")
PW("T", "MEC-FAERIS-TELEPORT", "trigger", "Then winked. Left eye.", "Tess's trigger is now a left-eye wink (it used to be the finger); the drone reads her iris for depth.")
PW("A", "MEC-TIME-POWER", "power", "on Leah's feed the world went syrup-slow around her—just her, just that sliver of space—while FAERIS locked on and *pushed*", "Draft: Ahdia powers each teammate's move remotely from her chair; each one sinks the cold deeper.")
PW("A", "MEC-FAERIS-TELEPORT", "power", "\"FAERIS, paint me for translocation. Center of the plaza.\"", "FAERIS translocates her from the penthouse into the plaza.")
PW("A", "MEC-TIME-POWER", "cost", "Blood ran freely from her nose, her ears, and when she touched her face her fingers came away red from her tear ducts too.", "A forty-seven-minute freeze: bleeding from nose, ears and eyes; collapse on release.")
PW("A", "MEC-TIME-POWER", "limit", "She couldn't save them all. She'd known that going in.", "Twenty-four moved to safety; one death she never reached.")
MC("MEC-BASELINE", "what", "*TEMPORAL SUSPENSION ACTIVE. CELLULAR INTEGRITY: 89%.*", "The HUD reports cellular integrity live during a freeze.")
MC("MEC-BASELINE", "what", "Twenty-three points in under an hour", "Ryu's reading of the freeze.")
MC("MEC-CR7", "rule", "daily treatments for the next week instead of the usual three-day interval", "Draft: usual interval three days; daily for a week after the freeze.")
MC("MEC-TIME-POWER", "what", "Time stopped.", "A full stop: gas hangs, a baton hangs six inches from a skull; only she and her blood move.")

# health
HL("A", "baseline", "*TEMPORAL SUSPENSION ACTIVE. CELLULAR INTEGRITY: 89%.*", "89% at the start of the freeze", 89)
HL("A", "baseline", "*CELLULAR INTEGRITY: 86%.*", "86%", 86)
HL("A", "baseline", "*CELLULAR INTEGRITY: 81%.*", "81%", 81)
HL("A", "baseline", "*CELLULAR INTEGRITY: 74%.*", "74% at minute fifteen", 74)
HL("A", "baseline", "\"Cellular integrity at forty percent,\" he said", "AR-Ryu says forty percent at minute thirty-one", 40)
HL("A", "baseline", "*CELLULAR INTEGRITY: 31%.*", "31%", 31)
HL("A", "baseline", "*CELLULAR INTEGRITY: 28%.*", "28%", 28)
HL("A", "baseline", "\"Your baseline dropped to sixty-seven percent.", "Ryu afterwards: baseline 67%", 67)
HL("A", "baseline", "\"Cellular integrity stabilizing at sixty-eight percent.", "stabilizing at 68%", 68)
HL("A", "injury", "She was crying blood.", "bleeding from nose, ears, tear ducts; collapses when time resumes")
HL("A", "mental", "She was gripping Ruth's wrist hard enough to leave marks. Her eyes were wet.", "Flashback to Firas at the autoinjector's sound")
HL("A", "mental", "She didn't sleep.", "Does not sleep; fixed on Daniel Farah")
HL("A", "treatment", "Ryu's got your treatment schedule—0800, don't skip it.", "Treatment at 0800")
HL("V", "injury", "\"Dislocated. They popped it back.\" A pause. \"Eventually.\"", "Left shoulder dislocated in custody; swollen eye; cut temple")
HL("V", "injury", "His ribs were bruised, not broken. The cut on his temple got proper stitches this time.", "Ribs bruised, stitches at the temple")
HL("Y", "mental", "Ryu finally turned. His eyes were red-rimmed. Too bright.", "Shaken by the upload")
HL("L", "status", "Leah at 94—she was a derby jammer, usually sat in the low 60s.", "Resting heart rate low 60s; 94 as the crowd turns")

# character states, relationships, facts about people
CS("A", "Ahdia shifted in her chair, pulling her hoodie tighter around herself.", "Runs overwatch from the penthouse; powers Leah, Ben; translocates into the riot and freezes time for forty-seven minutes; wakes at CADENS; hosts the team; sees the rooftop figure.", "baseline 89 to 68; knows Ryu saw the Firas memory; accepts the CADENS deal", "penthouse; plaza; CADENS medical")
CS("R", "Nightingale was on the south rooftop, elevated position with full sightlines.", "Calls the plays at the protest; treats Ahdia; tells the team about Bourn's offer and has already said yes.", "has made the CADENS deal", "south rooftop; CADENS; penthouse")
CS("B", "Night Knight on the northwest rooftop, prone behind his scope.", "Overwatch; jumps to the western tower; spots the agitators; builds the provocateur evidence.", "assigned the provocateur thread", "rooftops; penthouse")
CS("T", "Tess had her hood up, slouched against a wall like she was waiting for a bus.", "Street level, then rooftop by wink; detects EM interference; extracts Victor's position; traces bot networks.", "assigned the social media thread", "plaza; penthouse")
CS("L", "Leah beside her, arms crossed, trying too hard to look casual.", "Hits the north barricade at speed; spends twelve hours getting Victor out; drives him to the academy and the hospital.", "wants the names of the cops who beat him; assigned activist networks", "plaza; county lockup; academy; hospital; penthouse")
CS("V", "Victor had insisted on civilian gear tonight—no suit, no mask, just a discreet earpiece.", "With the organizers in civilian gear; gets an elderly woman out; beaten by four officers; a night in county lockup.", "dislocated shoulder, bruised ribs, stitches", "plaza; county lockup; academy; hospital; penthouse")
CS("Y", "Ryu was at a console across the room.", "Works her numbers at CADENS; admits he got the upload.", "saw the Firas memory", "CADENS medical")
CS("H", "Director Bourn stepped into the room, tablet in hand, already reading something on the screen.", "Wants a debrief on the agitators; offers the team contract work.", "", "CADENS medical")
CS("KO", "Leta's little brother. Seventeen, maybe eighteen.", "At the protest filming speeches; frozen mid-sprint toward a gas canister; Ahdia drags him clear.", "alive because of Ahdia; does not know it", "plaza")
CS("K", "Press conference. The riot still smoking in the B-roll behind him", "Campaigns on the riot the same night.", "", "TV")
RL("L", "V", "He leaned into her when she got close, just slightly", "She carries his weight; he lets her, which scares her. Hands held twice.")
RL("A", "R", "Added *bruised my best friend* to the list of things she'd done today.", "Ahdia calls Ruth her best friend.")
RL("A", "Y", "He remembered it as *him*.", "He lived the freeze as himself, unable to stop her.")
RL("L", "F", "Just like Firas hadn't.", "Leah took Firas's self-defense classes for two years; he never pressed her for why.")
RL("V", "F", "\"He used to let me use the community room for organizing meetings. Free of charge.", "Firas gave Victor the community room for organizing.")
RL("T", "A", "\"Saying screw you is more your thing than mine, Auerbach.\"", "Banter with an edge; Tess starts to apologize.")
RL("KO", "LT", "Leta's little brother.", "Korede is Leta's younger brother.")
CF("V", "other", "Krav Maga. Economy of motion.", "Fights with Krav Maga.")
CF("V", "occupation", "Five years doing this work", "Five years of organizing work.")
CF("L", "occupation", "Desmond from the ACLU who came into her coffee shop every morning for a cortado", "Works the coffee shop; knows an ACLU lawyer, Desmond, from it.")
CF("L", "other", "Her car was in the far corner because of course it was", "Draft: Leah drives her own car.")
CF("F", "age", "Firas Bacchus. Twenty-three. Her little brother.", "Draft says twenty-three (Book 1 ruled age: twenty-five).")
CF("KO", "age", "Leta's little brother. Seventeen, maybe eighteen.", "Seventeen, maybe eighteen (Ahdia's guess).")
CF("Y", "body", "the slightly crooked ones he never quite fixed", "Glasses, slightly crooked; drums his fingers when deep in data.")
CF("A", "family", "Her parents had paid for it, back when her parents were alive to pay for things.", "Draft: the penthouse was paid for by her parents.")
KS("A", "knows", "One person died while she was freezing time for forty-seven minutes.", "One died: Daniel Farah.")
KS("A", "does-not-know", "Who stands on a rooftop in the dark with purple lightning?", "Who the rooftop figure is.")

# themes
H("COST", "dramatized", "\"Then I burn out saving people instead of watching them die from a penthouse.\"", "She spends herself knowingly.")
H("WORTH", "stated", "The thought settled in her chest like it belonged there. *You're not a teammate. You're a replacement. A bad one.*", "Her worth measured against Firas.")
H("BOTH", "stated", "Both/and.", "She saves the protester and the cop.")
H("FIX", "dramatized", "It wasn't enough. It was never going to be enough.", "Twenty-four saved and she counts the one.")
H("INST", "dramatized", "\"The cops did what cops do.\"", "Police charge a peaceful crowd; the system makes Leah wait.")
H("FEAR", "dramatized", "*Leadership. Safety. Order.* Words that meant nothing, words that meant everything", "Kain sells the riot as a reason for order.")
H("GRIEF", "dramatized", "Two people who'd lost something they couldn't name", "Leah and Victor outside the academy.")
H("ORD", "dramatized", "\"That the neighborhood would be pissed if I stopped.\"", "Why Victor keeps organizing.")
H("SURV", "dramatized", "\"They definitely will,\" Ben said. \"I'll find them.\"", "CADENS gear will carry trackers.")

# hard facts
FC("b2d-protest-crowd-size", "Crowd at the Isaiah Bennett protest", "two thousand, maybe more", "Two thousand people, maybe more. Signs bobbing")
FC("b2d-riot-start-time", "When the police line's behavior changes", "6:47 PM", "6:47 PM.")
FC("b2d-freeze-length", "Length of Ahdia's freeze at the riot", "forty-seven minutes (she had promised forty-seven seconds)", "One person died while she was freezing time for forty-seven minutes.")
FC("b2d-freeze-saved", "People Ahdia moved to safety in the freeze", "twenty-four by her count in the freeze; Ruth says twenty-three", "Twenty-four people. She'd saved twenty-four people")
FC("b2d-freeze-saved-ruth", "People alive because of the freeze, per Ruth", "twenty-three", "\"Twenty-three people are alive because of you.")
FC("b2d-baseline-before-riot", "Ahdia's cellular integrity before the riot freeze", "89%", "*TEMPORAL SUSPENSION ACTIVE. CELLULAR INTEGRITY: 89%.*")
FC("b2d-baseline-after-riot", "Ahdia's baseline after the riot freeze", "67%, stabilizing at 68%", "\"Your baseline dropped to sixty-seven percent.")
FC("b2d-daniel-farah", "Daniel Farah", "thirty-one, accountant, trampled near the south barricade", "\"Daniel Farah. Thirty-one. Accountant. He was there with his girlfriend")
FC("b2d-gear-stolen-when", "When the team took CADENS gear", "six months before chapter 1", "they'd stolen their gear from six months ago")
FC("b2d-treatment-interval", "Usual treatment interval", "every three days; daily for the week after the riot", "daily treatments for the next week instead of the usual three-day interval")
FC("b2d-ryu-stop-count", "Times AR-Ryu told her to stop", "fourteen", "I told you *fourteen times*, I counted")
FC("b2d-leah-resting-heart-rate", "Leah's resting heart rate", "low 60s", "usually sat in the low 60s")
FC("b2d-leah-classes", "Leah's classes with Firas", "Tuesday and Thursday evenings, 7 to 9, for two years", "Tuesday and Thursday evenings, 7 to 9")
FC("b2d-ahdia-out-cold", "How long Ahdia was out after the freeze", "about four hours", "You've been out about four hours.")

# setups (open; only Joe labels them)
PR("b2d-em-interference-at-the-riot", "EM interference over the whole plaza just before the violence starts", "I'm getting weird EM interference. The whole plaza.", "Later tied by Bourn to Geneva and Kain being in one room.")
PR("b2d-behavior-spreading-through-crowd", "Something behavioral moves through the crowd and the police before anyone throws anything", "Something's moving through the crowd. Not physical—behavioral. It's spreading.", "The team's heart rates climb first; Ben snaps.")
PR("b2d-who-funds-the-provocateurs", "Someone with money, training and access to police schedules staged the riot", "\"Military-grade,\" Ben said. \"Someone's funding this.\"")
PR("b2d-purple-figure-on-the-rooftop", "A figure wrapped in purple light watches the penthouse and vanishes", "Purple light. Flickering around the figure like lightning that forgot to strike.")
PR("b2d-cops-names", "Leah wants the names of the officers who beat Victor", "\"I want their names.\"")
PR("b2d-academy-someday", "Leah and Victor may reopen the academy", "\"Not yet,\" he said. \"But maybe. Someday.\"")
PR("b2d-why-leah-came-to-class", "Leah never said why she took self-defense", "\"City safety.\" She shrugged, the same shrug she'd given Firas two years ago.")
PR("b2d-cadens-trackers-in-new-gear", "CADENS gear will carry tracking devices", "\"I'm sure they won't install tracking devices or anything.\"")
PR("b2d-debate-as-first-deployment", "The Geneva/Kain debate is the team's first CADENS deployment, with Ahdia as the sensor", "\"There's a debate in three days. Geneva versus Kain.")
PR("b2d-memorial-in-three-days", "A memorial in three days where Geneva and Kain both speak", "\"The memorial's in three days,\" Leah said")
PR("b2d-ryu-saw-the-firas-memory", "Ryu has seen her memory of Firas at the singularity", "The upload, it—I saw it. The memory.")

LAB("""24 joking S=A; 28 reassuring T=A; 30 bitter INST; 42 briefing; 46 plain; 48 warm ORD; 50 warm; 52 dry; 54 plain; 56 dry; 58 teasing; 60 dry;
76 tense; 78 tense; 82 asking; 84 tense; 88 tense INST; 94 joking S=A T=B; 96 sharp; 124 urgent FEAR; 126 urgent; 128 commanding; 132 urgent;
134 commanding S=R T=L INST; 150 commanding S=R T=B; 160 calm S=B; 166 commanding S=R T=T; 172 amused; 174 teasing; 176 dry; 178 teasing; 180 sharp;
186 apologetic; 190 tense; 194 urgent S=L; 198 tense; 200 joking; 202 tense; 204 joking; 206 tense; 208 shaken; 210 commanding; 222 urgent INST;
226 bitter INST; 228 bitter IMP; 234 urgent; 236 tense; 238 dry; 240 dry; 244 commanding; 246 defiant ORD; 248 urgent; 250 defiant; 252 dry;
262 afraid; 268 urgent; 274 briefing; 276 asking; 278 sharp; 280 plain; 288 tense INST; 290 sharp; 292 plain; 300 tense; 302 dry; 304 tense;
318 resolved COST; 322 warning S=R; 324 resolved COST; 328 resolved; 336 pleading; 338 sharp S=A; 348 urgent; 352 warning COST; 354 defiant COST,WORTH S=A;
358 commanding S=R; 362 plain; 364 plain; 422 warm; 432 joking COST; 488 dry BOTH; 512 weary COST; 524 warning COST S=AR-Ryu T=A; 526 weary S=A T=AR-Ryu;
528 warning S=AR-Ryu T=A; 532 warning S=AR-Ryu T=A; 534 weary S=A; 544 exasperated S=A T=KO; 556 joking S=A T=KO; 572 warning S=AR-Ryu; 574 pleading S=A T=AR-Ryu COST;
594 afraid S=R; 614 weak S=A T=R; 616 calm S=R T=A; 618 joking S=A T=R; 620 warm S=R T=A; 626 urgent S=A T=R; 630 firm S=R T=A; 634 asking S=A T=Y;
636 evasive S=Y T=A; 642 formal S=H T=A; 646 dry; 650 insistent S=A T=R; 652 gentle S=R T=A GRIEF; 658 asking S=A T=R; 660 gentle S=R T=A; 668 teasing S=A T=Y;
670 confessing S=Y T=A; 680 shaken S=A T=Y; 684 angry S=Y T=A COST; 692 firm S=R T=A; 708 worried S=R T=A; 710 apologetic S=A T=R GRIEF; 716 gentle S=R T=A;
720 shaken S=Y T=A; 726 grieving S=A T=Y GRIEF; 728 formal S=H T=Y; 732 briefing S=Y T=H; 734 formal S=H T=A; 742 firm S=R T=A; 746 reassuring S=R T=A WORTH;
748 bitter S=A T=R FIX; 754 firm S=R T=A FIX; 780 weary S=V T=L; 782 warm S=L T=V; 786 worried; 788 dry S=V; 792 worried; 794 dry S=V; 800 asking;
802 briefing; 804 asking T=L; 806 briefing; 808 bitter IMP; 810 asking; 812 bitter INST; 816 firm; 818 firm; 820 worried; 822 firm; 826 hushed GRIEF;
842 gentle; 844 grieving S=L GRIEF; 846 fond GRIEF; 848 fond S=L; 850 fond; 854 asking S=L; 856 fond ORD; 860 confessing; 862 gentle; 864 evasive S=L SECR;
866 hushed S=L; 868 hushed S=L SECR; 870 fond S=V T=L; 872 hushed S=L T=V; 876 weary S=V T=L INST; 880 firm S=V T=L ORD; 884 hopeful T=V HOPE; 888 grieving T=V GRIEF;
890 hopeful S=V; 892 uncertain; 896 gentle HOPE; 898 hopeful; 902 firm; 904 plain S=V; 916 briefing; 918 plain; 920 worried; 922 reassuring; 924 dry;
928 cold; 930 asking; 932 cold IMP; 936 gentle; 948 awkward S=A; 960 formal S=K FEAR; 962 dry; 966 bitter IMP; 968 weary; 972 briefing; 974 angry INST;
976 briefing; 980 grieving GRIEF; 984 firm; 986 asking; 988 firm IMP; 990 flat S=A; 992 commanding S=R T=B; 994 plain S=B T=R; 996 commanding S=R T=T;
998 plain; 1000 commanding; 1002 plain; 1004 worried T=R ORD; 1006 firm; 1010 careful; 1014 careful S=R T=TEAM; 1016 dry; 1018 asking; 1020 briefing;
1022 bitter; 1024 firm; 1026 asking; 1028 briefing WORTH; 1030 flat WORTH; 1034 briefing T=TEAM; 1036 flat WORTH; 1040 plain; 1044 worried;
1046 careful; 1048 bitter WORTH,COST; 1050 gentle; 1052 firm COST; 1056 plain; 1058 dry SURV; 1060 dry SURV; 1090 worried; 1098 evasive S=A T=R SECR;
1106 firm S=R T=A; 1110 dry S=A T=R; 1112 amused S=L""")
sys.exit(1 if done() else 0)
