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
]
