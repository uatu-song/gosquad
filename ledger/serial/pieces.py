"""Who holds which chess pieces in a book's game. Read live from that book's triplets file, so a changed set recodes itself.
Every holding is two rows (concept 880): one on the person, one on the piece. Every piece's moves are one row (concept 200)."""
import re,os,collections
DOC={2:'../../5_story_bibles/book_2/BOOK2_TRIPLETS_PROPOSED.md'}   # a later book: add its triplets file and its working ruling
WORK={2:'B-0570'}
JOE={2:{('korede','d-pawn'):'B-0106',**{('eidolon',p):'B-0138' for p in('dark bishop','g8 knight','a-pawn')},**{('jericho',p):'B-0141' for p in('a-pawn','b7 pawn','f7 pawn')}}}
WHO={'the secretary and whitford':['secdef','whitford'],'webb and the police':['webb','ccpd'],'the shooter':['shooter'],'the crowd':['marchers'],'eidolon':['eidolon']}
W=["king","queen","a1 rook","king's rook","dark bishop","light bishop","b1 knight","g1 knight"]+[c+'-pawn' for c in'abcdefgh']
B=["king","queen","a8 rook","king's rook","dark bishop","light bishop","b8 knight","g8 knight"]+[c+'-pawn' for c in'abcdefgh']
key=lambda side,p:f"pc_{side}_"+re.sub(r"[^a-z0-9]+",'',{'b7 pawn':'b-pawn','f7 pawn':'f-pawn'}.get(p,p))
def reglines(N):return [f"{key(s,p)}|930|Book {N}: {n}'s {p}||" for s,n,L in(('w','White',W),('b','Black',B)) for p in L]
def load(N,H,reg,bad):
    """-> [(person, side, piece, rank, why, ruling)], {piece key: track}"""
    T=open(os.path.join(H,DOC[N])).read().replace('’',"'");hold=[];why={};tr={};side='w'
    for l in T.split('\n'):
        if l[:3]=='## ':side='b' if 'enemy' in l.lower() else 'w' if 'squad' in l.lower() else side
        m=re.match(r'(White|Black): (.+)',l)
        if m:
            s=m[1][0].lower()
            for x in re.split(r'\. (?=[A-Za-z0-9\' -]+: |b7 and f7)',m[2].rstrip('.')):
                if x[:9]=='b7 and f7':
                    for p in('b-pawn','f-pawn'):tr[key(s,p)]='never moves'
                    continue
                p,_,w=x.partition(': ');tr[key(s,p.lower())]=w
        m=[x.strip() for x in l.split('|')[1:-1]] if l[:2]=='| ' and l[:11]!='| Character' else []
        if m:
            n=re.sub(r' *\(.*','',m[0]).lower()
            for r,p in enumerate(m[1:4],1):
                p=re.sub(r' *\(.*','',p).strip().lower()
                if p and p!='none':
                    for k in WHO.get(n,[n]):hold.append([k,side,p,r,n])
        m=re.match(r"- ([A-Z][A-Za-z ]+?)\. (.+)",l)
        if m:
            q=re.split(r"(?:(?<=\. )|^)((?:[a-h]\d|[Kk]ing's|[Dd]ark|[Ll]ight|[a-h]-pawn|King|Queen)(?: rook| knight| bishop)?)(?: \([^)]*\))?(?:: |\. (?=[A-Z]|$)| only; )",m[2])
            for a,b in zip(q[1::2],q[2::2]):why[m[1].lower(),a.lower()]=b.strip()
            if 'Their secret: ' in m[2]:why[m[1].lower(),'c-pawn']=re.search(r'Their secret: (.+?\.)',m[2])[1]
    why={k:re.sub(r' *Their secret: .*','',v) if k[1]!='c-pawn' else v for k,v in why.items()}
    if N==2:
        if 'White a-pawn, Black b7 and f7 pawns' not in T:bad.append('pieces: Jericho\'s set is worded differently now')
        hold+=[['jericho','w','a-pawn',1,'jericho'],['jericho','b','b7 pawn',2,'jericho'],['jericho','b','f7 pawn',3,'jericho']]
    out=[]
    for k,s,p,r,n in hold:
        if k not in reg:bad.append(f'pieces: no such person {k}');continue
        if key(s,p) not in reg:bad.append(f'pieces: no such piece {s} {p} ({k})');continue
        out.append((k,s,p,r,why.get((n,p),''),JOE[N].get((k,p),WORK[N])))
    for s,L in(('w',W),('b',B)):
        for p in L:
            if key(s,p) not in tr:bad.append(f'pieces: no track for {s} {p}')
    return out,tr
def page(f,N,HO,tr,reg,code):
    O='first second third'.split();by=collections.OrderedDict();pc=collections.defaultdict(list)
    for h in HO:by.setdefault(h[0],[]).append(h);pc[key(h[1],h[2])].append(h)
    J=lambda h:' (Joe\'s own)' if h[5]!=WORK[N] else ''
    nm=lambda h:f"{'White' if h[1]=='w' else 'Black'}'s {h[2]}"
    t=[f'# Who holds which chess pieces, Book {N}','',f'{len(by)} holders, {len(HO)} holdings, 32 pieces. The working set for laying the book out again (ruling {WORK[N]}). The sets are Claude\'s, saved at Joe\'s instruction, except those marked Joe\'s own. White is the squad\'s side. A piece being taken is not the person dying. The moves in the last column were checked against the game file.','',
       '## By person','','| Code | Person | First | Second | Third |','|---|---|---|---|---|']
    for k,g in by.items():
        c={h[3]:nm(h)+J(h) for h in g};t.append(f"| {code(k)} | {reg[k]['name']} | "+' | '.join(c.get(i,'') for i in(1,2,3))+' |')
    t+=['','## By piece','','| Code | Piece | Held by | Its moves in the game |','|---|---|---|---|']
    for s,L in(('w',W),('b',B)):
        for p in L:
            q=key(s,p);t.append(f"| {code(q)} | {'White' if s=='w' else 'Black'}'s {p} | "+(', '.join(f"{reg[h[0]]['name']} ({O[h[3]-1]})" for h in pc[q]) or ('Dr. Jericho (unassigned, so his by B-0773; not one of his three)' if s=='b' else 'nobody'))+f" | {tr.get(q,'')} |")
    t+=['','## Why each one','','Claude\'s reasons, from the triplets file. MEDIUM and THIN are its own marks for a weaker fit.','']
    for k,g in by.items():t+=[f"- **{reg[k]['name']}**: "+' '.join(f"{nm(h)}{J(h)}: {h[4] or 'no reason written.'}" for h in g)]
    open(f,'w').write('\n'.join(t)+'\n')
    return len(HO)
