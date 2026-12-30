"""Book 2 draft, chapter 9 "Building the Case". Read in full 2026-12-26."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.CH = "09"
b2.WHO["WF"] = "Agent Marcus Webb (FBI)"

define("THREADS", "code", "THR-TANK-KAIN-MASSACRE", "the Tank Kain massacre and who started it")
define("THREADS", "code", "THR-TRIOMF-MONEY-TRAIL", "TRIOMF Solutions payments from Kain's campaign")
define("KNOWLEDGE", "secret", "SEC-KAIN-STAGES-THE-RIOTS", "Kain's campaign pays for provocateurs and pre-positions its response")
define("KNOWLEDGE", "secret", "SEC-TRIOMF-FUNDS-THE-REACTOR", "the same shell company funds the riots and the fusion reactor")
define("ITEMS", "code", "ITM-BEN-BRIEFCASE-CASE-FILE", "Ben's briefcase: eighteen inches of documentation")
define("ITEMS", "code", "ITM-TANK-KAIN-FOOTAGE", "the Tank Kain massacre footage")
define("ITEMS", "code", "ITM-BEN-CONSPIRACY-WALL", "Ben's wall of photos, markers and string")
define("LOCATIONS", "code", "LOC-FBI-FIELD-OFFICE", "the Caledonia FBI field office")
define("LOCATIONS", "code", "LOC-BEN-APARTMENT", "Ben's apartment")
define("ORGANIZATIONS", "code", "ORG-FBI", "the FBI")

POV("Ben (close third), all five scenes, with a narrator's look ahead at the end", "past", "Two in the morning. Ben's apartment looked like a crime scene.", "")
WHEN("Tank Kain massacre. Six months ago.", "six months after the Tank Kain massacre; scene 1 at two in the morning")
WHEN("One week later. Ben's apartment had transformed from crime scene to something worse", "scene 3 is one week after the FBI meeting")
WHEN("A new payment series, starting three weeks ago.", "the reactor payments began three weeks before scene 3")
LC("LOC-BEN-APARTMENT", "what", "Files covered every horizontal surface—coffee table, kitchen counter, the floor around his desk.", "Three monitors, files everywhere, later a string wall.")
LC("LOC-FBI-FIELD-OFFICE", "what", "Fluorescent lights, government-issue furniture, the particular institutional smell of floor wax and coffee that had been sitting too long.", "Conference room six overlooks the city; twenty minutes' walk from Ben's apartment.")

T("THR-TANK-KAIN-MASSACRE", "opens", "At 13:47, violence erupted.", "Six operators in protest gear start the violence; Kain's armored vehicle was in place forty minutes before the march.")
T("THR-BEN-KAIN-INVESTIGATION", "advances", "\"Evidence of systematic campaign violence orchestrated by a presidential candidate.\"", "Ben takes the case to an FBI contact, who warns him it may be buried.")
T("THR-BEN-KAIN-INVESTIGATION", "advances", "Ben pushed through the field office doors. Ready to submit.", "He submits the full case.")
T("THR-TRIOMF-MONEY-TRAIL", "opens", "\"Security firm called TRIOMF Solutions. Large payments from Kain's campaign every month.", "Payments spike before each of seven riots.")
T("THR-TRIOMF-MONEY-TRAIL", "advances", "The same shell company funding riots was funding a reactor that could kill thousands if it failed.", "TRIOMF money also builds the reactor.")
T("THR-KAIN-FUSION-PROJECT", "advances", "Permits rushed through in weeks instead of months.", "Permits rushed, reviews waived, EPA scientists overruled.")
T("THR-BEN-GRIEF-FOR-SARAH", "advances", "And the only way Ben knew to make that mean something was to stop the man whose tactics had killed her.", "He ties Sarah's death to Kain's tactics and works alone.")
T("THR-PAID-PROVOCATEURS", "advances", "Agent provocateurs. Textbook tactics.", "The pattern across seven cities.")
T("THR-KAIN-NARRATIVE-MACHINE", "advances", "The massacre footage played in every campaign ad—edited carefully, of course, to show only Kain's response.", "The massacre becomes campaign footage.")

K("SEC-KAIN-STAGES-THE-RIOTS", "B", "learns", "Kain's team had positioned for response before there was anything to respond to.", "From footage, traffic cameras and payments.")
K("SEC-KAIN-STAGES-THE-RIOTS", "Agent Marcus Webb (FBI)", "learns", "\"Body language is wrong,\" Webb said.", "Ben shows him.")
K("SEC-KAIN-STAGES-THE-RIOTS", "TEAM", "does-not-know", "Couldn't explain what he was doing without revealing the investigation", "Ben has not told the team.")
K("SEC-TRIOMF-FUNDS-THE-REACTOR", "B", "learns", "A new payment series, starting three weeks ago.", "Found while reviewing TRIOMF expenditures.")
K("SEC-AHDIA-SECRET-CAMPAIGN", "B", "does-not-know", "He didn't know about her operations.", "Narrator.")
kr = K("SEC-AHDIA-SECRET-CAMPAIGN", "READER", "knows", "Didn't know she was burning through her cellular integrity preventing genocides, lying to the team, using Ryu as her enabler.", "Narrator states it outright.")
over(kr, "K-0491 (ruled: the reader is tricked into thinking she is down and out); K-0493 (the reveal is how Book 2 ends)")

I("ITM-TANK-KAIN-FOOTAGE", "introduced", "He dragged the playhead back to 13:47. Again. For the forty-third time", "Ben", "Multiple angles: news crews, security cameras, civilian phones.")
I("ITM-BEN-BRIEFCASE-CASE-FILE", "introduced", "Eighteen inches of documentation that could end a presidential campaign.", "Ben", "Master document, timelines, financials, video timestamps, fusion violations.")
I("ITM-BEN-CONSPIRACY-WALL", "introduced", "Wall covered in photos and timeline markers, connected by string", "Ben's apartment", "")
I("ITM-BEN-KAIN-FILES", "used", "Files sorted by date, color-coded by category.", "Ben", "")

OG("ORG-TRIOMF", "what", "TRIOMF Solutions. Owned by a holding company. Owned by another holding company.", "Draft: 'TRIOMF Solutions', a security firm paid monthly by Kain's campaign; ownership deliberately obscured.")
OG("ORG-TRIOMF", "holds", "Southwest lab. Stellarator prototype. American Energy Independence Act.", "Pays for the reactor's construction, equipment and facility.")
OG("ORG-CADENS", "rule", "His clearance still worked, even in semi-retirement.", "Ben still has CADENS database clearance.")
OG("ORG-FBI", "what", "\"I'm saying authorization for this kind of investigation comes from the Director's office. Possibly DOJ.", "Authorization takes weeks and faces pressure at every step.")
OG("ORG-KAIN-PAC", "event", "\"Seven riots in the past year. All in cities where Kain made campaign stops.", "Seven riots follow Kain's stops; polling rises each time.")

HL("B", "body", "Dark circles under his eyes. Weight loss visible in his face, his clothes hanging looser than they should.", "Dark circles, weight loss, unshaven; sleeps three hours")
HL("B", "mental", "Obsession replacing discipline.", "Obsessed, isolated, working to keep grief out")
CS("B", "He hadn't turned on the lights.", "Finds the provocateurs and the pre-positioned vehicle; briefs the FBI; maps seven riots and the reactor money; stops answering the team; submits the case.", "has handed the case to the FBI in hope", "his apartment; FBI field office")
CS("K", "Kain was running for President now.", "Runs on 'Tough on crime' with the massacre footage in his ads.", "", "")
RL("B", "Agent Marcus Webb (FBI)", "Former colleague, still active duty.", "Old FBI colleague who takes the evidence and warns him.")
RL("B", "TEAM", "He'd stopped responding days ago.", "Seventeen missed calls; tells Ruth he will explain soon.")
RL("B", "SR", "She would have told him not to do this alone.", "He does alone what she would have told him to share.")
CF("B", "occupation", "He'd spent twenty years reading people. FBI training, military intelligence before that.", "Twenty years: military intelligence, then FBI; once stationed in Caledonia; semi-retired with CADENS clearance.")
CF("B", "belief", "the conservative faith that institutions served justice", "Believes proper procedure leads to proper outcomes.")
CF("WF", "occupation", "Agent Marcus Webb met him in the lobby. Former colleague, still active duty.", "The draft names Ben's FBI contact Marcus Webb (chapter 5 gives that name to the police officer).")
KS("B", "believes", "The system would work. Evidence mattered. That was what he had to believe.", "The evidence will matter.")

H("INST", "dramatized", "Ready to believe.", "Ben's faith in procedure before it fails.")
H("AV", "dramatized", "More work to fill the space where grief wanted to live.", "Work as avoidance.")
H("FIX", "stated", "Working alone. Carrying secret burden. Convinced only she could do this.", "The parallel with Ahdia.")
H("IMP", "dramatized", "someone decided their deaths would make good campaign footage", "The massacre.")
H("FEAR", "stated", "reframed by fear into proof of his willingness to make \"hard choices.\"", "Evidence reframed.")
H("GRIEF", "dramatized", "Work was safer than remembering.", "Ben.")

FC("b2d-massacre-when", "Tank Kain massacre", "six months before chapter 9", "Tank Kain massacre. Six months ago.")
FC("b2d-massacre-toll", "Tank Kain massacre toll", "fourteen dead, forty-seven injured", "Fourteen people had died. Forty-seven injured.")
FC("b2d-massacre-start", "When the violence began", "13:47; six operators", "At 13:47, violence erupted.")
FC("b2d-armored-vehicle-lead", "Armored vehicle arrival", "forty minutes before the march, two blocks away", "It had arrived forty minutes before the march began.")
FC("b2d-riot-count", "Riots matching the pattern", "seven in the past year: Portland, Minneapolis, Atlanta, Phoenix, Detroit, Denver, Chicago", "Portland. Minneapolis. Atlanta. Phoenix. Detroit. Denver. Chicago.")
FC("b2d-ben-career", "Ben's years reading people", "twenty", "He'd spent twenty years reading people.")
FC("b2d-fusion-timeline-ch9", "Fusion timeline per scientists (chapter 9)", "three to five years; Kain promised ten months", "Scientists said three to five years minimum for safe prototype development. Kain promised ten months.")
FC("b2d-case-file-size", "Ben's case file", "eighteen inches of documentation", "Eighteen inches of documentation that could end a presidential campaign.")
FC("b2d-ben-missed-calls", "Ben's missed calls", "seventeen: Ruth 4, Victor 3, Tess 2; 47 unread messages", "His phone showed seventeen missed calls.")

PR("b2d-evidence-will-not-matter", "The evidence will not matter", "He didn't know yet that the evidence wouldn't matter.")
PR("b2d-cadens-classifies-the-case", "CADENS will classify parts of Ben's case", "That CADENS would classify portions of his case as national security concerns.")
PR("b2d-month-8-leak", "A desperate leak in Month 8; Kain's polling rises", "except a desperate leak in Month 8")
PR("b2d-ben-faith-shatters", "Ben's faith in institutions will shatter", "He didn't know that his faith in institutions would shatter.")
PR("b2d-triomf-ownership", "Who owns TRIOMF Solutions", "The trail got murky there. Deliberately obscured.")
PR("b2d-reactor-could-kill-thousands", "The reactor could fail catastrophically", "magnetic field collapse, plasma containment breach, thermal devastation in the blast radius")
PR("b2d-ben-will-explain-soon", "Ben will explain everything to the team soon", "Typed a response to Ruth's message: *Yes. Will explain everything soon.*")

LAB("""13 quoted-slogan S=K FEAR; 75 dry S=WF T=B; 77 dry S=B T=WF; 79 plain S=WF T=B; 85 briefing S=B T=WF; 87 dry S=WF T=B; 89 firm S=B T=WF; 93 tense S=WF T=B; 95 briefing S=B T=WF;
97 flat S=WF T=B; 99 briefing S=B T=WF; 103 careful S=WF T=B; 105 briefing S=B T=WF IMP; 107 asking S=WF T=B; 109 briefing S=B T=WF IMP; 113 warning S=WF T=B; 115 firm S=B T=WF IMP;
117 warning S=WF T=B INST; 119 firm S=B T=WF; 121 warning S=WF T=B INST; 123 bitter S=B T=WF IMP; 125 careful S=WF T=B INST; 129 firm S=B T=WF INST; 133 plain S=WF T=B;
135 asking S=B T=WF; 137 warning S=WF T=B INST; 141 hushed S=B T=WF GRIEF; 145 gentle S=WF T=B GRIEF; 297 quoted-slogan S=K""")
sys.exit(1 if done() else 0)
