#!/usr/bin/env python3
"""Build the dashboard page for a sealed run, showing only the moves opened so far.
   python3 feed.py RUN.json FILLS.json N OUT.html      (N = turns opened)
Nothing past turn N is written into the page."""
import json, sys, html, os, re, chess, chess.pgn
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book3_cast
from play_game import level
run = json.load(open(sys.argv[1]))
if run.get("sides"): book3_cast.SQUAD = run["sides"]["White"]; book3_cast.ENEMY = [p for p in run["sides"]["Black"] if p not in run["sides"]["White"]]
fills = json.load(open(sys.argv[2])); N = int(sys.argv[3]); out = sys.argv[4]
PGN = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "g28.pgn")
E_ = html.escape
WORDS = {"Skill":("done well","botched"),"Nerve":("brave","afraid"),"Insight":("understood it","missed it"),"Charisma":("people came with them","people pulled away"),
 "Luck":("chance helped","chance hurt"),"Timing":("on time","late"),"Notice":("widely seen","unseen"),"Cost":("heavy price","light price"),
 "Regard":("warmth","friction"),"Trust":("relied on","doubted")}
def phrase(x):
    w = WORDS[x["factor"]][0 if x["off"] > 0 else 1]
    return x["factor"] + (" with " + x["with_"] if "with_" in x else ""), w
def outcome(v):
    a = abs(v); s = "for the squad" 
    if a < 3: return "even", "Even. Nothing won or lost."
    word = "Slightly" if a < 10 else "Clearly" if a < 25 else "Hugely"
    return ("good" if v > 0 else "bad"), f"{word} {'good' if v > 0 else 'bad'} for the side that moved."
REPORT = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "GAME_28_REPORT.md")
def nm(t): return f"move {(t+1)//2}, {chr(39)+chr(39) and ('squad' if t%2 else 'villains')}"
_t = open(REPORT).read(); _t = _t[_t.index("## Each move traced forward"):_t.index("### The long threads")]
LEADS = [re.sub(r"^- \*\*.*?\*\* \((White|Black)\): ", "", l) for l in _t.split("\n") if l.startswith("- **")]
assert len(LEADS) == 56, len(LEADS)
g = chess.pgn.read_game(open(PGN)); b = g.board(); boards = []; FROM = []; lastmoved = {}; tags = [e["tag"].rstrip(".") + (" (reply)" if e["side"] == "Black" else "") for e in run["log"]]
for ti, mv in enumerate(g.mainline_moves()):
    parts = []
    if mv.from_square in lastmoved: parts.append(f"This piece last moved on {nm(lastmoved[mv.from_square]+1)}.")
    else: parts.append("This piece has not moved before.")
    if b.is_capture(mv) and mv.to_square in lastmoved: parts.append(f"It takes the piece that arrived there on {nm(lastmoved[mv.to_square]+1)}.")
    elif b.is_capture(mv): parts.append("It takes a piece that had never moved.")
    FROM.append(" ".join(parts)); lastmoved.pop(mv.from_square, None); lastmoved[mv.to_square] = ti
    b.push(mv); rows = str(b).split("\n"); to = mv.to_square
    boards.append((rows, 7 - chess.square_rank(to), chess.square_file(to)))
def board_html(i):
    rows, r, f = boards[i]; o = []
    for ri, row in enumerate(rows):
        cells = row.split(" ")
        cells = [f'<b class="to">{c}</b>' if (ri == r and ci == f) else c for ci, c in enumerate(cells)]
        o.append(f"{8-ri}  " + " ".join(cells))
    o.append("   a b c d e f g h")
    return "<pre class=\"board\" aria-label=\"Board after this move\">" + "\n".join(o) + "</pre>"
BOOK = sys.argv[5] if len(sys.argv) > 5 else None
_q = os.path.splitext(sys.argv[1])[0] + "_QC.json"; QCALL = json.load(open(_q)) if os.path.exists(_q) else {}; QC = {k: v for k, v in QCALL.items() if not k.startswith("_")}      # Joe, Dec 31 2026: "put the ratings back on the html" (B-0894 reinstated the raters; B-0879 had killed them)
if BOOK:
    import sheet; _c = sheet.load(BOOK); STAND = json.loads(json.dumps(_c["standing"])); meters = json.loads(json.dumps(_c["meters"])); stats = json.loads(json.dumps(_c["cards"]))
