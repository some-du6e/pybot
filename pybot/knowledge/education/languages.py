"""Learning a foreign language (task #202): the fastest way and immersion, whether an app is enough,
learning from shows, finding an exchange partner, how many words you need, shyness about speaking,
understanding fast native speech, motivation and plateaus, new writing systems, and how long it
takes (US Foreign Service Institute hours for the language asked about). The easiest and hardest
languages and speaking practice are in knowledge/school/; apps by name are in technology/apps.py
and platform verdicts in platform_verdicts.py."""

import re

from .words import TEACHER

# A language, or a word that only comes up when learning one. Not "english": English homework is a
# school subject, and the entries that need English learners name them.
LANGS = ["language", "languages", "spanish", "french", "german", "italian", "japanese", "chinese", "mandarin",
         "cantonese", "korean", "portuguese", "arabic", "russian", "hindi", "dutch", "greek", "turkish",
         "vietnamese", "swedish", "norwegian", "danish", "polish", "hebrew", "thai", "tagalog", "latin",
         "ukrainian", "persian", "farsi", "swahili", "indonesian", "foreign language", "second language",
         "target language", "esl", "fluent", "fluency"]
_LEARN = ["learn", "learning", "learned", "learnt", "study", "studying", "pick up", "picking up", "become fluent",
          "get fluent", "improve", "improving", "practice", "practise", "practicing", "master", "speak"]

_SCRIPTS = (
    (re.compile(r"\b(?:hiragana|katakana|kana)\b"),
     "Hiragana and katakana have 46 basic characters each, and most learners know them in one to two weeks: learn "
     "five or so a day with picture mnemonics, write each one a few times, and drill them in a flashcard app like "
     "Anki. Start reading simple words straight away so they stick, then move on to kanji."),
    (re.compile(r"\b(?:kanji|japanese (?:characters|writing|script))\b"),
     "Learn hiragana and katakana first, then build kanji from their parts: the common radicals make new "
     "characters far easier to remember. Add five to ten a day in a spaced-repetition app like Anki or WaniKani, "
     "always inside real words rather than alone, and read graded readers to see them in context. About 2,000 "
     "everyday kanji (the joyo list) cover most of what you'll read."),
    (re.compile(r"\b(?:hanzi|pinyin|chinese (?:characters|writing|script)|mandarin characters)\b"),
     "Learn pinyin and the four tones first, then learn characters through their parts (radicals), which carry "
     "hints about meaning and sound. Add five to ten a day in a spaced-repetition app like Anki or Pleco, always "
     "in common words, and write them by hand to fix their shapes. About 2,500 characters cover roughly 98% of "
     "everyday text."),
    (re.compile(r"\b(?:hangul|korean (?:alphabet|letters|characters|writing|script))\b"),
     "Hangul is quick: 14 basic consonants and 10 vowels, combined into syllable blocks, and most people can read "
     "it within a few days. Learn the letters from a chart or an app in small groups, practice building and "
     "sounding out blocks, then read signs, menus and song lyrics to get faster."),
    (re.compile(r"\b(?:cyrillic|russian (?:alphabet|letters|script)|ukrainian (?:alphabet|letters))\b"),
     "The Russian alphabet has 33 letters, and most learners can read it within a week: a few look and sound "
     "like English letters, some look familiar but sound different (P is 'r' and H is 'n'), and the rest are "
     "new. Learn a handful a day, sound out simple words and names, and read short signs or song lyrics."),
    (re.compile(r"\b(?:arabic (?:alphabet|letters|script|writing))\b"),
     "Arabic has 28 letters written right to left, and most letters change shape a little depending on where "
     "they sit in a word. Learn them in families that share a shape and differ only by dots, practice writing "
     "each form, and read short texts with the vowel marks; most learners can sound out words in two to four "
     "weeks."),
)
_SCRIPT_WORDS = ["kanji", "hiragana", "katakana", "kana", "hanzi", "pinyin", "hangul", "cyrillic",
                 "japanese characters", "japanese writing", "japanese script", "chinese characters",
                 "chinese writing", "chinese script", "mandarin characters", "korean alphabet", "korean letters",
                 "korean characters", "korean writing", "korean script", "russian alphabet", "russian letters",
                 "russian script", "ukrainian alphabet", "ukrainian letters", "arabic alphabet", "arabic letters",
                 "arabic script", "arabic writing"]


