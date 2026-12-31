#!/usr/bin/env python3
"""Who could know what, when. Compares each event's story time with the moment asked about.
  when.py who RUTH --at 1:21:7        what Ruth has seen, been told, and has not been shown learning, as of Book 1 chapter 21 line 7
  when.py who RUTH --at T5.1500.040   the same, as of the start of a story time
  when.py who RUTH --at 2:D:6         Book 2: section letters of tags/b2_beats.txt (D debate ...); 2:1:4 = chapter 1 shot 4
     --about WORDS                    only events whose title has one of these words
  when.py event WORDS|920-14          one event: when it happens, who was there, who was told and when
  when.py order [T5.1500 [T5.1520]]   events in story order
Seen = on the page while it happens. Told = present when someone says it aloud or the footage plays. Neither proves belief or understanding.
"No page shows it" is not proof of ignorance. People hidden, unconscious or frozen are left out by hand in timeline/*.txt. PROPOSED and PROVISIONAL beats are labelled.
Rows from KNOWLEDGE.jsonl (who learns, suspects, believes wrongly) are added, sorted by the same story time."""
import json,os,re,sys
H=os.path.dirname(os.path.abspath(__file__));D=json.load(open(H+'/out_timeline/EVENTS.json'));EV=D['events'];NM=D['names']
sys.path.insert(0,H)
from craft import BN,bn
for e in EV:
    for s in e['seen']:
        for k in 'az':
            if isinstance(s[k],float):s[k]=BN(s[k])
S=sorted(((s['b'],s['c'],s['a'],s['z'],e) for e in EV for s in e['seen'] if s['k']=='s'),key=lambda x:x[2])
def ch(c):return c.lstrip('0') if re.match(r'\d',c) else c
def at(b,c,n):
    """the event a line belongs to; a blank line takes the next one"""
    g=[x for x in S if x[0]==b and x[1].upper()==ch(c).upper()]
    for x in g:
        if x[2]<=n<=x[3] or n<x[2]:return x[4]
    return g[-1][4] if g else None
def lo(t):return t[:3]+t[3:].split('~')[0]
def hi(t):return t[:3]+t[3:].split('~')[-1]
class Now:
    def __init__(s,x):
        s.b=s.c=s.n=None
        if x[0]=='T':s.t=x;s.e=None;return
        p=x.split(':');s.b=int(p[0]);s.c=ch(p[1])
        if len(p)>2:s.n=bn(p[2])
        else:s.n=max([z for b,c,a,z,_ in S if b==s.b and c.upper()==s.c.upper()] or [0])
        s.e=at(s.b,s.c,s.n)
        if not s.e:sys.exit('No scene there: '+x)
        s.t=s.e['at']
    def past(s,t,place=None,ev=None):
        """yes, no or maybe: is a thing at story time t (on page place b,c,line in event ev) behind this moment?"""
        if t[:2]!=s.t[:2]:return 'no'
        if ev is not None and s.e is not None and ev is s.e:
            b,c,n=place
            if b==s.b and c.upper()==s.c.upper():return 'yes' if n<=s.n else 'no'
        if hi(t)<lo(s.t):return 'yes'
        if lo(t)>=hi(s.t):return 'no'
        return 'maybe' if '~' in t+s.t else 'no'
def person(w):
    w=w.upper().replace('CHR-','');g=[c for c,(n,o) in NM.items() if 'CHR-'+w in o.split()] or [c for c,(n,o) in NM.items() if w in re.split(r'\W+',n.upper()) and c[:3] in('100','190')]
    if len(g)!=1:sys.exit(f'{w}: '+(', '.join(c+' '+NM[c][0] for c in g) or 'nobody of that name saw or heard any event'))
    return g[0]