else:
    meters = {p: dict(dict(Health=10, Morale=10, Power=10), **book3_cast.METERS.get(p, {})) for p in book3_cast.CARDS}; stats = json.loads(json.dumps(book3_cast.CARDS))
stats0 = json.loads(json.dumps(stats))
start = json.loads(json.dumps(meters)); stand_changes = []; card_changes = []
cards = []
for i in range(N):
    e = run["log"][i]; fl = fills.get(str(i + 1), {})
    for c in e["changes"]:
        if c[0] == "meter": meters[c[1]][c[2]] = max(0, min(10, meters[c[1]][c[2]] + c[3]))
        if c[0] == "standing" and BOOK: STAND.setdefault(c[1], dict(Regard=0, Trust=0)); STAND[c[1]][c[2]] += c[3]
        if c[0] == "standing": stand_changes.append((i + 1, c[1].replace("|", " and ").replace(">", " toward "), c[2], c[3]))
        if c[0] == "card": stats[c[1]][c[2]] += c[3]
        if c[0] == "card": card_changes.append((i + 1, c[1], c[2], c[3]))
    side = "Squad" if e["side"] == "White" else "Villains"
    kind, otext = outcome(e["value"])
    def kind_of(x): return "stood out" if abs(x["off"]) >= 8 else "mild" if abs(x["off"]) >= 4 else "ordinary"   # row shading only; every roll is read (B-0766)
    trs = "".join(f'<tr class="{kind_of(x).replace(" ","-")}"><th scope="row">{E_(phrase(x)[0])}</th><td class="n">{x["dice"]}</td><td class="n">{x["mod"]:+d}</td><td class="n">{x["off"]:+d}</td><td>{level(x["off"])}</td></tr>' for x in e["results"])
    ch = []
    for c in e["changes"]:
        if c[0] == "meter": ch.append(f"{c[1]}: {c[2].lower()} {'+' if c[3]>0 else ''}{c[3]}")
        elif c[0] == "standing": ch.append(f"{c[1].replace('|',' and ').replace('>',' toward ')}: {c[2].lower()} {'+' if c[3]>0 else ''}{c[3]}")
        elif c[0] == "card": ch.append(f"{c[1]}: {c[2].lower()} {'+' if c[3]>0 else ''}{c[3]} on their card")
        elif c[0] == "weight": ch.append(f"{c[1]}: {c[2].lower()} matters {'more' if c[3]>0 else 'less'} to them now")
        elif c[0] == "status": ch.append(f"{c[1].replace('|',' and ').replace('>',' toward ')}: now {c[2]}")
    chtxt = "".join(f"<li>{E_(x)}</li>" for x in ch) or "<li>No changes.</li>"
    who = E_(e["owner"]) + (", with " + ", ".join(E_(o) for o in e["others"]) if e["others"] else ", alone")
    if not e["held"]: who += " (nobody holds this piece, so the whole side rolled for it)"
    def tip(text, why): return f'<span class="why" tabindex="0">{E_(text)}<span class="tipbox" role="tooltip"><b>Why:</b> {E_(why)}</span></span>' if why else E_(text)
    qa = "".join(f"<dt>{E_(q[0])}</dt><dd>{tip(q[1], q[2] if len(q) > 2 else '')}</dd>" for q in fl.get("qa", []))
    hdr = f'<header><span class="num">{(i+2)//2}</span><div><h3>Move {(i+2)//2}, {side.lower()}: {who}</h3><p class="sub">Game move {E_(e["tag"])} · piece: {E_(e["piece"])}</p></div><span class="pill {kind}">{E_(otext)}</span></header>'
    raw = f'''<article class="move raw {kind}" id="raw-{i+1}">{hdr}
  <div class="body"><div class="left">{board_html(i)}<p class="fixed"><b>Fixed by the board:</b> {E_(fl.get("fixed",""))} Value {e["value"]:+.1f}.</p></div>
  <div class="right"><div class="tw"><table class="dice"><thead><tr><th>Question</th><th>Dice</th><th>Push</th><th>From middle</th><th>Read as</th></tr></thead><tbody>{trs}</tbody></table></div>
  <h4>The board's chain</h4><ul class="changes"><li><b>Comes from:</b> {E_(fl.get("from_board") or FROM[i])}</li><li><b>Leads to:</b> {E_(LEADS[i])}</li></ul>
  <p class="shade">Skill drew on {E_(e["skill_from"].lower())}. Working-together bonus: {e["chemistry"]:+d}.</p>
  <h4>What changed</h4><ul class="changes">{chtxt}</ul></div></div></article>'''
    beat = " ".join(tip(x[0], x[1] + (" Known to: " + ", ".join(x[2]) + "." if len(x) > 2 else "")) for x in fl.get("beat", [])) or "Not filled in yet."
    story = f'''<article class="move story {kind}" id="story-{i+1}">{hdr}
  <p class="beat">{beat}</p>
  {f'<p class="rests"><b>Honors what came before:</b> {tip(fl["honors_from"], fl.get("honors_from_why",""))}</p>' if fl.get("honors_from") else ""}
  {f'<p class="rests"><b>Honors what it leads to:</b> {tip(fl["honors_to"], fl.get("honors_to_why",""))}</p>' if fl.get("honors_to") else ""}
  {f'<p class="rests"><b>Rests on:</b> {tip(fl["rests_on"], fl.get("rests_why",""))}</p>' if fl.get("rests_on") else ""}
  {f'<p class="rests"><b>Touches an earlier move:</b> {tip(fl["touches"], fl.get("touches_why",""))}</p>' if fl.get("touches") else ""}</article>'''
    qc = QC.get(str(i + 1), {}); extra = ""
    if fl.get("rulings"): extra += '<h4>Your rulings on this move</h4><ul class="changes">' + "".join(f"<li>{E_(x)}</li>" for x in fl["rulings"]) + "</ul>"
    if fl.get("open"): extra += '<h4>Still open</h4><ul class="changes">' + "".join(f"<li>{E_(x)}</li>" for x in fl["open"]) + "</ul>"
    if qc:
        rounds = max(len(v) for v in qc.values())
        qrows = "".join(f'<tr><th scope="row">{E_(a)}</th>' + "".join(f'<td class="n" title="{E_(v[r]["reasons"]) if r < len(v) else ""}">{(format(v[r]["score"], "g") if r < len(v) else "")}</td>' for r in range(rounds)) + "</tr>" for a, v in qc.items())
        avg = "".join(f'<td class="n"><b>{sum(v[r]["score"] for v in qc.values() if r < len(v)) / max(1, sum(1 for v in qc.values() if r < len(v))):.1f}</b></td>' for r in range(rounds))
        state = "Standing raters" if str(i + 1) in QCALL.get("_standing", []) else "Opened by your override" if str(i + 1) in QCALL.get("_override", {}) else ("Cleared" if all(v for v in qc.values()) and sum(v[-1]["score"] for v in qc.values()) / len(qc) >= 7 else "Blocked: under 7")
        extra += f'<h4>Quality board <span class="tag">{state}</span></h4><div class="tw"><table><thead><tr><th>Rater</th>' + "".join(f"<th>Round {r+1}</th>" for r in range(rounds)) + f'</tr></thead><tbody>{qrows}<tr><th scope="row">Average</th>{avg}</tr></tbody></table></div><p class="note">Each rater worked alone. Hover over a score for its reasons. A second round is the score after a revision.</p>'
    story = story.replace("</article>", extra + "</article>")
    cards.append((raw, story))
