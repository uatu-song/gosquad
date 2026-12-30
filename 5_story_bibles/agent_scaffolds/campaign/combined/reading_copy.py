"""Clean reading copy of book2_campaign.md: strips dice, board and source notes, and the lines that give away Geneva.
combine.py imports MAIN (everything) and ENDING (Ruth at Ahdia's door)."""
import re
from pathlib import Path
C=Path(__file__).resolve().parents[1]
s=(C/"book2_campaign.md").read_text()
s=s[s.index('## Instance 1'):]
s=re.sub(r"(?ms)^### For Joe to mark.*?(?=^## )","",s)
s=re.sub(r"(?m)^\|.*\n","",s)
s=re.sub(r"(?m)^(Joe, same day|\*\*Built from|\*\*What each call|\*\*Fixed going|\*\*The board\.\*\*|Follows instance|The squad's standing).*\n","",s)
s=re.sub(r" ?Stretch \d ends where instance \d+ begins\.","",s)
s=re.sub(r"\(moves 12 to 14, squad 19 down to 9\)","",s)
s=re.sub(r" ?(The|Its) (squad's )?standing on the board is \d+[^.]*\.","",s)
s=re.sub(r"(?m)^(## [^(\n]*?) \((?:\d|full|7|16).*\)$",r"\1",s)
s=re.sub(r"(?m)^(##) (?:Instance|Round) \d+[:,] ?",r"\1 ",s)
s=re.sub(r"(?m)^(### \w+): .*$",r"\1",s)
# parenthetical DM tags
s=re.sub(r" ?\((?:[^()]|\([^()]*\))*(?:invented|ruling|per the files|draft 2|page 1|canon|plan)(?:[^()]|\([^()]*\))*\)","",s)
# jericho as shooter
s=re.sub(r"(?m)[^.\n]*\bshooter\b[^.\n]*Jericho[^.\n]*\.|The man she has just handed the squad's whole case to is the shooter, and he now knows","He now knows",s)
k=re.compile(r"daughter|avatar|garment|body I wore|what she was|Geneva was|my children|\bsubject\b|acted on what was mine|fired into my work|a mother|she sits among|ended Geneva|did not stop it|I note that it stings|spent herself|her curtains|I have looked at them|They tell me nothing|used her power|breathing since morning|A day under|checked her first|thinking of her first|That ordering|My other reason|she follows|I am concerned|I should not be|counting what|I count what|I count it twice|The room I built|filmed her|I would hear where|from her, and|holds? at the wall|one channel on her|her cohort|her people|mourners",re.I)
out=[]
for b in re.split(r"(?m)^(?=#{2,3} )",s):
    if b.startswith('### Bellatrix') or b.startswith('### Kain'):
        L=[]
        for l in b.split('\n'):
            pre='> ' if l.startswith('> ') else ''
            t=l[len(pre):]
            if t.startswith('###') or not t.strip(): L.append(l); continue
            q=[x for x in re.split(r'(?<=[.?!"])\s+',t) if b.startswith('### Kain') and not re.search('daughter',x) or not k.search(x)]
            if t.startswith('**DM ruling') and q and not q[0].startswith('**DM'): q.insert(0,'**DM ruling.**')
            if q: L.append(pre+' '.join(q))
        b='\n'.join(L)
    out.append(b)
s=''.join(out)
s=re.sub(r"\*\*DM ruling[^*]*\*\*","**What happens.**",s)
s=re.sub(r"\*\*Where this round ends\.\*\*","**So.**",s)
s=s.replace(' Nothing about Geneva comes out.','').replace('**The board:** this is the queen\'s check that gives the game back.','').replace('## full table','## the shot').replace(' That offer is where instance 2 begins.','')
s=re.sub(r'(?m)^### Where instance \d+ ends','### Where things stand',s)
s=re.sub(r'(?m)^>\n(?=>\n|\n)','',s)
s=re.sub(r"\n{3,}","\n\n",s)
j=s.index('## the hall');s=re.sub(r'(?:(?<=[.?!] )|(?<=;)) ?[^.?!;\n]*\b(?:draft|Joe[’\']?s?|this table)\b[^.?!\n]*(?:\.|;)','',s[:j])+s[j:]
i=s.index('### Ruth',s.index('the key in the lock'))
MAIN,ENDING=s[:i],s[i:]
