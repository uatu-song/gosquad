"""A stand-in cast for testing the system only. Triplets are random Set 1; cards, weights and standing
are Claude's test values. None of this is ruled for Book 3."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
SQUAD = "Ruth Tess Leah Victor Ben Ryu Ahdia Diana Leta Korede Bourn".split()
ENEMY = ["Kain","Whitford","Eidolon","Bellatrix","Secretary of Defense"]
S = lambda *a: dict(zip("Strength Speed Agility Durability Fighting Intelligence Wisdom Charisma Nerve Power".split(), a))
CARDS = {"Ruth":S(3,3,4,3,3,6,5,5,4,2),"Tess":S(4,5,6,4,6,5,5,3,5,4),"Leah":S(3,5,5,4,4,4,4,5,5,3),"Victor":S(5,5,6,5,6,4,3,6,5,3),
"Ben":S(6,4,4,6,5,4,4,4,4,3),"Ryu":S(3,3,3,3,2,7,4,3,3,5),"Ahdia":S(4,6,6,3,5,5,3,5,4,7),"Diana":S(4,6,6,4,6,6,6,4,6,7),
"Leta":S(3,3,3,3,2,5,5,6,5,1),"Korede":S(3,5,5,3,3,4,3,4,3,1),"Bourn":S(3,3,3,3,3,6,6,5,6,4),
"Kain":S(3,3,3,3,2,5,3,6,2,4),"Whitford":S(4,3,3,4,4,4,3,4,3,3),"Eidolon":S(6,6,5,6,5,4,3,2,7,7),"Bellatrix":S(4,4,4,6,3,7,2,3,6,7),"Secretary of Defense":S(3,2,2,3,2,5,4,5,4,5)}
WEIGHTS = {"Ruth":{"Nerve":2,"Trust":2},"Ahdia":{"Cost":3,"Timing":2},"Tess":{"Insight":2,"Trust":2},"Leah":{"Nerve":2,"Cost":2},"Victor":{"Charisma":2,"Regard":2},
"Ben":{"Nerve":2},"Ryu":{"Skill":2,"Regard":2},"Diana":{"Insight":3},"Leta":{"Charisma":2,"Notice":2},"Korede":{"Notice":2},"Bourn":{"Trust":2,"Notice":2},
"Kain":{"Notice":2,"Nerve":2},"Whitford":{"Trust":2},"Eidolon":{"Nerve":3},"Bellatrix":{"Insight":2}}
def P(a, b, r, t, status=None): return ("|".join(sorted((a, b))), dict(Regard=r, Trust=t, status=status))
STANDING = dict([P("Victor","Leah",3,3,"couple"),P("Tess","Leta",3,2,"couple"),P("Ryu","Ahdia",2,1,"possible"),P("Ruth","Ahdia",2,3),
P("Tess","Whitford",-2,-4),P("Ruth","Tess",1,2),P("Ruth","Ben",1,2),P("Ruth","Leah",1,2),P("Ruth","Ryu",1,2),P("Ruth","Bourn",0,1),
P("Ahdia","Leah",1,1),P("Ahdia","Ben",1,1),P("Ahdia","Bourn",0,-1),P("Ahdia","Kain",-3,-3),P("Ahdia","Bellatrix",-3,-3),
P("Bellatrix","Kain",0,-1),P("Kain","Eidolon",0,1),P("Kain","Whitford",1,2),P("Leah","Tess",1,2),P("Bourn","Ryu",1,1)])
def cast(set_no=0):
    trip = json.load(open(os.path.join(HERE, "standin_triplets.json")))[set_no]
    return dict(sides={"White":SQUAD, "Black":ENEMY}, pieces=trip, cards=CARDS, weights=WEIGHTS, standing=STANDING)