def bar(v, s): 
    cls = "crit" if v <= 2 else "warn" if v <= 5 else "ok"
    return f'<span class="bar {cls}" title="{v} of 10 (started at {s})"><i style="width:{v*10}%"></i></span><span class="n">{v}</span>'
_mv = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "game28_moves.json")))
from play_game import acts
_sides = run.get("sides") or {"White": book3_cast.SQUAD, "Black": book3_cast.ENEMY}
def nmoves(p): return sum(1 for m in _mv if p in _sides[m["side"]] and m["piece"] in run["pieces"][p] and acts(run, p, m["tag"]))
def rows(names):
    o = []
    for p in sorted(names, key=lambda x: -nmoves(x)):
        pcs = run["pieces"][p]; m = meters[p]; s = start[p]
        set_ = ' <span class="tag">set by you</span>' if p in ("Tess", "Whitford") else ""
        o.append(f'<tr><th scope="row">{E_(p)}{set_}</th><td class="n">{nmoves(p)}</td><td class="pcs">{E_(", ".join(pcs))}</td><td>{bar(m["Health"],s["Health"])}</td><td>{bar(m["Morale"],s["Morale"])}</td><td>{bar(m["Power"],s["Power"])}</td></tr>')
    return "".join(o)
SN = "Strength Speed Agility Durability Fighting Intelligence Wisdom Charisma Nerve Confidence Power".split()
def vcell(p, k):
    v, v0 = stats[p][k], stats0[p][k]
    return f'<td class="n">{v}</td>' if v == v0 else f'<td class="n chg" title="started at {v0}"><b>{v}</b> <small>({"+" if v>v0 else ""}{v-v0})</small></td>'
