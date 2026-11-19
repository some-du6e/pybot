"""Picks among film festivals, streaming services, instruments, games, art supplies,
languages, learning apps and fabrics."""

_FEST = ["festival", "festivals", "film", "films"]
_STREAM = ["streaming service", "streaming services", "services", "subscription", "subscriptions", "platforms"]
_INSTR = ["instrument", "instruments"]
_GAME = ["game", "games", "board game", "board games"]
_PAINT = ["paint", "paints", "painting", "paintings", "canvas", "brush", "brushes", "art"]
_LANG = ["language", "languages"]
_LEARN = ["course", "courses", "class", "classes", "learn", "learning", "platform", "platforms", "website",
          "websites", "app", "apps"]
_FABRIC = ["fabric", "fabrics", "material", "materials", "cotton", "clothes", "clothing", "wear"]

PICKS = [
    {"id": "ent.festival.cannes",
     "domain": ["film festival", "film festivals", "movie festival", "movie festivals"],
     "items": ["cannes"], "with": _FEST,
     "traits": ["biggest", "popular", "prestigious", "best", "glamorous"],
     "answers": ["Cannes is the biggest and most prestigious: every May it brings tens of thousands of film "
                 "professionals and press to the French Riviera, and its Palme d'Or is the top prize in world "
                 "cinema. Berlin and Toronto draw the largest public audiences."]},
    {"id": "ent.festival.venice",
     "domain": ["film festival", "film festivals", "movie festival", "movie festivals"],
     "items": ["venice"], "with": _FEST,
     "traits": ["oldest"],
     "answers": ["Venice is the oldest film festival in the world, first held in 1932, and it still runs every year "
                 "on the Lido from late August into September, awarding the Golden Lion."]},
    {"id": "ent.festival.sundance",
     "domain": ["film festival", "film festivals", "movie festival", "movie festivals"],
     "items": ["sundance"], "with": _FEST,
     "traits": ["independent", "indie", "documentary", "documentaries"],
     "answers": ["Sundance, held every January, is the biggest festival for independent film in the US, and indie "
                 "hits from Little Miss Sunshine to CODA premiered there."]},

    {"id": "ent.stream.netflix",
     "domain": ["streaming service", "streaming services", "streaming platform", "streaming platforms"],
     "items": ["netflix"], "with": _STREAM,
     "traits": ["biggest", "popular"],
     "answers": ["Netflix is the biggest, with more than 300 million paying households around the world and the "
                 "widest mix of original series, films and international shows. Disney+ is the one to pick for "
                 "families."]},
    {"id": "ent.stream.disney",
     "domain": ["streaming service", "streaming services", "streaming platform", "streaming platforms"],
     "items": ["disney plus", "disney+", "disney"], "with": _STREAM,
     "traits": ["kid", "child", "family", "animation", "marvel"],
     "answers": ["Disney+ is the best pick for kids and families: Disney and Pixar animation, Marvel, Star Wars and "
                 "National Geographic in one place, with a kids profile that hides anything not "
                 "age-appropriate."]},

    {"id": "music.instr.ukulele",
     "domain": ["instrument", "instruments"],
     "items": ["ukulele", "ukuleles", "uke"], "with": _INSTR,
     "traits": ["easiest", "cheapest", "lightest", "portable"],
     "answers": ["The ukulele is the easiest to start with: four nylon strings that are gentle on your fingertips, "
                 "small chord shapes, and you can strum simple songs within a week or two. It's also one of the "
                 "cheapest, with decent beginner ukuleles around $50."]},
    {"id": "music.instr.piano",
     "domain": ["instrument", "instruments"],
     "items": ["piano"], "with": _INSTR,
     "traits": ["kid", "child", "easiest", "versatile", "theory"],
     "answers": ["The piano is a great first instrument, especially for kids: the notes are laid out in a line, so "
                 "it's easy to see how music works, and you can play a tune from the very first lesson."]},
    {"id": "music.instr.violin",
     "domain": ["instrument", "instruments"],
     "items": ["violin", "violins"], "with": _INSTR,
     "traits": ["hardest"],
     "answers": ["The violin is usually considered the hardest: there are no frets, so you have to find each note "
                 "by ear, and getting a clean tone with the bow takes months of practice."]},
    {"id": "music.instr.guitar",
     "domain": ["instrument", "instruments"],
     "items": ["guitar", "guitars"], "with": _INSTR,
     "traits": ["popular", "versatile"],
     "answers": ["The guitar is the most popular instrument to learn: it's used in almost every style from folk to "
                 "rock, and there are countless free lessons and songs to start with."]},

    {"id": "games.board.ticket_to_ride",
     "domain": ["board game", "board games"],
     "items": ["ticket to ride"], "with": _GAME,
     "traits": ["easiest", "family", "kid", "child"],
     "answers": ["Ticket to Ride is the easiest to learn: you collect colored train cards and claim routes across a "
                 "map, so new players get it in about ten minutes, and it works for ages 8 and up."]},
    {"id": "games.board.monopoly",
     "domain": ["board game", "board games"],
     "items": ["monopoly"], "with": _GAME,
     "traits": ["popular"],
     "answers": ["Monopoly is the best-selling board game of all time, with more than 275 million copies sold since "
                 "1935, though Catan is the most popular modern strategy game."]},

    {"id": "hobby.paint.acrylic",
     "domain": ["art supplies", "learn to paint", "learning to paint", "start painting", "paint as a hobby",
                "painting as a hobby"],
     "items": ["acrylic", "acrylics"], "with": _PAINT,
     "traits": ["easiest", "fastest", "cheapest"],
     "answers": ["Acrylics are the easiest to start with: they dry fast, clean up with water, and you can paint "
                 "over mistakes, so they're very forgiving for beginners."]},
    {"id": "hobby.paint.watercolor",
     "domain": ["art supplies", "learn to paint", "learning to paint", "start painting", "paint as a hobby",
                "painting as a hobby"],
     "items": ["watercolor", "watercolors", "watercolour", "watercolours"],
     "with": _PAINT,
     "traits": ["hardest"],
     "answers": ["Watercolor is usually the hardest to control: it's transparent and keeps moving on wet paper, so "
                 "you can't easily cover mistakes and have to plan your light areas ahead."]},

    {"id": "lang.spanish",
     "domain": ["language to learn", "languages to learn", "learn a language", "learn a new language",
                "learning a language", "learning a new language", "foreign language", "foreign languages"],
     "items": ["spanish"], "with": _LANG,
     "traits": ["easiest", "useful"],
     "answers": ["Spanish is one of the easiest for English speakers: it's spelled the way it sounds, shares "
                 "thousands of words with English, and has about 500 million native speakers to practice with."]},
    {"id": "lang.mandarin",
     "domain": ["language to learn", "languages to learn", "learn a language", "learn a new language",
                "learning a language", "learning a new language", "foreign language", "foreign languages"],
     "items": ["mandarin", "chinese"], "with": _LANG,
     "traits": ["hardest"],
     "answers": ["Mandarin is one of the hardest for English speakers: it's tonal, so a syllable's meaning changes "
                 "with its pitch, and reading takes a few thousand characters. The US Foreign Service Institute "
                 "puts it at about 88 weeks of full-time study, alongside Japanese, Korean and Arabic."]},
    {"id": "lang.english",
     "domain": ["language to learn", "languages to learn", "learn a language", "learn a new language",
                "learning a language", "learning a new language", "foreign language", "foreign languages"],
     "items": ["english"], "with": _LANG,
     "traits": ["popular", "spoken", "speaker"],
     "answers": ["English is the most spoken language overall, with about 1.5 billion speakers counting "
                 "second-language learners, while Mandarin Chinese has the most native speakers, about 940 "
                 "million."]},
    {"id": "learn.app.duolingo",
     "domain": ["language app", "language apps", "language learning app", "language learning apps"],
     "items": ["duolingo"], "with": _LANG + ["app", "apps"],
     "traits": ["popular", "easiest", "free", "cheapest", "fun"],
     "answers": ["Duolingo is the most popular, with well over 100 million monthly users, and its free, game-like "
                 "daily lessons make it the easiest habit to keep; add a conversation app like italki once you "
                 "want to start speaking."]},
    {"id": "learn.site.khan",
     "domain": ["online course", "online courses", "learning website", "learning websites",
                "learning platform", "learning platforms"],
     "items": ["khan academy"], "with": _LEARN,
     "traits": ["free", "cheapest", "kid", "child", "student", "math"],
     "answers": ["Khan Academy is the best free pick, especially for kids and students: it covers math, science "
                 "and more from early grades through college, with no ads or fees."]},
    {"id": "learn.site.coursera",
     "domain": ["online course", "online courses", "learning website", "learning websites",
                "learning platform", "learning platforms"],
     "items": ["coursera"], "with": _LEARN,
     "traits": ["certificate", "degree", "career", "job", "resume", "university"],
     "answers": ["Coursera is the one for certificates and career skills: its courses come from universities and "
                 "companies like Google and IBM, and many can be audited for free."]},

    {"id": "fashion.fabric.linen",
     "domain": ["fabric", "fabrics"],
     "items": ["linen"], "with": _FABRIC,
     "traits": ["summer", "hot", "heat", "coolest", "cool", "breathable", "humid"],
     "answers": ["Linen is the coolest for summer: its loose weave lets air through, it wicks sweat and dries fast. "
                 "Cotton is a close second and wrinkles less."]},
    {"id": "fashion.fabric.wool",
     "domain": ["fabric", "fabrics"],
     "items": ["merino", "wool"], "with": _FABRIC,
     "traits": ["warmest", "winter", "cold", "hiking", "warm"],
     "answers": ["Merino wool is the warmest for its weight, stays warm even when damp and resists odors, so it's "
                 "ideal for winter layers and hiking socks."]},
]
