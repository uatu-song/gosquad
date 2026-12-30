"""Setups, reminders and payoffs: setups.txt is the only source of concepts 630, 635 and 640."""
import re,collections
T={'S':630,'R':635,'P':640}
z=lambda s:s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\u00a0',' ').lower()
def register(H,reg,bad):
    for l in open(H+'/setups.txt'):
        if l[0]=='=' and '|' in l:
            k,s,n=l[2:].strip().split('|')
            if k in reg:bad.append('DUP KEY '+k)
            else:reg[k]=dict(shelf=int(s),name=n,old='',al=[])
def read(H,reg,CH,line,bad):
    E=collections.OrderedDict();k=None
    for l in open(H+'/setups.txt'):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#':continue
        if l[0]=='=':
            k=l[2:].strip().split('|')[0]
            if k not in reg:bad.append('setups.txt: key '+k+' not in register')
            continue
        m=re.match(r'([SRP]) (\w+):(\d+) (.+?)(?: ## (.*))?$',l)
        if not m:bad.append('setups.txt cannot read: '+l);continue
        c,n=m[2],int(m[3])
        if z(m[4]) not in z(line(c,n)):bad.append(f'setups.txt {c}:{n} words not on line: {m[4]}')
        e=E.setdefault((CH.index(c),n,k,T[m[1]]),[[],[]]);e[0].append(m[4]);m[5] and e[1].append(m[5])
    return [(ci,n,k,co,' / '.join(f'"{w}"' for w in ws)+(f' ({"; ".join(nt)})' if nt else ''),()) for (ci,n,k,co),(ws,nt) in E.items()]
def page(H,out,reg,code,SH):
    """One page: every setup, where it is planted, where it returns, where it pays off, or that it is open."""
    by=collections.OrderedDict()
    for o in out:
        if o[2] in(630,635,640):by.setdefault(o[1],[]).append(o)
    cell=lambda k,co:'<br>'.join(f"**{o[3]}:{o[4]}** {o[5].replace('|','/')}" for o in by[k] if o[2]==co)
    has=lambda k,co:any(o[2]==co for o in by[k])
    paid=[k for k in by if has(k,640)];opn=[k for k in by if not has(k,640)]
    n=lambda co:sum(o[2]==co for v in by.values() for o in v)
    t=['# Setups and payoffs, Book 1','',f'{len(by)} setups: {len(paid)} pay off in Book 1, {len(opn)} are open at the end of it. {n(630)} plants, {n(635)} reminders, {n(640)} payoffs, each one a coded row.','',
       '- Each place is chapter:line with the exact words on that line. The code is the thing\'s number; its page in `things/` has every serial code.',
       '- "Open" only means no payoff was found in Book 1.',
       '- Which lines count as a setup, a reminder or a payoff is one reader\'s judgment. The quotes and places are checked by machine; the list is not guaranteed to be every one there is.','']
    for title,ks in(('Open in Book 1',opn),('Pays off in Book 1',paid)):
        t+=[f'## {title} ({len(ks)})','']
        G=collections.OrderedDict([('Threads',(710,)),('Secrets',(720,)),('Lore',(730,)),('Small callbacks and returning lines',(750,)),('Planted on a person, power, place or object',None)])
        for h,sh in G.items():
            kk=[k for k in by if k in ks and (reg[k]['shelf'] in sh if sh else reg[k]['shelf'] not in(710,720,730,750))]
            if not kk:continue
            t+=[f'### {h}','','| Setup | Planted | Returns | Pays off |','|---|---|---|---|']
            for k in kk:t.append(f"| {code(k)} {reg[k]['name']} | {cell(k,630)} | {cell(k,635)} | {cell(k,640) or 'open'} |")
            t.append('')
    open(H+'/out/SETUPS_AND_PAYOFFS.md','w').write('\n'.join(t)+'\n')
    return len(by),len(paid),len(opn),n(630),n(635),n(640)