values = '<div class="tw"><table><thead><tr><th>Who</th>' + "".join(f'<th title="{k}">{k[:3]}</th>' for k in SN) + '</tr></thead><tbody>' + "".join(f'<tr><th scope="row">{E_(p)}</th>' + "".join(vcell(p, k) for k in SN) + '</tr>' for p in book3_cast.SQUAD + book3_cast.ENEMY) + '</tbody></table></div>'
def sgn(v): return f"+{v}" if v > 0 else str(v)
def standing_table():
    if not BOOK: return ""
    o = []; ppl = book3_cast.SQUAD + book3_cast.ENEMY
    for a in ppl:
        for b in ppl:
            if a >= b: continue
            x = STAND.get(f"{a}>{b}", dict(Regard=0, Trust=0)); y = STAND.get(f"{b}>{a}", dict(Regard=0, Trust=0)); m = x["Regard"] + x["Trust"]; t = y["Regard"] + y["Trust"]
            if not (m or t): continue
            kind = "mutual" if (m > 0 and t > 0) or (m < 0 and t < 0) else "one way" if (m == 0 or t == 0) else "opposed"
            stt = (STAND.get("|".join(sorted((a, b)))) or {}).get("status") or ""
            o.append(f'<tr><th scope="row">{E_(a)}</th><td class="n">{sgn(x["Regard"])} / {sgn(x["Trust"])}</td><th scope="row">{E_(b)}</th><td class="n">{sgn(y["Regard"])} / {sgn(y["Trust"])}</td><td>{kind}{", " + stt if stt else ""}</td></tr>')
    return '<div class="tw scroll"><table><thead><tr><th>Who</th><th>Regard / trust toward the other</th><th>Other</th><th>Theirs back</th><th>Reads as</th></tr></thead><tbody>' + "".join(o) + '</tbody></table></div><p class="note">Each direction is its own number, −5 to +5. Pairs with nothing on record either way are left out. Start numbers are the dossier readers’ estimates.</p>'
