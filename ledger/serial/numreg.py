"""Permanent numbers. numbers.tsv holds every number ever given; a number is never changed and never used again.
A thing is found by its key, then by its named code, then by its name on the same shelf, so renaming one of the three is safe.
New things from Book 1 pages take the next plain number on their shelf; new things from a later book's beats or rulings take the next P number."""
import os
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'numbers.tsv')
def load():
    L=[]
    if os.path.exists(F):
        for l in open(F):
            if l[0]!='#' and l.strip():
                s,n,k,c,nm=l.rstrip('\n').split('\t');L.append([int(s),n,k,c,nm])
    return L
M=os.path.join(os.path.dirname(F),'moves.txt')
MOVES=[l.rstrip('\n').split('|') for l in open(M) if l.strip() and l[0]!='#']
def pointers(folder,reg,code):
    """a page under each old number that says where the thing is now"""
    for k,s,n,why in MOVES:
        if k in reg and reg[k].get('num'):open(f'{folder}/{s}-{n}_MOVED.md','w').write(f"# {s}-{n} is now {code(k)} {reg[k]['name']}\n\n{why}. The old number is not used for anything else.\n")
def assign(reg,keys,bad,P=False):
    L=load()
    for k,s,n,why in MOVES:   # retire the old number: its line stays, under a key nothing else has
        for r in L:
            if (r[0],r[1],r[2])==(int(s),n,k):r[2:]=['moved: '+k,'',f'(moved off this shelf) {r[4]}']
    used={(r[0],r[1]) for r in L};assert len(used)==len(L),'numbers.tsv has a number twice'
    sk=lambda k:'scene: '+reg[k]['name'] if reg[k]['shelf']==850 and k[0]=='s' and k[1:].isdigit() else k
    byk={r[2]:r for r in L};byc={c:r for r in L for c in r[3].split()};byn={(r[0],r[4]):r for r in L}
    claimed={sk(k) for k in reg};new=[];took={}
    for k in keys:
        v=reg[k];s=sk(k)
        r=byk.get(s)
        if not r:
            for q in [byc.get(c) for c in v['old'].split()]+[byn.get((v['shelf'],v['name']))]:
                if q and q[2] not in claimed:r=q;break
        if r and r[0]!=v['shelf']:bad.append(f"{k} is numbered {r[0]}-{r[1]} and cannot move to shelf {v['shelf']}");v['num']=r[1];continue
        if not r:
            n=max([int(a.strip('P')) for h,a in used if h==v['shelf'] and (a[0]=='P')==P]+[0])+1
            r=[v['shelf'],('P' if P else '')+str(n),s,v['old'],v['name']];L.append(r);used.add((r[0],r[1]));new.append(k)
        r[2:]=[s,' '.join(dict.fromkeys(r[3].split()+v['old'].split())),v['name']];byk[s]=r
        t=(r[0],r[1])
        if took.setdefault(t,k)!=k:bad.append(f'{k} and {took[t]} share {t}')
        v['num']=r[1] if r[1][0]=='P' else int(r[1])
    L.sort(key=lambda r:(r[0],r[1][0]=='P',int(r[1].strip('P'))))
    with open(F+'.new','w') as f:
        f.write('# shelf\tnumber\tkey\tnamed codes\tname. Written by the build. Never edit or delete a line: a number once given is never changed or reused.\n')
        for r in L:f.write('\t'.join(map(str,r))+'\n')
    os.replace(F+'.new',F)
    if new:print('new numbers:',', '.join(f"{reg[k]['shelf']}-{reg[k]['num']} {reg[k]['name']}" for k in new[:40])+(' ...' if len(new)>40 else ''))
    return new
