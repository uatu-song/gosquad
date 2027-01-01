"""Read the six standing rater threads' sheets into the run's QC file, so the dashboard shows them.
  python3 ratings_in.py RUN.json [RATINGS_DIR]
Joe, Dec 31 2026 (B-0894): raters reinstated as lasting threads; "put the ratings back on the html".
Each heading that names a half and ends in a score is one round for that rater; a later heading for the same half is the next round."""
import json, os, re, sys
run = sys.argv[1]; src = sys.argv[2] if len(sys.argv) > 2 else "/mnt/project-files/book3/ratings/"
SEATS = [("theme", "Theme"), ("originality", "Originality"), ("character", "Character consistency"), ("continuity", "Continuity"), ("board", "Fits the board"), ("dice", "Fits the dice")]
qp = os.path.splitext(run)[0] + "_QC.json"; qc = json.load(open(qp)) if os.path.exists(qp) else {}
new = {}
for fn, seat in SEATS:
    p = os.path.join(src, fn + ".md")
    if not os.path.exists(p): continue
    parts = re.split(r"(?m)^(#{2,3} .*)$", open(p).read())
    for h, body in zip(parts[1::2], parts[2::2]):
        m = re.search(r"(?:QC_RUN1_MOVE_|file )(\d+)", h) or re.search(r"\((\d+)\)\s*:", h)      # "(QC_RUN1_MOVE_21.md)", "(file 21)" or a bare "(21):"
        if not m or ":" not in h: continue
        s = re.search(r"\d+(?:\.\d+)?", h.rsplit("):", 1)[-1] if "):" in h else h.rsplit(":", 1)[-1])
        if not s: continue
        reasons = " ".join(body.split())
        new.setdefault(m.group(1), {}).setdefault(seat, []).append({"score": float(s.group()), "reasons": reasons[:900] + ("…" if len(reasons) > 900 else "")})
    for m in re.finditer(r"(?m)^\*\*(\d+), move [^:*]*: (\d+(?:\.\d+)?)\.?\*\*(.*)$", open(p).read()):      # the board rater's one-line form: **3, move 2 squad (f3): 7.** reasons
        new.setdefault(m.group(1), {}).setdefault(seat, []).append({"score": float(m.group(2)), "reasons": m.group(3).strip()[:900]})
for k, v in new.items(): qc[k] = v
qc["_standing"] = sorted(new, key=int)
json.dump(qc, open(qp, "w"), indent=1, ensure_ascii=False)
for k in sorted(new, key=int): print(k, {a: [r["score"] for r in v] for a, v in new[k].items()})
