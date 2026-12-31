"""Story time. Reads timeline/b1.txt (events in story order; the format is at its top) for build.py, and gives every line its time.
A time code is T5.1500.030: T5 = the fifth of Ahdia's timelines (ours), 1500 = day slot, 030 = place within the day. Slots are an order, not dates."""
import re,collections,os
from craft import bn
CON3={660:'Told of',670:'Remembered',680:'Played back'}
KIND={'s':650,'t':660,'m':670,'r':680}
T=lambda x:'T5.'+x if x[0]!='T' else x
Z=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('’',"'"))
def load(f,reg,bad,line=None,CH=None,shelf=920,old=()):
    """events in file order: dict(key,at,how,title,why,say=[(kind,ch,a,b,mode,keys)])"""
    D=collections.OrderedDict();E=[];last='';cur=None;more=[]
    def cite(t,w):
        if not line:return
        for c,a,b,q in re.findall(r'(\d+[ab]?):(\d+)(?: to (?:\d+[ab]?:)?(\d+))?[^";0-9]{0,40}"([^"]+)"',t):
            if Z(q) not in ''.join(Z(line(c,i)) for i in range(int(a),int(b or a)+1)):bad.append(f'timeline {w}: words not at {c}:{a}: {q}')
        for c,a in re.findall(r'(?<![\d.])(\d{1,2}[ab]?):(\d+)',t):
            if c not in CH or not line(c,int(a)).strip():bad.append(f'timeline {w}: no line {c}:{a}')
    for l in open(f):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#':continue
        if l[:4]=='day ':
            a,t,w=l[4:].split(' | ');s,h=a.split();D[s]=(h,t,w);cite(w,'day '+s)
            if s<last:bad.append('timeline: day out of order '+s)
            last=s
        elif l[:2]=='e ':
            a,t,w=(l[2:].rstrip(' |').split(' | ')+[''])[:3];k,at,h=a.split()
            if h not in('fixed','order','span','ruled'):bad.append('timeline: how? '+l)
            if (h=='span')!=('~' in at):bad.append('timeline: a span needs two ends, and only a span: '+k)
            if '~' in at and re.sub(r'^T\d\.','',at.split('~')[0])>=at.split('~')[1]:bad.append('timeline: span backwards '+k)
            if k in reg:bad.append('DUP event '+k)
            cur=dict(key=k,at=T(at),how=h,title=t,why=w,say=[],by=[],part=[]);E.append(cur);cite(w,k)
            reg[k]=dict(shelf=shelf,name='Event: '+t,old='',al=[],re=None)
        elif l[:2]=='+ ':   # more places for an event of an earlier book
            o=[e for e in old if e['key']==l[2:]]
            if not o:bad.append('timeline: no earlier event '+l);continue
            cur=dict(o[0],say=[],by=[]);more.append(cur)
        elif l[:3]==' b ':cur['by']+=l[3:].split()   # the rulings that say it
        elif l[:3]==' w ':   # part of it, though no page shows it
            cur['part']=l[3:].split(',')
            for k in cur['part']:
                if k not in reg:bad.append(f'timeline: no key {k}: {l}')
        else:
            m=re.match(r' ([stmr]) (\S+?):(\d+[a-z]?(?:-[ivx]+)?)(?:-(\d+[a-z]?(?:-[ivx]+)?))?(?: ([=+-])(\S+))?\s*$',l)
            if not m:bad.append('timeline: cannot read '+l);continue
            ks=(m[6] or '').split(',') if m[6] else []
            for k in ks:
                if k not in reg:bad.append(f'timeline: no key {k}: {l}')
            cur['say'].append((m[1],m[2],bn(m[3]),bn(m[4] or m[3]),m[5] or '',ks))
    return (D,E,more) if old else (D,E)
