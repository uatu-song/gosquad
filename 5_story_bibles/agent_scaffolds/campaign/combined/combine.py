"""Build combined/book2_combined.md: the draft's scenes and the campaign's, in one story order.

Draft prose is copied from 6_manuscript/book_2 and that folder is never written to. The only changes
to it are the ones in MCC (Joe's ruling T-0604), KOREDE (B-0058), GUNS and HANDS (B-0059, B-0060) and WITHHELD (B-0056), plus dropped beat
numbers and dice lines. Every edit must match exactly once or the build stops.
"""
import re, shutil
from pathlib import Path
from reading_copy import MAIN, ENDING
from secret_identities import SECRET
import penthouse
import hq

HERE = Path(__file__).resolve().parent
DRAFT = HERE.parents[3] / "6_manuscript/book_2"

MCC = [
    ("The penthouse was cold—she kept it that way, easier to stay awake—and the glow from her wall of screens didn't help.",
     "The mobile command center was cold—she kept it that way, easier to stay awake—and the glow from the horseshoe of monitors didn't help."),
    ("from a bank of monitors in a cold penthouse", "from a bank of monitors in a cold command center"),
    ("instead of watching them die from a penthouse", "instead of watching them die from a rooftop"),
    ("One second: penthouse, screens,", "One second: the MCC, screens,"),
    ("watched a riot from my penthouse", "watched a riot from the MCC"),
]
# Joe, 2026-12-26: "Korede is not on go squad yet. He should barely be in it unless plot centric" (B-0058).
# Draft chapter 5 had him on the patrol; his lines go to Leah or Victor, or come out.
KOREDE = [
    ("Tess kept her voice low, but Korede heard it anyway. He shrugged—he didn't know Ahdia well enough to judge. Hadn't seen her at full strength, didn't understand what \"treatment\" meant or what it cost. To him, she was just the time-freezer who sometimes wasn't there.",
     "Tess kept her voice low."),
    ("\"We should leave.\" Korede's voice was quiet.", "\"We should leave.\" Leah's voice was quiet."),
    ("Someone grabbed Korede's arm, trying to pull him from formation. Tess yanked him back,",
     "Someone grabbed Leah's arm, trying to pull her from formation. Tess yanked her back,"),
    ("\"They're going to kill us—\" Korede's voice was rising.", "\"They're going to kill us—\" Leah's voice was rising."),
    ("Korede spoke for the first time since they'd arrived. \"Where was she, though? Really?\"",
     "Leah looked at the floor. \"Where was she, though? Really?\""),
    ("Korede was watching her. He didn't know yet that Tess was his sister's girlfriend. Didn't know the weight of what he'd just witnessed.\n\nBut he noticed: Tess was terrified for someone.",
     "Victor was watching her. He noticed: Tess was terrified for someone."),
]
# Joe, 2026-12-26, on Ben's rifle scope in chapter 1: "No guns" (B-0059), then "Doesn't carry anything." (B-0060), then "He can have binocs or just a scope" (B-0061).
GUNS_01 = [
    ("prone behind his scope. His feed showed the crowd from above, crosshairs drifting methodically across",
     "prone at the roof's edge with his binoculars. His feed showed the crowd from above, drifting methodically across"),
    ("On his feed, the crosshairs panned across", "On his feed, the view panned across"),
    ("Night Knight asked, scope still sweeping.", "Night Knight asked, binoculars still sweeping."),
    ("Even Ben, prone and still behind his scope,", "Even Ben, prone and still on his rooftop,"),
    ("Landed in a roll, scope up before", "Landed in a roll, binoculars up before"),
    ("Ben's crosshairs tracked one of them.", "Ben's binoculars tracked one of them."),
    ("Ben said, scope tracking.", "Ben said, still tracking."),
]
GUNS_05 = [("A kid asked Ben if he was really a sniper.", "A kid asked Ben if he could really jump between rooftops."),
           ("Ben checked his scanner.", "Ben was reading it off his feed.")]
HANDS_11 = [("Zip-ties secured in seconds.", "Pinned in seconds.")]
HANDS_12 = [("Zip-ties securing wrists in seconds.", "Wrists pinned in seconds.")]
# The campaign beats where Korede's own turn moves the plot: he records the shot, posts it, is hunted at
# the vigil, calls the crowd to the academy, finds the second Kain's cuff, films Kain's hands.
KOREDE_KEEPS = {1, 4, 7, 13, 19, 25}
# (chapter, first words of a paragraph taken out because it tells the reader what Ahdia is hiding)
WITHHELD = {
    "03": ["She didn't know yet what that trust would cost her.", "But that was later. That was a different kitchen"],
    "09": ["Somewhere in Eastern Europe", "He didn't know about her operations.", "Hero complex. Isolation.",
           "Both of them drowning in purpose"],
}