head = '<thead><tr><th>Who</th><th>Moves</th><th>Pieces (by starting square)</th><th>Health</th><th>Spirits</th><th>Power</th></tr></thead>'
moved = "".join(f"<li>{nm(n).capitalize()}: {E_(a)}, {E_(f.lower())} {'+' if d>0 else ''}{d}</li>" for n, a, f, d in stand_changes) or "<li>Nothing has moved between any two people yet.</li>"
cardch = "".join(f"<li>{nm(n).capitalize()}: {E_(a)}, {E_(f.lower())} {'+' if d>0 else ''}{d}</li>" for n, a, f, d in card_changes) or "<li>No one's card has changed yet.</li>"
REAL = bool(run.get("sides"))        # the actual run carries its sides; the beta runs do not
TITLE = "Book 3 dashboard" if REAL else "Book 3 beta run feed"; H1 = "Book 3" if REAL else "Book 3 beta run"
LEDE = ("The actual run on the 28-move game." if REAL else "A test of the chess and dice method on the 28-move game.") + " The squad plays the capital letters and loses on the last move. The whole game is rolled and sealed; this page shows only the moves opened so far, newest first."
LABEL = fills.get("_label", "Played by the character agents" if REAL else "Claude's fill, test only")
JER = "Jericho holds a set of three and every piece nobody else has, on both sides. Diana acts on 6, 8, 11 and 26 only." if REAL else "Jericho holds nothing."
WHOSE = ("<li>Yours: Tess's three pieces, Whitford's queen, Leah's b2 pawn, what Diana's three have to be, how Ruth and Ben split, Webb having one, Jericho's rule.</li><li>Claude's proposal: everyone else's pieces.</li><li>Claude's: every number for Webb and Jericho.</li>" if REAL else "<li>Yours: the cast, where Book 2 leaves them, Tess and Whitford's seats, the ruled Book 3 points.</li><li>Random: every other piece, drawn through the checked dice.</li>")
NX = fills.get("_next")      # the next half that needs Joe's setting: briefing rows and a box to type in (Joe, Dec 31 2026: "Add that as a field I need to fill in for the html")
NEXT = "" if not NX else ('<section class="next"><h2>Needs your setting: ' + E_(NX["title"]) + '</h2><dl>' + "".join(f'<dt>{E_(k)}</dt><dd>' + ("<ul>" + "".join(f"<li>{E_(x)}</li>" for x in v) + "</ul>" if isinstance(v, list) else E_(v)) + '</dd>' for k, v in NX["rows"]) + '</dl><label for="setting">Where and when, and anything that has to happen</label><textarea id="setting" rows="4" placeholder="Type the setting here"></textarea><div class="nextrow"><button type="button" id="copyset">Copy</button><span id="copied" class="note" role="status"></span></div><p class="note">This box does not send anything. Press Copy, then paste it into the thread.</p></section><script>(function(){var t=document.getElementById("setting"),b=document.getElementById("copyset"),s=document.getElementById("copied");b.addEventListener("click",function(){t.select();var ok=false;try{ok=document.execCommand("copy")}catch(e){}if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t.value).then(function(){s.textContent="Copied. Paste it into the thread."},function(){s.textContent=ok?"Copied. Paste it into the thread.":"Select the text and copy it by hand."})}else{s.textContent=ok?"Copied. Paste it into the thread.":"Select the text and copy it by hand."}})})();</script>')
page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="claude:search" content="A dashboard for a chess and dice story method. It shows who holds which chess pieces, each person's condition, and a feed of the moves opened so far, each with its board, what the dice said and how the blanks were filled in. Reads like a match tracker or play-by-play log.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;800&family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;600&display=swap">
<style>
:root{{ /* layout: status strip, then two columns: the feed (wide) and a sticky side panel of cast and condition */
  --paper:#eef1f4; --card:#ffffff; --ink:#14202b; --muted:#5a6876; --line:#d3dae1; --accent:#0b6e8f;
  --good:#2f7d4f; --bad:#b3382c; --warn:#b07a12;
  --display:"Archivo","Arial Narrow",Arial,sans-serif; --body:"IBM Plex Sans",system-ui,sans-serif; --mono:"IBM Plex Mono",ui-monospace,Menlo,monospace; }}
