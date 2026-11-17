"""Records of people and culture: the oldest, tallest and fastest people, languages and words,
civilizations and empires, books, art, music, games, cars, pets and colors.

Format: pybot/knowledge/records/__init__.py. Left to other files: the hardest and easiest
languages to learn (school knowledge), the highest-grossing film, the longest-running show and
the most popular video and board games (entertainment), sports records (sports), the oldest
musical instrument (music), the most popular foods and drinks (food). Records that change every
year (the richest person, the oldest person alive, this year's top baby names) stay out."""

NOUNS = {
    "person": ("people", "human", "humans", "human being", "human beings", "individual", "living person"),
    "man": ("men", "male", "guy"),
    "woman": ("women", "female", "lady"),
    "runner": ("runners", "sprinter", "sprinters", "athlete", "athletes"),
    "olympian": ("olympians", "olympic athlete", "olympic athletes", "swimmer", "swimmers"),
    "team": ("teams", "national team", "national teams", "soccer team", "football team"),
    "movie": ("movies", "film", "films", "motion picture"),
    "language": ("languages", "spoken language", "language spoken", "language in the world"),
    "word": ("words", "english word", "english words", "word in english", "word in the english language",
             "word in the dictionary", "word in the english dictionary", "word in the english language"),
    "letter": ("letters", "letter in english", "letter in the alphabet", "letter of the alphabet",
               "letter in the english alphabet", "english letter"),
    "civilization": ("civilizations", "civilisation", "civilisations", "ancient civilization",
                     "ancient civilizations", "ancient civilisation", "human civilization"),
    "artifact": ("artifacts", "artefact", "artefacts", "tool", "tools", "stone tool", "stone tools",
                 "object made by humans", "man made object", "human made object", "human artifact",
                 "ancient artifact", "ancient artifacts", "archaeological find"),
    "university": ("universities", "college", "colleges"),
    "book": ("books", "story", "stories", "written story", "written work", "piece of writing",
             "piece of literature", "work of literature"),
    "novel": ("novels",),
    "empire": ("empires",),
    "religion": ("religions", "faith", "faiths"),
    "war": ("wars",),
    "instrument": ("instruments", "musical instrument", "musical instruments", "instrument to learn"),
    "painting": ("paintings", "artwork", "artworks", "work of art", "piece of art", "art piece", "art",
                 "cave painting", "cave paintings", "cave art", "rock art"),
    "painter": ("painters",),
    "composer": ("composers", "classical composer", "classical composers"),
    "alphabet": ("alphabets", "writing system", "writing systems", "script", "scripts"),
    "album": ("albums", "music album"),
    "song": ("songs", "single", "singles"),
    "artist": ("artists", "band", "bands", "musician", "musicians", "singer", "singers", "music act",
               "recording artist", "music artist", "music group"),
    "video game": ("video games", "game", "games", "computer game", "computer games"),
    "car": ("cars", "car model", "car models", "vehicle", "vehicles"),
    "pet": ("pets", "house pet", "household pet", "animal to keep as a pet", "family pet"),
    "color": ("colors", "colour", "colours", "favorite color", "favourite colour", "favorite colour",
              "favourite color"),
    "name": ("names", "first name", "first names", "given name", "surname", "last name"),
}

COUNTED = {
    "medals": ("medal", "olympic medals", "olympic medal", "gold medals", "olympic gold medals",
               "golds", "olympic golds"),
    "world cups": ("world cup", "world cup titles", "world cup wins", "world cup trophies",
                   "fifa world cups", "fifa world cup titles"),
    "oscars": ("oscar", "academy awards", "academy award"),
    "words": ("word", "vocabulary words"),
    "letters": ("letter", "letters in its alphabet", "letters in the alphabet"),
}

_CALMENT = ("The oldest person ever whose age was verified was Jeanne Calment of France, who lived to 122 "
            "years and 164 days, from 1875 to 1997. As a teenager in Arles she met the painter Vincent van "
            "Gogh.")
_WADLOW = ("The tallest person ever recorded was Robert Wadlow of Illinois, who reached 2.72 meters (8 feet "
           "11 inches) before he died in 1940 at age 22. The tallest man alive today, Sultan Kösen of "
           "Turkey, is about 2.51 meters (8 feet 3 inches).")
_BOLT = ("Usain Bolt of Jamaica is the fastest person ever recorded: he ran 100 meters in 9.58 seconds in "
         "Berlin in 2009, hitting a top speed of about 44.7 km/h (27.8 mph). He also holds the 200-meter "
         "record, 19.19 seconds.")