def scene(ch, *names):
    """Return the named '## ' sections of a draft chapter, cleaned of beat numbers and dice."""
    t = (DRAFT / f"chapter_{ch}.md").read_text()
    for a, b in {"01": MCC + GUNS_01, "05": KOREDE + GUNS_05, "11": HANDS_11, "12": HANDS_12}.get(ch, []):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    out = []
    parts = re.split(r"(?m)^(?=## )", t)
    for n in names:
        hit = [p for p in parts if p.startswith("## ") and p.split("\n")[0][3:].startswith(n)]
        assert len(hit) == 1, (ch, n, len(hit))
        body = hit[0].split("\n", 1)[1]
        body = re.sub(r"(?m)^### Beats? .*\n|^\*\*Rolls:\*\*.*\n|^\*End Chapter.*\n?|^\*\*Continues in.*\n?|^### (?=Ahdia|Tess|Kain)", "", body)
        out.append(body.strip().strip("-").strip())
    t = "\n\n---\n\n".join(out)
    for w in WITHHELD.get(ch, []):
        ps = t.split("\n\n")
        if any(p.startswith(w) for p in ps):
            t = "\n\n".join(p for p in ps if not p.startswith(w))
            used.add(w)
    return re.sub(r"\n{3,}", "\n\n", t)

used = set()
beats = re.split(r"(?m)^## ", MAIN)[1:]
camp = [b.split("\n", 1) for b in beats]          # 28 beats, in order
assert len(camp) == 28, [c[0] for c in camp]

def played(n):
    title, body = camp[n - 1]
    if n == 1:                                     # the draft's own prose is Ahdia's side of this minute
        body, k = re.subn(r"(?ms)^### Ahdia\n.*?(?=^### )", "", body)
        assert k == 1
    if n not in KOREDE_KEEPS:
        body, k = re.subn(r"(?ms)^### Korede\n.*?(?=^### |\Z)", "", body)
        assert k == 1, n
    if n == 28:
        body += "\n" + ENDING.split("### Where the book ends")[0]
    body = re.sub(r" ?The squad's standing on the board is [^.]*\.", "", body)
    body = re.sub(r"(?<=\S) {2,}", " ", body)
    return title.strip(), body.strip()

D = "draft"
PLAN = [
    ("Part 1: The riot and the shooting", [
        (D, "01", "The riot", ["Scene 1:", "Scene 2:"]),
        (D, "01", "CADENS medical", ["Scene 3:"]),
        (D, "01", "County lockup", ["Scene 3.5:"]),
        (D, "01", "The deal with Bourn", ["Scene 4:"]),
        (D, "02", "The memorial", ["Scene 1:"]),
        (D, "02", "Forty seconds", ["Scene 2:"]),
        1, 2, 3]),
    ("Part 2: The vigil and the names", [
        4, 5, 6, 7, 8, 9, 10, 11,
        (D, "04", "The alley", ["Scene 2:"]),
        (D, "03", "The kettle", ["Scene 3:"]),
        12, 13, 14, 15, 16]),
    ("Part 3: Without Ahdia", [
        17,
        (D, "05", "The patrol mob", ["Scene 1:", "Scene 2:", "Scene 3:", "Scene 4:"]),
        (D, "06", "Ben alone", ["Scene 2:"]),
        (D, "05", "Webb walks free", ["Scene 6:"]),
        (D, "06", "Tess and Leta at home", ["Scene 1:"]),
        (D, "09", "Ben finds the pattern", ["Scene 1:", "Scene 2:"]),
        (D, "10", "But and and", ["Scene 1:", "Scene 2:", "Scene 3:", "Scene 4:", "Scene 5:"]),
        (D, "11", "Four protests in one night", ["Scene 1:", "Scene 2:", "Scene 3:", "Scene 4:", "Scene 5:", "Scene 6:", "Chapter Close"]),
        (D, "12", "Triage", ["Scene 1:", "Scene 2:", "Scene 3:", "Scene 4:", "Scene 5:", "Scene 6:", "Chapter Close"]),
        (D, "09", "Ben submits the case", ["Scene 3:", "Scene 4:", "Scene 5:"]),
        (D, "04", "Bourn is threatened", ["Scene 1:"]),
        18]),
    ("Part 4: Two Kains", [19, 20, 21, 22, 23, (D, "07", "Ruth runs", ["Scene 2:"])]),
    ("Part 5: The election", [24, 25, 26, 27, 28]),
]

