#!/usr/bin/env python3
"""Build whole_campaign.md: the ten instances and the eighteen rounds in story order. Usage: whole.py (run assemble.py first)"""
import os,re
base=os.path.dirname(os.path.abspath(__file__))
log=open(os.path.join(base,"..","campaign_log.md")).read()
cont=open(os.path.join(base,"..","continuous_log.md")).read()
# instance sections: the full-table section for instance 1, then instances 2-10
secs=re.split(r"(?m)^(?=#{1,2} )",log)
inst={}
for s in secs:
    m=re.match(r"## Instance (\d+)(, full table| ?:)",s)
    if not m: continue
    n=int(m.group(1))
    if n==1 and "full table" not in s.split("\n")[0]: continue
    inst[n]=s.strip()
rounds={}
for s in re.split(r"(?m)^(?=## Round )",cont)[1:]:
    n=int(re.match(r"## Round (\d+)",s).group(1))
    s=re.sub(r"(?m)^# Stretch .*\n?","",s).strip()
    rounds[n]=s
assert sorted(inst)==list(range(1,11)) and sorted(rounds)==list(range(1,19)),(sorted(inst),sorted(rounds))
out=["# Book 2 campaign: the whole run in story order\n\nTen instances on the 17-move game, with two rounds of continuous play after each of the first nine. Every steward wrote every turn. Steward text is verbatim. DM rulings are the table's inventions unless tagged otherwise; nothing here is canon until Joe marks it. Built by continuous/whole.py from campaign_log.md and continuous_log.md.\n"]
for i in range(1,11):
    out.append(inst[i]+"\n")
    if i<10:
        out.append(rounds[2*i-1]+"\n"); out.append(rounds[2*i]+"\n")
open(os.path.join(base,"..","whole_campaign.md"),"w").write("\n".join(out))
print("instances:",len(inst),"rounds:",len(rounds))
