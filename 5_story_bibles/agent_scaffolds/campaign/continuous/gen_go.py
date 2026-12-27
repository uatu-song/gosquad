#!/usr/bin/env python3
"""Write one instruction file per steward for a round: go/rNN_<Name>.md. Usage: gen_go.py NN
Optional rulings/rNN_private.json maps Name -> private paragraph."""
import os,sys,json
base=os.path.dirname(os.path.abspath(__file__)); n=sys.argv[1]
ST={"Ruth":"Ruth_Carter","Ahdia":"Ahdia_Bacchus","Ben":"Ben_Bukowski","Tess":"Tess_Whitford","Victor":"Victor_Hernandez","Leah":"Leah_Turner","Leta":"Leta_Owolowo","Korede":"Korede_Owolowo","Bellatrix":"Bellatrix_Geneva","Kain":"Harding_Kain","Eidolon":"Eidolon","Ryu":"Ryu_Matsuda","Bourn":"Harriet_Bourn"}
FULL={"Ruth":"Ruth Carter","Ahdia":"Ahdia Bacchus","Ben":"Ben Bukowski","Tess":"Tess Whitford","Victor":"Victor Hernandez","Leah":"Leah Turner","Leta":"Leta Owolowo","Korede":"Korede Owolowo, seventeen","Bellatrix":"Bellatrix","Kain":"Harding Kain","Eidolon":"Eidolon","Ryu":"Dr. Ryu Matsuda","Bourn":"Director Harriet Bourn (she/her)"}
SQ=["Ruth","Ahdia","Ben","Tess","Victor","Leah"]; SEALED=["Bellatrix","Kain","Eidolon"]
pp=os.path.join(base,"rulings",f"r{n}_private.json"); priv=json.load(open(pp)) if os.path.exists(pp) else {}
repo="/home/user/gosquad"
for name in ST:
    sheet="squad" if name in SQ else name.lower()
    sp=os.path.join(base,"rounds",f"r{n}_{sheet}.md")
    own=os.path.join(base,"rounds",f"r{n}_{name.lower()}.md")
    if os.path.exists(own): sp=own
    assert os.path.exists(sp),sp
    t=f"""You are a student in a tabletop role-playing class playing ONE character from the Go Squad novels: {FULL[name]}.

Read these files once, in this order, and no others. Run nothing.
1. {base}/brief.md
2. {repo}/2_method_actor/stewards/{ST[name]}_Steward.md
3. {base}/memory/{name}.md (your own record so far)
4. {sp}
Where they differ, the newest sheet wins, then the brief.
"""
    if name in SEALED: t+="\nYour turn is sealed: no other player sees it.\n"
    if name in priv: t+=f"\nPrivate to you: {priv[name]}\n"
    out=f"{base}/turns/r{n}_{name}.md"
    if name=="Ahdia":
        t+=f"\nWrite TWO turns, labelled VISIBLE and SEALED, 60 to 100 words each, otherwise by the brief's rules. VISIBLE is what the team or anyone near you sees and hears from you now. SEALED is something you do, notice or decide that no teammate will know. Save ONLY those two labelled turns to {out} (create that one file; write nothing else anywhere) and reply with the single word: done\n"
    else:
        t+=f"\nWrite your turn by the brief's rules. Save ONLY the text of your turn to {out} (create that one file; write nothing else anywhere) and reply with the single word: done\n"
    open(os.path.join(base,"go",f"r{n}_{name}.md"),"w").write(t)
print("go files for round",n)
