import json,secrets,sys
rng=secrets.SystemRandom()
F=["Skill","Nerve","Insight","Charisma","Romance","Trust","Luck","Timing","Notice","Cost"]
CARDS={ # TEST VALUES ONLY, 1-7, 4 = ordinary capable adult
"Ruth":dict(Strength=3,Speed=3,Agility=4,Durability=3,Fighting=3,Intelligence=6,Wisdom=5,Charisma=5,Nerve=4,Power=2),
"Victor":dict(Strength=5,Speed=5,Agility=6,Durability=5,Fighting=6,Intelligence=4,Wisdom=3,Charisma=6,Nerve=5,Power=3),
"Ryu":dict(Strength=3,Speed=3,Agility=3,Durability=3,Fighting=2,Intelligence=7,Wisdom=4,Charisma=3,Nerve=3,Power=5)}
OWN={"Ruth":{"Nerve":2,"Trust":2},"Victor":{"Charisma":2,"Romance":2},"Ryu":{"Skill":2,"Romance":2}}
PAIR={frozenset(("Ruth","Ryu")):{"Trust":2}}
move=dict(tag="1",san="e4",piece="White e2 pawn",value=0.0,skill_stat="Intelligence",holders=["Ruth","Victor","Ryu"])
log={"move":move}
own={p:rng.randint(1,20) for p in move["holders"]}; log["owner_rolls"]=own
owner=max(own,key=own.get); log["owner"]=owner
others=[p for p in move["holders"] if p!=owner]
statfor={"Skill":move["skill_stat"],"Timing":"Speed","Cost":"Durability","Insight":"Wisdom","Charisma":"Charisma","Nerve":"Nerve"}
res=[]
for f in F:
    r=rng.randint(1,20); mod=CARDS[owner][statfor[f]]-4 if f in statfor else 0
    w=OWN[owner].get(f,1)
    for o in others: w*=PAIR.get(frozenset((owner,o)),{}).get(f,1)
    score=(r+mod-10.5)*w+move["value"]/10
    res.append(dict(factor=f,roll=r,mod=mod,weight=w,score=round(score,1)))
log["factors"]=res; log["read"]=sorted(res,key=lambda x:-abs(x["score"]))[:3]
json.dump(log,open("test_roll_move1.json","w"),indent=1)
print(own,owner,others)
for x in res: print(x)
print([ (x["factor"],x["score"]) for x in log["read"]])