pl=lambda b,c,a,z:f'{b}:{c}:{a}'+(f'-{z}' if z!=a else '')
import os as _o
DR=_o.path.exists(_o.path.dirname(_o.path.abspath(__file__))+'/tags/b2_draft.txt')   # Book 2 moves set back to a first draft
P=lambda s:' FIRST DRAFT' if DR and s['b']==2 else ' '+s['prop'] if s['prop'] else ''
def who(w,x,about):
    p=person(w);N=Now(x);print(f"{NM[p][0]} as of {x} = {N.t}"+(f" ({N.e['title']})" if N.e else ''))
    if N.e and N.b==1:
        s=[y for y in N.e['seen'] if y['k']=='s' and y['a']<=N.n<=y['z'] and y['c']==N.c]
        if s and p not in s[0]['who']:print('(not in this scene)')
    saw=[];told=[];may=[];un=[];later=0
    for e in EV:
        if e['at'][:2]!=N.t[:2] or (about and not re.search('|'.join(map(re.escape,about)),e['title'],re.I)):continue
        got=None;m=None
        if p in e['part']:
            r=N.past(e['at'])
            if r=='yes':got=(e['at'],'took part, off the page')
            elif r=='maybe':m=(e['at'],'takes part, off the page')
        for s in sorted(e['seen'],key=lambda s:'srtm'.index(s['k'])):
            if p not in s['who']:continue
            if s['k']=='s':t,ev=e['at'],e
            else:
                ev=at(s['b'],s['c'],s['a'])
                if not ev:continue
                t=ev['at']
            r=N.past(t,(s['b'],s['c'],s['a']),ev);how={'s':'saw','t':'told','r':'saw footage'}[s['k']];z=(t,f"{how} at {pl(s['b'],s['c'],s['a'],s['z'])}{P(s)}"+('' if s['k']=='s' else f' = {t}'))
            if r=='yes' and (got is None or (z[0]<got[0] and got[1][:3] not in('saw','too'))):got=z
            elif r=='maybe' and not m:m=z
        h=N.past(e['at'],(e['seen'][0]['b'],e['seen'][0]['c'],e['seen'][0]['a']) if e['seen'] else (0,'',0),e if any(s['k']=='s' for s in e['seen']) else None)
        l=f"  {e['at']}  {e['title']}  ["
        if got:(saw if got[1][:4] in('saw ','took') and 'footage' not in got[1] else told).append(l+got[1]+']')
        elif m:may.append(l+m[1]+', and that could be before or after now]')
        elif h=='yes':un.append(l[:-3]+('' if any(s['k']=='s' and s['who'] for s in e['seen']) or not e['seen'] else ' [never shown, only spoken of or narrated]'))
        elif h=='maybe':may.append(l+'may not have happened yet; no page shows this person learning it]')
        else:later+=1
    for t,g in (('SEEN OR TOOK PART',saw),('TOLD OR SHOWN FOOTAGE',told),('NOT CERTAIN, the pages leave the order open',may),('HAPPENED, and no page shows this person seeing or hearing it by now',un)):
        print(f'\n{t} ({len(g)})');print('\n'.join(g))
    print(f'\nNOT HAPPENED YET: {later} events')
    k=[];code=NM[p][1].split()
    for l in open(H+'/../KNOWLEDGE.jsonl'):
        r=json.loads(l)
        if r.get('who') not in code or r.get('source')!='page' or str(r.get('book'))!='1':continue
        ev=at(1,r['chapter'],r['line'])
        if about and not re.search('|'.join(map(re.escape,about)),r['secret'].replace('-',' ')+' '+r.get('how',''),re.I):continue
        q=N.past(ev['at'],(1,ch(r['chapter']),r['line']),ev)
        if q!='no':k.append((ev['at'],f"  {ev['at']}  {r['state']}{' (order open)' if q=='maybe' else ''}: {r['secret'][4:].replace('-',' ').lower()}. {r['how']} [1:{ch(r['chapter'])}:{r['line']}]"))
    print(f'\nKNOWLEDGE ROWS by story time ({len(k)})');print('\n'.join(x for _,x in sorted(k)))
def event(w):
    g=[e for e in EV if e['code']==w] or [e for e in EV if all(re.search(re.escape(x),e['title'],re.I) for x in w.split())]
    for e in g:
        print(f"\n{e['at']}  {e['title']}  ({e['code']}, {e['how']})"+(f"\n  placed by: {e['why']}" if e['why'] else '')+(f"\n  rulings: {', '.join(e['by'])}" if e['by'] else ''))
        if e['part']:print('  part of it, off the page: '+', '.join(NM[c][0] for c in e['part']))
        for s in sorted(e['seen'],key=lambda s:lo((at(s['b'],s['c'],s['a']) or e)['at'])):
            x=at(s['b'],s['c'],s['a']);print(f"  {dict(s='shown',t='told',m='remembered or narrated',r='played back')[s['k']]} {pl(s['b'],s['c'],s['a'],s['z'])}{P(s)}"+(f" = {x['at']}" if s['k']!='s' and x else '')+('' if s['k']=='m' else ': '+(', '.join(NM[c][0] for c in s['who']) or 'nobody')))
    if not g:print('no event has those words')
def order(a='T',b='U'):
    for e in EV:
        if lo(e['at'])>=a and lo(e['at'])[:len(b)]<=b:print(e['at'].ljust(24),e['code'].ljust(8),e['how'].ljust(6),e['title'])
if __name__=='__main__':
    a=sys.argv[1:]
    if not a:sys.exit(__doc__)
    if a[0]=='who':
        i=a.index('--at');who(a[1],a[i+1],a[a.index('--about')+1:] if '--about' in a else [])
    elif a[0]=='event':event(' '.join(a[1:]))
    elif a[0]=='order':order(*a[1:])
    else:sys.exit(__doc__)
