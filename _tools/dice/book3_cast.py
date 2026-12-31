"""Book 3 beta cast. Real characters, where they stand at the end of Book 2.
WHAT IS RECORD: who exists, the sides, the standing notes marked R (a page line or a ruling of Joe's supports the direction).
WHAT IS CLAUDE'S: every number. Joe has not given card numbers, standing numbers or pieces.
Pieces are drawn at random through the logged dice (Joe: "anyone can be assigned that piece... Keep it open").
Jericho holds nothing (Joe: he is the weather). Kings are flags and are held by nobody."""
import dice
SQUAD = "Ruth Tess Leah Victor Ben Ryu Ahdia Diana Leta Korede Bourn".split()
ENEMY = ["Kain","Whitford","Eidolon","Bellatrix","Secretary of Defense"]
S = lambda *a: dict(zip("Strength Speed Agility Durability Fighting Intelligence Wisdom Charisma Nerve Power Confidence".split(), a))
CARDS = {"Ruth":S(3,3,4,3,3,6,5,5,4,2,5),"Tess":S(4,5,6,4,6,5,5,3,5,4,4),"Leah":S(3,5,5,4,4,4,4,5,5,3,4),"Victor":S(5,5,6,5,6,4,3,6,5,3,4),
"Ben":S(6,4,4,6,5,4,4,4,4,3,4),"Ryu":S(3,3,3,3,2,7,4,3,3,5,3),"Ahdia":S(4,6,6,3,5,5,3,5,4,7,3),"Diana":S(4,6,6,4,6,6,6,4,6,7,6),
"Leta":S(3,3,3,3,2,5,5,6,6,1,5),"Korede":S(3,5,5,3,3,4,3,4,3,1,3),"Bourn":S(3,3,3,3,3,6,6,5,6,4,5),
"Kain":S(3,3,3,3,2,5,3,6,2,4,6),"Whitford":S(4,3,3,4,4,4,3,4,3,3,4),"Eidolon":S(6,6,5,6,5,4,3,2,7,7,3),"Bellatrix":S(4,4,4,6,3,7,2,3,6,7,4),"Secretary of Defense":S(3,2,2,3,2,5,4,5,4,5,5)}
WEIGHTS = {"Ruth":{"Nerve":2,"Trust":2},"Ahdia":{"Cost":3,"Timing":2},"Tess":{"Insight":2,"Trust":2},"Leah":{"Nerve":2,"Cost":2},"Victor":{"Charisma":2,"Regard":2},
"Ben":{"Nerve":2},"Ryu":{"Skill":2,"Regard":2},"Diana":{"Insight":3},"Leta":{"Charisma":2,"Notice":2},"Korede":{"Notice":2},"Bourn":{"Trust":2,"Notice":2},
"Kain":{"Notice":2,"Nerve":2},"Whitford":{"Trust":2},"Eidolon":{"Nerve":3},"Bellatrix":{"Insight":2}}
def P(a, b, r, t, status=None): return ("|".join(sorted((a, b))), dict(Regard=r, Trust=t, status=status))
STANDING = dict([
 P("Victor","Leah",3,3,"couple"),      # R: established couple
 P("Tess","Leta",3,2,"couple"),        # R: a couple; Leta does not know who Tess is
 P("Ryu","Ahdia",2,1,"possible"),      # R: will-they-won't-they; she extorts him for treatments
 P("Ruth","Ahdia",3,-2),               # R: Ruth has just found the island; Ahdia lied to her
 P("Ruth","Tess",2,3), P("Ruth","Ben",2,3), P("Ruth","Leah",3,3), P("Ruth","Victor",2,3),   # R: "They trust her."; she put Victor back on his feet; gave Leah the injection
 P("Ruth","Ryu",1,0),                  # R: he treats Ahdia behind Ruth's back; built the interface for her
 P("Ruth","Bourn",0,-1),               # R: Ruth's terms begin with a refusal
 P("Ruth","Leta",2,1),                 # R: Leta stepped in front of the crowd for her
 P("Ruth","Eidolon",1,0),              # R: she treated him as a patient and he let go
 P("Ahdia","Leah",2,1), P("Ahdia","Ben",1,1), P("Ahdia","Korede",2,1), P("Ahdia","Bourn",0,-1),
 P("Ahdia","Kain",-3,-3), P("Ahdia","Bellatrix",-2,-3),
 P("Tess","Whitford",-2,-4), P("Tess","Leah",2,2), P("Tess","Korede",1,1), P("Tess","Ryu",1,1),
 P("Tess","Victor",1,2), P("Tess","Ben",1,2), P("Victor","Ben",2,2), P("Leah","Ben",1,2), P("Leta","Korede",3,3),
 P("Bourn","Ryu",1,1), P("Bellatrix","Kain",0,-1), P("Kain","Eidolon",-1,-2), P("Kain","Whitford",0,-1),
 P("Kain","Secretary of Defense",-1,-2), P("Whitford","Secretary of Defense",1,2),   # R: those two are working around Kain
 P("Victor","Eidolon",-2,-2)])         # R: the vapor strike
# Where Book 2 leaves them (R for the direction, numbers Claude's)
METERS = {"Victor":dict(Health=6,Morale=8,Power=10), "Leah":dict(Health=7,Morale=9,Power=10), "Ahdia":dict(Health=5,Morale=6,Power=4),
          "Ruth":dict(Health=9,Morale=9,Power=10), "Eidolon":dict(Health=10,Morale=6,Power=7), "Kain":dict(Health=10,Morale=10,Power=10)}
UNSEEN = ["Diana"]      # R: nobody sees her, only her work. Nothing is rolled between her and anyone, and Notice is never read for her.
FIXED = {"Tess": "e2 pawn", "Whitford": "d8 queen"}     # Joe, for the beta run: Tess costs the game (alone on that pawn); Whitford delivers the win
def draw():
    """The two fixed seats first. Then Black: the other 14 pieces dealt out, three each (two to Whitford).
    White: the other 14 pieces, each held at least twice, nobody holding one twice; nobody but Tess holds the e2 pawn."""
    files = "abcdefgh"; back = dict(a="rook",b="knight",c="bishop",d="queen",f="bishop",g="knight",h="rook")
    def pieces(rank_p, rank_b): return [f"{f}{rank_p} pawn" for f in files] + [f"{f}{rank_b} {k}" for f, k in back.items()]
    def shuffle(xs, tag):
        xs = list(xs)
        for i in range(len(xs) - 1, 0, -1):
            j = dice.roll(i + 1, f"draw {tag}") - 1; xs[i], xs[j] = xs[j], xs[i]
        return xs
    out = {}
    b = shuffle([p for p in pieces(7, 8) if p != "d8 queen"], "Black"); i = 0
    for p in ENEMY:
        n = 2 if p == "Whitford" else 3
        out[p] = (["d8 queen"] if p == "Whitford" else []) + b[i:i+n]; i += n
    w = [p for p in pieces(2, 1) if p != "e2 pawn"]
    while True:
        pool = shuffle(w, "White") + shuffle(w, "White") + shuffle(w, "White")[:4]      # 32 slots: Tess takes 2, ten others take 3
        hands = {}; i = 0
        for p in SQUAD:
            n = 2 if p == "Tess" else 3
            hands[p] = (["e2 pawn"] if p == "Tess" else []) + pool[i:i+n]; i += n
        if all(len(set(h)) == 3 for h in hands.values()): break
    out.update(hands); return out
def cast():
    return dict(sides={"White":SQUAD, "Black":ENEMY}, pieces=draw(), cards=CARDS, weights=WEIGHTS, standing=STANDING, meters=METERS, unseen=UNSEEN)
