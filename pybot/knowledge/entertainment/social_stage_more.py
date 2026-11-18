"""Social media safety asks (fake accounts, friend requests from strangers, reporting harassment), getting a
child to practice and online music lessons, used board games, and two theater history facts (Thespis,
commedia dell'arte). Each needs its own ask words, so a platform name or an instrument alone never fires."""

_SOCIAL = ["instagram", "insta", "facebook", "tiktok", "snapchat", "twitter", "x", "threads", "social media",
           "discord", "reddit", "youtube", "online"]
_KID = ["kid", "kids", "child", "children", "son", "daughter", "my boy", "my girl", "toddler", "4 year old",
        "5 year old", "6 year old", "7 year old", "8 year old", "9 year old", "10 year old", "11 year old",
        "12 year old", "teen", "teenager"]

ENTRIES = [
    {"id": "ent.social_more.fake_accounts",
     "any": ["fake account*", "fake profile*", "bot account*", "bots", "catfish*", "real person", "spam account*",
             "fake follower*", "is it fake", "fake or real", "real or fake", "impersonat*", "scam account*",
             "is fake", "are fake", "fake one", "fake ones", "spot a fake", "spot fake"],
     "also": [_SOCIAL + ["account", "accounts", "profile", "profiles", "dm", "dms", "follower*", "message*"]],
     "not": ["dating app*", "tinder", "hinge", "bumble", "review*", "amazon", "product*", "money", "bank*",
             "email*", "phone call*", "text message*"],
     "weight": 0.1,
     "answers": ["Fake accounts usually have few posts but lots of follows, a recent join date, a stolen or AI-looking "
                 "profile photo and generic comments, and they message you fast with links, investment or crypto "
                 "offers, or requests for money. On Instagram, tap the account's name and 'About this account' to see "
                 "when it joined and where it's based. Don't click its links; block and report it instead."],
     "ask": ""},
    {"id": "ent.social_more.stranger_requests",
     "any": ["friend request*", "follow request*", "follow back", "accept requests", "accept a request",
             "strangers following", "stranger following", "people i do not know", "someone i do not know",
             "people i have never met", "someone i have never met"],
     "also": [_SOCIAL + ["accept", "add", "follow", "following", "followers", "account", "profile"]],
     "not": ["linkedin", "work", "coworker*", "boss", "dating"],
     "weight": 0.1,
     "answers": ["It's safest to decline requests from people you don't know in real life, especially on a personal "
                 "account: strangers can be scammers, fake accounts gathering details for phishing, or worse. If "
                 "you're unsure, check for mutual friends and a real posting history, and keep your profile private "
                 "so declining doesn't cost you anything. For a public creator account, let them follow but don't "
                 "accept DMs from strangers."],
     "ask": ""},
    {"id": "ent.social_more.report_harassment",
     "any": ["harass*", "bully*", "cyberbull*", "threaten*", "threats", "abusive", "stalk*", "creep", "creepy",
             "keeps messaging", "will not stop messaging", "keeps texting", "mean comments", "hate comments", "trolls",
             "trolling"],
     "also": [_SOCIAL + ["comments", "dms", "dm", "messages", "account", "online"],
              ["report*", "block*", "stop", "deal with", "handle", "what do i do", "what should i do", "how do i",
               "what can i do", "get rid of", "make it stop"]],
     "not": ["at work", "coworker*", "boss", "neighbor*", "school bully", "playground", "sexual harassment at work"],
     "weight": 0.1,
     "answers": ["Screenshot the messages or comments first, then report the account: on most apps, tap the three "
                 "dots on their profile, post or message and choose Report, then block or restrict them so they can't "
                 "reach you. Turn on comment filters and limit who can message you, and if there are threats or "
                 "you feel unsafe, contact the police with your screenshots."],
     "ask": ""},
    {"id": "ent.music_lessons.kid_practice",
     "any": ["practice*", "practise*"],
     "also": [_KID, ["piano", "guitar", "violin", "cello", "drums", "flute", "clarinet", "trumpet", "saxophone",
                     "ukulele", "instrument*", "music lesson*", "lessons", "keyboard"],
              ["get", "make", "motivat*", "encourag*", "refuse*", "hate*", "will not", "does not want", "fight*",
               "battle*", "stick with", "keep", "how much", "how long", "how often", "every day"]],
     "not": ["soccer", "football", "basketball", "baseball", "swim*", "homework", "handwriting", "spelling",
             "reading"],
     "weight": 0.1,
     "answers": ["Make it short and routine: 10 to 15 minutes a day for young beginners, at the same time each day, "
                 "like right after a snack, works better than long weekend sessions. Let them choose some songs they "
                 "love, use a sticker chart or a small goal for the week, and praise effort rather than mistakes. "
                 "Sitting with them or asking for a mini concert for the family makes it feel less like a chore."],
     "ask": "What instrument are they learning?"},
    {"id": "ent.music_lessons.online_vs_in_person",
     "any": ["online lesson*", "online music lesson*", "online piano lesson*", "online guitar lesson*",
             "online class*", "online teacher*", "virtual lesson*", "zoom lesson*", "lessons online",
             "learn online", "learning online", "youtube lesson*", "piano app*", "guitar app*", "learning app*",
             "simply piano", "yousician", "flowkey"],
     "also": [["piano", "guitar", "violin", "drums", "singing", "voice", "ukulele", "instrument*", "music"],
              ["as good", "better", "worth", "work", "effective", "in person", "real teacher", "vs", "versus", "or a",
               "instead of", "enough"]],
     "not": ["language*", "spanish", "french", "math*", "coding", "school", "degree", "college"],
     "weight": 0.1,
     "answers": ["They can work well, especially for teens and adults with some focus: live video lessons with a real "
                 "teacher give most of the benefit of in-person ones and widen your choice of teachers. Apps and "
                 "YouTube are great for practice but miss a teacher spotting bad habits like tense hands or poor "
                 "posture. Young kids and complete beginners usually do better in person, at least for the first "
                 "few months."],
     "ask": ""},
    {"id": "ent.board_games.buy_used",
     "any": ["used", "second hand", "secondhand", "pre owned", "preowned", "cheap", "cheaper", "cheapest",
             "discount*", "deals", "sale", "sales"],
     "also": [["board game*", "boardgame*", "tabletop game*", "card game*", "puzzle*"],
              ["buy", "buying", "find", "get", "shop", "where", "store*", "sell", "selling"]],
     "not": ["video game*", "console*", "make my own", "design*"],
     "weight": 0.1,
     "answers": ["Check Facebook Marketplace and local buy-and-sell groups, thrift stores, your local game shop's "
                 "used shelf, the BoardGameGeek marketplace and eBay, and look for game swaps and flea markets at "
                 "conventions. Before you pay, count the pieces against the component list in the rulebook, which you "
                 "can usually find online."],
     "ask": ""},
    {"id": "ent.stage_history.thespis",
     "any": ["thespis", "thespian*", "first actor", "first ever actor", "first actors"],
     "not": ["first actor to", "first actor who", "first actor in", "first actor cast", "first actor as",
             "first actors to", "first actors in", "oscar*", "academy award*", "bond", "batman", "superman",
             "doctor who", "spider man"],
     "weight": 0.1,
     "answers": ["Thespis of Icaria is remembered as the first actor: around 534 BC in Athens he stepped out of the "
                 "chorus and spoke lines as a character, and he won the first tragedy contest at the City Dionysia "
                 "festival. That's why actors are still called thespians."],
     "ask": ""},
    {"id": "ent.stage_history.commedia",
     "any": ["commedia dell'arte", "commedia dell arte", "commedia"],
     "weight": 0.1,
     "answers": ["Commedia dell'arte was Italian improvised comedy from the 1500s to the 1700s: touring troupes played "
                 "stock characters in masks, like the trickster servant Harlequin, the miser Pantalone and the clever "
                 "maid Columbina, building love stories, schemes and slapstick from a plot outline. It shaped "
                 "pantomime, Punch and Judy and slapstick comedy."],
     "ask": ""},
]
