import os,tempfile,collections,sys
os.environ["DICE_LOG"]=os.path.join(tempfile.mkdtemp(),"r.jsonl")
import dice,play_game,standin_cast
N=int(sys.argv[1]) if len(sys.argv)>1 else 200;C=collections.Counter()
for g in range(N):
    st,log=play_game.play(standin_cast.cast(0))
    net={p:sum(c[k]-st["start_cards"][p].get(k,4) for k in c) for p,c in st["cards"].items()}
    C["someone near death (Health 2 or less)"]+=any(m["Health"]<=2 for m in st["meters"].values())
    C["someone at zero Health"]+=any(m["Health"]==0 for m in st["meters"].values())
    C["someone spirit broken (Morale 2 or less)"]+=any(m["Morale"]<=2 for m in st["meters"].values())
    C["someone up 4+ card points"]+=max(net.values())>=4
    C["someone up 6+"]+=max(net.values())>=6
    C["someone down 4+"]+=min(net.values())<=-4
    C["someone down 6+"]+=min(net.values())<=-6
    C["a stat above 7"]+=any(v>7 for c in st["cards"].values() for v in c.values())
    C["a stat at 1 that began 3+"]+=any(c[k]==1 and st["start_cards"][p].get(k,4)>=3 for p,c in st["cards"].items() for k in c)
    C["people unchanged (card)"]+=sum(1 for v in net.values() if v==0)
    C["ups"]+=sum(e[4] for e in st["events"] if e[1]=="card" and e[4]>0); C["downs"]-=sum(e[4] for e in st["events"] if e[1]=="card" and e[4]<0)
    C["both a near-death and an up 4+"]+=any(m["Health"]<=2 for m in st["meters"].values()) and max(net.values())>=4
ok,out=dice.check(verbose=False); print(out[-1])
for k,v in C.items(): print(f"{k}: {v/N:.2f}")
