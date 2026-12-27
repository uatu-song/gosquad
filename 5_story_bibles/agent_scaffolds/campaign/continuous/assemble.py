#!/usr/bin/env python3
"""Build continuous_log.md from rounds/, turns/, rulings/ and rolls. Usage: assemble.py"""
import os,re,glob,json
base=os.path.dirname(os.path.abspath(__file__))
ORDER=["Ruth","Ahdia","Ben","Tess","Victor","Leah","Leta","Korede","Bellatrix","Kain","Eidolon","Ryu","Bourn"]
out=["# Book 2 campaign: continuous play between the ten instances\n\nEach round, every steward was told how their last attempt went and what the people with them did, then wrote again. Steward text is verbatim. DM rulings are the table's inventions unless tagged otherwise; nothing here is canon until Joe marks it. The ten instances themselves are in campaign_log.md.\n"]
for head in sorted(glob.glob(os.path.join(base,"rulings","r*_head.md"))):
    n=re.search(r"r(\d+)_head",head).group(1)
    out.append(open(head).read().strip()+"\n")
    rolls=json.load(open(os.path.join(base,"rulings",f"r{n}_rolls.json")))
    rul=open(os.path.join(base,"rulings",f"r{n}_rulings.md")).read()
    rd={m.group(1):m.group(2).strip() for m in re.finditer(r"^@(\w+)\n(.*?)(?=^@\w+\n|\Z)",rul,re.S|re.M)}
    for name in ORDER:
        p=os.path.join(base,"turns",f"r{n}_{name}.md")
        if not os.path.exists(p): continue
        t=open(p).read().strip()
        v=rolls.get(name)
        res="failure" if v<=6 else "success at a cost" if v<=14 else "success"
        out.append(f"### {name}: {v}, {res}\n")
        out.append("\n".join("> "+l if l.strip() else ">" for l in t.split("\n"))+"\n")
        if name in rd: out.append("**DM ruling.** "+rd[name]+"\n")
    if "END" in rd: out.append("**Where this round ends.** "+rd["END"]+"\n")
open(os.path.join(base,"..","continuous_log.md"),"w").write("\n".join(out))
print("rounds:",len(glob.glob(os.path.join(base,"rulings","r*_head.md"))))
