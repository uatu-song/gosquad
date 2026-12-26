"""Joe's own statements about arcs and relationships, as ruling rows (his words are in ledger/DECISIONS_LOG.md)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import codify as C


def arc(code, book, quote, value, when="2026-12-25"):
    return C.ruling("CHARACTER_ARCS", "AR", quote, code=code, field="Book %s (Joe)" % book, value=value, book=book, ruled=when, file="ledger/DECISIONS_LOG.md")


def rel(a, b, book, quote, value, when="2026-12-25", kind=None):
    f = dict(a=a, b=b, value=value, book=book, ruled=when, file="ledger/DECISIONS_LOG.md")
    if kind:
        f["kind"] = kind
    return C.ruling("RELATIONSHIPS", "RL", quote, **f)


A = "CHR-AHDIA"
arc(A, 1, "she gains her powers, she uses them surreptitiously, mostly due to a sense of self-worth and overcompensation, but is saved in the last minute from sacrificing herself for this self-martyrdom by her brother, and not before she (we) get a glimpse of Bellatrix.",
    "Gains her powers, uses them in secret out of self-worth and overcompensation, is saved from martyring herself by her brother, and glimpses Bellatrix.")
arc(A, 2, "she hasn't stopped, just got better at hiding it--she goes on a secret operation by basically extorting Ryu into helping her with CR-7 treatments and Intel",
    "Has not stopped; hides it better. Runs a secret operation, extorting Ryu for CR-7 and intel, while the team and the reader think she is down and out.")
arc(A, 2, "She's fridged for the story but only because she's been running a global political cleansing campaign that comes to a head when Ruth stumbles upon her secret",
    "Off the page because she is running a global campaign; it comes to a head when Ruth finds her asleep in front of the island show. Book 2 ends before she wakes.")
arc(A, 3, "Book 3 starts with the telling of Ahdia's secret campaign, how she came to the conclusion of gathering them on an island, using the FAERIS drones as cameramen.",
    "Opens with her telling of the secret campaign and how she came to the island.")
arc(A, 3, "Ahdia reveals that she tried taking Kain but when she brought him to the island, he melted",
    "Reveals she tried to take Kain and he melted: a clone, one of countless decoys.")
arc(A, 3, "Ahdia is, for some reason, in a distraught state of desperation, and she tries to time travel by slowing time and then running as fast as she can",
    "Ends in desperation, trying to outrun light to travel in time; knocked down at the last instant by herself, Ahdia-Prime.")
arc(A, 3, "She can't stop thinking about it--which is why the last scene of the book would land as a moment built up, interrupted by the completely unexpected.",
    "Time travel is hinted and warned against through the book; she cannot stop thinking about it.")
arc(A, 3, "For now, it's enough to know what the shape of it is, not exactly what it is, which is best built off the other story threads.",
    "The middle of her Book 3 is left open on purpose: shape only, to be built from the other threads.")
arc(A, 4, "book 4 opens with Ahdia prime standing over Ahdia... by the end of book 4, she's been stranded in the between",
    "Opens with Prime standing over her; ends stranded in The Between (Joe's statement, put as a question and answered from the files).")
arc(A, 4, "After ahdia is lost to the dimensional rift, she's presumed dead again, and we don't return to her until it's time, when it's least expected.",
    "After the rift she is presumed dead again and stays off the page until least expected.", when="2026-12-20")
arc(A, 5, "AR-Ryu effectively died and Ahdia's feelings for Ryu are strangely not for him.",
    "Returns to Earth as AR-Ryu's battery dies with nothing uploaded; her feelings turn out not to be for the real Ryu.")
arc(A, 6, "Ahdia does parkour training with Korede.", "Opens training parkour with Korede.")
arc(A, 6, "they're training together, not learning from him", "They train as peers; Korede is not her teacher.")
arc("CHR-DIANA", 4, "We aren't entirely without ahdia. Diana is ahdia-prime after all and she's got a much better handle on her powers to help the go squad.",
    "While Ahdia is lost, Diana (Ahdia-Prime) is the team's Ahdia, with a better handle on the powers.", when="2026-12-20")
arc("CHR-RUTH", 3, "Ruth redeems herself from book 1 by not keeping Ahdia's secret from the rest of the team.",
    "Redeems her Book 1 secrecy by telling the team.")
arc("CHR-BELLATRIX", "series", "deeply confused and is trying to make sense of trauma and loss in ways only an extradimensional being without guidance is tasked with navigating human emotion and experience; the joke is all she needs is a good therapist.",
    "Her core across the series: confusion, trauma and loss with no guidance.", when="2026-12-26")
arc("CHR-BELLATRIX", "series", "not to reconnect with her children, but to reshape the world into one she knows her children could enjoy, failing each time with each Utopia",
    "Returns as Geneva to remake the world for her children, and fails with each utopia.", when="2026-12-26")
arc("CHR-JERICHO", "series", "I've been writing him as the Dr. Doom of the Go Squad universe. He has grand ambition--he wants to rule Earth",
    "Grand, self-serving ambition: to rule Earth, perhaps to usurp the Conclave.", when="2026-12-26")
arc("CHR-JERICHO", "series", "so rule it, Jericho is Faraz, late arc reveal", "He is Faraz; revealed late in the arc.", when="2026-12-26")
arc("CHR-TESS", 3, "Tess brutalizing Webb happens later.", "Brutalizing Webb comes later than first planned.", when="2026-12-20")

rel(A, "CHR-AR-RYU", 5, "The AR-Ryu and Ahdia love story", "A love story with AR-Ryu, formed while she is trapped in The Between.", kind="romantic")
rel("CHR-AR-RYU", "CHR-RYU", 5, "AR-Ryu and Ryu never meet. That exchange would have never happened.", "They never meet.")
rel(A, "CHR-RYU", 2, "basically extorting Ryu into helping her with CR-7 treatments and Intel", "She extorts him for treatments and intel.")
rel(A, "CHR-KOREDE", 6, "they're training together, not learning from him", "Training partners, peers.")
rel("CHR-FARAZ", "CHR-NAIMA", "series", "That's Faraz and Naima, who unexpectedly fall in love and have a family.", "Fell in love in their human avatars and had a family.", when="2026-12-26", kind="romantic")
rel("CHR-FARAZ", "CHR-NAIMA", "series", "they are no longer lovers, they don't have the language/substrate to feel and behave as such; but something lingers", "In their true forms no longer lovers; something lingers that neither can handle.", when="2026-12-26", kind="romantic")
rel("CHR-FARAZ", "CHR-NAIMA", "series", "Faraz objects but Naima does it anyway.", "He objects to her return; she goes anyway.", when="2026-12-26")
rel("CHR-BELLATRIX", "CHR-DIANA", "series", "What Diana doesn't know, what Bellatrix does not reveal is that she was once Naima, too, Diana's mother.", "Her mother, which Diana does not know.", when="2026-12-26")
rel("CHR-BELLATRIX", "CHR-KAIN", 1, "Bellatrix is the mastermind of book 1; Kain is her puppet.", "He is her puppet.", when="2026-12-26")
rel("CHR-FARAZ", "CHR-AHDIA", "series", "He should also be affected by being a parent but differently than Bellatrix.", "Marked by being her parent, in a different way than Bellatrix is.", when="2026-12-26")
sys.exit(1 if C.done() else 0)