def attach(E,CH,bodies,rows,bad):
    """the time of every prose line, and the event rows"""
    at={};tells=collections.defaultdict(list);on=collections.defaultdict(list)
    for r in rows:
        if r[3]==100:
            for a,b in re.findall(r'line(?:s)? (\d+)(?: to (\d+))?',r[4]):on[r[0]].append((int(a),int(b or a),r[2]))
    new=[]
    for e in E:
        for i,(kd,c,a,b,mo,ks) in enumerate(e['say']):
            ci=CH.index(c)
            here=list(dict.fromkeys(k for x,y,k in sorted(on[ci]) if x<=b and y>=a))
            who=ks if mo=='=' else [k for k in here if not(mo=='-' and k in ks)]+([k for k in ks if k not in here] if mo=='+' else [])
            if kd=='m':who=[]
            e['say'][i]=(kd,c,a,b,who)
            new.append((ci,a,e['key'],KIND[kd],f'lines {a} to {b}' if a!=b else f'line {a}',who))
            for n in range(a,b+1):
                if n not in bodies[c]:
                    if n in(a,b):bad.append(f'timeline {e["key"]}: {c}:{n} is not a prose line')
                    continue
                if kd=='s':
                    if (c,n) in at:bad.append(f'timeline: {c}:{n} is in two scenes, {at[c,n]["key"]} and {e["key"]}')
                    at[c,n]=e
                elif e not in tells[c,n]:tells[c,n].append(e)
    for c in CH:
        m=[n for n in bodies[c] if (c,n) not in at]
        if m:bad.append(f'timeline: {c} lines with no story time {m}')
    return at,tells,new
def attach_shots(E,want,rows,reg,place,CN,CON,bad,at,tells):
    """the same for Book 2's shots and beats. Who is there = whoever does, says, knows, feels or shows something in those shots."""
    HERE={CON[x] for x in('act','able','say','body','feel','know')}
    ppl=collections.defaultdict(list)
    for o,slot,ref,k,co,t,w in list(rows):
        if o[0]!=1 and co in HERE and reg[k]['shelf'] in(100,190,195) and k!='narr':ppl[slot,ref].append(k)
    for e in E:
        for i,(kd,c,a,b,mo,ks) in enumerate(e['say']):
            sh=[n for x,n in want if x==c and a<=n<=b]
            if not sh or a not in sh or b not in sh:bad.append(f'timeline {e["key"]}: no shot {c}.{a} to {c}.{b}');continue
            here=list(dict.fromkeys(k for n in sh for k in ppl[place(c,n)[1:]]))
            who=ks if mo=='=' else [k for k in here if not(mo=='-' and k in ks)]+([k for k in ks if k not in here] if mo=='+' else [])
            if kd=='m':who=[]
            e['say'][i]=(kd,c,a,b,who)
            rows.append((*place(c,a),e['key'],KIND[kd],f'{a} to {b}' if a!=b else '',who))
            for n in sh:
                if kd=='s':
                    if (c,n) in at:bad.append(f'timeline: shot {c}.{n} is in two scenes, {at[c,n]["key"]} and {e["key"]}')
                    at[c,n]=e
                elif e not in tells[c,n]:tells[c,n].append(e)
    m=[f'{c}.{n}' for c,n in want if (c,n) not in at]
    if m:bad.append(f'timeline: shots with no story time {m}. Add them to timeline/b2.txt')
