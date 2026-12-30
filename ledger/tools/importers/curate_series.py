#!/usr/bin/env python3
"""Hand-filed rows for the series: ages and identities, mechanics, timelines, powers, health,
places, organizations, relationships, arcs. Every row is proven before it is written
(see codify.py). Safe to run again: a row already filed is not filed twice.

    python3 ledger/tools/importers/curate_series.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codify as C  # noqa: E402

TOPO = "canon/book_1_ed1/CH01-30_TOPOGRAPHY.md"
TM = "canon/series/TEMPORAL_MECHANICS.md"

C.schema("MECHANICS", {"row": "{id, code: MEC-, field: what | rule | cost | limit | who | open, value, source, proof}",
                       "rules": "How the world works. page and ruling rows are settled; plan rows are 'per the files'; field open = a question Joe has not ruled."})
C.schema("TIMELINES", {"row": "{id, code: TL-1..TL-5 | TL-ALL, field: event | state | rule | open, value, source, proof}",
                       "rules": "The five Ahdia timelines. One world at a time: a timeline is erased when she jumps from it."})
C.schema("POWERS", {"row": "{id, code: CHR-, mec: MEC-, field: power | trigger | cost | limit | status, value, source, proof}",
                    "rules": "What each character can do, what sets it off, what it costs, where it stops, and whether they still have it."})
C.schema("HEALTH", {"row": "{id, code: CHR-, book, chapter, field: baseline | injury | treatment | mental | exhaustion | status | death, value, number?, source, proof}",
                    "rules": "Body and mind per character per chapter. number is given only where the source gives one."})
C.schema("LOCATIONS", {"row": "{id, code: LOC-, field: what | where | who | event | rule, value, source, proof}", "rules": "Places. Registry of codes and aliases: codex/INDEX.yaml > locations."})
C.schema("ORGANIZATIONS", {"row": "{id, code: ORG-, field: what | leader | member | rule | event | holds, value, source, proof}", "rules": "Groups and institutions. Registry: codex/INDEX.yaml > organizations."})

CF = lambda *a, **k: None  # noqa: E731


def cf_page(q, code, field, value, book=1, chapter=None):
    return C.page("CHARACTER_FACTS", "CF", book, q, chapter=chapter, code=code, field=field, value=value)


def cf_rule(q, code, field, value):
    return C.ruling("CHARACTER_FACTS", "CF", q, code=code, field=field, value=value)


def cf_plan(path, q, code, field, value):
    return C.plan("CHARACTER_FACTS", "CF", path, q, code=code, field=field, value=value)


# ── 1. CHARACTERS: age ──────────────────────────────────────────────────────
cf_page("twenty-seven years old", "CHR-AHDIA", "age", "27 in Book 1", chapter="19")
cf_page("herself at eight years old", "CHR-AHDIA", "age", "8 at Montana")
cf_plan(TOPO, "Firas at twenty-five", "CHR-FIRAS", "age", "25 in Book 1; founded the team at 21")
cf_plan(TOPO, "Firas six", "CHR-FIRAS", "age", "6 at Montana")
cf_plan(TOPO, "The gap is NINETEEN years", "CHR-AHDIA", "age", "Montana is nineteen years before Book 1")
cf_page("seventeen years old and learning", "CHR-KOREDE", "age", "17 in Book 2 (draft)", book=2)
cf_page("He was thirty-one years old", "CHR-DANIEL-FARAH", "age", "31 at death (draft)", book=2)
cf_page("She's twenty-nine years old", "CHR-MAYA", "age", "29 (draft)", book=2)
cf_rule("a human construct that is in her teen years (older than Ahdia by a few years)", "CHR-GENEVA", "age",
        "A teen when she arrives on Earth, a few years older than Ahdia; so about 30 when Ahdia is 27")
for path, q, code, val in [
    ("7_characters/profiles/Geneva_Windrow_EXTENDED.md", "Early-to-mid 30s", "CHR-GENEVA", "early-to-mid 30s"),
    ("7_characters/profiles/Ruth_Carter_EXTENDED.md", "Late 20s / Early 30s", "CHR-RUTH", "late 20s / early 30s"),
    ("7_characters/profiles/Ben_Bukowski_EXTENDED.md", "Late 30s / Early 40s", "CHR-BEN", "late 30s / early 40s"),
    ("7_characters/profiles/Tess_Whitford_EXTENDED.md", "19-20 (youngest Go Squad member)", "CHR-TESS", "19-20, youngest of the team"),
    ("7_characters/profiles/Leah_Turner_EXTENDED.md", "Mid-to-late 20s", "CHR-LEAH", "mid-to-late 20s"),
    ("7_characters/profiles/Victor_Hernandez_EXTENDED.md", "Early 30s", "CHR-VICTOR", "early 30s"),
    ("7_characters/profiles/Harding_Kain_EXTENDED.md", "Mid-to-late 50s (publicly)", "CHR-KAIN", "mid-to-late 50s publicly; true age unknown"),
    ("7_characters/profiles/Harriet_Bourn_EXTENDED.md", "Late 50s / Early 60s", "CHR-BOURN", "late 50s / early 60s"),
    ("7_characters/profiles/Bentley_Mack_EXTENDED.md", "Late 50s / Early 60s", "CHR-MACK", "late 50s / early 60s"),
    ("7_characters/profiles/Chief_John_Whitford_EXTENDED.md", "Mid-to-late 50s (publicly)", "CHR-WHITFORD", "mid-to-late 50s publicly"),
    ("7_characters/profiles/Rahs_Jericho.md", "Early 60s", "CHR-JERICHO", "early 60s"),
    ("7_characters/profiles/Ryu_Matsuda.md", "Mid-to-late 20s (closer to Ahdia's age)", "CHR-RYU", "mid-to-late 20s"),
    ("7_characters/arcs/Korede_Arc_Tracker.md", "Teen (specific age TBD - likely 15-17 in Book 2)", "CHR-KOREDE", "older note: 15-17; the draft page says 17"),
]:
    cf_plan(path, q, code, "age", val + " (profile)")

# ── 1. CHARACTERS: identity (rulings) ───────────────────────────────────────
cf_rule("so rule it, Jericho is Faraz, late arc reveal", "CHR-JERICHO", "identity", "Dr. Raz Jericho is Faraz, the father. Revealed late in the series.")
cf_rule("so rule it, Jericho is Faraz, late arc reveal", "CHR-FARAZ", "identity", "Faraz returns as Dr. Raz Jericho.")
cf_rule("I've been writing him as the Dr. Doom of the Go Squad universe", "CHR-JERICHO", "identity", "The Dr. Doom of this universe: grand ambition, wants to rule Earth, may usurp the Conclave.")
cf_rule("he becomes the chief science officer of CADENS", "CHR-JERICHO", "occupation", "Becomes chief science officer of CADENS, with access to FAERIS teleport tech. He is the one who shoots Geneva.")
cf_rule("she and another superior being are commissioned to Earth as infiltrators", "CHR-BELLATRIX", "identity", "A superior being sent to Earth by the Conclave as an infiltrator in a human avatar (Naima).")
cf_rule("she and another superior being are commissioned to Earth as infiltrators", "CHR-FARAZ", "identity", "A superior being sent to Earth by the Conclave as an infiltrator in a human avatar.")
cf_rule("That's Faraz and Naima, who unexpectedly fall in love and have a family", "CHR-NAIMA", "identity", "Bellatrix's first human avatar; mother of Ahdia and Firas; recalled with no explanation to the children.")
cf_rule("she was once Naima, too, Diana's mother", "CHR-BELLATRIX", "identity", "Bellatrix was Naima. Diana does not know.")
cf_rule("Bellatrix, on the other hand, returns as Geneva", "CHR-GENEVA", "identity", "Geneva Windrow is Bellatrix's second human avatar.")
cf_rule("Bellatrix is the mastermind of book 1; Kain is her puppet", "CHR-BELLATRIX", "identity", "Mastermind behind Book 1; Kain is her puppet.")
cf_rule("Bellatrix is the mastermind of book 1; Kain is her puppet", "CHR-KAIN", "identity", "Bellatrix's puppet.")
cf_rule("the joke is all she needs is a good therapist", "CHR-BELLATRIX", "voice", "Deeply confused; making sense of trauma and loss with no guidance in human emotion.")
cf_rule("She's Ahdia Prime because no one stopped her", "CHR-DIANA", "identity", "The first Ahdia. Nobody stopped her from finding she could go back to prevent Geneva's murder.")
cf_rule("Diana is ahdia-prime after all", "CHR-DIANA", "names", "Diana is Ahdia Prime; she has a much better handle on the powers and helps the Go Squad.")
cf_rule("because of her genetic distinction that makes her extra-human", "CHR-AHDIA", "identity", "Extra-human by birth (daughter of two avatars); exists in one timeline only.")
cf_rule("The Helminth IS a giant tardigrade", "CHR-HELMINTH", "body", "A giant tardigrade. One creature, not a thing that sends tardigrade agents.")
cf_rule("kind of like a blue whale to humans", "CHR-HELMINTH", "identity", "Massive, impossible to relate to, driven by instinct and natural purpose; devouring worlds is astrophysics at a scale humans can't grasp.")
cf_rule("AR-Ryu and Ryu never meet", "CHR-AR-RYU", "identity", "AR-Ryu and the real Ryu never meet.")
cf_rule("her AR-Ryu's battery died right before", "CHR-AR-RYU", "health", "His battery dies right before Ahdia is back in range of Ryu; nothing uploads. He effectively dies.")
cf_rule("Ahdia does parkour training with Korede", "CHR-KOREDE", "other", "Trains parkour with Ahdia at the opening of the later book, as peers.")
cf_rule("Faraz objects but Naima does it anyway", "CHR-FARAZ", "other", "Objected to Naima's return to Earth.")
cf_rule("they are no longer lovers", "CHR-FARAZ", "family", "In their true forms he and Naima are no longer lovers; something lingers that neither can grapple with.")
cf_rule("He should also be affected by being a parent but differently than Bellatrix", "CHR-FARAZ", "family", "Parenthood marked him too, differently from Bellatrix.")
cf_rule("Faraz sees Earth as a potential carrot to dangle in front of a horse", "CHR-FARAZ", "other", "Sees Earth as a carrot to dangle in front of a horse to control it, never giving it the carrot.")

# Book 2 draft identities (page level, draft strength)
cf_page("A man named Daniel Farah died in a protest turned violent", "CHR-DANIEL-FARAH", "identity", "Died in a protest turned violent; an accountant (draft).", book=2)
cf_page("Daniel's girlfriend is still in the hospital. Maya.", "CHR-MAYA", "health", "Broken collarbone and three fractured ribs from being trampled (draft).", book=2)

# Cast table (ruled codename map, Sept 2026) as plan rows
for q, code, field, val in [
    ("none — he refused one", "CHR-FIRAS", "names", "No codename; he refused one."),
    ("CADENS-issued, ch15", "CHR-AHDIA", "names", "AUERBACH is CADENS-issued (ch15)."),
    ("ER doctor, Johns Hopkins, Firas's girlfriend of years", "CHR-RUTH", "occupation", "ER doctor, Johns Hopkins; Firas's girlfriend of years; invented CR-7."),
    ("Ex-marine, personal trainer. Tactical lead.", "CHR-BEN", "occupation", "Ex-marine, personal trainer, tactical lead."),
    ("Barista at the Bean Post; jammer, Caledonia Roller Derby", "CHR-LEAH", "occupation", "Barista at the Bean Post; roller derby jammer."),
    ("Depression, Sertraline 100mg", "CHR-TESS", "health", "Depression; Sertraline 100mg."),
    ("Director at a shoestring community nonprofit", "CHR-VICTOR", "occupation", "Director at a shoestring community nonprofit."),
    ("No dead wife — ruled, ever", "CHR-VICTOR", "family", "No dead wife. Ruled."),
    ("The team is EXACTLY six", "CHR-FIRAS", "other", "The team is exactly six in Book 1 (Firas plus five)."),
]:
    cf_plan(TOPO, q, code, field, val)

# ── 11. MECHANICS ───────────────────────────────────────────────────────────
M = lambda q, code, field, value: C.ruling("MECHANICS", "MC", q, code=code, field=field, value=value)  # noqa: E731
MP = lambda path, q, code, field, value: C.plan("MECHANICS", "MC", path, q, code=code, field=field, value=value)  # noqa: E731
MG = lambda q, code, field, value, book=1, chapter=None: C.page("MECHANICS", "MC", book, q, chapter=chapter, code=code, field=field, value=value)  # noqa: E731

M("Ahdia doesn't translocate herself--it's a FAERIS function, standard since book 1.", "MEC-FAERIS-TELEPORT", "rule", "Translocation is FAERIS tech, never Ahdia's power. It costs no baseline.")
M("teleport from the MCC to the Go Squad", "MEC-FAERIS-TELEPORT", "rule", "In Book 2 Ahdia has FAERIS teleport her from the MCC to whoever needs her time power.")
M("he'd have access to the FAERIS drone teleportation tech", "MEC-FAERIS-TELEPORT", "who", "Jericho, as CADENS chief science officer, has access to FAERIS teleport tech (how he reaches Geneva).")
M("There's no way she should know about the FAERIS drones until after CADENS reveals", "MEC-FAERIS-TELEPORT", "rule", "In Book 1 the team does not know about FAERIS drones until CADENS reveals itself and they meet Ryu.")
M("Never dormant but I think this could be more clearly illustrated; the secret from CADENS but not the team.", "MEC-HYPER-SEED", "rule", "The Seed was never dormant. That is a secret from CADENS, not from the team. The first use in Book 2 should surprise the reader.")
MG("The Seed's dormant. Maybe permanently.", "MEC-HYPER-SEED", "what", "What Ahdia tells Bourn (ruled a lie, Sept 2026).", chapter="30")
M("what is a time crystal and is that something we can incorporate instead of just space magic rock", "MEC-HYPER-SEED", "what", "Direction: a time crystal, more than a space magic rock.")
M("We can imbue it with some kind of property that the conclave of their society adds", "MEC-HYPER-SEED", "open", "A time crystal plus a property the Conclave adds. Which property is open.")
M("Several, like infinity gems", "MEC-HYPER-SEED", "rule", "There are several Hyper Seeds.")
M("The conclave does use the hyper seeds as chum to keep the Helminth at bay", "MEC-HELMINTH-FEEDING", "open", "Joe's latest idea, logged, not ruled: Seeds are chum; Earth is one in a long line; surveyors tend each Seed until the Helminth arrives, then extract it and move it on.")
M("that's what I've always envisioned in some form but couldn't exactly pin down", "MEC-HYPER-SEED", "open", "Soft yes, set aside: each Seed carries its own power (Ahdia's is time; the Tamois Heart may be one).")
M("Ahdia being imbued with the hyper seed is also a nexus event", "MEC-SEED-BONDING", "rule", "Ahdia getting the Seed is a constant in every timeline.")
M("Ahdia being imbued with the hyper seed is also a nexus event", "MEC-CONSTANTS", "rule", "Ahdia's bonding is a constant. The word for it is constant.")
M("it only happens everytime because Faraz/Raz makes it happen", "MEC-CONSTANTS", "rule", "Geneva's shooting is not a given. It recurs because Faraz makes it happen each time.")
M("So everything after that is fair game", "MEC-CONSTANTS", "rule", "Everything after the recall can differ between timelines.")
M("every timeline she jumps from immediately gets \"erased\"", "MEC-TIME-TRAVEL", "rule", "Each timeline Ahdia jumps from is erased; she exists in one timeline only, so there is no multiverse of her.")
M("She can't go further back in time than when the avatars of Faraz and Naima are recalled", "MEC-TIME-TRAVEL", "limit", "Bellatrix will not go back earlier than the recall, or the children would not be hers.")
M("it's more likely to just displace her in time than to be able to change anything", "MEC-TIME-TRAVEL", "limit", "The warning Ahdia gets in Book 3: trying it is more likely to displace her in time than change anything.")
M("she tries to time travel by slowing time and then running as fast as she can", "MEC-TIME-TRAVEL", "what", "How Ahdia attempts it at the end of Book 3: slow time, then run to beat the speed of light.")
M("taking on Human avatars for their consciousnesses that exist extradimensionally", "MEC-HUMAN-AVATARS", "what", "Superior beings live extradimensionally and take human avatars to be on Earth.")
M("She can't go back as Naima because--reasons, TBD", "MEC-HUMAN-AVATARS", "open", "Why she can't return in the Naima avatar is not decided.")
M("they don't have the language/substrate to feel and behave as such", "MEC-HUMAN-AVATARS", "limit", "Out of their avatars they lack the substrate to feel as humans do.")
M("when she brought him to the island, he melted; he's a genetic clone", "MEC-CLONE-AVATARS", "what", "A Kain taken to the island melts. He is one of countless clone decoys.")
M("Why is she empowering Kain by giving him endless clone avatars of himself?", "MEC-CLONE-AVATARS", "open", "Why Bellatrix gives Kain the clones is open.")
M("The team learns; the world doesn't.", "MEC-CLONE-AVATARS", "who", "Sept 2026: the team learns Kain can't be killed; the public never does.")
M("Proportional, as Book 1 has it.", "MEC-BASELINE", "rule", "Each use converts a fraction of what remains, for good. Treatment adds back a fixed amount per dose.")
MP("canon/book_2/DECISIONS_LOG.md", "Thresholds absolute: <50 concerning, <30 dangerous, <10", "MEC-BASELINE", "rule", "Thresholds: under 50 concerning, under 30 dangerous, under 10 critical, under 1 transcendence risk.")
MG("maybe thirty percent total regeneration", "MEC-BASELINE", "what", "Ryu's reading after the seven doses.")
MP(TOPO, "Nine doses, THREE", "MEC-CR7", "rule", "CR-7 Temporal Variant: nine doses, three weeks apart, then monthly.")
M("basically extorting Ryu into helping her with CR-7 treatments and Intel", "MEC-CR7", "who", "In Book 2 Ahdia gets CR-7 and intel by extorting Ryu.")
M("using the FAERIS drones as cameramen", "MEC-EXILE-ISLAND", "what", "The island is filmed by FAERIS drones.")
M("exile island reveal is how book 2 ends", "MEC-EXILE-ISLAND", "rule", "Hidden through Book 2; revealed at its end.")
M("gathered in a \"Real World\" style reality show on a tropical island, not unlike Survivor", "MEC-EXILE-ISLAND", "what", "Missing despots and monarchs gathered into a Real World style reality show on a tropical island.")
MP("canon/book_2/DECISIONS_LOG.md", "The number already on the page (ch19: 28 subjects", "MEC-EXILE-ISLAND", "rule", "28 subjects (Sept 2026 ruling), not 37.")
M("Instead of this early on, start smaller, like a regime army succumbing to a protest", "MEC-EXILE-ISLAND", "rule", "Early signs in Book 2 start smaller than vanishing dictators.")
M("driven by instinct and natural purpose", "MEC-HELMINTH-FEEDING", "what", "The Helminth devours worlds by instinct; it is nature at a scale too large to grasp.")
MP("CLAUDE.md", "Eidolon AMPLIFIES fear (cannot create new fears)", "MEC-EIDOLON-FEAR", "rule", "Amplifies fear that is already there; cannot create new fears.")
MP("CLAUDE.md", "Fear fragment torn from unified being by Bellatrix", "MEC-EIDOLON-FEAR", "what", "Per the files: a Fear fragment torn from a unified being by Bellatrix.")
MP("CLAUDE.md", "currently Ch19 — Bellatrix forces Ahdia into The Between", "MEC-THE-BETWEEN", "what", "Per the files: Bellatrix forces Ahdia into The Between at the rift.")
M("she's been stranded in the between, where Bellatrix emerges from a dimensional rift caused by a TRIOMF funded mini-sun", "MEC-THE-BETWEEN", "what", "Joe (fuzzy, as a question): by the end of Book 4 Ahdia is stranded in The Between; Bellatrix emerges from a rift caused by a TRIOMF-funded mini-sun.")
MP(TM, "## 7.", "MEC-TEAM-TRIGGERS", "what", "The bible's section on the team's powers.")
MP(TOPO, "Her translocation is the only power that survived the docks", "MEC-TEAM-TRIGGERS", "rule", "Tess's translocation is the only team power that survived the docks, and drones execute it.")

# ── 20. TIMELINES ───────────────────────────────────────────────────────────
T = lambda q, code, field, value: C.ruling("TIMELINES", "TM", q, code=code, field=field, value=value)  # noqa: E731
T("in the prime timeline, the one and only timeline in which Ahdia exists", "TL-1", "state", "The only timeline at first. Geneva is killed; the world goes into chaos; Ahdia stumbles on time travel.")
T("in Diana's prime timeline, book 1 still happens", "TL-1", "event", "Book 1 happens here too. It diverges only at Windrow's survival.")
T("the assassination in the prime timeline wasn't part of Bellatrix's plan", "TL-1", "event", "Geneva's assassination was not Bellatrix's plan.")
T("Bellatrix returns as Geneva Windrow the first time, Ahdia Prime's timeline", "TL-1", "event", "Bellatrix first returns as Geneva here, against the Conclave's wishes.")
T("She prevents the murder of Geneva in the Ahdia-2 timeline. The first utopia occurs, fails.", "TL-2", "event", "Prime prevents the murder. The first utopia rises and fails.")
T("she travels back to the convention, prevents the murder again and advises Ahdia-3", "TL-3", "event", "Prime, older and wiser, prevents the murder again and advises Ahdia-3. The second utopia rises and falls.")
T("Diana travels back again, advises Ahdia-4, and that utopia rises and falls again", "TL-4", "event", "The third try. The third utopia rises and falls.")
T("that's our (the reader's) reveal that Geneva was Bellatrix all along", "TL-4", "event", "In the last utopia, before Diana jumps again, Bellatrix reveals herself. This is where the reader learns Geneva was Bellatrix.")
T("Diana allows Geneva to be killed and prevents Ahdia-5 from traveling back in time", "TL-5", "event", "Ours. Diana lets Geneva die and stops Ahdia-5 from going back.")
T("Each utopia fails for their own reasons", "TL-ALL", "rule", "Each utopia fails for its own reasons (paperwork: book_2/planning/Time_Loop_Utopia_Iterations.md).")
T("every timeline she jumps from immediately gets \"erased\"", "TL-ALL", "rule", "A timeline is erased the moment Ahdia jumps from it.")
T("it only happens everytime because Faraz/Raz makes it happen", "TL-ALL", "rule", "In every timeline it is Faraz, as Jericho, who has Geneva shot.")
T("Ahdia being imbued with the hyper seed is also a nexus event", "TL-ALL", "rule", "Ahdia bonds with the Seed in every timeline.")
T("The Ahdia-5 timeline is the only one where Bellatrix deploys Kain", "TL-5", "open", "Joe's idea, logged, not ruled: Kain is deployed only here, as an agent of opposition.")
T("failing each time with each Utopia", "TL-ALL", "state", "Bellatrix's aim in each: reshape the world into one her children could enjoy. It fails each time.")
C.plan("TIMELINES", "TM", "CLAUDE.md", "Prime = Ahdia-1. Current Ahdia = Ahdia-5. 5 total iterations", code="TL-ALL", field="rule", value="Five iterations in all (not 43 or 47 from early planning).")
C.plan("TIMELINES", "TM", "CLAUDE.md", "mech pilot from erased Iteration 3", code="TL-3", field="event", value="Per the files: Captain Suzie Rivets is from erased Iteration 3.")

# ── 21. POWERS ──────────────────────────────────────────────────────────────
P = lambda q, code, mec, field, value: C.ruling("POWERS", "PW", q, code=code, mec=mec, field=field, value=value)  # noqa: E731
PP = lambda path, q, code, mec, field, value: C.plan("POWERS", "PW", path, q, code=code, mec=mec, field=field, value=value)  # noqa: E731
PG = lambda q, code, mec, field, value, book=1, chapter=None: C.page("POWERS", "PW", book, q, chapter=chapter, code=code, mec=mec, field=field, value=value)  # noqa: E731
P("Ahdia doesn't translocate herself--it's a FAERIS function, standard since book 1.", "CHR-AHDIA", "MEC-FAERIS-TELEPORT", "limit", "She does not teleport herself. FAERIS moves her.")
P("Never dormant but I think this could be more clearly illustrated; the secret from CADENS but not the team.", "CHR-AHDIA", "MEC-TIME-POWER", "status", "Live through Book 2. The team knows; CADENS does not.")
P("she hasn't stopped, just got better at hiding it", "CHR-AHDIA", "MEC-TIME-POWER", "status", "In Book 2 she keeps using it and hides it better.")
P("she's got a much better handle on her powers to help the go squad", "CHR-DIANA", "MEC-TIME-POWER", "power", "Far better control of the same powers than Ahdia-5.")
P("stumbles on her ability to travel through time", "CHR-DIANA", "MEC-TIME-TRAVEL", "power", "Can travel back in time; has done it four times.")
P("Diana allows Geneva to be killed and prevents Ahdia-5 from traveling back in time", "CHR-AHDIA", "MEC-TIME-TRAVEL", "limit", "Ahdia-5 is stopped from going back by Diana.")
P("She can't go further back in time than when the avatars of Faraz and Naima are recalled", "CHR-BELLATRIX", "MEC-TIME-TRAVEL", "limit", "Will not go back earlier than the recall.")
P("returns as Geneva", "CHR-BELLATRIX", "MEC-HUMAN-AVATARS", "power", "Can take a new human avatar (Geneva).")
P("he melted; he's a genetic clone", "CHR-KAIN", "MEC-CLONE-AVATARS", "power", "Countless clone decoys of himself.")
PP(TOPO, "Her translocation is the only power that survived the docks", "CHR-TESS", "MEC-FAERIS-TELEPORT", "status", "Translocation, drone-executed; the only team power left after the docks.")
PP(TOPO, "Has no power and never did", "CHR-RUTH", "MEC-TEAM-TRIGGERS", "status", "No power and never had one; her case is left ambiguous forever.")
PP("CLAUDE.md", "Prime burned out her temporal abilities", "CHR-AHDIA", "MEC-TIME-POWER", "status", "Per the files: powerless in Book 4, Prime burned out her temporal abilities.")
PP("CLAUDE.md", "Eidolon AMPLIFIES fear (cannot create new fears)", "CHR-EIDOLON", "MEC-EIDOLON-FEAR", "limit", "Amplifies only.")
P("Only Tess is left to her own devices with her own personal FAERIS", "CHR-TESS", "MEC-FAERIS-TELEPORT", "status", "In Book 2 she works alone with her own FAERIS.")

# ── 27. HEALTH AND VITALITY ─────────────────────────────────────────────────
H = lambda q, code, field, value, **k: C.ruling("HEALTH", "HL", q, code=code, field=field, value=value, **k)  # noqa: E731
HP = lambda path, q, code, field, value, **k: C.plan("HEALTH", "HL", path, q, code=code, field=field, value=value, **k)  # noqa: E731
HG = lambda q, code, field, value, book=1, chapter=None, **k: C.page("HEALTH", "HL", book, q, chapter=chapter, code=code, field=field, value=value, **k)  # noqa: E731
H("Ahdia doesn't collapse. She's just exhausted from overworking, not in medical peril.", "CHR-AHDIA", "exhaustion", "End of Book 2: exhausted from overwork, not in medical peril. She does not collapse.", book=2)
H("finding her exhausted on her bed watching reality TV", "CHR-AHDIA", "exhaustion", "End of Book 2: Ruth finds her exhausted on her bed.", book=2)
H("Ahdia is, for some reason, in a distraught state of desperation", "CHR-AHDIA", "mental", "End of Book 3: distraught, desperate; can't stop thinking about time travel.", book=3)
H("She can't stop thinking about it", "CHR-AHDIA", "mental", "Book 3: fixated on time travel after being warned off it.", book=3)
H("Proportional, as Book 1 has it.", "CHR-AHDIA", "baseline", "Her number falls by a fraction of what remains with each use; only treatment raises it.", book="series")
H("basically extorting Ryu into helping her with CR-7 treatments and Intel", "CHR-AHDIA", "treatment", "Book 2: CR-7 through Ryu.", book=2)
H("Grief as the cover.", "CHR-AHDIA", "mental", "Book 2: the team reads her withdrawal as grief for Firas. She is grieving, and also running the island.", book=2)
H("tricking the Go Squad (and the reader) into thinking she was just down and out", "CHR-AHDIA", "mental", "Book 2: looks down and out after Geneva's assassination. It is a cover.", book=2)
H("Correction, Firas isn't bedridden. The CR therapy is slowly", "CHR-FIRAS", "treatment", "Book 1 ch21: not bedridden; CR therapy is slowly working.", book=1)
H("She is shot early on and killed", "CHR-GENEVA", "death", "Shot early in Book 2 and killed.", book=2)
H("her AR-Ryu's battery died right before", "CHR-AR-RYU", "death", "Battery dies before any upload.", book=5)
HG("bleeding from the nose, twenty-seven years old, and supposed to be dead since August", "CHR-AHDIA", "injury", "Nosebleed; presumed dead since August.", chapter="19")
HG("maybe thirty percent total regeneration", "CHR-AHDIA", "baseline", "After seven doses: maybe thirty percent total regeneration (Ryu).", number=30)
HP(TOPO, "approximately one-third cellular recovery", "CHR-AHDIA", "baseline", "CADENS' later scan: about one-third cellular recovery when she left.", book=1, number=33)
HP(TOPO, "right arm in a sling", "CHR-VICTOR", "injury", "End of Book 1: right arm in a sling, from the pull.", book=1)
HP(TOPO, "Bruised throat from ch24", "CHR-RUTH", "injury", "Bruised throat from ch24.", book=1)
HP(TOPO, "Shotgunned CH03; bedridden CH04; walking on it anyway from ch21", "CHR-FIRAS", "injury", "Shotgunned ch3, bedridden ch4, walking on it from ch21.", book=1)
HP(TOPO, "Shot CH07, presumed dead in the CH08 fire", "CHR-AHDIA", "injury", "Shot ch7; presumed dead in the ch8 fire.", book=1)
HP(TOPO, "Depression, Sertraline 100mg", "CHR-TESS", "mental", "Depression; Sertraline 100mg.", book=1)
HP(TOPO, "Her treatment status after ch29 is", "CHR-AHDIA", "treatment", "After ch29 her treatment status is not stated in numbers anywhere; do not supply one.", book=1)
HP("CLAUDE.md", "Ahdia at 0.7% baseline", "CHR-AHDIA", "baseline", "Per the files: 0.7% at the end of Book 3.", book=3, number=0.7)
HP("CLAUDE.md", "Leah's coma M11-M24", "CHR-LEAH", "injury", "Per the files (Run 1): coma from move 11 to move 24 of Book 3.", book=3)
HP("CLAUDE.md", "Ben's wife Sarah — cause of death UNSPECIFIED (never invent)", "CHR-SARAH", "death", "Dead before the books. Cause unspecified; never invent one.", book="series")
HP("CLAUDE.md", "Leta dies Ch23 (killed by Webb)", "CHR-LETA", "death", "Per the files: killed by Webb (old chapter 23; now Book 3).", book=3)
HG("She has a broken collarbone and three fractured ribs from being trampled", "CHR-MAYA", "injury", "Broken collarbone, three fractured ribs (draft).", book=2)

# ── 17. LOCATIONS ───────────────────────────────────────────────────────────
L = lambda path, q, code, field, value: C.plan("LOCATIONS", "LC", path, q, code=code, field=field, value=value)  # noqa: E731
LR = lambda q, code, field, value: C.ruling("LOCATIONS", "LC", q, code=code, field=field, value=value)  # noqa: E731
LG = lambda q, code, field, value, book=1, chapter=None: C.page("LOCATIONS", "LC", book, q, chapter=chapter, code=code, field=field, value=value)  # noqa: E731
L(TOPO, "third-biggest US city, between twin rivers", "LOC-CALEDONIA", "what", "Third-biggest US city, between twin rivers, a 150-year commerce hub.")
L(TOPO, "Coin", "LOC-CALEDONIA", "rule", "Use the named places; coin nothing else.")
L(TOPO, "midtown (Ahdia's penthouse, 34th floor, keycard access)", "LOC-PENTHOUSE", "where", "Midtown, 34th floor, keycard access.")
L(TOPO, "is publicly a parkour school and covertly the base", "LOC-ACADEMY", "what", "Publicly a parkour school, covertly the base.")
L(TOPO, "the intersection with the bank (ten stories", "LOC-MAIN-STREET", "what", "The intersection with the ten-storey bank, the pharmacy, the overturned bus, the crater.")
L(TOPO, "Natural History Museum on Grand Ave", "LOC-MUSEUM", "where", "On Grand Ave.")
L(TOPO, "Renata's Bakery on Grand", "LOC-LITTLE-POLAND", "what", "Little Poland; Renata's Bakery on Grand.")
L(TOPO, "Rodriguez's Bodega on", "LOC-RODRIGUEZ-BODEGA", "where", "On Morrison Street.")
L(TOPO, "Caledonia Harbor/the docks (District 7)", "LOC-DOCKS", "where", "Caledonia Harbor, District 7.")
L(TOPO, "the endgame", "LOC-MCC", "rule", "The MCC is a base, not transport. The team does not drive.")
LG("a machine that belonged to nobody hummed on a roof", "LOC-MCC", "where", "On a roof thirty blocks south of the team (end of Book 1).", chapter="30")
LG("horseshoe of monitors", "LOC-MCC", "what", "A horseshoe of monitors; taken out of a hangar without paperwork.", chapter="30")
LR("teleport from the MCC to the Go Squad", "LOC-MCC", "event", "Book 2: Ahdia works from here and teleports to the team.")
LR("The children were at the campsite while all that may have occurred", "LOC-MONTANA", "event", "The children were at the campsite while the confrontation and explosion happened elsewhere.")
LG("One blue door stood open on Montana. Pine, woodsmoke, the campground", "LOC-MONTANA", "what", "Pine, woodsmoke, the campground.")
LR("gathered in a \"Real World\" style reality show on a tropical island", "LOC-EXILE-ISLAND", "what", "A tropical island; the despots live there on camera.")
LR("finding her exhausted on her bed watching reality TV", "LOC-PENTHOUSE", "event", "End of Book 2: Ruth visits one night and finds Ahdia on her bed with the show on.")
LR("she's been stranded in the between", "LOC-THE-BETWEEN", "event", "Ahdia is stranded here by the end of Book 4 (Joe, as a question).")
LR("a dimensional rift caused by a TRIOMF funded mini-sun", "LOC-FUSION-REACTOR", "event", "The rift Bellatrix emerges from is caused by a TRIOMF-funded mini-sun.")
LG("Caledonia Civic Center", "LOC-CIVIC-CENTER", "what", "Named on the Book 2 draft page.", book=2)
LG("Fifth and Morrison", "LOC-FIFTH-AND-MORRISON", "what", "Named on the Book 2 draft page.", book=2)
LG("Riverside", "LOC-RIVERSIDE", "what", "Named on the Book 2 draft page.", book=2)
L("5_story_bibles/book_2/CANON.md", "## Ahdia's Penthouse (Team Hub)", "LOC-PENTHOUSE", "what", "Per the files: the team hub in Book 2 planning (the MCC ruling of 2026-12-26 now places Ahdia's work at the MCC).")

# ── 18. ORGANIZATIONS ───────────────────────────────────────────────────────
O = lambda path, q, code, field, value: C.plan("ORGANIZATIONS", "OG", path, q, code=code, field=field, value=value)  # noqa: E731
OR_ = lambda q, code, field, value: C.ruling("ORGANIZATIONS", "OG", q, code=code, field=field, value=value)  # noqa: E731
O(TOPO, "The team is EXACTLY six", "ORG-GO-SQUAD", "member", "Exactly six in Book 1: Firas plus five. Ends the book at five on the page with Ahdia on comms. Never invent a seventh.")
O(TOPO, "stay secret, never take credit; NO GUNS; take people", "ORG-GO-SQUAD", "rule", "Stay secret, never take credit; no guns; take people down, don't kill them.")
O(TOPO, "The team does not drive — ever", "ORG-GO-SQUAD", "rule", "The team does not drive, with two ruled exceptions.")
O(TOPO, "Leads the Go Squad.", "ORG-GO-SQUAD", "leader", "Ruth leads at the end of Book 1.")
O(TOPO, "runs a near-police-state under", "ORG-CCPD", "what", "Runs a near-police-state under Chief John Whitford; Kain owns him.")
O(TOPO, "the drives Ben copied in ch21 contain proof the chief is on Kain's", "ORG-CCPD", "holds", "The copied drives prove the chief is on Kain's payroll. Nothing done with them by the end of Book 1.")
O(TOPO, "has **filed a lawsuit over the money paid to the Kain PAC**", "ORG-KAIN-PAC", "event", "Victor's consumer advocacy group has sued over money paid to the Kain PAC.")
O(TOPO, "\"Carl Tucker", "ORG-CARL-TUCKER-TONIGHT", "what", "Kain's friendly media.")
O("5_story_bibles/book_2/CANON.md", "### TRIOMF (Replaces \"Titan Strategic\")", "ORG-TRIOMF", "what", "Per the files: TRIOMF replaces Titan Strategic.")
OR_("a dimensional rift caused by a TRIOMF funded mini-sun", "ORG-TRIOMF", "event", "Funds the mini-sun behind the Book 4 rift.")
OR_("the conclave of the superiors (I believe mentioned in book 1) are fascinated with Earth", "ORG-CONCLAVE", "what", "Fascinated with Earth, the only plane with the three axes of physics. Sent Faraz and Naima as infiltrators.")
OR_("they recalled Naima and Faraz because they deemed their mission was over", "ORG-CONCLAVE", "event", "Recalled the two because it deemed the mission over; enough evidence gathered.")
OR_("Naima jeopardizes the findings or the resources gathered from their deployment by going back to Earth", "ORG-CONCLAVE", "event", "Naima's return is against its wishes and puts its findings at risk.")
OR_("he wants to rule Earth because maybe he discovers something about it that can make him usurp the Conclave", "ORG-CONCLAVE", "event", "Jericho may aim to usurp it.")
OR_("Bellatrix sees Geneva as a way to recreate the conditions for the Conclave to emerge on Earth", "ORG-CONCLAVE", "event", "Bellatrix wants the conditions for a Conclave to emerge on Earth.")
OR_("he becomes the chief science officer of CADENS", "ORG-CADENS", "member", "Jericho becomes chief science officer.")
OR_("the secret from CADENS but not the team", "ORG-CADENS", "rule", "CADENS believes the Seed is dormant through Book 2.")
OR_("Ahdia has been smartly using the FAERIS system to teleport from the MCC to the Go Squad", "ORG-GO-SQUAD", "event", "Book 2: Ahdia supports the team by teleport from the MCC; the team is fully aware.")
OR_("Ruth redeems herself from book 1 by not keeping Ahdia's secret from the rest of the team", "ORG-GO-SQUAD", "event", "Book 3: Ruth tells the team Ahdia's secret.")

sys.exit(1 if C.done() else 0)
