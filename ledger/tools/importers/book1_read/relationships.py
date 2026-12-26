"""Book 1 pages (v1.2): relationship beats, read 2026-12-26 during the dialogue pass. Each row quotes its page line."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import b2
from b2 import *  # noqa
b2.BOOK = 1


def r(c, a, b, quote, value):
    b2.CH = c
    RL(a, b, quote, value)


r("01", "R", "F", "“Don’t forget about our dinner plans tonight. No body armor,”", "Partners on the radio and a couple off it; she sets the terms for dinner.")
r("01", "F", "R", "“Thanks, Ruth.”", "He breaks his own no-names rule to thank her.")
r("03", "R", "F", "“Then I just experimented on my boyfriend without his consent and it didn’t help.”", "He is her boyfriend; she treats him with an untested therapy to save him.")
r("04", "F", "R", "“Hey, Nightingale,”", "Wakes to her; uses her codename as an endearment.")
r("04", "F", "R", "Or I’m just getting into accidents so I can come back and see you.", "How they met, in Ruth's telling: her patient, flirting.")
r("05", "R", "F", "“I said no body armor,”", "Angry that he went out alone on their night.")
r("05", "F", "R", "“You saved my life. That’s enough.”", "He tells her it is enough.")
r("03", "F", "A", "“Hey, sis,”", "Shot, he goes to his sister's penthouse, not a hospital.")
r("04", "F", "A", "were always the emergency plan", "She was always his emergency plan.")
r("05", "F", "A", "“All you do is waste time feeling bad for yourself that our parents are gone,”", "He says the cruel thing about her grief.")
r("05", "A", "F", "“You stupid idiots,”", "Furious at him and Ruth for risking their lives.")
r("12", "F", "A", "My sister was already dead inside anyway.", "Believing her dead, he says it may be for the best.")
r("26", "A", "F", "“Hey, little bro.”", "Reunited downtown; they put the reckoning off until later.")
r("26", "F", "A", "“I’m benched. You’re not.”", "Gives her his own armor.")
r("29", "F", "A", "“We do this together.”", "Holds on to her at the singularity with no Seed of his own.")
r("29", "F", "A", "“I knew you were in there somewhere.”", "His last words to her.")
r("02", "NM", "A", "“You don’t always have to fix things for other people, Ahdia.", "Her mother's lesson at the campsite.")
r("02", "FZ", "A", "you are already trapped in one event horizon, my queen", "Her father's goodnight.")
r("20", "R", "A", "“Because you’re my friend.”", "Why Ruth brought her back.")
r("20", "R", "A", "“Because you’re worth saving.”", "Ruth's answer to 'why'.")
r("20", "A", "R", "“Don’t tell him,”", "Asks Ruth to keep her alive-and-dying secret from Firas.")
r("25", "A", "R", "“It’s not her fault,”", "Takes the blame for the secret in front of the team.")
r("30", "A", "R", "“This doesn’t work without you, boss,”", "Calls Ruth the boss and asks her to lead.")
r("15", "Y", "A", "“I’m your guy in the chair,”", "Her handler; they share references from the first hour.")
r("15", "Y", "A", "“I’ve been watching the surveillance footage,”", "He knows her from the footage, and says she is doing better.")
r("16", "Y", "A", "Then I’ll document what happens. For science.", "He will not stop her; he will record it.")
r("30", "Y", "A", "“You holding up?”", "Stands with her at the glass after downtown.")
r("13", "H", "A", "“Everything is a test, Ms. Bacchus.", "Bourn watched and tested her before speaking to her.")
r("30", "H", "A", "“We have no reason to monitor you anymore, Ms. Bacchus.”", "Lets her go, on the record.")
r("11", "L", "V", "“Maybe if you’re nice to me, I’ll show it to you later,”", "Flirting on a rooftop mid-fight.")
r("21", "V", "L", "“You look good. That’s all I’m saying.”", "He says it; she tells him not to.")
r("12", "T", "WH", "“I don’t even talk to my dad anymore.", "Estranged from her father, the police chief.")
r("21", "T", "WH", "tell my dad I tried", "Her message for him if she does not come back.")
r("17", "K", "WH", "“Your ego is showing, John.”", "Kain handles the chief like staff.")
r("17", "IN", "K", "“I am offering partnership.", "The caller offers Kain a partnership.")
r("30", "IN", "K", "Win the presidency. That’s your role.", "She gives him his role.")
r("17", "K", "J", "“Then you’d better work quickly.”", "Kain holds Jericho and sets him forty-eight hours.")
r("21", "K", "J", "“Then you can get back to making me a god.”", "What Kain wants from him.")
r("25", "B", "R", "“We trusted you.”", "The team's trust in Ruth breaks over the secret.")
r("30", "L", "R", "“You’ve been holding us together,”", "Leah names what Ruth has been to them since Firas died.")
r("19", "R", "H", "“You want me to manage the lie.”", "Ruth's terms with Bourn begin with a refusal to call it anything else.")
r("28", "M", "H", "“Some things are more important than careers, ma’am.”", "Mack acted without her authorization.")
r("30", "H", "Y", "“We document everything. We build the file. And we wait.”", "Bourn's orders to Ryu about Kain.")
bad = done()
p = os.path.join(R.LEDGER, "RELATIONSHIPS.jsonl")
rows_ = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
PAIRS = [{"CHR-TESS", "CHR-LETA"}, {"CHR-LEAH", "CHR-VICTOR"}, {"CHR-RUTH", "CHR-FIRAS"}]
n = 0
for x in rows_:
    if x.get("source") in ("page", "draft") and {x.get("a"), x.get("b")} in PAIRS and not x.get("kind"):
        x["kind"] = "romantic"; n += 1
open(p, "w", encoding="utf-8").write("\n".join(json.dumps(x, ensure_ascii=False) for x in rows_) + "\n")
print("romantic pairs tagged:", n)
sys.exit(1 if bad else 0)
