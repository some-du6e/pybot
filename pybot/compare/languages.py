"""Language pairs: which to learn or take at school and how two languages differ ("Should I take
French or Spanish?", "Is Japanese harder than Korean?", "Mandarin vs Cantonese?"). Difficulty
figures are the US Foreign Service Institute's estimates for English speakers. British vs
American English is in school.py.

Language names are also nationality words, so every pair skips food, culture, sport and other
"French toast vs Spanish omelette" senses."""

_NOT = ["food", "foods", "cuisine", "cuisines", "cooking", "cook", "dish", "dishes", "recipe*", "meal*", "wine",
        "wines", "cheese*", "bread*", "omelet*", "omelette*", "rice", "fries", "toast", "press", "roast", "onion*",
        "sausage*", "ham", "olive*", "pastr*", "dessert*", "coffee", "beer", "horn", "horns", "bulldog*", "mastiff*",
        "shepherd*", "dog", "dogs", "breed*", "braid*", "manicure", "revolution", "civil war", "armada", "empire",
        "colon*", "guitar*", "fashion", "architecture", "door", "doors", "kiss", "football", "soccer", "league",
        "team", "teams", "players", "wrestling", "new year", "zodiac", "medicine", "tea", "garden*", "martial arts",
        "kung fu", "karate", "sword*"]

_ROMANCE = "Both are among the quickest languages for English speakers, about 24 to 30 weeks of full-time study."