def series(path,evs,reg,code,CN,secname):
    """out_timeline/: every event of every book in story order. evs = [(event, book, days)], lines carry (kind,place,a,b,who,proposed)."""
    import json,os
    os.makedirs(path,exist_ok=True)
    raw=evs;evs=[x[0] for x in raw];J=[];key=lambda e:(e['at'][:2],e['at'][3:].split('~')[0],e['at'])
    for e in sorted(evs,key=key):
        J.append(dict(code=code(e['key']),at=e['at'],how=e['how'],title=e['title'],why=e['why'],by=e['by'],part=[code(x) for x in e['part']],
            seen=[dict(k=k,b=b,c=c,a=a,z=z,who=[code(x) for x in w],prop=p) for k,b,c,a,z,w,p in e['all']]))
    names={code(x):(reg[x]['name'],reg[x]['old']) for e in evs for x in [y for s in e['all'] for y in s[5]]+e['part']}
    json.dump(dict(events=J,names=names),open(path+'/EVENTS.json','w'),ensure_ascii=False,indent=0)
    pl=lambda s:(f"{s['b']}:{s['c']}:{s['a']}"+(f"-{s['z']}" if s['z']!=s['a'] else '') if s['b']==1 else f"Book 2 {secname(s['c'])} {s['a']}"+(f"-{s['z']}" if s['z']!=s['a'] else '')+(' '+s['prop'] if s['prop'] else ''))
    W=lambda s:', '.join(names[x][0] for x in s['who']) or 'nobody on the page'
    H={'fixed':'stated','order':'before/after only','span':'somewhere between','ruled':'ruled'}
    def st(j):
        if not j['seen']:return 'ruling only'
        p={s['prop'] for s in j['seen']}
        return 'Book 1' if j['seen'][0]['b']==1 else 'ratified shots' if '' in p else 'PROVISIONAL' if 'PROVISIONAL' in p else 'PROPOSED'
    n=collections.Counter((st(j),j['how']) for j in J)
    t=['# Every event in story order','','Read by when.py. How the code works: CONVENTIONS.md, "Story time". Written by build_book.py 2; do not edit by hand.','',
       'The slots give an order, not dates. "Stated" means a page or beat fixes where it falls. "Before/after only" means the page gives only the order. "Somewhere between" means it could fall anywhere between the two codes.','',
       '| From | Stated | Before/after only | Somewhere between | Ruled | All |','|---|---|---|---|---|---|']
    D2=os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/tags/b2_draft.txt')
    LB={'ratified shots':'Book 2 first draft, not ratified','PROVISIONAL':'Book 2 first draft, placeholder moves','PROPOSED':'Book 2 first draft, only proposed'} if D2 else {}
    for x in ('Book 1','ratified shots','PROVISIONAL','PROPOSED','ruling only'):
        t.append(f'| {LB.get(x,x)} | '+' | '.join(str(n[x,h] or '') for h in H)+f' | {sum(n[x,h] for h in H)} |')
    T0='';D=None
    days={(b,s):d for _,b,dd in raw for s,d in dd.items()};dn={s:d for (b,s),d in days.items()}
    for j in J:
        tl,sl=j['at'][:2],j['at'][3:7]
        if tl!=T0:
            T0=tl;D=None;t+=['',{'T0':'# T0: the same in all of Ahdia’s timelines','T5':'# T5: our timeline'}.get(tl,f'# {tl}: Ahdia’s timeline {tl[1]}, erased when she jumped')]
        if sl!=D:
            D=sl;t+=['',f"## {tl}.{sl}"+(f" {dn[sl][1]}" if sl in dn else '')]
        t+=['',f"**{j['at']}** {j['title']} ({j['code']}; {H[j['how']]}{'; '+LB.get(st(j),st(j)) if st(j)[:3]=='PRO' or st(j) in LB else ''})"]
        if j['why']:t.append(('- PAGES DISAGREE: '+re.sub(r'(^|, |; )x ',r'\1',j['why'])) if re.search(r'(^|[ ,;])x \d',j['why']) else '- Placed by: '+j['why'])
        if j['by']:t.append('- Rulings: '+', '.join(j['by']))
        if j['part']:t.append('- Part of it, off the page: '+', '.join(names[x][0] for x in j['part']))
        for k,l in (('s','Shown'),('r','Played back'),('t','Told'),('m','Remembered or narrated')):
            g=[s for s in j['seen'] if s['k']==k]
            if g:t.append(f'- {l}: '+'; '.join(pl(s)+('' if k=='m' else f' ({W(s)})') for s in g))
    open(path+'/STORY_ORDER.md','w').write('\n'.join(t)+'\n')
    return n,J
