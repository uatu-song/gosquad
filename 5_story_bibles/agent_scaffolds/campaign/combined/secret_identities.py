"""Edits to the campaign's turns so nobody outside the squad's circle learns who they are.

Joe, 2026-12-27: "You have them revealing their identities to the city?? That's a hard no." (B-0062)
and "Nothing ties what kain knows as go squad." (B-0063)
Each pair must match the combined text exactly once. The played record itself is not changed.
"""
SECRET = [
    # 14. Kain has no history with Leah
    ("Leah Turner, row ten. I know that back. She asked", "Leah Turner, row ten. She asked"),
    # 25. Kain has no Go Squad note and no camera on Ruth's street
    ("""> I push the security note back across the desk to my man.
>
> "Book it, inside the three weeks, no roof over me. Now this flat. Nobody knocks. One man on that street with a camera, every face that goes through the door. And find me the sixth one."
""",
     """> I push the proposal back across the desk to my man.
>
> "Book it, inside the three weeks, no roof over me."
"""),
    (" A man with a camera is on the nurse's street by morning, and every face that goes through that door is on Kain's desk by the weekend. The sixth one is not found.", ""),
    ("> There's a man with a camera on this street too. I don't know that it's the same hand. I don't know that it isn't.\n>\n", ""),
    ("Ruth has five people and four posts and a man with a camera on her own street. She says", "Ruth has five people and four posts. She says"),
    # 37. Tess is masked behind the stage
    ("Then I raise my middle finger, look at the strip of asphalt", "Then I pull my mask up, raise my middle finger, look at the strip of asphalt"),
    ("watched Gloom Girl arrive out of the air beside their candidate.", "watched Gloom Girl, masked, arrive out of the air beside their candidate."),
    # 39 and 40. Kain tries to buy the film from Ben, as a man with a camera
    ("Ruth, assume he reads your name off it this morning. Is there", "Ruth, your number isn't under any name in it. Is there"),
    ("> A squad standing on my stage is a squad my people stop fearing on anybody's terms but mine. And a film they have agreed to keep is a film they can't put out later without calling themselves liars. I would pay more than a thank-you for that.",
     "> Bukowski is a man with a phone and a grudge, and a man like that has a price. A film he has sold is a film he can't put out later without calling himself a liar. I would pay well over the asking for that."),
    ("\"To the nurse, and nobody else. Not the door, not a neighbor. Her hand. You don't wait for a reply and you don't answer questions. If she asks who sent you,",
     "\"To Bukowski, and nobody else. Not the door, not a neighbor. His hand. You don't wait for a reply and you don't answer questions. If he asks who sent you,"),
    ("It does not reach her hand. The nurse is out. A big man with strapped ribs opens the door, says \"Bukowski\" when asked who he is, and takes the envelope before the courier has decided whether he is allowed to give it. The offer about \"your Mr. Bukowski\" is read first by Mr. Bukowski.",
     "It reaches his hand. Ben goes home for a clean shirt and finds the courier on his own step. He carries the envelope back to Ruth's and opens it there: money for the film, more than he has seen in one place, and his silence with it."),
    ("Kain's campaign offers the squad a stage, recognition and money in return for Ben's footage staying private.", "Kain offers Ben money for his footage, if it stays private."),
    ("withdraw the offer before the cohort answers it.", "withdraw the offer before Bukowski answers it."),
    ("strike the paragraph naming the Go Squad a menace. In its place I write two versions in my own hand: one welcoming Carter's people onto my stage as the city's own, one naming Bukowski a man who films grieving families for profit. Both go in my breast pocket. Silence from Carter is still an answer,",
     "strike the last paragraph. In its place I write two versions in my own hand: one thanking a private citizen named Bukowski for handing over what he filmed, one naming him a man who films grieving families for profit. Both go in my breast pocket. Silence from Bukowski is still an answer,"),
    ("Then I tell them all of it: both offers came to me, I've held them since dawn, and I haven't slept.",
     "Then I tell them all of it: one offer came to Ben, the other came to me, I've held mine since dawn, and I haven't slept."),
    ("let me answer Kain's offer on air before noon, in my own name. They believe me, and I have told him no once. I will not stand on his stage and be useful to him again.",
     "let me say it on air before noon, in my own name: Harding Kain tried to buy a film, and my friend isn't selling. They believe me, and I have told him no once. Ben shouldn't have to do it by himself."),
    ("a stage would thank me for a door I did not hold, and a board would speak", "Kain's money would buy a film, and a board would speak"),
    # 43. They go to Leta's block as her neighbors
    ("Don't fight for them. Be seen with them.\" I zip the jacket. \"So I'm going on foot, no finger, my own face, and I'm sitting down in a row. Yeah, no, I know what that asks of each of you.\"",
     "Don't fight for them. Sit with them.\" I zip the jacket. \"So the masks stay here. No finger, no names. As far as anyone on that street knows, we're friends of Leta's who came to sit down. Yeah, no, I know what that asks of each of you.\""),
    ("Tess walks out of that flat with her own face and three people behind her who have never once been seen beside her in daylight.",
     "Every mask in the flat goes into the drawer under the kettle, and it stays there."),
    ("All five of the squad are on the block with their own faces.", "All five are on the block in ordinary clothes, and nobody there but Leta and Korede knows what else they are."),
    # 44. The street
    ("She asks the squad: do not fight for us, be seen with us.", "She asks five friends: do not fight for us, sit with us."),
    ("> I walk to the end of Leta's first row and sit down on the asphalt, medic bag in my lap, face toward the cameras. Then I give the only callout I have tonight: \"Squad, on me. Spread along the rows and sit. Hands open, faces up. Nobody triggers, whatever he says.\" For a month I've run nights from the dark, covering the gap where Ahdia should be. Leta asked to be seen. So I want two thousand people to see my face first, and my hands holding nothing but gauze.",
     "> I walk to the far end of Leta's last row, past the last lamp, and sit down on the asphalt with my medic bag in my lap. Then I give the only callout I have tonight, low, into the earpiece: \"Spread along the rows and sit. Hands open. Nobody triggers, whatever he says. Tonight we're neighbors.\" For a month I've run nights from the dark, covering the gap where Ahdia should be. Leta didn't ask for the Go Squad. She asked for people. So I sit like everyone else on this street, with nothing in my hands but gauze."),
    ("> I walk out of our building's front door with my mask in my back pocket and my hands empty,", "> I walk out of our building's front door with my pockets and my hands empty,"),
    ("and what they'll get is my face beside hers. She asked", "and what they'll get is a woman sitting next to her girlfriend. She asked"),
    ("The cost is the mask in her pocket: the city now has Gloom Girl's face, and the front door she walked out of.",
     "To the city she is the organizer's girlfriend and nothing else. The cost is the sitting still. She has never in her life let someone she loves stand up in front of a crowd alone."),
    ("Leta asked to be seen, so I am seen. Four days ago", "Leta asked for people to sit with her, so I sit. Four days ago"),
    ("one man, open hand, and five of theirs standing over him.", "one man, open hand, and a crowd of theirs standing over him."),
    ("The five he meant to have looming are sitting on the asphalt with their faces bare, and the one person", "The crowd he meant to have looming is sitting on the asphalt in rows, and the one person"),
    # 45. Election morning
    ("four of them are in my front room with their faces on every screen. I count them anyway.", "four of them are in my front room, and Leta's rows are on every screen. I count them anyway."),
    ("\"I'm at Ruth's. My face is out, so I've got nothing left to hide by staying in. Are you voting today? If you are, I'll stand in the line beside you, on foot, where their observers can count me.\"",
     "\"I'm at Ruth's. Out there I'm your girlfriend and nobody's asked me what else. Are you voting today? If you are, I'll stand in the line beside you, on foot, like anybody.\""),
    ("\"Yeah, no, I know what my face does to a queue. So say it now if that's wrong.\"", "\"Yeah, no, I know. There'll be cameras on her. So say it now if that's wrong.\""),
    ("Tess stands in the line with her own face and people shake her hand. The cost is the cameras. Within twenty minutes of her arriving", "Tess stands in the line beside her and people shake both their hands. The cost is the cameras. Within twenty minutes of Leta arriving"),
    # 46. Election afternoon
    ("\"Leta wants us there from seven, bare-faced. One hour,", "\"Leta wants us there from seven, plain clothes. One hour,"),
    ("Leta wants five bare faces at the big polling place from seven.", "Leta wants five more people in the line at the big polling place from seven."),
    ("> Three crews walked behind me to Leta's queue this morning. They filmed my face, and then they filmed everyone standing near it. I brought that to her door. It goes on the list.",
     "> Three crews walked behind Leta to her queue this morning. They filmed her face, and then they filmed everyone standing near it. I was standing near it. It goes on the list."),
    ("from seven. Bare faces, like last night. The last hour", "from seven. Plain clothes, like last night. The last hour"),
    ("Three crews followed me this morning, so they'll follow all of us.", "Three crews followed her this morning, so nobody does anything a neighbor couldn't."),
    ("\"Tess, tell Leta yes from me. Seven, bare-faced.\"", "\"Tess, tell Leta yes from me. Seven.\""),
    # 47. The last hour
    ("Leta asks the squad to stand bare-faced at the largest polling place for the last hour.", "Leta asks the five of them to stand in line with her neighbors at the largest polling place for the last hour."),
    ("the largest polling place, bare-faced, and stand where Kain's observers", "the largest polling place and stand where Kain's observers"),
    ("Tonight my face is the one thing I have that's worth votes, so I spend it here,", "Tonight people know me as the woman from the vigil, and that might be worth a few votes, so I spend it here,"),
    ("Then I start for the polling place, bare-faced, to stand", "Then I start for the polling place, to stand"),
    ("> Then I raise my middle finger at the city and aim for the spot at Leta's left shoulder, bare-faced, where Kain's observers can read me. My face is already public. She asked. For one hour it can be useful to her.",
     "> Then I raise my middle finger at the city and aim for the loading dock behind the polling hall, where there isn't a camera or a window, and I walk the rest. By the time I'm at Leta's left shoulder I'm a woman who ran for a bus. She asked. For one hour I can be that."),
    ("And the masked heroes who sat in the street last night? Gone. Didn't show.", "And the masked heroes you've heard so much about? Where are they tonight? Didn't show."),
    ("Tess lands at Leta's shoulder, which is where she meant to be. The cost is that she arrived out of the air at a polling place, in front of Kain's observers' cameras. And into",
     "Tess comes round the corner on foot and takes her place at Leta's shoulder. The cost is that nobody will ever know the Go Squad came. And into"),
    ("goes out over footage with three of them plainly in it, and nobody minds.", "goes out over footage with three of them plainly in it, and only Leta and Korede know."),
    ("I asked for the Go Squad because I believe they are worth votes. But these people came out before anyone promised them heroes, and I won't let an hour of waiting teach them to need one.",
     "I asked five friends to stand here because I believe a full line keeps itself full. But these people came out before any of them, and nobody promised them heroes. I won't let an hour of waiting teach them to need one."),
    ("Tonight I stand at Ahdia's door bare-faced and put", "Tonight I stand at Ahdia's door and put"),
    ("\"Go stand with Leta. Bare faces, last hour.", "\"Go stand with Leta. Plain clothes, last hour."),
]
