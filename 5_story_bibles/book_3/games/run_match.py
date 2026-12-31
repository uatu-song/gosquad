import json,math,secrets,collections,chess,chess.pgn,sys
rng=secrets.SystemRandom()
n='28'
R=json.load(open(f'r{n}.json'))['rows']
SETS=json.load(open('triplet_sets.json')); CAST=SETS[0]   # random Set 1
SQUAD="Ruth Tess Leah Victor Ben Ryu Ahdia Diana Leta Korede Bourn".split(); ENEMY=["Kain","Whitford","Eidolon","Bellatrix","Secretary of Defense"]
F=["Skill","Nerve","Insight","Charisma","Regard","Trust","Luck","Timing","Notice","Cost"]
S=lambda *a: dict(zip("Strength Speed Agility Durability Fighting Intelligence Wisdom Charisma Nerve Power".split(),a))
CARDS={ # TEST VALUES ONLY (Claude's), 1-7, 4 = ordinary capable adult
"Ruth":S(3,3,4,3,3,6,5,5,4,2),"Tess":S(4,5,6,4,6,5,5,3,5,4),"Leah":S(3,5,5,4,4,4,4,5,5,3),"Victor":S(5,5,6,5,6,4,3,6,5,3),
"Ben":S(6,4,4,6,5,4,4,4,4,3),"Ryu":S(3,3,3,3,2,7,4,3,3,5),"Ahdia":S(4,6,6,3,5,5,3,5,4,7),"Diana":S(4,6,6,4,6,6,6,4,6,7),
"Leta":S(3,3,3,3,2,5,5,6,5,1),"Korede":S(3,5,5,3,3,4,3,4,3,1),"Bourn":S(3,3,3,3,3,6,6,5,6,4),
"Kain":S(3,3,3,3,2,5,3,6,2,4),"Whitford":S(4,3,3,4,4,4,3,4,3,3),"Eidolon":S(6,6,5,6,5,4,3,2,7,7),"Bellatrix":S(4,4,4,6,3,7,2,3,6,7),"Secretary of Defense":S(3,2,2,3,2,5,4,5,4,5)}
OWN={"Ruth":{"Nerve":2,"Trust":2},"Ahdia":{"Cost":3,"Timing":2},"Tess":{"Insight":2,"Trust":2},"Leah":{"Nerve":2,"Cost":2},"Victor":{"Charisma":2,"Regard":2},
"Ben":{"Nerve":2},"Ryu":{"Skill":2,"Regard":2},"Diana":{"Insight":3,"Notice":0},"Leta":{"Charisma":2,"Notice":2},"Korede":{"Notice":2},"Bourn":{"Trust":2,"Notice":2},
"Kain":{"Notice":2,"Nerve":2},"Whitford":{"Trust":2},"Eidolon":{"Nerve":3},"Bellatrix":{"Insight":2},"Secretary of Defense":{}}
P=lambda a,b,**w:(frozenset((a,b)),w)
PAIR=dict([P("Victor","Leah",Regard=3,Nerve=2),P("Ruth","Ahdia",Trust=3,Cost=2),P("Ryu","Ahdia",Regard=2,Cost=2,Trust=2),P("Tess","Whitford",Trust=3),P("Tess","Leta",Regard=2,Trust=2),
P("Ruth","Tess",Trust=2),P("Ruth","Ben",Trust=2),P("Ruth","Leah",Trust=2,Cost=2),P("Ruth","Ryu",Trust=2),P("Ruth","Bourn",Trust=2),P("Ahdia","Leah",Trust=2),P("Ahdia","Ben",Trust=2),
P("Ahdia","Korede",Skill=2),P("Ahdia","Bourn",Trust=2),P("Ahdia","Kain",Nerve=2),P("Ahdia","Bellatrix",Cost=3,Insight=2),P("Bellatrix","Diana",Insight=3),P("Bellatrix","Kain",Insight=2,Trust=2),
P("Kain","Eidolon",Trust=2),P("Kain","Whitford",Charisma=2,Trust=2),P("Leah","Tess",Trust=2),P("Bourn","Ryu",Trust=2)])
COUPLE={frozenset(("Victor","Leah")),frozenset(("Tess","Leta"))}; POSSIBLE={frozenset(("Ryu","Ahdia"))}
STATFOR={"Timing":"Speed","Cost":"Durability","Insight":"Wisdom","Charisma":"Charisma","Nerve":"Nerve"}
SKILLSTATS=["Fighting","Agility","Power","Intelligence"]
wp=lambda v:100/(1+math.exp(-0.368208*v))
g=chess.pgn.read_game(open(f'g{n}.pgn')); b=g.board()
NM={1:'pawn',2:'knight',3:'bishop',4:'rook',5:'queen',6:'king'}
ident={sq:('White' if p.color else 'Black',chess.square_name(sq)+' '+NM[p.piece_type]) for sq,p in b.piece_map().items()}
def holders(k):
    grp=SQUAD if k[0]=='White' else ENEMY
    return [p for p in grp if k[1] in CAST[p]]
