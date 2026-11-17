"""Grade-school language facts a definition can't give: how many languages there are, the
letters of the alphabet, where English came from, when to use commas, semicolons and
apostrophes, and how to practice speaking a new language.

Parts of speech, similes, sign language and grammar terms are glossary terms
(pybot/glossary/language.py), vowel/consonant and dialect/language are compare pairs, the
most-spoken language is a record (task #92) and questions about one given word (plurals,
synonyms, spelling) belong to task #134."""

_OTHER_ALPHABETS = ["greek", "russian", "cyrillic", "arabic", "hebrew", "japanese", "chinese", "korean",
                    "hindi", "spanish", "french", "german", "italian", "hawaiian", "phonetic", "nato"]

_PUNCT_NAMES = ["comma", "commas", "semicolon*", "semi colon*", "apostrophe*", "colon", "colons", "quotation*",
                "exclamation*", "question mark*", "full stop*", "hyphen*", "dash", "dashes", "parenthes*",
                "bracket*"]

ENTRIES = [
    {"id": "school.language.how_many_languages",
     "any": ["how many languages", "number of languages", "how many different languages"],
     "also": [["world", "earth", "planet", "globally", "there", "exist", "spoken today", "humans", "people speak"]],
     "not": ["programming", "coding", "code", "you speak", "can you speak", "should i", "should my",
             "learn at once", "india", "official", "fluent", "bilingual", "my kid", "my child", "europe", "africa",
             "country", "countries"],
     "answers": ["There are about 7,000 languages spoken in the world today. Asia and Africa have the most, and "
                 "Papua New Guinea alone has more than 800. Many are tiny, though: about 40% are endangered, and "
                 "just 23 languages are the mother tongue of over half the world's people."]},
    {"id": "school.language.alphabet_letters",
     "any": ["how many letters", "number of letters", "letters in the alphabet", "letters are in the alphabet",
             "letters does the alphabet", "letters in the english alphabet", "letters of the alphabet",
             "letters are there in the alphabet", "letters does the english alphabet"],
     "also": [["alphabet", "abc", "abcs", "a to z"]],
     "not": _OTHER_ALPHABETS + ["word", "words", "name", "password", "spell", "teach", "teaching", "toddler",
                                "song", "preschool"],
     "answers": ["The English alphabet has 26 letters, from A to Z. Five of them, a, e, i, o and u, are vowels, "
                 "and the other 21 are consonants, though y can work as a vowel too, as in \"gym\" and \"happy\"."]},
    {"id": "school.language.english_origin",
     "any": ["english language come from", "english language came from", "origin of english", "origins of english",
             "origin of the english language", "origins of the english language", "english originate",
             "english language originate", "history of the english language", "english come from",
             "english came from", "english language start", "english language begin", "english language develop",
             "english language developed", "english develop", "roots of english", "english language evolve",
             "english evolve", "english language get started", "beginning of the english language"],
     "not": ["muffin*", "breakfast", "bulldog*", "tea", "the word", "this word", "that word", "saying", "phrase",
             "expression", "horse*", "garden*", "football", "soccer", "literature", "course", "settlers in america"],
     "answers": ["English began with the Angles, Saxons and Jutes, Germanic tribes who settled in Britain in the "
                 "400s and 500s; their Old English is hard for us to read now. Viking settlers added Norse words "
                 "like \"sky\" and \"egg\", the Norman conquest of 1066 brought in thousands of French words, and "
                 "Latin and Greek later gave it many science and school words."]},
    {"id": "school.language.comma",
     "any": ["comma", "commas"],
     "not": ["oxford", "serial", "splice", "semicolon*", "semi colon*", "apostrophe*", "excel", "csv", "number*",
             "decimal*", "thousand*", "spreadsheet"],
     "answers": ["Use a comma to separate items in a list (eggs, milk and bread), before \"and,\" \"but\" or "
                 "\"so\" when they join two complete sentences, and after an opening phrase, as in \"After school, "
                 "we went home.\" Commas also go around extra information, as in \"My sister, who is ten, loves "
                 "art,\" and in dates like July 4, 1776."]},
    {"id": "school.language.semicolon",
     "any": ["semicolon", "semicolons", "semi colon", "semi colons"],
     "not": ["javascript", "code", "coding", "python", "programming", "sql", "css", "java", "tattoo"],
     "answers": ["Use a semicolon to join two complete sentences that are closely related, without \"and\" or "
                 "\"but\": \"It was raining; we stayed inside.\" It also separates items in a list when the items "
                 "already have commas, like \"Paris, France; Rome, Italy; and Cairo, Egypt.\" If one side can't "
                 "stand alone as a sentence, use a comma instead."]},
    {"id": "school.language.apostrophe",
     "any": ["apostrophe", "apostrophes"],
     "not": ["code", "excel", "keyboard", "type", "typing", "iphone", "android"],
     "answers": ["An apostrophe does two jobs: it shows that something belongs to someone (the dog's bone, the "
                 "girls' bedroom) and it marks missing letters in a contraction (do not becomes don't, it is "
                 "becomes it's). Don't use one to make a plural: one apple, two apples."]},
    {"id": "school.language.punctuation_marks",
     "any": ["punctuation", "punctuation marks"],
     "not": _PUNCT_NAMES + ["period", "periods", "text*", "texting", "message*", "email*", "code", "coding"],
     "answers": ["The main punctuation marks are the period (.), question mark (?) and exclamation point (!), "
                 "which end sentences; the comma (,) for pauses and lists; the apostrophe (') for contractions and "
                 "ownership; quotation marks around someone's exact words; and the colon (:) and semicolon (;) for "
                 "linking ideas. Each one tells the reader how to read the sentence."]},
    {"id": "school.language.practice_speaking",
     "any": ["practice speaking", "practise speaking", "speaking practice", "practice talking",
             "improve my speaking", "get better at speaking", "become fluent", "get fluent", "speak fluently",
             "speak it better", "conversation practice", "practice conversation*", "practice my spanish",
             "practice my french", "practice my english", "practice my german", "practice my japanese",
             "practice my italian", "speaking skills"],
     "also": [["language", "languages", "spanish", "french", "german", "italian", "japanese", "chinese",
               "mandarin", "korean", "portuguese", "arabic", "russian", "english", "hindi", "dutch", "greek",
               "turkish", "vietnamese", "swedish"]],
     "not": ["public speaking", "presentation*", "speech", "stutter*", "toddler", "baby", "speech therapy",
             "how long", "how many years", "how many months", "sign language", "my kid", "my child"],
     "answers": ["Start speaking early, mistakes and all: find a conversation partner on an exchange app like "
                 "Tandem or HelloTalk, or book short sessions with a tutor on italki. Between chats, repeat short "
                 "audio clips out loud right after the speaker (shadowing), talk yourself through everyday tasks "
                 "in the language, and record yourself to hear what to fix."]},

    {"id": "school.language.vocabulary",
     "any": ["improve my vocabulary", "improve vocabulary", "build my vocabulary", "expand my vocabulary",
             "better vocabulary", "bigger vocabulary", "learn new words", "increase my vocabulary",
             "grow my vocabulary", "broaden my vocabulary", "improve your vocabulary", "build vocabulary",
             "build a vocabulary", "learn more words", "vocabulary skills"],
     "not": ["toddler", "baby", "speech delay"],
     "answers": ["Read a lot, and widely: novels, news and nonfiction all bring words you rarely hear in conversation. "
                 "When a word is new, guess its meaning from context, check it in a dictionary, and use it in a "
                 "sentence of your own within a day or two. A small notebook or flashcard app reviewed for a few "
                 "minutes daily makes new words stick."]},
    {"id": "school.language.how_long_to_learn",
     "any": ["how long does it take to learn", "how long to learn", "how long will it take to learn",
             "how many years to learn", "how long does it take to become fluent", "how long to become fluent",
             "how long would it take to learn", "how long does it take to get fluent", "how long until i am fluent"],
     "also": [["language", "languages", "spanish", "french", "german", "italian", "japanese", "chinese", "mandarin", "korean", "portuguese", "arabic", "russian", "english", "hindi", "dutch", "greek", "turkish", "fluent"]],
     "not": ["guitar", "piano", "code", "coding", "programming", "python", "drive", "swim", "sign language"],
     "answers": ["For an English speaker, a close language like Spanish, French or Italian takes about 600 to 750 hours "
                 "of study to reach good working fluency, a year or two at an hour a day, by the US Foreign Service "
                 "Institute's estimates. German takes about 900 hours, and Arabic, Mandarin, Japanese and Korean about "
                 "2,200. Simple conversations come after a few months of daily practice."]},
    {"id": "school.language.easiest_to_learn",
     "any": ["easiest language", "easiest languages", "language is the easiest", "languages are the easiest",
             "language is easiest", "easiest foreign language", "easy language to learn", "easier languages",
             "language easiest", "simplest language", "languages are easiest"],
     "also": [["english speakers", "english speaker", "learn", "learning", "for me", "speak", "foreign"]],
     "not": ["programming", "coding", "code", "computer", "python", "java", "javascript", "software"],
     "answers": ["For English speakers the easiest languages are usually Spanish, Italian, Portuguese, French, Dutch, "
                 "Norwegian and Swedish: they share lots of words with English and use the same alphabet. The US "
                 "Foreign Service Institute puts them at about 600 to 750 class hours, against 2,200 for Mandarin, "
                 "Japanese, Korean and Arabic. Spanish is a popular first pick because it's so widely spoken."]},
    {"id": "school.language.english_spelling",
     "any": ["english spelling", "spelling in english", "english so hard to spell", "spelling so hard",
             "spelling is so hard", "spelling so difficult", "spelling is hard", "spelled the way they sound",
             "spelled like they sound", "spelt the way they sound", "english words spelled", "silent letters"],
     "also": [["why", "how come", "reason"]],
     "answers": ["English spelling is hard because it mixes words from Old English, Norse, French, Latin and Greek, each "
                 "with its own spelling habits, and because pronunciation kept changing after early printers fixed the "
                 "spellings in the 1400s and 1500s. That's why \"though,\" \"through\" and \"tough\" all end in "
                 "-ough but sound different. Learning common patterns and word roots helps."]},
    {"id": "school.language.reading_better",
     "any": ["better at reading", "improve my reading", "read better", "reading skills", "become a better reader",
             "be a better reader", "improve reading", "reading comprehension", "understand what i read",
             "remember what i read", "better reader", "read more books", "reading more"],
     "not": ["kid", "child", "toddler", "my son", "my daughter", "glasses", "eyes", "dyslexi*", "music", "palm",
             "tarot", "body language", "map", "maps", "people", "minds", "sheet music", "room", "the room"],
     "answers": ["Read a little every day, starting with books you actually enjoy at a comfortable level, and slowly "
                 "try harder ones. To understand more, preview the headings first, pause after each section to sum it "
                 "up in your own words, and look up words that block the meaning. Reading along with an audiobook can "
                 "build fluency too."]},
]
