"""Book 2 draft, chapter 8 "The First Line Crossed". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "08"

define("THREADS", "code", "THR-KAIN-FUSION-PROJECT", "Kain's fusion reactor, the 'artificial sun'")
define("THREADS", "code", "THR-RYU-FALSIFIES-RECORDS", "Ryu falsifies Ahdia's treatment records")
define("KNOWLEDGE", "secret", "SEC-RYU-FALSIFIES-AHDIA-RECORDS", "Ryu logs Ahdia's emergency treatments as routine")
define("KNOWLEDGE", "secret", "SEC-MOLDOVA-WAS-AHDIA", "the collapsed Moldova arms deal was Ahdia's doing")
define("ITEMS", "code", "ITM-RYU-INTEL-FILE", "the intelligence file Ryu sends Ahdia: coordinates, summary, FAERIS codes")
define("ITEMS", "code", "ITM-EMERGENCY-SYNTHESIS-COMPOUND", "Ryu's stronger emergency compound")
define("ITEMS", "code", "ITM-AHDIA-TV", "Ahdia's television")
LOCDEF = define("LOCATIONS", "code", "LOC-MOLDOVA", "Moldova, the arms transfer point")

POV("Ahdia (close third, interior), all three scenes", "past", "The doorbell rang at 9 AM, exactly when it always did.", "Draft gives Ahdia's interior and shows the campaign begin. Ruled 2026-12-25: the reader is tricked along with the team, and the reveal is how Book 2 ends.")
WHEN("Forty-eight hours later, Ahdia materialized in her apartment and collapsed.", "treatment at 9 AM; the Moldova operation ends forty-eight hours later; scene 3 is that evening")
WHEN("\"The President-elect's big initiative.\"", "Ryu calls Kain the President-elect in this chapter")
LC("LOC-MOLDOVA", "event", "One second in Moldova, frozen time crystallizing around her as she worked", "Ahdia's first intervention: the arms shipment scattered, documents exposed.")
LC("LOC-PENTHOUSE", "event", "Forty-eight hours later, Ahdia materialized in her apartment and collapsed.", "She comes home to the floor; Ryu lets himself in with a key.")
LC("LOC-FUSION-REACTOR", "what", "\"Southwest lab got requisitioned this week. Government project, everyone reassigned or loaned out.\"", "CADENS's southwest lab requisitioned for Kain's stellarator prototype.")

t1 = T("THR-AHDIA-SECRET-CAMPAIGN", "opens", "Everything she needed. Handed to her by someone who should have said no.", "Draft: Ryu mentions an arms shipment during treatment; she asks for coordinates; he sends them with FAERIS access codes.")
over(t1, "T-0590 (ruled: she extorts Ryu into helping with treatments and intel)")
T("THR-AHDIA-SECRET-CAMPAIGN", "advances", "The arms shipment was scattered across three countries now, documents exposed to local journalists", "Moldova: shipment scattered, complicity exposed, militias turn on each other; no attribution.")
T("THR-AHDIA-SECRET-CAMPAIGN", "advances", "She scrolled through them. Sudan. Myanmar. Venezuela.", "The file has more crises; a new intercept is already verified.")
T("THR-AHDIA-USES-RYU", "advances", "the way he always came when she needed him, the way he couldn't quite say no", "She presses on what she has noticed in how he looks at her.")
T("THR-RYU-FALSIFIES-RECORDS", "opens", "\"I'm going to falsify this treatment in the records,\" he said quietly.", "He logs the emergency as routine so Ruth will not see the drop.")
T("THR-AHDIA-DECLINE-AND-TREATMENT", "advances", "Fifty-two percent. She'd been at seventy-three two days ago.", "73 to 52 in one operation; emergency compound brings her to 61 by evening.")
T("THR-KAIN-FUSION-PROJECT", "opens", "\"American Energy Independence Act. Announced it yesterday—artificial sun, American jobs, energy dominance.\"", "Kain promises fusion in ten months where scientists say three years; CADENS is made to help.")
T("THR-WHERE-IS-AHDIA", "advances", "Ahdia typed: *Rough week. Depression bad. Sorry for the silence.*", "She texts Ruth the cover story.")
T("THR-AHDIA-AND-RUTH", "advances", "Ruth. Keeping her alive. Trusting her completely. Being lied to with every message.", "Guilt.")

kr = K("SEC-AHDIA-SECRET-CAMPAIGN", "READER", "learns", "She could stop it.", "Draft: the reader watches the first intervention from inside her head.")
over(kr, "K-0491 (ruled: the reader is tricked into thinking she is down and out); K-0493 (the reveal is how Book 2 ends)")
K("SEC-AHDIA-SECRET-CAMPAIGN", "Y", "knows", "They both knew she wouldn't be investigating. They both pretended otherwise.", "He supplies it knowing what she will do.")
K("SEC-MOLDOVA-WAS-AHDIA", "WORLD", "does-not-know", "No mention of enhanced individuals. No attribution. Perfect intervention.", "The news credits leaks and insiders.")
K("SEC-RYU-FALSIFIES-AHDIA-RECORDS", "Y", "knows", "\"I'll log it as routine treatment. Normal degradation rate. Compound adjustment for optimization.\"", "")
K("SEC-RYU-FALSIFIES-AHDIA-RECORDS", "A", "knows", "\"Okay,\" she said.", "First explicit agreement between them.")
K("SEC-RYU-FALSIFIES-AHDIA-RECORDS", "R", "does-not-know", "\"Ruth monitors your baseline. If she sees a twenty-one point drop and emergency synthesis, she'll ask questions.", "")
K("SEC-AHDIA-SECRET-CAMPAIGN", "R", "does-not-know", "Ruth responded: *I'm here if you need anything. Always.*", "She accepts the depression text.")

I("ITM-RYU-MEDICAL-CASE", "used", "Dr. Ryu Matsuda stood in the hallway with his medical case, CADENS credentials visible on his lanyard.", "Ryu", "Scanner, synthesis device, vials.")
I("ITM-RYU-INTEL-FILE", "introduced", "Message from Ryu: coordinates attached, intelligence summary, FAERIS access codes for international translocation.", "Ahdia's phone and HUD", "Footnotes list other crises.")
I("ITM-EMERGENCY-SYNTHESIS-COMPOUND", "introduced", "Stronger compound than usual—she could tell by the color", "Ryu", "Used on the floor at 52 percent.")
I("ITM-AHDIA-TV", "described", "The news played on the TV she'd left running.", "penthouse", "Runs news of the collapsed arms deal.")
I("ITM-AHDIA-HUD-VISOR", "used", "Her HUD displayed the intelligence summary Ryu had sent.", "Ahdia", "Shows her percentage and the file.")
I("ITM-AHDIA-PHONE", "used", "Her phone showed seventeen missed calls.", "Ahdia", "")

MC("MEC-BASELINE", "number", "\"Seventy-three percent,\" he said. \"Stable from last week.\"", "Draft: 73 percent before Moldova.", )
MC("MEC-BASELINE", "number", "Twenty-one percent burned in a single operation.", "Draft: one long-range operation costs 21 points (73 to 52).")
MC("MEC-BASELINE", "rule", "\"This is critical range. Another five percent and we're looking at permanent degradation.\"", "Draft: 52 is critical range; five more points means permanent degradation.")
MC("MEC-CR7", "rule", "Sit still, let the treatment work, don't use powers for at least an hour afterward.", "Twenty minutes to integrate; no powers for an hour; scheduled every two weeks.")
MC("MEC-CR7", "what", "\"Dr. Carter's synthesis compound is working.\"", "Ruth's synthesis compound holds her stable.")
MC("MEC-FAERIS-TELEPORT", "what", "the nauseating lurch of long-distance jump, eight thousand miles folded into a single step", "Draft: Ahdia jumps to Moldova and back using FAERIS access codes for international translocation.")
MC("MEC-TIME-POWER", "what", "frozen time crystallizing around her as she worked", "She works the whole operation inside frozen time.")

HL("A", "baseline", "\"Seventy-three percent,\" he said. \"Stable from last week.\"", "73 percent at the routine treatment", 73)
HL("A", "baseline", "Fifty-two percent. She'd been at seventy-three two days ago.", "52 percent after Moldova", 52)
HL("A", "baseline", "The treatment had stabilized her at sixty-one percent—not recovered, but not critical.", "61 percent by evening after the emergency compound", 61)
h1 = HL("A", "collapse", "She hit the floor. Couldn't make it to the couch.", "Draft: collapses on the floor, cannot move, in 'critical range'")
over(h1, "HL-0001 (ruled: Ahdia doesn't collapse; exhausted, not in medical peril)")
HL("A", "body", "The injection site was a constellation of small bruises", "Bruised from treatments too close together")
HL("A", "mental", "The depression was real. Had been real since long before the powers", "Depression predates the powers")
HL("Y", "mental", "The professional mask was intact but his hands were shaking", "Shaken; crossing his own lines")
PW("A", "MEC-TIME-POWER", "limit", "each one necessary to protect the next operation", "Each operation burns baseline she cannot fully get back.")

CS("A", "Ahdia pulled herself off the couch—same couch, same position", "Gets coordinates from Ryu, stops the Moldova shipment, collapses at 52 percent, agrees to the falsified record, texts Ruth a cover.", "the pattern is set: intel, intervention, treatment, false record", "penthouse; Moldova")
CS("Y", "Dr. Ryu Matsuda stood in the hallway with his medical case", "Mentions the intercept, sends coordinates and FAERIS codes, treats her on the floor, falsifies the log, brings the next intercept.", "complicit", "penthouse")
CS("R", "Her phone buzzed. Ruth: *Checking in—everything okay? Haven't heard from you in days.*", "Checks in by text and is told it is depression.", "", "")
CS("K", "\"The President-elect's big initiative.\"", "Announces the American Energy Independence Act and a ten-month fusion timeline.", "called President-elect here", "")
RL("A", "Y", "First acknowledgment that they were in this together now—whatever \"this\" was.", "Conspirators: he supplies intel, treats her and falsifies the record; she leans on his feelings.")
RL("Y", "R", "Should tell him not to risk his career, his ethics, his relationship with Ruth.", "He is now lying to Ruth in the records she monitors.")
CF("Y", "occupation", "CADENS credentials visible on his lanyard", "CADENS physician making house calls; has treated her for months.")
KS("A", "believes", "The numbers justified everything.", "Twenty-one points for eight thousand lives is worth it.")

H("COST", "stated", "Twenty-one percent degradation for eight thousand lives. Less than a thousandth of a percent per person saved.", "Her arithmetic.")
H("FIX", "dramatized", "Let people die when she could stop it? That wasn't a choice.", "The hero complex.")
H("SECR", "stated", "\"We're already lying. This is just maintaining the lie.\"", "Ryu.")
H("WORTH", "dramatized", "Burning through her humanity to save people who would never know her name.", "Worth as usefulness.")
H("BOTH", "stated", "\"Both at once.\"", "Good technology, dangerous approach.")
H("INST", "stated", "We have authorization gaps that mean we watch instead of act.\"", "CADENS cannot act.")

FC("b2d-baseline-ch8-start", "Ahdia's baseline at the routine treatment", "73 percent", "\"Seventy-three percent,\" he said.")
FC("b2d-baseline-after-moldova", "Ahdia's baseline after Moldova", "52 percent (21 points burned in forty-eight hours)", "Fifty-two percent. She'd been at seventy-three two days ago.")
FC("b2d-baseline-ch8-evening", "Ahdia's baseline that evening", "61 percent", "The treatment had stabilized her at sixty-one percent")
FC("b2d-moldova-lives", "Lives saved in Moldova by her count", "eight thousand, maybe more", "Eight thousand lives. Maybe more.")
FC("b2d-moldova-distance", "Distance of the jump home", "eight thousand miles", "eight thousand miles folded into a single step")
FC("b2d-fusion-timeline", "Fusion prototype timeline", "scientists say three years minimum; Kain promised ten months", "Scientists estimate three years minimum for safe prototype development. Kain promised ten months.")
FC("b2d-kardashev", "Civilization on the Kardashev scale", "Type 0.72", "\"Type 0.72. Not even Type I yet.\"")
FC("b2d-treatment-interval", "Scheduled treatment interval", "two weeks", "\"I'll see you at the next scheduled treatment,\" he said at the door. \"Two weeks.\"")
FC("b2d-treatment-integration", "Integration time for a treatment", "twenty minutes; no powers for an hour", "\"Twenty minutes for full integration,\" Ryu said")
FC("b2d-ahdia-missed-calls-ch8", "Missed calls after Moldova", "seventeen: Ruth 4, Ryu 3, group chat 23 messages", "Her phone showed seventeen missed calls.")

PR("b2d-fusion-artificial-sun", "Kain's rushed 'artificial sun' with safety waived", "Safety protocols waived, environmental protections ignored.", "Per the files this pays off in the later rift.")
PR("b2d-records-falsified", "Ryu falsifies records Ruth monitors", "\"Ruth monitors your baseline.")
PR("b2d-pattern-will-repeat", "The pattern will repeat for months", "Months of this. Maybe longer.")
PR("b2d-next-intercept", "A new intercept is verified", "Ryu: *New intercept verified. Details tomorrow.*")
PR("b2d-ryu-cannot-say-no", "Ryu cannot say no to her", "the way he couldn't quite say no")
PR("b2d-ahdia-misses-the-parallel", "Ahdia and Kain both run past safe limits and she does not see it", "She didn't see the parallel.")
PAID("b2d-arms-deal-collapses", "The arms shipment was scattered across three countries now", "Draft: chapter 5's news ticker is explained as an intervention of this kind (chapter 5 names Southeast Asia, chapter 8 Moldova).")

LAB("""11 formal S=Y T=A; 13 dry S=A T=Y; 15 gentle S=Y T=A; 17 joking S=A T=Y; 21 plain S=Y T=A; 27 briefing S=Y T=A COST; 29 asking S=A T=Y; 31 briefing S=Y T=A; 37 plain S=Y T=A;
45 careful S=Y T=A; 49 careful S=Y T=A INST; 51 asking S=A T=Y; 53 briefing S=Y T=A; 57 asking S=A T=Y; 59 briefing S=Y T=A; 61 sharp S=A T=Y INST; 63 weary S=Y T=A INST;
65 bitter S=A T=Y INST; 67 weary S=Y T=A INST; 71 urgent S=A T=Y; 73 briefing S=Y T=A; 77 urgent S=A T=Y; 81 careful S=Y T=A; 83 evasive S=A T=Y SECR; 85 dry S=Y T=A;
87 evasive S=A T=Y SECR; 91 evasive S=Y T=A; 95 plain S=Y T=A; 97 asking S=A T=Y; 99 plain S=Y T=A; 101 surprised S=A T=Y; 103 dry S=Y T=A; 107 asking S=A T=Y; 109 briefing S=Y T=A;
111 uncertain S=A T=Y BOTH; 113 earnest S=Y T=A BOTH; 115 asking S=A T=Y; 117 worried S=Y T=A; 119 asking S=A T=Y; 121 careful S=Y T=A; 125 asking S=Y T=A; 127 asking S=A T=Y;
129 briefing S=Y T=A; 131 asking S=A T=Y; 133 amused S=Y T=A; 135 plain S=A T=Y; 137 worried S=Y T=A BOTH; 139 plain S=A T=Y BOTH; 141 plain S=Y T=A; 145 firm S=A T=Y;
149 firm S=A T=Y; 151 warning S=Y T=A; 153 pleading S=A T=Y SECR; 157 hushed S=Y T=A SECR; 159 flat S=A T=Y; 161 worried S=Y T=A; 163 firm S=A T=Y SECR; 167 resigned S=Y T=A SECR;
171 relieved S=A T=Y; 173 worried S=Y T=A; 177 formal S=Y T=A; 179 flat S=A T=Y; 223 worried S=Y T=A; 227 weary S=A T=Y COST; 231 flat S=Y T=A COST; 233 weary S=A T=Y;
235 warning S=Y T=A COST; 237 flat S=A T=Y; 243 firm S=Y T=A; 251 defiant S=A T=Y; 253 flat S=Y T=A; 255 defiant S=A T=Y COST; 257 flat S=Y T=A; 261 hushed S=Y T=A SECR;
263 surprised S=A T=Y; 265 briefing S=Y T=A SECR; 267 worried S=A T=Y; 269 flat S=Y T=A SECR; 271 worried S=A T=Y; 273 flat S=Y T=A SECR; 279 resigned S=A T=Y SECR;
281 quoted S=NARR; 287 careful S=Y T=A; 291 careful S=Y T=A; 293 urgent S=A T=Y; 295 resigned S=Y T=A""")
sys.exit(1 if done() else 0)