# US Foreign Service Institute class hours for an English speaker to reach working fluency.
_FSI = (
    ("about 600 to 750 hours", ("spanish", "french", "italian", "portuguese", "dutch", "swedish", "norwegian",
                                "danish", "romanian", "afrikaans")),
    ("about 900 hours", ("german", "indonesian", "malay", "swahili")),
    ("about 1,100 hours", ("russian", "ukrainian", "polish", "czech", "greek", "hebrew", "hindi", "urdu",
                           "turkish", "thai", "vietnamese", "tagalog", "persian", "farsi", "finnish",
                           "hungarian")),
    ("about 2,200 hours", ("japanese", "korean", "chinese", "mandarin", "cantonese", "arabic")),
)
_YEARS = {"about 600 to 750 hours": "a year or two at an hour a day",
          "about 900 hours": "about two years at an hour a day",
          "about 1,100 hours": "two to three years at an hour a day",
          "about 2,200 hours": "four years or more at an hour a day, and often longer"}
_HOW_LONG_ANY = ("For an English speaker, a close language like Spanish, French or Italian takes about 600 to 750 "
                 "hours of study to reach good working fluency, a year or two at an hour a day, by the US Foreign "
                 "Service Institute's estimates. German takes about 900 hours, and Arabic, Mandarin, Japanese and "
                 "Korean about 2,200. Simple conversations come after a few months of daily practice.")
_HOW_LONG_ENGLISH = ("It depends mostly on how close your first language is to English: speakers of Spanish, French, "
                     "German or Dutch often reach a confident working level in one to two years of steady study, "
                     "while speakers of Chinese, Japanese, Korean or Arabic usually need two to four. Daily "
                     "listening and regular conversation speed it up far more than extra grammar drills.")


_HOURS = dict((lang, hours) for hours, langs in _FSI for lang in langs)


def _how_long(turn, ctx):
    # The language in the ask clause wins ("I speak Spanish. How long to learn Italian?"), then the
    # last one named in the message.
    for words in (turn.focus.split(), reversed(turn.words)):
        for w in words:
            if w == "english":
                return _HOW_LONG_ENGLISH
            if w in _HOURS:
                hours = _HOURS[w]
                return ("For an English speaker, %s takes %s of study to reach good working fluency by the US "
                        "Foreign Service Institute's estimates, roughly %s. Simple conversations come after a few "
                        "months of daily practice, and speaking with people every week speeds it up."
                        % (w.capitalize(), hours, _YEARS[hours]))
    return _HOW_LONG_ANY


_OTHER_SCRIPTS = (
    ("greek", "The Greek alphabet has 24 letters, and many will look familiar from maths and science, like alpha, "
              "beta and pi. Learn the ones that look like English but sound different first (P is 'r', H is a long "
              "'i'), sound out simple words and place names, and most learners read it comfortably within a week."),
    ("hebrew", "Hebrew has 22 letters, all consonants, written right to left, and five of them take a different "
               "shape at the end of a word. Learn a few letters a day with their sounds, read texts printed with "
               "the vowel dots (nikud) at first, and most learners can sound out words within two to three weeks."),
    ("hindi", "Hindi uses the Devanagari script: about 46 basic letters written left to right under a line, with "
              "vowels added as marks around the consonants. Learn the vowels and a few consonant groups at a time, "
              "practice joining them into syllables, and most learners read slowly within a month."),
    ("thai", "Thai has 44 consonants, grouped into three classes that help set each syllable's tone, and vowels "
             "written above, below or around them, with no spaces between words. Learn the classes and the most "
             "common letters first, then practice reading short words and signs every day."),
)
# A language name alone ("the Russian alphabet") points at its script.
_BY_LANG = (("japanese", 1), ("chinese", 2), ("mandarin", 2), ("korean", 3), ("russian", 4), ("ukrainian", 4),
            ("arabic", 5))


