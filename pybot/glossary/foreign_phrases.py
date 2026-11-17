"""Glossary: foreign words and phrases English speakers meet ("what does bonjour mean", "what does
gracias mean in English", "what is the meaning of carpe diem"). The normalizer drops accented
letters ("deja vu" typed with accents becomes "d j vu"), so give the accented spelling as an aka
next to the plain one. Format in docs/glossary.md."""

TERMS = [
    # ---- French ----
    {"term": "bonjour",
     "def": "Bonjour is French for \"hello\" or \"good day\", the everyday greeting in France until evening, when "
            "people switch to bonsoir (\"good evening\")."},
    {"term": "merci", "aka": ["merci beaucoup"],
     "def": "Merci is French for \"thank you\"; merci beaucoup means \"thank you very much\". The usual reply is de "
            "rien, \"you're welcome\"."},
    {"term": "au revoir",
     "def": "Au revoir is French for \"goodbye\", literally \"until we see each other again\". Friends often just "
            "say salut or à bientôt (\"see you soon\")."},
    {"term": "s'il vous plait", "aka": ["s'il vous plaît", "sil vous plait", "s il vous plait", "s'il te plait"],
     "def": "S'il vous plaît is French for \"please\", literally \"if it pleases you\". With friends and family "
            "people say s'il te plaît."},
    {"term": "c'est la vie", "aka": ["cest la vie", "c est la vie"],
     "def": "C'est la vie is French for \"that's life\", said with a shrug when something disappointing happens "
            "that you just have to accept."},
    {"term": "bon appetit", "aka": ["bon appétit"],
     "def": "Bon appétit is French for \"enjoy your meal\", literally \"good appetite\", said just before people "
            "start eating."},
    {"term": "bon voyage",
     "def": "Bon voyage is French for \"have a good trip\", said to someone who's about to travel."},
    {"term": "deja vu", "aka": ["déjà vu"],
     "def": "Déjà vu, French for \"already seen\", is the strange feeling that you've lived through a moment "
            "before. It's common and harmless; scientists think it's a brief glitch in how the brain checks "
            "memories."},
    {"term": "faux pas", "aka": ["a faux pas"], "no_plural": True,
     "def": "A faux pas, French for \"false step\", is an embarrassing social mistake, like wearing white to "
            "someone else's wedding or forgetting a host's name."},
    {"term": "voila", "aka": ["voilà", "wala"],
     "def": "Voilà is French for \"there it is\", said when you show off something finished or a surprise, as in "
            "\"Add the cheese, bake for ten minutes, and voilà!\""},
    {"term": "rendezvous", "aka": ["rendez vous"], "no_plural": True,
     "def": "A rendezvous, from the French for \"present yourselves\", is a planned meeting at a set time and "
            "place, often a secret or romantic one."},
    {"term": "cul de sac", "aka": ["cul-de-sac"], "no_plural": True,
     "def": "A cul-de-sac is a dead-end street with a round turning area at the end. The name is French for "
            "\"bottom of the bag\"."},
    # ---- Spanish ----
    {"term": "hola",
     "def": "Hola is Spanish for \"hello\", used any time of day. You'll also hear buenos días (\"good morning\") "
            "and buenas noches (\"good evening\" or \"good night\")."},
    {"term": "gracias", "aka": ["muchas gracias"],
     "def": "Gracias is Spanish for \"thank you\"; muchas gracias means \"thank you very much\". The reply is de "
            "nada, \"you're welcome\"."},
    {"term": "de nada",
     "def": "De nada is Spanish for \"you're welcome\", literally \"it's nothing\", the usual reply to gracias."},
    {"term": "adios", "aka": ["adiós"],
     "def": "Adiós is Spanish for \"goodbye\". For a casual \"see you later\", people often say hasta luego."},
    {"term": "por favor",
     "def": "Por favor is Spanish for \"please\", as in \"Un café, por favor\" (\"A coffee, please\")."},
    {"term": "hasta la vista", "aka": ["hasta la vista baby"],
     "def": "Hasta la vista is Spanish for \"see you later\", literally \"until the sight\". The Terminator movies "
            "made \"Hasta la vista, baby\" famous."},
    {"term": "amigo", "aka": ["amiga"],
     "def": "Amigo is Spanish for \"friend\" (amiga for a female friend), and English speakers use it as a "
            "friendly word for a pal."},
    {"term": "manana", "aka": ["mañana"],
     "def": "Mañana is Spanish for \"tomorrow\"; la mañana means \"the morning\". In English, \"mañana\" can "
            "jokingly mean \"some time later\"."},
    # ---- Italian and German ----
    {"term": "ciao",
     "def": "Ciao is Italian for both \"hi\" and \"bye\", a casual greeting among friends. In shops or with "
            "strangers, Italians say buongiorno instead."},
    {"term": "grazie", "aka": ["grazie mille"],
     "def": "Grazie is Italian for \"thank you\"; grazie mille means \"a thousand thanks\". The reply is prego, "
            "\"you're welcome\"."},
    {"term": "danke", "aka": ["danke schon", "danke schön", "danke schoen"],
     "def": "Danke is German for \"thank you\", and danke schön means \"thank you very much\". The reply is bitte, "
            "\"you're welcome\"."},
    {"term": "auf wiedersehen",
     "def": "Auf Wiedersehen is German for \"goodbye\", literally \"until we see again\". Casually, Germans just "
            "say tschüss."},
    {"term": "gesundheit",
     "def": "Gesundheit is German for \"health\", and English speakers say it after someone sneezes, like \"bless "
            "you\"."},
    # ---- Japanese, Hindi, Hebrew, Arabic, Swahili ----
    {"term": "konnichiwa",
     "def": "Konnichiwa is Japanese for \"hello\" or \"good afternoon\", used during the day. Ohayō means \"good "
            "morning\" and konbanwa \"good evening\"."},
    {"term": "arigato", "aka": ["arigatou", "arigato gozaimasu", "arigatou gozaimasu"],
     "def": "Arigatō is Japanese for \"thank you\"; arigatō gozaimasu is the more polite version for shop staff, "
            "teachers and strangers."},
    {"term": "sayonara",
     "def": "Sayōnara is Japanese for \"goodbye\", but it sounds final, like you won't meet for a long time. For "
            "everyday partings, people say ja ne (\"see you\") or mata ne."},
    {"term": "namaste",
     "def": "Namaste is a respectful Hindi greeting, said with palms pressed together and a slight bow. It means "
            "\"I bow to you\" and works as both hello and goodbye; in yoga it often closes a class."},
    {"term": "shalom",
     "def": "Shalom is Hebrew for \"peace\", and Israelis use it to say both hello and goodbye."},
    {"term": "salaam", "aka": ["salam", "assalamu alaikum", "as salaam alaikum", "salaam alaikum", "salam alaikum"],
     "def": "Salaam, or as-salaam alaikum, is the Arabic greeting \"peace be upon you\", used across the Muslim "
            "world. The reply is wa alaikum as-salaam, \"and upon you be peace\"."},
    {"term": "hakuna matata",
     "def": "Hakuna matata is Swahili for \"no worries\", a common phrase in East Africa that The Lion King made "
            "famous worldwide."},
    # ---- Latin ----
    {"term": "carpe diem",
     "def": "Carpe diem is Latin for \"seize the day\", from the Roman poet Horace: make the most of today instead "
            "of waiting for tomorrow."},
    {"term": "per se",
     "def": "Per se is Latin for \"by itself\" or \"in itself\", as in \"Money isn't bad per se, it depends on "
            "how you use it.\""},
    {"term": "vice versa",
     "def": "Vice versa is Latin for \"the other way around\", as in \"Cats chase dogs and vice versa.\""},
    {"term": "status quo",
     "def": "The status quo, Latin for \"the state in which\", is the way things are right now, as in \"Many "
            "people resist change and prefer the status quo.\""},
    {"term": "ad hoc",
     "def": "Ad hoc is Latin for \"for this\": something made up for one specific purpose rather than planned, like "
            "an ad hoc committee formed to plan a single event."},
    {"term": "bona fide",
     "def": "Bona fide is Latin for \"in good faith\" and means real or genuine, as in \"a bona fide expert\"."},
    {"term": "quid pro quo",
     "def": "Quid pro quo is Latin for \"something for something\": a favor or thing given in exchange for "
            "another, as in \"I'll help you move if you help me paint, quid pro quo.\""},
]
