"""The second pass on the campaign's turns, applied after secret_identities.py.

Joe, 2026-12-27: "They can still meet at the penthouse. At least that's established. I don't know what a
safe house is." (B-0064) and "Go on medical leave? Did she join CADENS?" (B-0065).
- The squad meets at the penthouse, never at Ruth's apartment or a safe house.
- Ahdia isn't CADENS staff, so there is no leave. She says no to an examination and shuts her own bedroom door.
- The night before the vote and at the polls, only Tess is on the ground, as Leta's girlfriend. The others stay masked.
- "Kain shouldn't either know or post the team's hq." (B-0066) The academy is the HQ, so it is out of Kain's story.
  Victor's children's class is at the community center, where the draft already has him teaching, and that is
  the public place Kain points people at. Korede posts no address.
EDITS must each match exactly once. TURNS replaces one character's whole turn in one numbered scene.
"""
EDITS = [
    # 17 to 21. Bourn does not own Ahdia
    ("Bacchus is my asset, under my signature,", "Bacchus is treated here on my signature,"),
    ("held by the Director pending interview of the asset.", "held by the Director pending an interview with Ms. Bacchus."),
    ("No re-examination of this asset by any office proceeds until I have interviewed her myself. She is under my authority.",
     "No examination of this patient by any office proceeds until I have spoken with her myself. She is not ours to order, and I will not have another office forget it."),
    ("And the asset she meant to interview does not arrive.", "And the woman she meant to speak with does not arrive."),
    # 20 to 22. The academy's address
    ("At two, somebody finds the academy and the four o'clock class, address and all. Nobody of mine",
     "At two, somebody finds the academy and the four o'clock class, address and all. By four I want a crowd of frightened folks at that door, and him on the step in front of them. Let him raise his voice once with a camera on him and I have my radical. Nobody of mine"),
    ("I spent the afternoon keeping your crowd off the road so Kain couldn't film them. Both of those are real.",
     "I spent the afternoon on that pavement, and I found out from a stranger's phone that your name was on it. Both of those are real."),
    # 22 and 23. Dr. Jericho's form, not a leave paper
    ("> Bourn's paper has been in my bag since her office. I could sign it tonight and tell her after.", "> Dr. Jericho's form has been in my bag since Bourn's office. I could answer it tonight and tell her after."),
    ("\"Jericho's office pulled your file. Bourn can refuse them an examination only if I put you on medical leave. No MCC, no FAERIS, no calls from us, until she lifts it. I sign by noon tomorrow, or they examine you the day after, with instruments. I'm not signing it behind your back.",
     "\"Jericho's office pulled your file, and they want to examine you, with instruments. Bourn says you don't work for them and nobody can make you. But they want your answer by noon tomorrow, in your own hand, and if you let noon go by they'll call that a yes. If it's no, stay away from that building and off their system for a while, so there's nothing for them to read. I'm not answering it behind your back."),
    ("**So.** The leave paper is on the couch, unsigned.", "**So.** Dr. Jericho's form is on the couch, unanswered."),
    ("I have slept on that number, badly. I can sign on it. What I can't do is sign over a patient who hasn't said yes, and call that care.",
     "I have slept on that number, badly. I believe it. What I can't do is answer for a patient who hasn't spoken, and call that care."),
    ("\"Five hours. I'm your medic, so the signature is mine, but the leave is yours. If I sign, tonight none of us can call you, and I have to run them without you. Can you stay off that roof if I do?",
     "\"Five hours. This one's yours, not mine. If it's no, you stay off that roof and off their system until they lose interest, and I run tonight without you. Can you do that?"),
    ("Ruth takes the pen and does not sign. \"Not at seven in the morning. Everybody says their piece first. Then I sign it in front of you.\"",
     "Ruth keeps the pen. \"Not at seven in the morning. Everybody says their piece first. Then you write it.\""),
    ("If Ruth signs, I am on the ground tonight", "If Ahdia steps back, I am on the ground tonight"),
    ("so her words sit next to her form.", "so her words sit next to his form."),
    ("Don't count me as a reason to leave that unsigned. I can stand in a crowd on my own legs. What do you want Ruth to do?\"",
     "Don't count me as a reason to stay up there. I can stand in a crowd on my own legs. What do you want to do?\""),
    ("\"And whatever you sign, I don't go dark.", "\"And whatever you write, I don't go dark."),
    ("It keeps instruments off you tomorrow. And it puts you behind a door where none of us can call.\"",
     "Saying no keeps instruments off you tomorrow. And you have the look of somebody who means to shut a door on the rest of us while she's at it.\""),
    ("Before Ruth picks up that pen, what do you want, Ahdia?\"", "Before anybody picks up that pen, what do you want, Ahdia?\""),
    ("It's your name on that paper, and Ruth's. I only want", "It's your name on that paper. I only want"),
    ("If she lets noon pass, the science office puts instruments on her tomorrow, and they will read in an afternoon what I have kept out of her file for months. If she signs, she is on leave, and the paper does not say whether I may come through her door with a line and a drip.",
     "If she lets noon pass, the science office puts instruments on her tomorrow, and they will read in an afternoon what I have kept out of her file for months. If she refuses, someone will ask why a patient would, and whether I am still the one who should be treating her."),
    ("\"Ahdia. It's Ryu. Sign it before noon. Do not let them examine you. I will ask the Director in writing, today, to name me in the terms as your treating physician. Tell me you'll sign.\"",
     "\"Ahdia. It's Ryu. Tell them no, in writing, before noon. Do not let them examine you. I will ask the Director in writing, today, to keep me named as your physician. Tell me you'll refuse.\""),
    ("\"I'm signing. You heard it here second.\" The cost is the half she leaves out. She does not say whether she wants him named in the terms,",
     "\"I'm saying no. You heard it here second.\" The cost is the half she leaves out. She does not say whether she wants him to ask,"),
    # 24. The answer
    ("## 24. The leave paper [", "## 24. The answer ["),
    ("**The call.** Bourn will keep Jericho's instruments off Ahdia only if Ahdia goes on medical leave today: no MCC, no FAERIS, no calls from the team. The paper is on the table with a pen.",
     "**The call.** Dr. Jericho's office wants to examine Ahdia, and her answer is due by noon. A yes ends the story that her power is gone. A no means keeping away from CADENS, the MCC and the callouts until they stop looking. The form is on the table with a pen."),
    ("and medical leave signed by noon is the only thing keeping instruments off her tomorrow. I ask her to sign it.", "and a refusal in her own hand by noon is the only thing keeping instruments off her tomorrow. I ask her to write it."),
    ("Dr. Matsuda phoned the asset an hour before her leave began.", "Dr. Matsuda phoned the patient an hour before she refused."),
    ("on the table beside the leave paper. Here's what", "on the table beside the form. Here's what"),
    ("So before any pen moves, I ask Ruth to write the gap and his explanation into the leave form itself, dated, in her hand as medic.", "So before any pen moves, I ask Ahdia to write the gap and his explanation under her answer, dated, in her own hand."),
    ("Ruth writes it in. The leave form that takes Ahdia off the board carries, in the same ink,", "She writes it in. The form that keeps her out of Dr. Jericho's office carries, in the same ink,"),
    ("beside the leave paper, not on the pen,", "beside the form, not on the pen,"),
    ("I say it now, before anyone signs, because", "I say it now, before anyone writes, because"),
    ("He asks her not to go after she has already signed,", "He asks her not to go after she has already written it,"),
    ("she made a joke, signed first, and did not look", "she made a joke, wrote first, and did not look"),
    ("next to the leave paper and play", "next to the form and play"),
    # 25. One week behind the door
    ("## 25. One week into the leave [", "## 25. One week behind the door ["),
    ("then carrying a plate across town on top of it.", "then carrying a plate down that hall on top of it."),
    ("> I get up from her kitchen chair,", "> I get up from the kitchen chair,"),
    ("> Ruth comes in with the empty bag folded flat in her hand. So the food went in again. I don't ask about the curtains.",
     "> Ruth comes back up the hall with an empty plate. So the food went in again. I don't ask what she heard."),
    ("get my jacket off the back of Ruth's chair.", "get my jacket off the back of a chair."),
    ("> Ruth comes in with the empty bag folded in her hand. So the food went in again. I watch that bag longer than I should.",
     "> Ruth comes back up the hall with the empty plate in her hand. So the food went in again. I watch that plate longer than I should."),
    ("and go to Ruth's kitchen. I take down her big pot", "and go to the kitchen. I take down the big pot"),
    ("I asked her not to go, after she had signed.\"", "I asked her not to go, after she had already said it.\""),
    ("> I found my spot by Ruth's door the first night we met here, and I'm in it now. Ruth has just come back from Ahdia's. I don't ask about the curtains.",
     "> I'm in my spot by the penthouse door. Ruth has just come back from the other one, at the end of the hall. I don't ask."),
    ("\"The morning she signed, when you asked her not to go.", "\"The morning she shut that door, when you asked her not to."),
    ("\"Dr. Matsuda is designated treating physician to Ms. Bacchus for the term of her medical leave, by the Director.", "\"Dr. Matsuda remains treating physician to Ms. Bacchus under this agency's contract, by order of the Director."),
    # 28. No safe house
    ("The team had gathered at the safe house, still bruised", "The team had gathered at the penthouse, still bruised"),
    ("In the safe house, the team watched", "In the penthouse, the team watched"),
    ("Go Squad in the safe house. Still hurt", "Go Squad in the penthouse. Still hurt"),
    # 36 to 38
    ("I count them at my own front door. Four.", "I count them at the penthouse door. Four."),
    ("which she now has to carry out of the flat with her.", "which she now has to carry out of the penthouse with her."),
    ("Leta's address is still on Ruth's board under my name,", "Leta's address is still on the board under my name,"),
    ("Ruth asked me two things two weeks ago and I went to her stove instead.", "Ruth asked me two things two weeks ago and I went to the stove instead."),
    ("I'm at my spot by Ruth's door, which tonight", "I'm at my spot by the door, which tonight"),
    ("Ahdia is on leave behind a shut door,", "Ahdia stays behind her bedroom door and the squad lets her,"),
    ("standing outside Ahdia's, at night, with a medical case. I signed the paper that says nobody calls on her, and I never wrote him an exception.",
     "standing outside Ahdia's bedroom, at night, with a medical case. She asked all of us not to knock, and nobody told me she'd made an exception for him."),
    ("Get where you can see that door, and don't knock. Tell me whether she opens it, and what he takes out.\"", "Get where you can see her window, and stay out of sight. Tell me whether she lets him in, and what he takes out.\""),
    ("from a roofline across the street: the door opened a hand's width,", "from a roofline across the street: the bedroom door opened a hand's width,"),
    ("Assignment: Ms. Bacchus, on medical leave by my order. Entered by the Director. Held under seal pending my interview of the asset.",
     "Assignment: Ms. Bacchus, who withdrew from all contract work three weeks ago. Entered by the Director. Held under seal until I have spoken with her."),
    # 39
    ("> Ben comes through my door on his own feet,", "> Ben comes through the penthouse door on his own feet,"),
    ("I signed the paper that keeps us all off that door. I never signed one that keeps her medic out.", "She asked us to stay off that door. I'm still her medic."),
    ("> I lift the med bag off its hook and put the strap over my shoulder. My keys are already in my other hand.", "> I lift the med bag off its hook and put the strap over my shoulder."),
    ("I'm going to Ahdia's, and this time I'm knocking.", "I'm going down that hall, and this time I'm knocking."),
    ("and the door opens on the chain.", "and the bedroom door opens a hand's width."),
    ("through a hand's width of door and counts", "through the gap and counts"),
    ("She leaves the food on the mat.", "She leaves the food on the floor."),
    ("the only copy of his film goes down the stairs in her coat pocket.", "the only copy of his film goes down the hall in her coat pocket."),
    ("Ruth stops in the doorway with her keys to hear it through.", "Ruth stops in the hallway with her bag to hear it through."),
    ("> Five in the small flat, and no sleep", "> Five in the high apartment, and no sleep"),
    ("She gets Carter on the first ring, on those same stairs.", "She gets Carter on the first ring, in that same hallway."),
    ("Ruth walks home with a second thing to carry.", "Ruth walks back to the others with a second thing to carry."),
    ("He carries the envelope back to Ruth's and opens it there:", "He carries the envelope back to the penthouse and opens it there:"),
    ("open it on Ruth's counter to a clean page. Date and hour at the top.\n>\n> I clear my throat. \"Before anything else.", "open it on the counter to a clean page. Date and hour at the top.\n>\n> I clear my throat. \"Before anything else."),
    ("I put my phone on Ruth's table, face up, the cuff frame open on it.", "I put my phone on the table, face up, the cuff frame open on it."),
    ("pull a chair out from Ruth's table for him.", "pull a chair out from the table for him."),
    # 40 and 41
    ("assigned to Ms. Bacchus, on medical leave. Then I enter", "assigned to Ms. Bacchus, who has done no contract work in three weeks. Then I enter"),
    ("I signed the paper that keeps us off her door. I'm her medic, and I'm going over tonight with my bag to put my own hands on her. Tess, will you walk me there?\"",
     "She asked us to leave that door alone, and I've let that be enough. I'm her medic, and I'm going down that hall tonight with my bag to put my own hands on her. Tess, will you come with me?\""),
    ("At the penthouse door she meets Ryu Matsuda coming out.", "At the bedroom door she meets Ryu Matsuda coming out."),
    ("open it on Ruth's table to a clean page.", "open it on the table to a clean page."),
    ("and I'm still standing in Ruth's kitchen with", "and I'm still standing in Ahdia's kitchen with"),
    ("she walks out of that flat with all five names", "she walks out of that room with all five names"),
    ("> Ruth's table is laid and my spot", "> The table is laid and my spot"),
    ("Ruth has gone home without knocking.", "Ruth has let her sleep."),
    ("> Dinner is on Ruth's table and I haven't", "> Dinner is on the table and I haven't"),
    # 43
    ("I take the original out of my pocket and set it on Ruth's table,", "I take the original out of my pocket and set it on the table,"),
    ("Tess, tell Leta we're coming. I'd like to put this in front of her tonight, on her block, in person, and let her watch it through.",
     "Tess, tell Leta I have it. I'd like to put this in front of her tonight, in person, before the rest of us go up, and let her watch it through."),
    ("and unfold it flat on Ruth's table. Four names", "and unfold it flat on the table. Four names"),
    ("I'd like to sit down in Leta's rows tonight. And I owe", "I'll be on a roof over Leta's rows tonight. And I owe"),
    ("Tess, I'd like to go. I'll sit down in the rows with them, under my own name.\"", "Tess, put me on the roof nearest her. If he walks up to that row, I want to be close enough to feel it.\""),
    ("When he sits down with his hands empty", "When he stops with his hands empty"),
    ("He goes from a shut door straight to a street, and when he sits down he is in a row with a stranger's shoulder on one side and the woman's on the other, and a hundred people are breathing in fours, and that is a thing to do.",
     "He goes from a shut door straight to a rooftop, with the woman beside him and a hundred people below breathing in fours, and watching over them is a thing to do."),
    ("The woman beside him sits up straight.", "The woman beside him goes still."),
    ("All five are on the block in ordinary clothes, and nobody there but Leta and Korede knows what else they are.", "Tess is in the front row beside Leta. Ruth, Ben, Victor and Leah are on the rooftops, masked."),
    # 44
    ("She asks five friends: do not fight for us, sit with us.", "She asks one thing of the squad: do not fight for us."),
    ("I settle on the steady man in the rows and find", "I settle on the steady man on the roof and find"),
    ("where people I am responsible for are standing in the open,", "where a hundred people are sitting in the open,"),
    # 45
    ("four of them are in my front room, and Leta's rows", "four of them are in Ahdia's front room, and Leta's rows"),
    ("Ruth is left in her own kitchen with", "Ruth is left in Ahdia's kitchen with"),
    ("all last night while I sat on the asphalt.", "all last night while I knelt on a roof."),
    ("open it on Ruth's counter to a clean page. Date and hour at the top.\n>\n> I clear my throat. \"Tess.", "open it on the counter to a clean page. Date and hour at the top.\n>\n> I clear my throat. \"Tess."),
    ("> The laptop is shut on Ruth's table.", "> The laptop is shut on the table."),
    ("\"I'm at Ruth's. Out there I'm your girlfriend", "\"I'm at Ahdia's. Out there I'm your girlfriend"),
    ("> Nine o'clock, and nothing has been asked of me. My hands are steady around Ruth's cup this morning. They were not steady last night, and the city has the film of it.",
     "> Nine o'clock, and nothing has been asked of me. My hands are steady around the cup this morning. They were not steady last night, and Leah saw them."),
    ("and unfold it flat on Ruth's table. I put one finger", "and unfold it flat on the table. I put one finger"),
    ("so what shook was mine. And I stayed sat. Both.\"", "so what shook was mine. And I stayed put. Both.\""),
    ("I'd like to go this morning, with my own face. Ahdia's note", "I'd like to go this morning. Ahdia's note"),
    ("\"You're the one who was shaking on the news.\" She stands back", "\"You're the one from the east exit. You kept your arms up.\" She stands back"),
    ("> Nine o'clock at Ruth's, and the coffee", "> Nine o'clock, and the coffee"),
    ("> I told the rows I would call it out", "> I told everyone I would call it out"),
    ("Last night it went past me in the rows, like", "Last night it went past me on that roof, like"),
    ("\"Mine. In the rows, before he ever came", "\"Mine. On the roof, before he ever came"),
    ("and that he sat through it twice in one night,", "and that he held through it twice in one night,"),
    ("> He sat through all of it with his hands open.", "> He knelt through all of it with his hands open."),
    ("look for one who was in the rows last night, near enough to watch him stay seated.", "look for one who was in the rows last night and stayed seated."),
    ("who sat in the third row last night and watched the big man shake.", "who sat in the third row last night."),
    ("Ruth's pad is still on her table.", "Ruth's pad is still on the table."),
    # 46
    ("Victor is carrying last night's rows and an hour", "Victor is carrying last night's roof and an hour"),
    ("\"Leta wants us there from seven, plain clothes. One hour, all five, where I can see every one of you. At eight I go to Ahdia's alone, like I said, and I wake her. Victor, tell me straight: if it comes at you again in that queue, can you stand through it?\"",
     "\"Leta wants eyes on that line from seven. Tess is in it with her. The rest of us are on the roofs, masked, same as last night. One hour, all five, where I can see every one of you. At eight I come back here alone, like I said, and I wake her. Victor, tell me straight: if it comes at you again up there, can you hold?\""),
    ("Leta wants five more people in the line at the big polling place from seven.", "Leta wants us over the big polling place from seven."),
    ("set it on Ruth's counter, then open", "set it on the counter, then open"),
    ("I won't carry our only copy into that queue. Ruth, it's your flat. Tell me", "I won't carry our only copy onto that roof. Ruth, you know this kitchen better than any of us. Tell me"),
    ("put my phone on Ruth's table, face up, Leta's message open.", "put my phone on the table, face up, Leta's message open."),
    ("\"Leta wants all five of us at the big polling place from seven. Plain clothes, like last night.", "\"Leta wants me in that line from seven and the rest of you over it, same as last night."),
    ("so nobody does anything a neighbor couldn't. Ruth, you wanted pairs. Set them now, and I'll walk in whichever one you put me in.\"",
     "so I do nothing a girlfriend couldn't, and nobody gives them a reason to look up. Ruth, you wanted pairs. Set them now.\""),
    ("Tess with Ben, Victor with Leah, herself between.", "Ben on the roof over Tess, Victor with Leah, herself between."),
    ("and lay it on Ruth's table, folded.", "and lay it on the table, folded."),
    ("She looked at me and said, 'You're the one who was shaking on the news.' Then she let me in.\" I let that sit. \"The whole city saw my hands last night, and a woman opened her door to them. Both.\"",
     "She looked at me and said, 'You kept your arms up.' Then she let me in.\" I let that sit. \"I've been carrying that exit as the place I failed, and she opened her door to me for it. Both.\""),
    ("\"Leta wants us from seven. I'll go, with this face. Tess, tell her I'd like the back of the queue, where people give up first.", "\"Leta wants us from seven. Tess, tell her I'd like the roof over the back of the line, where people give up first."),
    ("the back of the queue is his, and she is glad", "the roof over the back is his, and she is glad"),
    ("> He sat through it in the rows last night, and this morning", "> He held through it on the roof last night, and this morning"),
    ("If it reaches for you again in that line, I'd like to be the one standing next to you.", "If it reaches for you again up there, I'd like to be the one next to you."),
    ("They're the ones who haven't sat through it yet.\"", "They're the ones who haven't been through it yet.\""),
    ("She is on leave by my order, and the man", "She refused them once, in her own hand, and the man"),
    ("\"Ms. Carter. The board has ordered Ms. Bacchus brought in tonight for examination.", "\"Ms. Carter. The board has tied her treatment to it. Ms. Bacchus is examined tonight, or the treatment stops."),
    # 47
    ("## 47. The key in the lock [", "## 47. The bedroom door ["),
    ("Leta asks the five of them to stand in line with her neighbors at the largest polling place for the last hour.", "Leta asks the squad to watch over the largest polling place for the last hour."),
    ("I asked five friends to stand here because I believe a full line keeps itself full. But these people came out before any of them, and nobody promised them heroes. I won't let",
     "I asked the Go Squad to watch over this line, and I know they're up there. But these people came out before anyone promised them heroes, and I won't let"),
    ("I built her leave on a false file.", "I shielded her with a false file."),
]
TURNS = {
(21, "Korede"): """> I open Leta's laptop and pull up the uncut recording. Twenty feet. Nobody touches him. Why would he say Victor's name unless he needed one? I post the whole thing, start to finish, no trimming, under my own name: "I'm the boy. I was there. Watch who confronts him. Nobody does." That man put his bad shoulder between me and a crowd. I'm not standing beside Kain tomorrow.

**What happens.** People watch it, and what they see is a man going down with nobody near him. The cost: his name is on it now, and he posted it without asking the two people he had promised to ask.""",
(21, "Leta"): """> I breathe once, all the way down, and I don't send the call for two hundred. Kain posted that address so a crowd would show up and be the "radical elements" on his footage. Fear is the weapon. I won't load it for him. I phone four marshals I trust and ask them to come with me to the academy by three, plain clothes, no signs, to stand at the door and walk children to their parents' cars. Korede stays home. He argues. I tell him the man with the shoulder already stood in front of him once.

**What happens.** She and her four are there by three. There are no children to walk. What comes at four is Kain's crowd, frightened people with their phones out, looking for radicals, and all they find is an old man alone on a step who won't raise his voice. She and her four spend the afternoon keeping them off the road and off his footage, and they manage it. The cost: while she is on that pavement, nobody is watching the laptop.""",
(24, "Ruth"): """> I hold out the pen and Ahdia takes it. She writes one word on Dr. Jericho's form, No, and her name under it. Instruments tomorrow would show what she is, and I won't hand Jericho that. Then I ask her, "When did you last sleep?" I want her to hear it from her friend before her medic. She says she's tired. She says she's been tired since Geneva, and she's going to go lie down. We can keep using the front room, she says. Just don't knock. So tonight the callouts are mine, and I tell her that's fine, because I need her to believe it.

**What happens.** It is filed before noon and the examination is off. She walks down the hall, and they hear the bedroom door shut and the television come on. Everyone in the room takes it for grief. Nobody goes after her.""",
(25, "Ruth"): """> Today's plate is on the floor outside her bedroom and yesterday's is empty beside it. The television was going behind the door. I didn't knock. She asked us not to, and I'm the one who told the others to give her room.
>
> I carry the empty back up the hall and count four in Ahdia's front room, with nothing on the board to count them for. Leah's shoulders are down, for once. Ben is sitting easier. Victor has the chair by the window and his hands are empty on his knees. A week now, and the children's classes are still shut.
>
> I make two cups of tea, carry them over, and hold one out until he has to take it. Then I sit on the windowsill beside him.
>
> "Victor. I was four minutes late to a fire, so I'm not asking from high ground. When did you last sleep through? And what's keeping that door shut?"

**What happens.** He is on his feet and at the stove before the tea is in his hand, and her two questions go to his back. He answers neither. She is left on the windowsill with two cups.""",
(43, "Ruth"): """> Tess reads Leta's message out, and I count them while she does. Five, with me. All upright, all fed. I have run out of people in this room to look at.
>
> Ryu's text is still on my phone. I read it again anyway. Last time I stood at her door, looked at his reading, listened to her sleep, and called that enough. It was his screen. He told me himself not to trust it.
>
> I take the med bag off its hook, check the strap by feel, and put it over my shoulder.
>
> "Go on ahead, all four of you. I'm going down that hall first, and this time I'm waking her. I want my own hands on her before tomorrow. Tess, will you tell Leta I'm coming late?"

**What happens.** Nobody argues. Ben says, "Go," the same as last time, and this time she means to use it. She is at the bedroom door with her hand up when every phone in the penthouse goes off together. Kain has called a march to Leta's block, tonight, now. She stands there for the length of one breath. Then she says it to the door, low, so that it is said: tomorrow, after the polls, alone, and she wakes her. She turns and runs for the stairs.""",
(43, "Tess"): """> Leta's message is short. Rows on the block again, same as every night for a month.
>
> There's the other thing she asked, the one I haven't said to this room yet. I turn it over once. Everything I'm good at is on the wrong side of it.
>
> I put the phone on the table, face up, and get my jacket off the chair.
>
> "Leta's people are sitting down on her block tonight, and she's asked us for one thing, if it comes." I wait a second. "Don't fight for them. Whatever he does, nobody comes off a roof unless somebody's bleeding." I zip the jacket. "I'm her girlfriend. I've got a reason to be in that row, so I'm going on foot, no finger, no mask. None of you do. So you're up top, masked, and you hold. Yeah, no, I know what that asks of each of you." I look at Ruth first. "Can you hold?"

**What happens.** One at a time they say yes. Ruth says it last. Tess leaves her mask in the penthouse and walks to the block by herself, like anybody going home.""",
(44, "Ruth"): """> From the roof over Leta's street I can see all of it: a hundred people sitting down, four minutes of empty road, and two thousand coming up it. I give the only callout I have tonight. "Masks on, hands off. Nobody goes down there, whatever he says, unless somebody's bleeding." For a month I've run nights from the dark, covering the gap where Ahdia should be. I know what she'd do. One second, and he'd be facing the other way. Leta asked us not to. So I count the rows, and I hold my people still.

**What happens.** All of them hold. It is the first callout of the book that every one of them follows to the letter.""",
(44, "Ben"): """> Northeast corner, mask on, binoculars up. The original is in my pocket. Twice I have carried this case to a front desk in my own handwriting, and I know what a desk does with it. Four days ago he named me a man who films grieving families. The family is right below me, and here he comes with his cameras. I could have him on the ground in three seconds. Here's what we know for certain: he'd love that. So I keep my hands where they are and I call his distance. Forty yards. Thirty.

**What happens.** He calls every yard and never moves. The cost: the original stays in his pocket through the one night the whole city was looking at that street.""",
(44, "Leah"): """> I'm on the roof straight above the front row, mask on, close enough to hear Leta count. I told them all I'd know it when I felt it, so I listen for the dial, in me first and then in the rows. "If your fear jumps all at once, it's being turned up," I say on the channel. "Tell me, and hold on." I've been invisible my whole life. Tonight it's a job.""",
(44, "Victor"): """> The roof puts me forty feet above Leta's brother, and everything in me wants to be down on that street with a fist around that vest, carrying him off this block. I know that fear. It is mine, and Leah says something turns it up. Both things are true. So I kneel at the edge and lay my hands open on the brick, palms up, and I say it low on the channel, so somebody hears me. "I want to go down there. I'm right here, and I'm staying put."

**What happens.** Eidolon turns it all the way up, and it gets the answer it came for: he refuses. He stays on that roof with his hands open while it is as loud in him as it was at the Civic Center door. That is the first time anyone has. The cost to Victor is that he can't stop shaking, and Leah sees it. The cost to Leah is that she was listening for it on herself, it was never on her, and she called nothing out.""",
(47, "Leah"): """> "Go," I tell Ruth. "She needs you more than this roof does." Then I pull my mask up and go to the edge, over the head of the line, where I can see every face in it. I spent my life staying invisible. Tonight I'd like to walk down there and stand beside them, and I can't, because somebody would work out who I am. So I do the job I have. I listen for the dial, for the whole line at once. Ahdia is my friend. This is how I protect her and Leta both: I stay, so Ruth can run.""",
(47, "Victor"): """> I turn to Ruth before she goes. "Tell her I love her. And tell her I stayed with the line." Then I take the roof over the back of it, where people give up first, and I kneel where I can see the families. Since the shooting I have called it love, putting Ahdia first, and some of it was fear. I love her and I cannot guard her door tonight. Both true. Those families are somebody's Ahdia too, and nobody else is coming for them.""",
(47, "Ruth"): """> I tell the squad on comms: "Stay with Leta's line, all of you. The science office reaches the penthouse at nine, and I'm going there now, alone. Don't argue; I'm the one who told you all to give her room, so I'm the one who stops." Then I pull my earpiece and drive. Ryu's text is five days old in my pocket: examine her yourself, weigh her. I've let a file do my looking for a month. The front room is dark. I go down the hall, and this time I don't knock. I open the door.

**What happens.** The examination she came to do never happens. She finds Ahdia face down on top of the covers with one arm off the bed, and what she does is what a friend does: she lifts the arm, turns her, and pulls the blanket up. The television is on, low. She is barely aware of it. Then she is aware of it. Men are arguing about whose turn it is to wash a pan, and she knows two of the voices from the news, and then a third, and there is a beach behind them, and small drones in the corner of the picture. The polls have been closed for twenty minutes. Her earpiece is in the car.""",
}
# The dice line after Kain's last speech
EDITS.append(("Three of the squad do reach the line, and it is the right thing and it does not work. They arrive one at a time with nobody calling it, because the voice that would have placed them is on the road with her earpiece out. Leah stands at the head of the queue and people look at her, and then they look past her. Victor stands at the end of it and the families nearest him, who know him from the east exit, move up. Tess comes round the corner on foot and takes her place at Leta's shoulder. The cost is that nobody will ever know the Go Squad came. And into",
    "Three of the squad stay with the line until the last vote, and it is the right thing and it does not work. Nobody calls the posts, because the voice that would have placed them is on the road with her earpiece out. Leah has the roof over the head of the line and Victor has the back, both masked. Tess comes round the corner on foot and takes her place at Leta's shoulder, a woman waiting with her girlfriend. The cost is that nobody in that line will ever know the Go Squad came. And into"))