def _script(turn, ctx):
    for rx, text in _SCRIPTS:
        if rx.search(turn.text):
            return text
    for lang, text in _OTHER_SCRIPTS:
        if lang in turn.wordset:
            return text
    for lang, i in _BY_LANG:
        if lang in turn.wordset:
            return _SCRIPTS[i][1]
    return _SCRIPTS[1][1]


ENTRIES = [
    {"id": "school.language.how_long_to_learn",
     "any": ["how long does it take to learn", "how long to learn", "how long will it take to learn",
             "how long will it take me to learn", "how long would it take to learn", "how long it takes to learn",
             "how long does it usually take to learn", "how long should it take to learn", "how many years to learn",
             "how many months to learn", "how many hours to learn", "how many hours does it take",
             "how long does it take to become fluent", "how long will it take to become fluent",
             "how long will it take me to become fluent", "how long would it take to become fluent",
             "how long it takes to become fluent", "how long to become fluent", "how long to get fluent",
             "how long does it take to get fluent", "how long will it take to get fluent", "how long until i am fluent",
             "how long until i can speak", "how long before i am fluent", "how long before i can speak",
             "how long before i can have a conversation", "how long to be fluent", "how long to be conversational",
             "how long does it take to be fluent", "how long to reach fluency", "how quickly can i learn",
             "how fast can i learn", "how quickly can you learn", "how fast can you learn", "how long will it take",
             "how long until i can", "how long before i can", "how long until i will be", "how long until i am",
             "how long before i will be", "how long would it take"],
     "also": [LANGS + ["english"]],
     "not": ["guitar", "piano", "violin", "code", "coding", "programming", "python", "drive", "swim",
             "sign language", "my baby", "toddler", "talk", "walk", "read", "typing", "type"],
     "answers": [_how_long],
     "ask": ""},
    {"id": "education.languages.fastest_way",
     "any": ["fastest way", "quickest way", "fastest", "quickest", "quickly", "quick", "fast", "faster",
             "as soon as possible", "in a short time", "short amount of time", "in a few months", "in three months",
             "in six months", "in 3 months", "in 6 months", "in a year", "immersion", "immerse myself",
             "immersing myself", "crash course", "intensive"],
     "also": [LANGS, ["learn", "learning", "pick up", "become fluent", "get fluent", "speak", "improve"]],
     "not": ["how long", "how fast can", "how quickly can", "how many", "programming", "coding", "code",
             "python", "sign language", "my baby", "toddler", "talk so fast", "talk too fast", "speak so fast",
             "speak too fast", "speak fast", "talk fast", "type faster", "read faster", "fast food", "vocabulary",
             "vocab", "grammar", "conjugat*", "verbs", "alphabet", "kanji", "characters"],
     "answers": ["Immersion is the fastest route, so get as much of the language into your day as you can: learn "
                 "the 1,000 most common words with a spaced-repetition app like Anki, follow a short course for "
                 "the grammar, and listen to podcasts and shows in the language every day. Most of all, speak "
                 "early, with two or three sessions a week with a tutor on italki or an exchange partner. An hour "
                 "or two a day beats a long weekend session."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.app_enough",
     "any": ["duolingo enough", "app enough", "apps enough", "fluent with duolingo", "fluent from duolingo",
             "fluent using duolingo", "fluent on duolingo", "fluent with an app", "fluent from an app",
             "fluent using an app", "fluent with just", "fluent just using", "fluent just from", "duolingo make me",
             "duolingo make you", "duolingo get me", "duolingo get you", "just duolingo", "only duolingo",
             "just using duolingo", "only using duolingo", "duolingo alone", "duolingo on its own",
             "duolingo by itself", "just an app", "only an app", "just using an app", "only using an app",
             "app alone", "app on its own", "app by itself", "babbel enough", "rosetta stone enough",
             "make me fluent", "make you fluent", "get me fluent", "get you fluent", "make me conversational"],
     "also": [LANGS + ["duolingo", "babbel", "rosetta stone", "learn", "learning"]],
     "answers": ["Not on its own: an app like Duolingo is great for a daily habit, basic vocabulary and simple "
                 "grammar, but it gives you little real listening and almost no conversation, so it won't make you "
                 "fluent by itself. Keep it as your warm-up and add podcasts or shows in the language, easy "
                 "reading, and regular speaking with a tutor or language exchange partner."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.from_shows",
     "any": ["by watching", "from watching", "just watching", "only watching", "watching tv", "watching shows",
             "watching movies", "watching films", "watching netflix", "watching anime", "watching cartoons",
             "watching youtube", "watching videos", "from tv", "from movies", "from shows", "from netflix",
             "from anime", "through tv", "through movies", "through shows", "with subtitles", "subtitles",
             "tv shows", "tv", "movies", "netflix", "anime", "cartoons", "dramas", "k dramas", "telenovelas"],
     "also": [LANGS, ["learn", "learning", "pick up", "become fluent", "get fluent", "help", "helps", "improve",
                      "work", "does it work", "really work", "enough", "useful", "good way", "effective"]],
     "not": ["recommend*", "suggest*", "what are some", "what are good", "which shows", "what shows",
             "which movies", "what movies", "best shows", "best movies", "watch list", "what should i watch",
             "what to watch", "shows to watch", "movies to watch", "good shows", "good movies", "any shows",
             "any movies", "sign language", "my baby", "toddler", "programming", "coding"],
     "answers": ["It helps a lot, especially for listening, but it works best alongside some study: choose shows "
                 "you enjoy or have seen before, turn on subtitles in the language you're learning rather than "
                 "English, pause to repeat lines out loud, and rewatch episodes. On their own, shows build "
                 "understanding but not speaking, so add some conversation practice to become fluent."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.exchange_partner",
     "any": ["language exchange", "language exchanges", "language partner", "language partners",
             "conversation partner", "conversation partners", "exchange partner", "exchange partners",
             "practice partner", "practice partners", "tandem partner", "someone to practice with",
             "someone to practice", "people to practice with", "people to practice", "native speaker to practice",
             "native speakers to practice", "practice with native speakers", "practice with a native speaker",
             "talk to native speakers", "chat with native speakers", "speak with native speakers",
             "meet native speakers", "find native speakers", "pen pal", "pen pals", "penpal", "penpals"],
     "also": [LANGS + ["english", "native", "speaking skills"]],
     "not": ["what is a language exchange", "what is language exchange"],
     "answers": ["Tandem and HelloTalk are the most popular free apps: native speakers who are learning your "
                 "language swap texts, voice notes and calls with you. ConversationExchange.com is good for finding "
                 "partners nearby, and Meetup groups, libraries and universities often run language cafes. Split "
                 "each session half in each language and keep a regular time so it sticks."],
     "ask": "Which language are you practicing?"},
    {"id": "education.languages.words_needed",
     "any": ["how many words do i need", "how many words should i", "how many words do you need",
             "how many words to", "how many words does it take", "how many words for", "how many words is",
             "how many words should you", "how many words do i have to", "how many words would i",
             "how many words does a", "words do i need to know", "words should i learn", "words should i know",
             "words to be fluent", "words to become fluent", "words to have a conversation",
             "words to hold a conversation", "words to speak", "words to get by", "vocabulary to be fluent",
             "vocabulary do i need", "how big a vocabulary", "how big of a vocabulary"],
     "also": [LANGS + ["english", "conversation", "conversational", "speak", "get by", "basic", "native",
                       "native speaker", "native speakers"]],
     "not": ["essay", "essays", "words long", "word count", "in the english language", "are there in",
             "does english have", "words in english"],
     "answers": ["About 1,000 of the most common words cover roughly 80% of everyday speech, which is enough for "
                 "simple conversations, and 2,000 to 3,000 lets you follow most everyday talk and speak "
                 "comfortably. Native speakers know 20,000 or more, but you don't need anything like that to start "
                 "talking. Learn words from a frequency list, in short phrases, with a spaced-repetition app like "
                 "Anki."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.shy_speaking",
     "any": ["too shy", "shy to speak", "shy about speaking", "nervous to speak", "nervous about speaking",
             "nervous speaking", "afraid to speak", "scared to speak", "embarrassed to speak",
             "afraid of speaking", "scared of speaking", "fear of speaking", "afraid of making mistakes",
             "scared of making mistakes", "worried about making mistakes", "afraid of sounding",
             "scared of sounding", "worried about sounding", "embarrassed", "anxious about speaking",
             "anxious when i speak", "nervous when i speak", "freeze up", "freeze when", "self conscious",
             "intimidated", "afraid to talk", "scared to talk", "nervous to talk", "shy", "nervous", "anxious",
             "scared", "afraid", "panic", "panic*"],
     "also": [LANGS, ["speak", "speaking", "talk", "talking", "practice", "practise", "conversation",
                      "conversations", "say", "native speakers", "accent", "out loud", "mistakes"]],
     "not": ["public speaking", "presentation*", "my baby", "toddler", "sign language", "my son", "my daughter",
             "my child", "my kid"],
     "answers": ["Start where it feels safe: talk to yourself in the language, send voice messages on an exchange "
                 "app like HelloTalk, or book a patient tutor on italki, since tutors are used to beginners and "
                 "mistakes. Then move to short real chats, like ordering food or asking directions. Native speakers "
                 "are almost always glad you're trying, so aim to be understood, not perfect: mistakes are how you "
                 "learn."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.listening",
     "any": ["understand native speakers", "understanding native speakers", "native speakers talk",
             "native speakers speak", "people talk too fast", "people talk so fast", "talk too fast",
             "talk so fast", "speak too fast", "speak so fast", "talk really fast", "speak really fast",
             "listening skills", "listening comprehension", "understand spoken", "understanding spoken",
             "understand when people speak", "understand people when they speak", "understand what people say",
             "understand what they are saying", "understand conversations", "improve my listening",
             "better at listening"],
     "also": [LANGS],
     "not": ["my baby", "toddler", "my husband", "my wife", "my boyfriend", "my girlfriend", "my partner",
             "my boss", "my teacher"],
     "answers": ["Listening improves with lots of input that's just a little hard: use podcasts or YouTube "
                 "channels for learners at your level, many with slower speech and transcripts. Play the same "
                 "short clip several times, first without and then with the transcript, and repeat lines out loud. "
                 "Shows with subtitles in the language help too, and native speed starts to feel normal after a "
                 "few weeks of daily listening."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.motivation",
     "any": ["motivated", "motivation", "lose interest", "losing interest", "lost interest", "give up",
             "giving up", "plateau", "plateaued", "not improving", "not making progress", "no progress",
             "stopped improving", "stuck at", "feel stuck", "feeling stuck", "keep going", "keep it up",
             "stick with it", "stick to it", "getting boring", "gets boring", "so boring", "bored of",
             "bored with", "discouraged", "frustrated"],
     "also": [LANGS, _LEARN],
     "not": ["my son", "my daughter", "my child", "my kid", "my students", "my class", "programming", "coding",
             "sign language"],
     "answers": ["Tie the language to something you enjoy, like a show, music, games or a trip you're planning, so "
                 "practice feels like fun rather than homework. Keep a small daily habit you can't fail, even ten "
                 "minutes, and every few weeks do something real with it, like ordering food or chatting with a "
                 "tutor, to see how far you've come. A plateau usually means it's time for more listening and "
                 "speaking."],
     "ask": "Which language are you learning?"},
    {"id": "education.languages.alphabet",
     "any": ["alphabet", "alphabets", "script", "scripts", "characters", "writing system", "letters",
             "the writing", "symbols"],
     "also": [["japanese", "chinese", "mandarin", "korean", "russian", "ukrainian", "arabic", "greek", "hebrew",
               "hindi", "thai"],
              _LEARN + ["memoriz*", "memoris*", "remember", "read", "reading", "write", "writing", "tips", "how",
                        "best way", "hard", "difficult", "scary", "intimidating", "struggling", "trouble", "start"]],
     "not": ["how many letters", "how many characters", "keyboard", "type in", "typing", "font", "fonts",
             "tattoo"],
     "answers": [_script],
     "ask": ""},
    {"id": "education.languages.vocabulary",
     "any": ["vocabulary", "vocab", "new words", "words", "verbs", "nouns", "phrases", "flashcards"],
     "also": [[l for l in LANGS if l not in ("language", "languages", "fluent", "fluency")] + ["language learning",
               "learning a language", "new language", "foreign words", "duolingo"],
              ["learn", "learning", "memoriz*", "memoris*", "remember", "remembering", "forget", "forgetting",
               "study", "studying", "retain", "stick", "build", "expand", "improve", "fast", "faster", "quickly",
               "best way", "tips", "how"]],
     "not": TEACHER + ["how many words", "spell*", "my son", "my daughter", "my child", "my kid", "toddler",
                       "baby", "programming", "coding", "essay", "sat", "gre", "vocabulary test", "vocab test",
                       "vocabulary quiz", "vocab quiz", "teacher", "teachers", "tutor"],
     "answers": ["Start with the most common words from a frequency list, learned in short phrases rather than "
                 "alone, and review them for 10 to 15 minutes a day in a spaced-repetition app like Anki or "
                 "Memrise. Say each one out loud, use new words in a sentence about your own life, and label things "
                 "around your home. Words you meet again in shows, songs and reading are the ones that stick."],
     "weight": 0.05,
     "ask": "Which language are you learning?"},
    {"id": "education.languages.grammar",
     "any": ["grammar", "conjugat*", "verb tenses", "tenses", "verb forms", "genders", "gender of nouns",
             "noun genders", "cases", "subjunctive", "articles"],
     "also": [[l for l in LANGS if l not in ("language", "languages", "fluent", "fluency")] + ["language learning",
               "learning a language", "new language", "duolingo"],
              ["learn", "learning", "memoriz*", "memoris*", "remember", "understand", "understanding", "study",
               "studying", "master", "practice", "struggling", "trouble", "hard", "confusing", "confused",
               "best way", "tips", "how"]],
     "not": TEACHER + ["teacher", "teachers", "tutor", "check my grammar", "check grammar", "grammar checker",
                       "grammarly", "my son", "my daughter", "my child", "my kid", "programming", "coding", "essay",
                       "court cases", "phone cases", "pillow cases", "suitcases", "brief cases", "in some cases",
                       "in most cases", "test cases"],
     "answers": ["Learn grammar in small pieces as you need it: one tense or pattern at a time from a course or "
                 "textbook, then use it straight away in a few sentences about your own life. Drill the most common "
                 "verbs, like to be, to have and to go, in all their forms with flashcards, and notice the pattern "
                 "when you read or listen. Getting it wrong while speaking is part of how it sticks."],
     "weight": 0.05,
     "ask": "Which language are you learning?"},
    {"id": "education.languages.writing_system",
     "any": _SCRIPT_WORDS,
     "also": [_LEARN + ["memoriz*", "memoris*", "remember", "remembering", "read", "reading", "write", "writing",
                        "tips", "how", "best way", "hard", "difficult", "struggling", "trouble", "start"]],
     "answers": [_script],
     "ask": ""},
]
