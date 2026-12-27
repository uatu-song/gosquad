#!/usr/bin/env python3
"""Split whole_campaign.md by Joe's ruling of 2026-12-26: everything Ahdia's steward wrote after
Geneva's assassination leaves Book 2 and is kept for Book 3. Instance 1 (the assassination) is untouched.
Writes book2_campaign.md and book3_ahdia_material.md. Usage: split_books.py (run whole.py first)"""
import os,re
base=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..")
s=open(os.path.join(base,"whole_campaign.md")).read()
cut=s.index("## Round 1:")
head,rest=s[:cut],s[cut:]
# DM narration (not steward text) that tells her hidden side; removed from Book 2 only
DM_CUTS=[l for l in open(os.path.join(base,"continuous","dm_cuts.txt")).read().split("\n") if l.strip()]
HOLD={tuple(l.split("|")) for l in open(os.path.join(base,"continuous","withheld_turns.txt")).read().split("\n") if l and not l.startswith("#")}
used=set();other=[]
b2=[];b3=[];blocks=0;rows=0
for sec in re.split(r"(?m)^(?=## )",rest):
    if not sec: continue
    title=sec.split("\n")[0]; got=[]; roll=""
    keep=[]
    for b in re.split(r"(?m)^(?=### )",sec):
        m=re.match(r"### (\w+)",b); key=(re.match(r"## (\w+ \d+)",title).group(1),m.group(1) if m else "")
        if key in HOLD:
            used.add(key)
            body,_,tail=b.partition("**Where this round ends.**")
            other.append(title+"\n\n"+body.strip()+"\n")
            if tail: keep.append("**Where this round ends.**"+tail)
        elif b.startswith("### Ahdia"): got.append(b.strip()); blocks+=1
        else:
            m=re.search(r"(?m)^\| Ahdia .*\n",b)
            if m: roll=m.group(0).strip(); b=b.replace(m.group(0),""); rows+=1
            keep.append(b)
    b2.append("".join(keep))
    assert len(got)==1,(title,len(got))
    b3.append(title+"\n\n"+("Roll: "+roll+"\n\n" if roll else "")+got[0]+"\n")
out="".join(b2)
assert used==HOLD,HOLD-used
for c in DM_CUTS:
    assert out.count(c)==1,(out.count(c),c)
    out=out.replace(c,"")
head=head.replace("# Book 2 campaign: the whole run in story order","# Book 2 campaign, with Ahdia's steward removed after the assassination")
head=head.replace("Built by continuous/whole.py from campaign_log.md and continuous_log.md.","By Joe's ruling, everything Ahdia's steward wrote after Geneva is shot has been moved to book3_ahdia_material.md, with the turns by other stewards that would show the reader her hidden side. Built by continuous/split_books.py.")
open(os.path.join(base,"book2_campaign.md"),"w").write(head+out)
open(os.path.join(base,"book3_ahdia_material.md"),"w").write("# Ahdia, from the Book 2 campaign, kept for Book 3\n\nEverything Ahdia's steward wrote after Geneva is shot, in story order, verbatim, each with its roll and the DM's ruling. VISIBLE is what anyone in the room or outside her door could see. SEALED is what she was really doing. Rulings are the table's inventions unless tagged otherwise; nothing here is canon until Joe marks it.\n\n"+"# Part one: Ahdia's own turns\n\n"+"\n".join(b3)+"\n# Part two: turns by Ryu, Bellatrix and Eidolon that show her side\n\n"+"\n".join(other))
print(len(other),"other turns;","moved",blocks,"blocks,",rows,"table rows,",len(DM_CUTS),"DM lines cut")