EDITS.append(("goes out over footage with three of them plainly in it, and only Leta and Korede know.", "goes out while two masks look straight down at him, and nobody thinks to look up."))

PLACE = [
    ("I closed my academy because I couldn't", "I closed my classes because I couldn't"),
    ("to Victor at his academy door", "to Victor at the community center door"),
    ("It's your school and they're your kids.", "It's your class and they're your kids."),
    ("And the school is shut because I'm afraid of it. Nobody is keeping it closed but me.", "And the classes are shut because I'm afraid of them. Nobody is keeping them closed but me."),
    ("the sleep and the school and \"nobody is keeping it closed but me,\"", "the sleep and the classes and \"nobody is keeping them closed but me,\""),
    ("I'm not asking you to open the school.", "I'm not asking you to open the classes."),
    ("a door at a school, a small coat,", "a door with a class behind it, a small coat,"),
    ("somebody finds the academy and the four o'clock class, address and all.", "somebody finds the community center and the four o'clock class, off the flyer on its own door."),
    ("the academy's", "the community center's"),
    ("academy", "community center"),
]

def apply(full):
    import re
    for a, b in EDITS:
        assert full.count(a) == 1, (full.count(a), a[:140])
        full = full.replace(a, b)
    for (n, who), new in TURNS.items():
        pat = re.compile(rf"(?ms)(^## {n}\. .*?^### {who}\n).*?(?=^#{{1,3}} |\Z)")
        m = pat.search(full)
        assert m and m.group(1).count("\n## ") == 0, (n, who)
        full = full[:m.start()] + m.group(1) + "\n" + new + "\n\n" + full[m.end():]
    # The class is at the community center. The academy keeps its place in the draft scenes.
    parts = re.split(r"(?m)^(?=## \d+\. )", full)
    for i, p in enumerate(parts):
        if "[Campaign," in p.split("\n")[0]:
            for a, b in PLACE:
                p = p.replace(a, b)
            assert "cademy" not in p, p[max(0, p.index("cademy") - 80):p.index("cademy") + 40]
            parts[i] = p
    return "".join(parts)
