"""Craft and action layer: humor, literary devices, point of view, action scenes, moves, enemy classes.
Used by build.py and build_b2.py. Tag lines (tags/craft/):
 pov 5-23 who [note]      who holds the point of view, one line per unbroken stretch (narr = outside any one person)
 act 5-23 kind name       an action scene; name '^' = the scene before it goes on
 37 met words | J dry,self who words | PK roll who words | HH kick who words
   device, joke, parkour move, hand-to-hand move.
 37 AP s,j Title = words  a pop culture reference of Ahdia's: s spoken by Ahdia, n narrated from Ahdia's point of view; j a joke, p not. The words are exact and checked against the line."""
import re,os
CON2={120:'In this class',320:'Parkour move',330:'Hand-to-hand move',650:'Occurs',850:'Holds point of view',860:'Makes a joke',870:'Makes a pop culture reference'}
Z=lambda s:re.sub(r'[^a-z0-9]','',s.lower())
def load(H,reg):
    for l in open(H+'/register_craft.txt'):
        if l.strip() and l[0]!='#':
            k,s,n,old,al=l.rstrip('\n').split('|')[:5]
            assert k not in reg,k
            reg[k]=dict(shelf=int(s),name=n,old=old,al=[a for a in al.split('/') if a])
    C=[]
    for l in open(H+'/classes.txt'):
        if l.strip() and l[0]!='#':
            k,s,n,al,mem=l.rstrip('\n').split('|')
            reg[k]=dict(shelf=int(s),name=n,old='',al=[a for a in al.split('/') if a])
            C.append((k,[m for m in mem.split(',') if m]))
    return C
PIN2=['aref_all','aref_sj','aref_sp','aref_nj','aref_np','alljokes','allpov','allacts','p_all','h_all']
SC={'last':None,'n':0}
class BN(float):
    """a beat with a letter, 6a: sorts after 6 and before 7, prints as 6a"""
    def __str__(s):h=round((float(s)-int(s))*10000);return f'{int(s)}'+(chr(96+h//100) if h>=100 else '')+(('-'+ROM[h%100]) if h%100 else '')
    __repr__=__str__
    def __format__(s,f):return str(s)
ROM=['','i','ii','iii','iv','v','vi']
def bn(x):
    if x.isdigit():return int(x)
    m=re.match(r'(\d+)([a-z]?)(?:-([ivx]+))?$',x)   # 4a-ii: after 4a, before 4b
    return BN(int(m[1])+(ord(m[2])-96 if m[2] else 0)/100+(ROM.index(m[3]) if m[3] else 0)/10000)
def read(f,reg,line,body,bad,ref,people):
    """line(n) gives the text; body = line numbers that must have a point of view; people(a,b) = who acts in it"""
    out=[];pov={}
    def add(n,k,c,t,w=()):
        if k not in reg:bad.append(f'{ref}:{n} craft key {k}');return
        out.append((n,k,c,t,tuple(w)))
    L=[l.rstrip('\n') for l in open(f) if l.strip() and l[0]!='#']
    span=lambda a,b:f'lines {a} to {b}' if a!=b else f'line {a}'
    for l in L:
        if l[:4]!='pov ':continue
        m=re.match(r'pov (\d+)-(\d+) (\S+) ?(.*)',l);a,b=int(m[1]),int(m[2]);t=span(a,b)+(f'; {m[4]}' if m[4] else '')
        add(a,m[3],850,t);add(a,'allpov',650,f"{reg[m[3]]['name']}: {t}",[m[3]])
        if 'first person' in m[4]:add(a,'firstperson',650,t,[m[3]])
        for n in [*range(a,b+1),*(x for x in body if x!=int(x) and a<x<b+1)]:
            if n in pov and n in body:bad.append(f'{ref}:{n} two points of view')
            pov[n]=m[3]
    for n in body:
        if n not in pov:bad.append(f'{ref}:{n} no point of view')
    for l in L:
        if l[:4]=='pov ':continue
        if l[:4]=='act ':
            m=re.match(r'act (\d+[a-z]?(?:-[ivx]+)?)-(\d+[a-z]?(?:-[ivx]+)?) (\w+) (.*)',l);a,b=bn(m[1]),bn(m[2]);w=people(a,b)
            if m[4]=='^':add(a,SC['last'],650,span(a,b)+'; goes on from before',w);continue
            SC['n']+=1;k=f"s{SC['n']}";SC['last']=k;reg[k]=dict(shelf=850,name=f"Scene: {m[4]}",old='',al=[],re=None)
            add(a,k,650,span(a,b),w);add(a,'a_'+m[3],650,f'{m[4]}, {span(a,b)}',w)
            if m[3]!='replay':add(a,'allacts',650,f'{m[4]}, {span(a,b)}',w)
            continue
        n,r=l.split(' ',1);n=bn(n)
        for p in r.split(' | '):
            w=p.split(' ')
            if w[0]=='J':
                ty=['j_'+x for x in w[1].split(',')];q=' '.join(w[3:]);who='narrvoice' if w[2]=='narr' else w[2]
                for k in ty:add(n,k,650,q,[who])
                add(n,'alljokes',650,q+' ('+', '.join(reg[k]['name'] if k in reg else k for k in ty)+')',[who])
                add(n,who,860,q,ty+([pov.get(n)] if w[2]=='narr' and pov.get(n) and pov[n]!='narr' else []))
            elif w[0]=='AP':
                ty=w[1].replace(',','');nm,q=' '.join(w[2:]).split(' = ')
                t=f"{q} ({nm}; {'spoken' if ty[0]=='s' else 'narrated'}, {'a joke' if ty[1]=='j' else 'not a joke'})"
                for k in('aref_all','aref_'+ty):add(n,k,650,t,['ahdia'])
                add(n,'ahdia',870,t,['aref_'+ty])
                if (pov.get(n)!='ahdia' and ty[0]=='n'):bad.append(f'{ref}:{n} narrated reference outside Ahdia point of view')
            elif w[0] in('PK','HH'):
                k=('p_' if w[0]=='PK' else 'h_')+w[1];ks=w[2].split(',');q=' '.join(w[3:]);al=k[:2]+'all'
                add(n,k,650,q,ks)
                if k!='h_krav':
                    add(n,al,650,q,[k]+ks)
                    for x in ks:add(n,x,320 if w[0]=='PK' else 330,q,[k])
            else:
                q=' '.join(w[1:]);add(n,'d_'+w[0],650,q)
            if not Z(q) or Z(q) not in Z(line(n)):bad.append(f'{ref}:{n} words not on line: {p}')
    return out,pov
def classes(C,rows,pos):
    """rows: (chapter, line, key, ...). One row per class and paragraph where any member is coded."""
    have={}
    for r in rows:have.setdefault(r[2],set()).add(r[:2])
    out=[]
    for k,mem in C:
        at={x:[] for x in have.get(k,())}
        for m in mem:
            m,_,g=m.partition('@');lo,hi=(None,None)
            if g:lo,hi=[pos(x) for x in g.split('-')]
            for x in have.get(m,()):
                if lo is None or lo<=x<=hi:at.setdefault(x,[]).append(m)
        have[k]=set(at)
        out+=[(x[0],x[1],k,120,'',tuple(ms)) for x,ms in at.items()]
    return out
