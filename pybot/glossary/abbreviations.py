"""Glossary: everyday abbreviations and texting slang ("what does RSVP stand for", "what does LOL
mean", "what does e.g. mean"). The lexicon expands some chat words before lookup ("tbh" becomes
"to be honest"), and aliases go through the same normalizer, so write them as people type.
Skip ones that expand to an everyday phrase ("idk", "imo"). Format in docs/glossary.md."""

TERMS = [
    {"term": "rsvp", "aka": ["r.s.v.p."], "no_plural": True,
     "def": "RSVP stands for the French répondez s'il vous plaît, \"please reply\": the host wants to know by a set "
            "date whether you're coming, so they can plan food and seating."},
    {"term": "asap", "no_plural": True,
     "def": "ASAP stands for \"as soon as possible\", as in \"Please call me back ASAP.\""},
    {"term": "fyi", "no_plural": True,
     "def": "FYI stands for \"for your information\", used to pass along something useful that doesn't need a "
            "reply."},
    {"term": "lol", "no_plural": True,
     "def": "LOL stands for \"laughing out loud\", used in texts to show something is funny. These days it often "
            "just means \"ha\" or makes a message sound friendlier."},
    {"term": "omg", "no_plural": True,
     "def": "OMG stands for \"oh my God\" or \"oh my gosh\", used in texts to show surprise or excitement."},
    {"term": "brb", "no_plural": True,
     "def": "BRB stands for \"be right back\", used in chats and games when you're stepping away for a moment."},
    {"term": "btw", "no_plural": True,
     "def": "BTW stands for \"by the way\", used to add a side note, as in \"BTW, the meeting moved to 3.\""},
    {"term": "tbh", "no_plural": True,
     "def": "TBH stands for \"to be honest\", used before a frank opinion, as in \"TBH, I liked the first movie "
            "better.\""},
    {"term": "ttyl", "no_plural": True,
     "def": "TTYL stands for \"talk to you later\", a casual way to end a chat."},
    {"term": "smh", "no_plural": True,
     "def": "SMH stands for \"shaking my head\", used online to show disbelief or disappointment at something "
            "silly."},
    {"term": "irl", "no_plural": True,
     "def": "IRL stands for \"in real life\", meaning offline, as in \"We met online but finally hung out IRL.\""},
    {"term": "dm", "aka": ["dms"], "no_plural": True,
     "def": "DM stands for \"direct message\", a private message on social media, as in \"DM me the details.\" In "
            "games like Dungeons & Dragons, the DM is the Dungeon Master who runs the story."},
    {"term": "jk", "no_plural": True,
     "def": "JK stands for \"just kidding\", added to show you were joking."},
    {"term": "np", "no_plural": True,
     "def": "NP stands for \"no problem\", a quick reply when someone thanks you."},
    {"term": "ngl", "no_plural": True,
     "def": "NGL stands for \"not gonna lie\", used before an honest opinion or confession, as in \"NGL, that test "
            "was hard.\""},
    {"term": "lmk", "no_plural": True,
     "def": "LMK stands for \"let me know\", as in \"LMK if you can make it Saturday.\""},
    {"term": "hmu", "no_plural": True,
     "def": "HMU stands for \"hit me up\", meaning text or call me, as in \"HMU if you want to grab lunch.\""},
    {"term": "afk", "no_plural": True,
     "def": "AFK stands for \"away from keyboard\", used in games and chats when you step away for a bit."},
    {"term": "gg", "no_plural": True,
     "def": "GG stands for \"good game\", said at the end of an online match to show good sportsmanship."},
    {"term": "icymi", "no_plural": True,
     "def": "ICYMI stands for \"in case you missed it\", used when re-sharing news or a post."},
    {"term": "tmi", "no_plural": True,
     "def": "TMI stands for \"too much information\", said when someone shares more personal detail than you "
            "wanted to hear."},
    {"term": "yolo", "no_plural": True,
     "def": "YOLO stands for \"you only live once\", said to justify doing something fun, bold or a little "
            "reckless."},
    {"term": "diy", "no_plural": True,
     "def": "DIY stands for \"do it yourself\": making, fixing or building things on your own instead of paying "
            "someone, like painting a room or putting up shelves."},
    {"term": "faq", "aka": ["faqs"], "no_plural": True,
     "def": "FAQ stands for \"frequently asked questions\", a list of common questions and answers on a website or "
            "product page."},
    {"term": "sos", "no_plural": True,
     "def": "SOS is the international distress signal: three short, three long and three short beeps in Morse code. "
            "It doesn't really stand for anything; it was picked in 1906 because it's easy to send and recognize."},
    {"term": "eta", "no_plural": True,
     "def": "ETA stands for \"estimated time of arrival\", as in \"What's your ETA?\", meaning when you expect to "
            "get there."},
    {"term": "tba", "aka": ["tbd"], "no_plural": True,
     "def": "TBA stands for \"to be announced\" and TBD for \"to be determined\": a detail, like the date or the "
            "venue, isn't settled yet."},
    {"term": "rip", "aka": ["r.i.p."], "no_plural": True,
     "def": "RIP stands for \"rest in peace\", from the Latin requiescat in pace, written on gravestones and in "
            "messages about someone who has died."},
    {"term": "aka", "aka": ["a.k.a."], "no_plural": True,
     "def": "AKA stands for \"also known as\", used before another name, as in \"Dwayne Johnson, aka The Rock.\""},
    {"term": "etc", "aka": ["etc.", "et cetera", "etcetera"], "no_plural": True,
     "def": "Etc. is short for the Latin et cetera, \"and the rest\": it means \"and so on\" at the end of a list, "
            "as in \"pens, paper, etc.\""},
    {"term": "e.g.", "aka": ["eg", "e.g"], "no_plural": True,
     "def": "E.g. is short for the Latin exempli gratia, \"for example\", and comes before examples: \"Bring "
            "snacks, e.g. fruit or nuts.\" Don't mix it up with i.e., which means \"that is\"."},
    {"term": "i.e.", "aka": ["ie", "i.e"], "no_plural": True,
     "def": "I.e. is short for the Latin id est, \"that is\", and introduces a restatement: \"Bring photo ID, i.e. "
            "a passport or driver's license.\" For examples, use e.g. instead."},
    {"term": "p.s.", "aka": ["postscript", "p.s"], "no_plural": True,
     "def": "P.S. stands for postscript, from the Latin post scriptum, \"written after\": a note added at the end of "
            "a letter or email, after the signature."},
    {"term": "ps", "sense": ["letter", "letters", "email", "emails", "note", "card", "message", "end", "signature",
                             "write", "writing"], "no_plural": True,
     "def": "PS, or P.S., stands for postscript, from the Latin post scriptum, \"written after\": a note added at "
            "the end of a letter or email, after the signature."},
    {"term": "pov", "no_plural": True,
     "def": "POV stands for \"point of view\": whose eyes a story is told through, or a person's perspective. "
            "Online, \"POV:\" videos put you in a situation, like \"POV: you're the new kid at school.\""},
    {"term": "tldr", "aka": ["tl;dr", "tl dr"], "no_plural": True,
     "def": "TL;DR stands for \"too long; didn't read\": a one-line summary at the top or bottom of a long post, "
            "or a jokey way of saying a text was too long."},
    {"term": "wfh", "no_plural": True,
     "def": "WFH stands for \"work from home\", as in \"I'm WFH on Fridays.\""},
    {"term": "ootd", "no_plural": True,
     "def": "OOTD stands for \"outfit of the day\", used on social media when people post what they're wearing."},
    {"term": "sus", "no_plural": True,
     "def": "Sus is slang for suspicious or shady, as in \"That deal sounds sus.\" The game Among Us made it hugely "
            "popular."},
    {"term": "no cap", "no_plural": True,
     "def": "\"No cap\" is slang for \"no lie\" or \"for real\", as in \"Best pizza I've ever had, no cap.\" On its "
            "own, \"cap\" means a lie."},
    {"term": "bae", "no_plural": True,
     "def": "Bae is slang for a boyfriend, girlfriend or someone you love, sometimes said to stand for \"before "
            "anyone else\"."},
]