_ENGLISH = ("English is the most spoken language in the world, with about 1.5 billion speakers when you "
            "count people who learned it as a second language. Mandarin Chinese has the most native "
            "speakers, about 1 billion, followed by Spanish.")

RECORDS = [
    # ---- people ----
    {"id": "people.oldest", "dims": ("old",), "noun": ("person", "woman"), "past": True,
     "holder": ("jeanne calment", "calment"), "text": _CALMENT},
    {"id": "people.oldest_man", "dims": ("old",), "noun": "man", "past": True,
     "holder": ("jiroemon kimura", "kimura"),
     "text": "Jiroemon Kimura of Japan is the oldest man ever verified: he lived to 116 years and 54 days, "
             "from 1897 to 2013. The oldest person of all, Jeanne Calment of France, reached 122."},
    {"id": "people.tallest", "dims": ("tall", "big"), "noun": ("person", "man"), "past": True,
     "holder": ("robert wadlow", "wadlow"), "text": _WADLOW},
    {"id": "people.tallest_woman", "dims": ("tall",), "noun": "woman", "past": True,
     "holder": ("zeng jinlian",),
     "text": "The tallest woman ever recorded was Zeng Jinlian of China, who reached about 2.48 meters (8 "
             "feet 1.75 inches) before she died in 1982 at 17. The tallest woman alive, Rumeysa Gelgi of "
             "Turkey, is 2.15 meters (7 feet 0.7 inches)."},
    {"id": "people.shortest", "dims": ("short", "small"), "noun": ("person", "man"), "past": True,
     "holder": ("chandra bahadur dangi", "dangi"),
     "text": "The shortest adult ever verified was Chandra Bahadur Dangi of Nepal, just 54.6 cm (21.5 "
             "inches) tall, who died in 2015 at 75."},
    {"id": "people.shortest_woman", "dims": ("short", "small"), "noun": "woman",
     "holder": ("jyoti amge", "pauline musters"),
     "text": "Jyoti Amge of India, 62.8 cm (2 feet 0.7 inches), is the shortest woman alive; the shortest "
             "woman ever recorded was Pauline Musters of the Netherlands, about 61 cm (2 feet), who died "
             "in 1895."},
    {"id": "people.fastest", "dims": ("fast",), "noun": ("person", "man", "runner"),
     "holder": ("usain bolt", "bolt"), "text": _BOLT},
    {"id": "people.fastest_woman", "dims": ("fast",), "noun": "woman",
     "holder": ("florence griffith joyner", "flo jo", "griffith joyner"),
     "text": "Florence Griffith-Joyner of the US is the fastest woman ever timed: her world records of 10.49 "
             "seconds for 100 meters and 21.34 seconds for 200 meters, both set in 1988, still stand."},
    {"id": "people.most_medals", "dims": ("most medals",), "noun": ("person", "olympian", "runner", "man"),
     "holder": ("michael phelps", "phelps"),
     "text": "Michael Phelps, the American swimmer, has won the most Olympic medals of anyone: 28, including "
             "a record 23 golds, from 2004 to 2016. He won eight golds at the 2008 Beijing Games alone."},
    {"id": "people.country_most_medals", "dims": ("most medals",), "noun": ("country", "team"),
     "holder": ("united states", "usa", "america"),
     "text": "The United States has won the most Olympic medals of any country, more than 2,600 at the Summer "
             "Games alone, and it topped the medal table again at Paris 2024."},
    {"id": "people.most_world_cups", "dims": ("most world cups",), "noun": ("country", "team"),
     "holder": ("brazil",),
     "text": "Brazil has won the most FIFA World Cups, five: in 1958, 1962, 1970, 1994 and 2002. Germany and "
             "Italy have four each, and Argentina, the 2022 champion, has three."},
    {"id": "people.most_oscars", "dims": ("most oscars",), "noun": ("person", "man"),
     "holder": ("walt disney", "disney"),
     "text": "Walt Disney won the most Oscars of anyone, 22 competitive awards plus 4 honorary ones, mostly "
             "for his animated shorts and nature documentaries."},
    {"id": "people.film_most_oscars", "dims": ("most oscars",), "noun": "movie",
     "holder": ("ben hur", "titanic", "return of the king"),
     "text": "Three films share the record for the most Oscars, 11 each: Ben-Hur (1959), Titanic (1997) and "
             "The Lord of the Rings: The Return of the King (2003)."},

    # ---- language ----
    {"id": "lang.most_spoken", "dims": ("spoken", "popular", "common", "big"), "noun": "language",
     "holder": ("english", "mandarin"), "text": _ENGLISH},
    {"id": "lang.oldest", "dims": ("old", "first"), "noun": "language", "holder": ("sumerian", "egyptian"),
     "text": "The oldest written languages are Sumerian and ancient Egyptian, first written down about 5,000 "
             "years ago. Among languages still spoken, Chinese, Greek, Hebrew and Tamil have written "
             "records going back roughly 2,000 to 3,500 years."},
    {"id": "lang.longest_word", "dims": ("long", "big"), "noun": "word",
     "holder": ("pneumonoultramicroscopicsilicovolcanoconiosis",),
     "text": "The longest word in major English dictionaries is pneumonoultramicroscopicsilicovolcanoconiosis, "
             "45 letters, a lung disease caused by breathing in very fine volcanic dust. The longest "
             "everyday word is often said to be antidisestablishmentarianism, with 28 letters."},
    {"id": "lang.common_word", "dims": ("common", "popular"), "noun": "word", "holder": ("the",),
     "text": "'The' is the most common word in English, about one word in every 20 we write, followed by "
             "'be', 'to', 'of' and 'and'."},
    {"id": "lang.common_letter", "dims": ("common", "popular"), "noun": "letter", "holder": ("e",),
     "text": "E is the most common letter in English, making up about 12% of the letters in ordinary text, "
             "followed by T, A and O; Q, J, X and Z are the rarest."},

    {"id": "lang.shortest_word", "dims": ("short", "small"), "noun": "word", "holder": ("a", "i"),
     "text": "The shortest words in English are one letter long: 'a' and 'I' are the only common ones, and "
             "'O', as in 'O Canada', is a rarer third."},
    {"id": "lang.most_words", "dims": ("most words",), "noun": "language", "holder": ("english",),
     "text": "English is often said to have the most words: the Oxford English Dictionary lists about "
             "600,000, including old and rare ones, though counting words in any language is tricky."},
    {"id": "lang.longest_alphabet", "dims": ("most letters", "long", "big"), "noun": ("language", "alphabet"),
     "holder": ("khmer",),
     "text": "Khmer, the language of Cambodia, has the longest alphabet in the world, with 74 letters, while "
             "Rotokas, spoken on an island of Papua New Guinea, has one of the shortest, with just 12."},
    {"id": "lang.shortest_alphabet", "dims": ("short", "small"), "noun": "alphabet", "holder": ("rotokas",),
     "text": "Rotokas, spoken on Bougainville island in Papua New Guinea, has one of the shortest alphabets "
             "in the world, just 12 letters; Khmer has the longest, with 74."},
    {"id": "lang.common_alphabet", "dims": ("common", "popular", "spoken"), "noun": "alphabet",
     "holder": ("latin",),
     "text": "The Latin alphabet, the one English uses, is the most widely used writing system in the world, "
             "used by more than half of humanity for hundreds of languages, from Spanish to Vietnamese."},
    {"id": "lang.oldest_alphabet", "dims": ("old", "first"), "noun": "alphabet", "holder": ("phoenician", "proto sinaitic"),
     "text": "The oldest alphabets grew from the Proto-Sinaitic script, used in Egypt and Sinai about 3,800 "
             "years ago; its descendant, the Phoenician alphabet, spread around the Mediterranean and led to "
             "the Greek, Latin, Hebrew and Arabic scripts."},

    # ---- history ----
    {"id": "hist.oldest_civilization", "dims": ("old", "first"), "noun": "civilization",
     "holder": ("sumer", "sumerians", "mesopotamia"),
     "text": "Sumer, in Mesopotamia (today's southern Iraq), is usually called the oldest civilization: its "
             "first cities, like Uruk and Ur, grew about 6,000 years ago, and its people invented cuneiform "
             "writing around 3200 BC. Ancient Egypt and the Indus Valley followed soon after."},
    {"id": "hist.oldest_artifact", "dims": ("old", "first"), "noun": "artifact", "holder": ("lomekwi",),
     "text": "The oldest known stone tools were found at Lomekwi in Kenya and are about 3.3 million years "
             "old, older than our own genus, Homo, so they were probably made by an earlier human relative. "
             "The oldest known cave paintings, in Indonesia, are more than 45,000 years old."},
    {"id": "hist.oldest_university", "dims": ("old", "first"), "noun": "university", "where": ("", "earth", "africa"),
     "holder": ("al qarawiyyin", "qarawiyyin"),
     "text": "The University of al-Qarawiyyin in Fez, Morocco, founded in 859 by Fatima al-Fihri, is often "
             "called the oldest university still operating. The University of Bologna, founded in 1088, is "
             "the oldest in Europe, and Oxford is next."},
    {"id": "hist.oldest_university_europe", "dims": ("old", "first"), "noun": "university", "where": ("europe",),
     "holder": ("bologna",),
     "text": "The University of Bologna in Italy, founded in 1088, is the oldest university in Europe, and "
             "Oxford, where teaching began by 1096, is the oldest in the English-speaking world."},
    {"id": "hist.oldest_university_uk", "dims": ("old", "first"), "noun": "university", "where": ("uk", "england"),
     "holder": ("oxford",),
     "text": "Oxford is the oldest university in the UK and the English-speaking world, with teaching there "
             "by 1096; Cambridge was founded in 1209 by scholars who left Oxford."},
    {"id": "hist.oldest_university_us", "dims": ("old", "first"), "noun": "university", "where": ("us",),
     "holder": ("harvard",),
     "text": "Harvard, founded in 1636 in Cambridge, Massachusetts, is the oldest university in the United "
             "States, followed by the College of William & Mary in 1693."},
    {"id": "hist.oldest_book", "dims": ("old", "first"), "noun": "book", "holder": ("gilgamesh",),
     "text": "The Epic of Gilgamesh, written in ancient Mesopotamia about 4,000 years ago, is the oldest "
             "surviving great story. The oldest printed book with a date is the Diamond Sutra, printed in "
             "China in 868."},
    {"id": "hist.oldest_novel", "dims": ("old", "first"), "noun": "novel", "holder": ("tale of genji", "genji"),
     "text": "The Tale of Genji, written by Murasaki Shikibu, a lady of the Japanese court, in the early "
             "1000s, is often called the world's first novel. In English, Robinson Crusoe (1719) is often "
             "named the first."},
    {"id": "hist.biggest_empire", "dims": ("big", "strong"), "noun": "empire",
     "holder": ("british empire", "mongol empire"),
     "text": "The British Empire was the largest empire in history: around 1920 it ruled about a quarter of "
             "the world's land and a fifth of its people. The Mongol Empire of the 1200s was the largest "
             "connected land empire, stretching from Korea to Eastern Europe."},
    {"id": "hist.biggest_religion", "dims": ("big", "popular", "common"), "noun": "religion",
     "holder": ("christianity",),
     "text": "Christianity is the largest religion, with about 2.3 billion followers, followed by Islam with "
             "about 2 billion, the fastest growing; Hinduism is third, with about 1.2 billion."},
    {"id": "hist.oldest_religion", "dims": ("old", "first"), "noun": "religion", "holder": ("hinduism",),
     "text": "Hinduism is usually called the oldest religion still practiced, with roots in India going back "
             "about 4,000 years, though it has no single founder. Judaism and Zoroastrianism are also more "
             "than 3,000 years old."},
    {"id": "hist.deadliest_war", "dims": ("deadly", "big"), "noun": "war",
     "holder": ("world war ii", "world war 2", "second world war"),
     "text": "World War II was the deadliest war in history, killing an estimated 70 to 85 million people "
             "between 1939 and 1945, about 3% of everyone alive at the time."},

    # ---- arts, music and things people buy ----
    {"id": "arts.popular_instrument", "dims": ("popular", "common"), "noun": "instrument",
     "holder": ("piano", "guitar"),
     "text": "The piano and the guitar are the most popular instruments in the world, played by tens of "
             "millions of people, because both let you play melody and chords together. The ukulele and "
             "drums are favorites too."},
    {"id": "arts.biggest_instrument", "dims": ("big", "heavy", "loud"), "noun": "instrument",
     "holder": ("pipe organ", "organ"),
     "text": "The pipe organ is the biggest musical instrument: the largest, in Boardwalk Hall in Atlantic "
             "City, has more than 33,000 pipes, some over 19 meters (64 feet) long."},
    {"id": "arts.hardest_instrument", "dims": ("hard",), "noun": "instrument",
     "holder": ("violin", "french horn", "oboe"),
     "text": "The violin, the French horn and the oboe are often named the hardest instruments to learn: the "
             "violin has no frets to guide your fingers, and the horn and oboe need very precise breath and "
             "lip control."},
    {"id": "arts.famous_painting", "dims": ("famous", "popular"), "noun": "painting",
     "holder": ("mona lisa",),
     "text": "The Mona Lisa, painted by Leonardo da Vinci in the early 1500s, is the most famous painting in "
             "the world. It hangs behind bulletproof glass in the Louvre in Paris, and its fame soared "
             "after it was stolen in 1911."},
    {"id": "arts.oldest_painting", "dims": ("old", "first"), "noun": "painting", "holder": ("sulawesi",),
     "text": "The oldest known paintings are on cave walls in Sulawesi, Indonesia, showing animals and "
             "people and dated to more than 45,000 years ago. Europe's famous Chauvet and Lascaux caves are "
             "about 36,000 and 17,000 years old."},
    {"id": "arts.famous_painter", "dims": ("famous", "popular"), "noun": "painter",
     "holder": ("leonardo da vinci", "leonardo", "da vinci"),
     "text": "Leonardo da Vinci, who painted the Mona Lisa, is probably the most famous painter in history, "
             "along with Vincent van Gogh, known for The Starry Night, and Pablo Picasso."},
    {"id": "arts.famous_composer", "dims": ("famous", "popular"), "noun": "composer",
     "holder": ("mozart", "beethoven", "bach"),
     "text": "Mozart and Beethoven are usually named the most famous composers of all time, with Bach close "
             "behind: Beethoven's Fifth Symphony and Mozart's Eine kleine Nachtmusik are among the best-known "
             "pieces ever written."},
    {"id": "arts.expensive_painting", "dims": ("expensive",), "noun": "painting", "holder": ("salvator mundi",),
     "text": "Salvator Mundi, a painting of Christ attributed to Leonardo da Vinci, is the most expensive "
             "painting ever sold, bought for about $450 million at auction in 2017."},
    {"id": "music.bestselling_album", "dims": ("bestselling", "popular"), "noun": "album",
     "holder": ("thriller",),
     "text": "Michael Jackson's Thriller, released in 1982, is the best-selling album of all time, with an "
             "estimated 70 million copies sold worldwide; AC/DC's Back in Black and Pink Floyd's The Dark "
             "Side of the Moon come next."},
    {"id": "music.bestselling_song", "dims": ("bestselling",), "noun": "song", "holder": ("white christmas",),
     "text": "Bing Crosby's White Christmas, written by Irving Berlin, is the best-selling single of all "
             "time, with an estimated 50 million copies sold since 1942."},
    {"id": "music.bestselling_artist", "dims": ("bestselling",), "noun": "artist", "holder": ("beatles",),
     "text": "The Beatles are the best-selling music act of all time, with an estimated 600 million records "
             "sold, and Elvis Presley and Michael Jackson are the best-selling solo artists."},
    {"id": "ent.bestselling_game", "dims": ("bestselling",), "noun": "video game", "holder": ("minecraft",),
     "text": "Minecraft is the best-selling video game of all time, with more than 300 million copies sold "
             "since 2011, ahead of Grand Theft Auto V; Tetris has sold even more if you count all its "
             "versions and phone downloads."},
    {"id": "hist.bestselling_book", "dims": ("bestselling", "popular"), "noun": "book",
     "holder": ("bible",),
     "text": "The Bible is the best-selling book of all time, with an estimated 5 billion copies printed. "
             "Among novels, Don Quixote and A Tale of Two Cities are often named, and Harry Potter is the "
             "best-selling series, with over 600 million copies."},
    {"id": "hist.bestselling_novel", "dims": ("bestselling", "popular"), "noun": "novel",
     "holder": ("don quixote",),
     "text": "Don Quixote, by Miguel de Cervantes, is often named the best-selling novel, with estimates of "
             "500 million copies over four centuries, followed by A Tale of Two Cities; the best-selling "
             "series is Harry Potter, with over 600 million."},
    {"id": "trans.bestselling_car", "dims": ("bestselling", "popular"), "noun": "car",
     "holder": ("corolla", "toyota corolla"),
     "text": "The Toyota Corolla is the best-selling car of all time, with more than 50 million sold since "
             "1966, and the Ford F-Series pickup has been America's best-selling vehicle for more than 40 "
             "years."},
    {"id": "pets.popular_pet", "dims": ("popular", "common"), "noun": "pet", "holder": ("dog", "dogs"),
     "text": "Dogs are the most popular pet, living in about half of US homes, with cats a close second in "
             "more than a third; counted one by one, though, freshwater fish outnumber them both."},
    {"id": "colors.popular_color", "dims": ("popular", "common"), "noun": "color", "holder": ("blue",),
     "text": "Blue is the world's most popular favorite color: in surveys across many countries it comes out "
             "on top, picked by more people than any other color, well ahead of green, purple and red."},
    {"id": "people.common_name", "dims": ("common", "popular"), "noun": "name", "holder": ("muhammad",),
     "text": "Muhammad, in its many spellings, is thought to be the most common first name in the world, "
             "and the Chinese surnames Wang, Li and Zhang each belong to around 100 million people."},
]