@media (prefers-color-scheme: dark){{ :root:not([data-theme="light"]){{ color-scheme:dark; --paper:#0f161d; --card:#17212b; --ink:#e6edf3; --muted:#9aa8b5; --line:#2a3744; --accent:#5cc0e0; --good:#62c389; --bad:#f08576; --warn:#e3b04a; }} }}
:root[data-theme="dark"]{{ color-scheme:dark; --paper:#0f161d; --card:#17212b; --ink:#e6edf3; --muted:#9aa8b5; --line:#2a3744; --accent:#5cc0e0; --good:#62c389; --bad:#f08576; --warn:#e3b04a; }}
*{{box-sizing:border-box}} html,body{{margin:0}} body{{background:var(--paper);color:var(--ink);font:16px/1.5 var(--body)}}
.wrap{{max-width:1240px;margin:0 auto;padding:24px 16px 64px;display:grid;gap:24px}}
h1{{font:800 30px/1.1 var(--display);margin:0;text-wrap:balance}} h2{{font:800 18px/1.2 var(--display);margin:0 0 12px;text-transform:uppercase;letter-spacing:.04em}}
h3{{font:600 18px/1.3 var(--body);margin:0}} h4{{font:600 13px/1.2 var(--body);margin:16px 0 8px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}}
p{{margin:0}} .lede{{color:var(--muted);max-width:65ch;margin-top:8px}}
.strip{{display:flex;flex-wrap:wrap;gap:12px}} .stat{{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:10px 14px;min-width:150px}}
.stat b{{display:block;font:800 22px/1.1 var(--display);font-variant-numeric:tabular-nums}} .stat span{{color:var(--muted);font-size:13px}}
.feeds{{display:grid;gap:16px;min-width:0}} .feedhead,.pair{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;align-items:start}}
@media (max-width:900px){{.feedhead,.pair{{grid-template-columns:minmax(0,1fr)}} .feedhead div:first-child{{display:none}}}}
.side{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:16px;min-width:0;align-items:start}}
.dice td.n{{font:400 14px var(--mono);font-variant-numeric:tabular-nums;text-align:right}} .dice tr.stood-out th,.dice tr.stood-out td{{font-weight:600;background:color-mix(in srgb,var(--accent) 10%,transparent)}} .dice tr.ordinary td,.dice tr.ordinary th{{color:var(--muted);font-weight:400}}
.beat{{margin-top:14px;font-size:17px;line-height:1.6;max-width:62ch}} .rests{{margin-top:12px}} .qa{{margin:14px 0 0;display:grid;gap:6px}} .qa dt{{font-weight:600}} .qa dd{{margin:0 0 6px}}
.why{{position:relative;text-decoration:underline dotted var(--accent);text-underline-offset:3px;cursor:help;outline-offset:2px}} .why:focus-visible{{outline:2px solid var(--accent)}}
.tipbox{{display:none;position:absolute;left:0;top:100%;z-index:5;width:min(360px,80vw);margin-top:6px;padding:10px 12px;background:var(--ink);color:var(--paper);border-radius:6px;font-size:14px;line-height:1.4;text-decoration:none;box-shadow:0 6px 18px rgba(0,0,0,.25)}}
.why:hover .tipbox,.why:focus .tipbox{{display:block}}
.panel,.move{{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:16px;min-width:0}}
.move{{border-left:5px solid var(--line)}} .move.good{{border-left-color:var(--good)}} .move.bad{{border-left-color:var(--bad)}}
.move header{{display:flex;gap:12px;align-items:flex-start;flex-wrap:wrap}} .num{{font:800 28px/1 var(--display);color:var(--accent);min-width:34px;font-variant-numeric:tabular-nums}}
.move header div{{flex:1;min-width:200px}} .sub{{color:var(--muted);font-size:13px}}
.pill{{font-size:13px;padding:4px 10px;border-radius:999px;border:1px solid var(--line);color:var(--muted)}} .pill.good{{color:var(--good);border-color:var(--good)}} .pill.bad{{color:var(--bad);border-color:var(--bad)}}
.body{{display:flex;gap:20px;flex-wrap:wrap;margin-top:12px}} .left{{flex:0 0 auto;max-width:100%}} .right{{flex:1;min-width:240px}} .right h4:first-child{{margin-top:0}}
.board{{font:400 15px/1.35 var(--mono);margin:0;padding:12px 14px;background:var(--paper);border:1px solid var(--line);border-radius:4px;overflow-x:auto}} .board .to{{color:var(--accent);font-weight:600;text-decoration:underline}}
.fixed{{font-size:14px;color:var(--muted);max-width:30ch;margin-top:8px}}
.chips{{list-style:none;margin:0;padding:0;display:grid;gap:6px}} .chip{{border:1px solid var(--line);border-left-width:4px;border-radius:4px;padding:6px 10px;display:flex;gap:8px;flex-wrap:wrap;align-items:baseline}}
.chip.up{{border-left-color:var(--good)}} .chip.down{{border-left-color:var(--bad)}} .chip .f{{font-weight:600}} .chip .lv{{font:600 13px var(--mono)}} .chip.up .lv{{color:var(--good)}} .chip.down .lv{{color:var(--bad)}} .chip .w{{color:var(--muted)}} .chip.quiet{{color:var(--muted)}}
.shade{{margin-top:10px;font-size:14px;color:var(--muted)}} .meaning{{margin-top:14px;font-size:17px;max-width:60ch}} .changes{{margin:0;padding-left:18px;font-size:15px}}
.fill{{margin-top:16px;border-top:1px dashed var(--line);padding-top:4px}} .fill dl{{margin:0;display:grid;gap:6px;max-width:70ch}} .fill dt{{font-weight:600}} .fill dd{{margin:0 0 4px}} .rests{{margin-top:8px;font-size:15px;color:var(--muted)}}
.tag{{font:600 11px var(--body);text-transform:uppercase;letter-spacing:.05em;color:var(--warn);border:1px solid var(--warn);border-radius:3px;padding:1px 5px;margin-left:6px;white-space:nowrap}}
.tw{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:14px}} th,td{{text-align:left;padding:6px 8px;border-bottom:1px solid var(--line);vertical-align:middle}} thead th{{color:var(--muted);font-weight:600;font-size:12px;text-transform:uppercase;letter-spacing:.05em}}
.pcs{{font:400 13px var(--mono)}} .bar{{display:inline-block;width:44px;height:7px;background:var(--line);border-radius:4px;vertical-align:middle;margin-right:6px;overflow:hidden}} .bar i{{display:block;height:100%;background:var(--good)}} .bar.warn i{{background:var(--warn)}} .bar.crit i{{background:var(--bad)}} .n{{font-variant-numeric:tabular-nums}}
.chg{{color:var(--warn)}} .scroll{{max-height:420px;overflow-y:auto;margin-top:10px}} .panel ul{{margin:0;padding-left:18px;font-size:15px}} .note{{color:var(--muted);font-size:14px;margin-top:10px}}
.next{{grid-column:1/-1;background:var(--card);border:2px solid var(--warn);border-radius:8px;padding:16px 18px;margin:14px 0}} .next h2{{margin:0 0 10px}} .next dl{{margin:0 0 12px;display:grid;grid-template-columns:minmax(120px,200px) 1fr;gap:6px 14px}} .next dt{{font-weight:600;color:var(--muted)}} .next dd{{margin:0}} .next dd ul{{margin:0;padding-left:18px}} .next label{{display:block;font-weight:600;margin-bottom:4px}} .next textarea{{width:100%;box-sizing:border-box;font:inherit;padding:8px;border:1px solid var(--line);border-radius:6px;background:var(--bg,#fff);color:inherit}} .nextrow{{display:flex;gap:10px;align-items:center;margin-top:8px}} .next button{{font:inherit;padding:6px 14px;border:1px solid var(--line);border-radius:6px;background:var(--card);color:inherit;cursor:pointer}} @media(max-width:700px){{.next dl{{grid-template-columns:1fr}}}}
</style></head><body><div class="wrap">
<header><h1>{H1}</h1><p class="lede">{LEDE}</p></header>
<div class="strip"><div class="stat"><b>{(N+1)//2} of 28</b><span>moves opened ({N} of 56 halves)</span></div><div class="stat"><b>Tess</b><span>costs the game (set by you)</span></div><div class="stat"><b>Whitford</b><span>delivers the win to Kain (set by you)</span></div><div class="stat"><b>Clean</b><span>roll checker, every die logged</span></div></div>
{NEXT}
<main class="feeds"><div class="feedhead"><div><h2>Raw results</h2><p class="note">The board and every die, as rolled.</p></div><div><h2>Story reading <span class="tag">{E_(LABEL)}</span></h2><p class="note">One short paragraph per move. Each one has to fit the dice and the board's chain. Hover over any sentence, or tab to it, to see what justifies it.</p></div></div>
{"".join(f'<div class="pair">{r}{st_}</div>' for r, st_ in reversed(cards))}</main>
<aside class="side">
<section class="panel"><h2>Squad</h2><div class="tw"><table>{head}<tbody>{rows(book3_cast.SQUAD)}</tbody></table></div></section>
<section class="panel"><h2>Other side</h2><div class="tw"><table>{head}<tbody>{rows(book3_cast.ENEMY)}</tbody></table></div><p class="note">Listed by how many of the game’s moves each person’s pieces make; most moves first, so the leads are at the top. Both kings are flags. Nobody holds them. {JER}</p></section>
<section class="panel"><h2>Attribute values</h2>{values}<p class="note">Read from the values spreadsheet. Start numbers are the dossier readers’ estimates, 1 to 7 at the start, up to 10 in play. A changed number shows its change. Every board state is in the spreadsheet’s Board states tab.</p></section>
<section class="panel"><h2>Between people</h2><h4>Moved in play</h4><ul>{moved}</ul>{standing_table()}</section>
<section class="panel"><h2>Cards changed</h2><ul>{cardch}</ul></section>
<section class="panel"><h2>What is whose</h2><ul>{WHOSE}<li>The dossier readers’ estimates, not yours: every number on a card or between two people. Change any of them in the spreadsheet’s Start tabs.</li><li>The story side is played by one agent per character. Each has the Books 1 and 2 briefs and its own dossier, and is told nothing of moves it was not in. Claude condenses their answers into the paragraph.</li><li>Claude's: what the flags stand for. The squad's flag is its good name with the city. The other side's flag is Kain's hold on his win.</li></ul><p class="note">Health, spirits and power run 0 to 10. Some people start below 10 because of where Book 2 leaves them.</p></section>
</aside></div></body></html>'''
os.makedirs(os.path.dirname(out), exist_ok=True); open(out, "w").write(page); print("wrote", out, len(page))
