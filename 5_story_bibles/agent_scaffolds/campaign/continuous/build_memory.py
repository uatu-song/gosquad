#!/usr/bin/env python3
"""Build each steward's private record: memory/<Name>.md.
Usage: build_memory.py <last_instance_reached> <last_round_played>
Story order: instance 1, r01, r02, instance 2, r03, r04, ... (two rounds follow each instance).
Each file holds only that steward's own turns and how each went for them. No other steward's text."""
import os,re,sys,json
base=os.path.dirname(os.path.abspath(__file__))
NAMES=["Ruth","Ahdia","Ben","Tess","Victor","Leah","Leta","Korede","Bellatrix","Kain","Eidolon","Ryu","Bourn"]
li,lr=int(sys.argv[1]),int(sys.argv[2])
log=open(os.path.join(base,"..","campaign_log.md")).read()
secs=re.split(r"^## ",log,flags=re.M)
inst={}
for s in secs:
    m=re.match(r"Instance (\d+)",s)
    if not m: continue
    n=int(m.group(1))
    for t in re.finditer(r"^### (\w+)[^\n]*\n+((?:>[^\n]*\n?)+)",s,re.M):
        body="\n".join(l[1:].strip() for l in t.group(2).strip().split("\n"))
        inst.setdefault(n,{}).setdefault(t.group(1),body)
def res(v): return "failure" if v<=6 else "success at a cost" if v<=14 else "success"
os.makedirs(os.path.join(base,"memory"),exist_ok=True)
for name in NAMES:
    out=[f"# {name}: your own record so far\n\nThese are your own earlier turns in this campaign, in story order, exactly as you wrote them. Stay consistent with them. How each attempt turned out is on the sheet the DM gave you at the time; the latest sheet repeats what still matters.\n"]
    for i in range(1,li+1):
        if name in inst.get(i,{}): out.append(f"## Earlier (scene {i})\n\n{inst[i][name]}\n")
        for r in (2*i-1,2*i):
            if r>lr: continue
            p=os.path.join(base,"turns",f"r{r:02d}_{name}.md")
            if os.path.exists(p):
                v=json.load(open(os.path.join(base,"rulings",f"r{r:02d}_rolls.json")))[name]
                out.append(f"## Round {r} (you rolled {v}: {res(v)})\n\n{open(p).read().strip()}\n")
    open(os.path.join(base,"memory",f"{name}.md"),"w").write("\n".join(out))
print({n:len(inst.get(n,{})) for n in sorted(inst)})