M={p:dict(Health=10,Morale=10,Power=10) for p in CARDS}
REL=collections.defaultdict(lambda:dict(Regard=0.0,Trust=0.0,scenes=0)); LED=collections.defaultdict(collections.Counter); OWNED=collections.Counter(); PMSUM=collections.Counter()
log=[]; sparks=[]; last={0:wp(0.2),1:wp(0.2)}
lvl=lambda s:"very high" if s>=10 else "high" if s>=5 else "very low" if s<=-10 else "low" if s<=-5 else "middling"
for i,mv in enumerate(g.mainline_moves()):
    side=i%2; r=R[i]; k=ident.pop(mv.from_square)
    pn=r['postnum']
    cur=(100.0 if side==0 else 0.0) if pn is None else (100.0 if pn>=90 else 0.0 if pn<=-90 else wp(pn))
    value=(cur-last[side])*(1 if side==0 else -1); last[side]=cur
    capk=None
    if b.is_capture(mv): capk=ident.pop(mv.to_square)
    if b.is_castling(mv):
        rk=chess.square_rank(mv.from_square); kf=chess.square_file(mv.to_square); rf,rt=(7,5) if kf==6 else (0,3); ident[chess.square(rt,rk)]=ident.pop(chess.square(rf,rk))
    ident[mv.to_square]=k; b.push(mv)
    H=holders(k); CH=holders(capk) if capk else []
    e=dict(tag=r['tag'],san=r['san'],side=k[0],piece=k[1],value=round(value,1),taken=capk[1] if capk else None,holders=H,taken_from=CH)
    grp=SQUAD if side==0 else ENEMY
    # morale for the whole side on big swings
    if abs(value)>=25:
        for p in grp: M[p]['Morale']=max(0,min(10,M[p]['Morale']+(1 if value>0 else -1)))
    for p in CH: M[p]['Morale']=max(0,M[p]['Morale']-2)
    if not H:
        e['owner']=None; e['note']='flag move' if 'king' in k[1] else 'piece held by nobody'
        rolls={f:rng.randint(1,20) for f in ("Luck","Timing","Notice")}; e['rolls']=rolls
        e['read']=[(f,round(v-10.5+value/10,1)) for f,v in rolls.items()]
        log.append(e); continue
    orolls={p:rng.randint(1,20) for p in H}; owner=max(H,key=lambda p:(orolls[p],rng.random())); others=[p for p in H if p!=owner]+CH
    e['owner_rolls']=orolls; e['owner']=owner; e['scene']=others; OWNED[owner]+=1; PMSUM[owner]+=value
    skillstat=SKILLSTATS[rng.randint(0,3)]; e['skill_from']=skillstat
    m=M[owner]; fac=[]
    for f in F:
        roll=rng.randint(1,20); stat=skillstat if f=="Skill" else STATFOR.get(f)
        mod=0
        if stat:
            sv=CARDS[owner][stat]
            if stat=="Power" and m['Power']<=3: sv=math.ceil(sv/2)
            mod=sv-4
        if f in("Skill","Timing"): mod-= 4 if m['Health']<=2 else 2 if m['Health']<=5 else 0
        if f in("Nerve","Trust"): mod-= 4 if m['Morale']<=2 else 2 if m['Morale']<=5 else 0
        w=OWN[owner].get(f,1); pw=max([PAIR.get(frozenset((owner,o)),{}).get(f,1) for o in others] or [1])
        w=min(3,w*pw)
        score=(roll+mod-10.5)*w+value/10
        fac.append(dict(factor=f,roll=roll,mod=mod,weight=w,score=round(score,1)))
    alone=not others
    readable=[x for x in fac if not(alone and x['factor'] in("Regard","Trust","Charisma"))]
    top=sorted(readable,key=lambda x:-abs(x['score']))[:3]
    e['factors']=fac; e['read']=[(x['factor'],x['score'],lvl(x['score'])) for x in top]
    for x in top: LED[owner][x['factor']+(' high' if x['score']>0 else ' low')]+=1
    sc={x['factor']:x for x in fac}
    # relationships
    for o in others:
        key=frozenset((owner,o)); REL[key]['scenes']+=1
        for f in("Regard","Trust"):
            base=(sc[f]['roll']+sc[f]['mod']-10.5)*min(3,OWN[owner].get(f,1)*PAIR.get(key,{}).get(f,1))
            REL[key][f]+=base
        rr=sc['Regard']['roll']
        if rr>=15:
            if key in COUPLE: sparks.append((r['tag'],owner,o,'couple, romantic')); 
            elif key in POSSIBLE:
                d=rng.randint(1,4); 
                if d==1: sparks.append((r['tag'],owner,o,'coded possible, turned romantic (1 in 4)'))
            elif rr==20:
                d=rng.randint(1,20); e.setdefault('spark_checks',[]).append((o,d))
                if d==20: sparks.append((r['tag'],owner,o,'UNCODED PAIR turned romantic (1 in 400)'))
    # meters
    ch={}
    cs=sc['Cost']['score']; drop=2 if cs>=12 else 1 if cs>=6 else 0
    if drop:
        which='Power' if skillstat=='Power' else 'Health' if (capk or r['check']) else 'Morale'
        m[which]=max(0,m[which]-drop); ch[which]=-drop
    dm=max(-3,min(3,round(value/15)))
    if dm:
        for p in [owner]+[o for o in others if o in grp]:
            M[p]['Morale']=max(0,min(10,M[p]['Morale']+dm))
        ch['Morale (owner and co-holders)']=dm
    e['meter_changes']=ch; e['owner_meters_after']=dict(m)
    log.append(e)
out=dict(cast=CAST,cards=CARDS,log=log,sparks=sparks,meters=M,owned=OWNED,pm=dict(PMSUM),led={p:dict(c) for p,c in LED.items()},
 rel={' + '.join(sorted(k)):v for k,v in REL.items()})
json.dump(out,open('run1.json','w'),indent=1,default=list)
print('sparks',sparks)
for p in SQUAD+ENEMY: print(f"{p:22} owned {OWNED[p]:2} pm {PMSUM[p]:+7.1f} {M[p]} {LED[p].most_common(3)}")
print(sorted(((round(v['Regard'],1),round(v['Trust'],1),v['scenes'],' + '.join(sorted(k))) for k,v in REL.items()),key=lambda x:-abs(x[0])-abs(x[1]))[:14])
print(sum(1 for e in log if e['owner'] is None), [ (e['tag'],e['san'],e['note']) for e in log if e['owner'] is None])
