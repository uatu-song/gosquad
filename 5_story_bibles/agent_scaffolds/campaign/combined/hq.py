"""B-0067: the penthouse is the squad's HQ from the end of Book 1. Nobody refers to it as that; it is just used that way.
Each edit must match exactly once."""
EDITS = [
    # scene 4: no first-time invitation
    ("She'd invited them. This was her idea. \"Use the penthouse,\" she'd said, like a person who has people over. Like someone who does that regularly and doesn't find it deeply weird to have other humans breathing the same air as her.\n\n", ""),
    (" She looked around the room—the room that wasn't hers, the room Ahdia had offered up like a normal person who did normal things.", " She looked around the room."),
    # scene 24: no permission needed
    (" We can keep using the front room, she says. Just don't knock.", " Just don't knock, she says."),
    # scene 33: the debrief
    ("\"Then let's extract. Debrief at base.\"", "\"Then let's extract. Debrief when we're back.\""),
    ("The parkour academy's back room had seen better nights.\n\nDim lighting. Folding chairs. The team", "The penthouse had seen better nights.\n\nDim lighting. The team"),
    ("The back room felt larger with just two", "The front room felt larger with just two"),
    ("on his way out. The back room went dark.", "on his way out. The front room went dark."),
]


def apply(full):
    for a, b in EDITS:
        assert full.count(a) == 1, (full.count(a), a)
        full = full.replace(a, b)
    return full