PAIRS = [
    {"id": "lang.spanish_french",
     "sides": [["spanish"], ["french"]],
     "not": _NOT,
     "answer": "Spanish is spoken in Spain, Mexico and most of Central and South America, by about 500 million native "
               "speakers, while French is spoken in France, Canada, Belgium, Switzerland and much of West and "
               "Central Africa. Spanish is usually a bit easier for English speakers since it's spelled the way it "
               "sounds; French has silent letters and trickier vowels."},
    {"id": "lang.spanish_german",
     "sides": [["spanish"], ["german"]],
     "not": _NOT,
     "answer": "Spanish is quicker for English speakers: regular spelling, no noun cases and about 24 weeks of study by "
               "US diplomats' estimates, against about 36 for German, which has three genders and four cases. Spanish "
               "is more useful in the Americas; German pays off for work, study or engineering in Germany, "
               "Austria and Switzerland."},
    {"id": "lang.french_german",
     "sides": [["french"], ["german"]],
     "not": _NOT,
     "answer": "French is a Romance language spoken in France, Canada, Belgium, Switzerland and much of Africa, and it "
               "shares lots of vocabulary with English. German is spoken by about 95 million people in Germany, "
               "Austria and Switzerland, with a more phonetic spelling but harder grammar: three genders and four "
               "cases. French is usually quicker to learn, about 30 weeks against 36."},
    {"id": "lang.spanish_italian",
     "sides": [["spanish"], ["italian"]],
     "not": _NOT,
     "answer": "Spanish and Italian are close cousins with much of their vocabulary and grammar in common, and both are "
               "spelled almost exactly as they sound. " + _ROMANCE + " Spanish has about 500 million native speakers "
               "across Spain and Latin America; Italian has about 65 million, mostly in Italy, and suits art, food "
               "and travel lovers."},
    {"id": "lang.french_italian",
     "sides": [["french"], ["italian"]],
     "not": _NOT,
     "answer": "French and Italian share a lot of vocabulary, but Italian is easier to pronounce and spell, since nearly "
               "every letter is spoken, while French has many silent endings and nasal vowels. French reaches further, as "
               "an official language in about 29 countries across Europe, Canada and Africa; Italian is spoken by "
               "about 65 million people, mostly in Italy."},
    {"id": "lang.spanish_portuguese",
     "sides": [["spanish"], ["portuguese"]],
     "not": _NOT,
     "answer": "Spanish and Portuguese are very close on paper, sharing most of their vocabulary, so speakers of one can "
               "often read the other. The sounds differ more: Portuguese has nasal vowels like 'ão' and many more "
               "vowel sounds, so it's harder to understand by ear. Spanish covers most of Latin America and Spain; "
               "Portuguese is spoken by about 250 million people, mainly in Brazil and Portugal."},
    {"id": "lang.japanese_korean",
     "sides": [["japanese"], ["korean"]],
     "not": _NOT,
     "answer": "Their grammar is surprisingly similar: both put the verb last, use particles and have politeness levels. "
               "Korean's alphabet, Hangul, has just 24 letters you can learn in a day, while Japanese mixes two "
               "syllable scripts with over 2,000 kanji; Japanese pronunciation is easier, though. Both take English "
               "speakers about 88 weeks of full-time study, so pick the one whose shows, music or travel you love."},
    {"id": "lang.japanese_chinese",
     "sides": [["japanese"], ["mandarin", "chinese", "mandarin chinese"]],
     "not": _NOT,
     "answer": "Mandarin has simple grammar, with no verb conjugations or plurals, but four tones and thousands of "
               "characters. Japanese has no tones and easy pronunciation, but harder grammar, politeness levels and "
               "three scripts: hiragana, katakana and kanji borrowed from Chinese. Both are among the hardest for "
               "English speakers; Mandarin has over 900 million native speakers, Japanese about 125 million."},
    {"id": "lang.korean_chinese",
     "sides": [["korean"], ["mandarin", "chinese", "mandarin chinese"]],
     "not": _NOT,
     "answer": "Korean is easier to start reading, since Hangul has just 24 letters, and it has no tones, but its grammar "
               "puts the verb last and uses particles and politeness levels. Mandarin's grammar is simpler, with no "
               "conjugation, but it has four tones and thousands of characters. Mandarin has far more speakers, "
               "over 900 million natively, against about 80 million for Korean."},
    {"id": "lang.spanish_chinese",
     "sides": [["spanish"], ["mandarin", "chinese", "mandarin chinese"]],
     "not": _NOT,
     "answer": "Spanish is far quicker for English speakers, about 24 weeks of full-time study against 88 for Mandarin, "
               "which adds four tones and thousands of characters. Spanish is the more useful choice day to day in the "
               "Americas; Mandarin, with over 900 million native speakers, stands out more for business with China "
               "and takes real long-term commitment."},
    {"id": "lang.spanish_japanese",
     "sides": [["spanish"], ["japanese"]],
     "not": _NOT,
     "answer": "Spanish is much quicker for English speakers, about 24 weeks of full-time study against 88 for "
               "Japanese, which has three writing systems and a verb-last grammar with politeness levels. Spanish is "
               "more useful day to day in the Americas; Japanese is worth the extra effort if you love Japan, its "
               "anime, games or culture, or plan to work or live there."},
    {"id": "lang.german_dutch",
     "sides": [["german"], ["dutch", "flemish"]],
     "not": _NOT,
     "answer": "Dutch and German are close relatives, and Dutch often sounds like a mix of English and German. Dutch "
               "grammar is simpler, with no case endings and only two genders in practice, while German has three "
               "genders and four cases. German has about 95 million native speakers; Dutch about 25 million in the "
               "Netherlands, Belgium and Suriname."},
    {"id": "lang.mandarin_cantonese",
     "sides": [["mandarin", "mandarin chinese", "putonghua"], ["cantonese"]],
     "not": _NOT,
     "answer": "Mandarin and Cantonese are both Chinese, but spoken they're as different as Spanish and French. Mandarin "
               "is the official language of China and Taiwan, with over 900 million native speakers and four tones; "
               "Cantonese is spoken in Hong Kong, Macau and Guangdong, with six tones. They share most written "
               "characters, though Hong Kong uses traditional ones and mainland China simplified."},
    {"id": "lang.spanish_latin",
     "sides": [["spanish"], ["latin"]],
     "not": _NOT + ["latin america*", "latin american", "latino", "latina", "latinx", "latin music", "latin dance*",
                    "pig latin"],
     "answer": "Spanish is a living language you can speak with about 500 million people, useful for travel, work and "
               "everyday conversation. Latin isn't spoken anymore, but it's the root of Spanish, French and Italian "
               "and of most English academic words, so it builds vocabulary and grammar skills that help in science, "
               "law and medicine. Choose Spanish for speaking, Latin for word roots and reading."},
    {"id": "lang.spanish_asl",
     "sides": [["spanish"], ["asl", "american sign language", "sign language"]],
     "not": _NOT,
     "answer": "Spanish is spoken by about 40 million people in the US alone and opens up travel across Latin America "
               "and Spain. American Sign Language is a full language with its own grammar, using handshapes, "
               "movement and facial expression, and it connects you with Deaf communities in the US and Canada. Many "
               "high schools and colleges accept ASL for the language requirement, but check yours first."},
    {"id": "lang.spain_latin_american_spanish",
     "sides": [["castilian", "castilian spanish", "spain spanish", "spanish from spain", "spanish in spain",
                "european spanish", "spanish of spain"],
               ["latin american spanish", "mexican spanish", "spanish in mexico", "spanish from mexico",
                "spanish in latin america", "spanish in south america", "south american spanish"]],
     "answer": "They're the same language and fully understandable to each other, like British and American English. "
               "Spain uses 'vosotros' for 'you all', where Latin America says 'ustedes', and many Spaniards say "
               "'z' and soft 'c' like English 'th'. Some everyday words differ too, like coche and carro for car, "
               "or ordenador and computadora for computer."},
    {"id": "lang.european_brazilian_portuguese",
     "sides": [["european portuguese", "portuguese from portugal", "portuguese in portugal", "portugal portuguese"],
               ["brazilian portuguese", "portuguese in brazil", "portuguese from brazil", "brazil portuguese"]],
     "answer": "They're one language with different accents and some vocabulary, like British and American English. "
               "Brazilian Portuguese sounds more open and melodic, while European Portuguese swallows unstressed "
               "vowels and sounds more clipped. Brazil uses 'você' for 'you' where Portugal often says 'tu', and with "
               "about 215 million speakers, Brazilian is the version most courses teach."},
]
