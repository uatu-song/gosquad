#!/usr/bin/env python3
"""Lines were added to or cut from a chapter: move its codes. shift.py CHAPTER FIRST_OLD_LINE DELTA   e.g. shift.py 15 133 4"""
import re,sys,os
H=os.path.dirname(os.path.abspath(__file__));c,a,d=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
F=lambda n:str(int(n)+d if int(n)>=a else int(n));lab=c.zfill(2) if c.isdigit() else c
def tag(l):
    if not l or l[0]=='#':return l
    if l[0]=='@':return '@'+';'.join('-'.join(map(F,p.split()[0].split('-')))+' '+p.split(None,1)[1] for p in l[1:].split(';'))
    m=re.match(r'((?:pov|act) )(\d+)-(\d+)(.*)',l)
    if m:return m[1]+F(m[2])+'-'+F(m[3])+m[4]
    m=re.match(r'((?:say|not|pov|act) )?(\d+)(.*)',l)
    return (m[1] or '')+F(m[2])+m[3] if m else l
for f in(f'{H}/tags/b1_ch{lab}.txt',f'{H}/tags/craft/{lab}'):
    s=open(f).read().split('\n');open(f,'w').write('\n'.join(map(tag,s)))
f=H+'/setups.txt';s=open(f).read()
open(f,'w').write(re.sub(rf'(?m)^([SRP] {c}:)(\d+)',lambda m:m[1]+F(m[2]),s))
f=H+'/timeline/b1.txt';s=open(f).read()
open(f,'w').write(re.sub(rf'(?<![\d.:]){c}:(\d+)(?:(-| to )(\d+)(?![\d:ab]))?',lambda m:f'{c}:{F(m[1])}'+(m[2]+F(m[3]) if m[2] else ''),s))