out = ["# Book 2, draft and campaign combined\n\nWorking assembly in story order, built by combined/combine.py. "
       "**[Draft]** scenes are the existing prose. **[Campaign]** scenes are the stewards' own turns, in first person, "
       "with what the dice made of them. Nothing here is canon until Joe marks it.\n"]
index, n, words = [], 0, {"Draft": 0, "Campaign": 0}
for part, items in PLAN:
    out.append(f"\n# {part}\n")
    for it in items:
        n += 1
        if isinstance(it, int):
            kind, (title, body), src = "Campaign", played(it), f"beat {it}"
            title = title[0].upper() + title[1:]
        else:
            _, ch, title, names = it
            kind, body, src = "Draft", scene(ch, *names), f"ch. {int(ch)}"
        w = len(body.split()); words[kind] += w
        out.append(f"\n## {n}. {title} [{kind}, {src}]\n\n{body}\n")
        index.append((n, part, kind, src, {"The leave paper": "The answer", "One week into the leave": "One week behind the door", "The key in the lock": "The bedroom door"}.get(title, title), w))
assert sorted(i for _, its in PLAN for i in its if isinstance(i, int)) == list(range(1, 29))
assert used == {w for v in WITHHELD.values() for w in v}, "a withheld paragraph was not found"
full = "\n".join(out)
for a, b in SECRET:                                # B-0062 and B-0063: nobody learns who the squad are
    assert full.count(a) == 1, (full.count(a), a[:120])
    full = full.replace(a, b)
full = penthouse.apply(full)                       # B-0064 to B-0066
full = hq.apply(full)                              # B-0067
(HERE / "book2_combined.md").write_text(full)

def held(title, blocks):
    return f"\n# {title}\n" + "".join(f"\n## {h}\n\n{scene(c, *ns)}\n" for h, c, ns in blocks)

(HERE / "draft_held_for_book3.md").write_text(
    "# Draft scenes held out of Book 2\n\nCopied from the draft, which is unchanged. Built by combined/combine.py.\n"
    + held("Ahdia after the shooting: Book 3", [
        ("The street outside (ch. 2)", "02", ["Scene 3:"]), ("Treatment (ch. 2)", "02", ["Scene 4:"]),
        ("The night after: Ahdia, Tess and Kain (ch. 2)", "02", ["Scene 5:"]),
        ("Ryu's house call (ch. 3)", "03", ["Scene 2:"]), ("Parallel isolation (ch. 5)", "05", ["Scene 5:"]),
        ("Moldova (ch. 8)", "08", ["Scene 1:", "Scene 2:", "Scene 3:"])])
    + held("Bellatrix as Geneva: a later book", [("Nowhere (ch. 2)", "02", ["Scene 6:"])])
    + held("Already covered by the campaign", [
        ("Team debrief (ch. 3)", "03", ["Scene 1:"]), ("Neutral ground (ch. 4)", "04", ["Scene 3:"]),
        ("Ruth visits Ahdia (ch. 7)", "07", ["Scene 1:"])]))
JOINS = """
## Join points for Joe

Places where a draft scene and the campaign tell it differently. The combined file leaves both as written.

1. **The shooting (scenes 5 to 7).** The draft has Ahdia standing in the wings and saving three people. The campaign, on Joe's ruling, has her in the MCC and saving one. *Suggested:* put her in the MCC in the draft scene and keep the draft's rescue.
2. **The patrol mob (scene 26).** Korede is out of it, by Joe's ruling. Ahdia being late from treatment now fits, since she has pulled away on her own. Still open: Ryu is on comms, and in the campaign he is suspended by then. *Suggested:* give his lines to FAERIS.
3. **When the squad learns about Eidolon (scenes 26, 40 and 41).** The draft names it after the patrol mob. In the campaign the whole squad learns that something turns fear up only on the day after the two Kains. *Suggested:* keep the earlier reveal and trim the later one.
4. **Victor's lesson (scene 31).** The penthouse now fits, since the squad still meets there. Still open: Leta is in the room, and in the campaign she hasn't met the squad yet. *Suggested:* take Leta out.
"""
rows, last = [], None
for num, part, kind, src, title, w in index:
    if part != last:
        rows.append(f"\n### {part}\n\n| # | Scene | From | Words |\n|---|---|---|---|")
        last = part
    rows.append(f"| {num} | {title} | {kind}, {src} | {w:,} |")
(HERE / "book2_map.md").write_text(f"# Book 2 combined: scene map\n\n{len(index)} scenes, about {sum(words.values()):,} words: {words['Draft']:,} from the draft and {words['Campaign']:,} from the campaign.\n" + JOINS + "\n## Scenes in order\n" + "\n".join(rows) + "\n")
for r in index: print(*r, sep=" | ")
print(words, sum(words.values()))
