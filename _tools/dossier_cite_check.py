import re,sys,glob,os
root='/home/user/gosquad/6_manuscript/book_1/'
files={}
for f in glob.glob(root+'first_edition_clean/chapter_*.txt')+glob.glob(root+'rewrite_pilot/chapter_*_metric_v1.txt')+[root+'rewrite_pilot/chapter_18_metric_v3.txt']:
    m=re.search(r'chapter_(\d+[ab]?)',os.path.basename(f)); c=m.group(1)
    n=int(re.match(r'\d+',c).group())
    if 'first_edition_clean' in f and n>11: continue
    if 'rewrite_pilot' in f and n<12: continue
    if c=='18' and 'v1' in f: continue
    files[c]=open(f,encoding='utf-8').read().split('\n')
def norm(s):
    s=s.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"').replace('\u00a0',' ').replace('\u2014','-').replace('—','-')
    s=re.sub(r'\s*\.\s*\.\s*\.\s*',' ',s); s=re.sub(r'[^a-z0-9 ]','',s.lower()); return re.sub(r'\s+',' ',s).strip()
nf={c:[norm(l) for l in L] for c,L in files.items()}
bad=0;tot=0
for d in sys.argv[1:]:
    for ln,line in enumerate(open(d,encoding='utf-8'),1):
        if line.startswith('From `') or 'Per the files' in line: break
        for m in re.finditer(r'"([^"]*)"',line):
            q=m.group(1)
            if len(q)<12: continue
            rest=line[m.end():]
            cites=[(x.group(1),int(x.group(2)),int(x.group(3) or x.group(2))) for x in re.finditer(r'(\d{2}[ab]?):(\d+)(?:-(\d+))?',rest)]
            if not cites: continue
            if not line.startswith('|'): cites=cites[:1]
            tot+=1
            parts=[norm(p) for p in re.split(r'\.\.\.|…|[.?!,;:]',q)]
            parts=[p for p in parts if len(p)>=10]
            if not parts: continue
            key=parts[0][:30]
            ok=False; found=[]
            for c,a_,b_ in cites:
                if c not in nf: continue
                hits=[i+1 for i,l in enumerate(nf[c]) if key in l]
                found+= [f'{c}:{h}' for h in hits[:3]]
                if any(a_-3<=h<=b_+3 for h in hits): ok=True
            if not ok:
                bad+=1; print(f'{os.path.basename(d)}:{ln} cited {cites[0][0]}:{cites[0][1]} found {found[:4]} "{q[:55]}"')
print('checked',tot,'bad',bad)
