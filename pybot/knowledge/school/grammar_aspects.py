"""Grammar asks beyond "what is a noun" (task #134): how to tell whether a word is a verb, noun,
adjective or adverb, nouns versus verbs, words that are more than one part of speech, how many parts
of speech there are, helping and linking verbs, gerunds, participles, infinitives and why grammar
matters. Plain definitions ("What is a verb?") stay with the glossary; these entries need an
identify/test cue or name a term the glossary lacks. Foreign-language grammar asks are excluded."""

_TELL = ["how do you know", "how can you tell", "how do i know", "how can i tell", "how do you tell", "how to tell",
         "how to know", "how to identify", "how do i identify", "how do you identify", "how can i identify",
         "how to find", "how do i find", "how do you find", "how can i find", "how to spot", "how do i spot",
         "how do you spot", "identify", "recognize", "trick", "easy way to tell", "way to tell",
         "tell if", "tell whether", "know if", "know whether", "figure out", "work out", "pick out",
         "find the", "spot the"]
_FOREIGN = ["spanish", "french", "german", "italian", "japanese", "chinese", "korean", "latin", "portuguese",
            "russian", "arabic", "dutch"]
_BOTH = ["noun or a verb", "noun or verb", "verb or a noun", "verb or noun", "noun and a verb", "noun and verb",
         "verb and a noun", "verb and noun", "nouns and verbs", "nouns or verbs", "verbs and nouns"]

ENTRIES = [
    {"id": "school.language.identify_verb",
     "any": ["verb", "verbs", "action word", "action words"],
     "also": [_TELL],
     "not": _FOREIGN + _BOTH + ["adjective", "adjectives", "adverb", "adverbs", "helping verb*", "linking verb*",
                                "auxiliary", "irregular", "past tense", "conjugat*", "subject"],
     "answers": ["A verb tells what someone or something does or is, so ask 'what's happening here?'. Quick "
                 "tests: it changes with time (walk, walked, will walk), it fits after 'I' or 'they' ('they "
                 "jump'), and you can put 'to' in front of its basic form ('to jump'). Words like is, seem and "
                 "have count too, even though they aren't actions."],
     "ask": ""},
    {"id": "school.language.identify_noun",
     "any": ["noun", "nouns", "naming word", "naming words"],
     "also": [_TELL],
     "not": _FOREIGN + _BOTH + ["pronoun", "pronouns", "proper noun*", "collective noun*", "abstract noun*",
                                "adjective", "adjectives", "countable", "uncountable", "plural"],
     "answers": ["A noun names a person, place, thing or idea, so look for the 'who' or 'what' in the sentence. "
                 "Try putting 'the' or 'a' in front of the word (the table, a dream) or making it plural (tables, "
                 "dreams): if that sounds right, it's a noun. Ideas and feelings count too, like happiness, "
                 "freedom and Tuesday."],
     "ask": ""},
    {"id": "school.language.identify_adjective",
     "any": ["adjective", "adjectives", "describing word", "describing words"],
     "also": [_TELL],
     "not": _FOREIGN + ["adverb", "adverbs", "noun", "nouns", "comparative", "superlative", "order of adjectives"],
     "answers": ["An adjective describes a noun, so it answers 'what kind?', 'which one?' or 'how many?': the red "
                 "car, that house, three cats. Test it by putting 'very' in front (very tall) or using it after "
                 "'is' ('the car is red'). Many adjectives end in -ful, -ous, -able or -y, like helpful, famous, "
                 "washable and sunny."],
     "ask": ""},
    {"id": "school.language.identify_adverb",
     "any": ["adverb", "adverbs"],
     "also": [_TELL],
     "not": _FOREIGN + ["adjective", "adjectives"],
     "answers": ["An adverb describes a verb, an adjective or another adverb, so it answers 'how?', 'when?', "
                 "'where?' or 'how much?': she ran quickly, we left early, it's very cold. Lots of adverbs end in "
                 "-ly, but not all (fast, soon, often, well), and some -ly words are adjectives, like friendly and "
                 "lovely, so check what the word describes."],
     "ask": ""},
    {"id": "school.language.noun_or_verb",
     "any": _BOTH,
     "also": [_TELL + ["difference", "differ", "explain", "teach", "mix up", "mixes up", "mixing up", "confuse",
                       "confuses", "confused", "confusing"]],
     "not": _FOREIGN,
     "answers": ["Look at the job the word does in that sentence. If you can put 'the' or 'a' in front of it, it's "
                 "working as a noun ('a walk in the park'); if it shows an action and changes with time, it's a "
                 "verb ('we walk to school', 'we walked'). Plenty of words do both, like run, light, play and "
                 "watch, so the same word can be a noun in one sentence and a verb in the next."],
     "ask": ""},
    {"id": "school.language.multiple_parts_of_speech",
     "any": ["more than one part of speech", "different parts of speech", "two parts of speech",
             "multiple parts of speech", "two different parts of speech", "both a noun and a verb",
             "change its part of speech", "change part of speech", "change parts of speech",
             "switch parts of speech"],
     "also": [["can a word", "can words", "can the same word", "same word", "a word be", "word be", "be both",
               "be more than one", "change", "changes", "switch", "switches", "depend", "depends", "why do some",
               "why are some"]],
     "not": _FOREIGN,
     "answers": ["Yes, lots of English words switch jobs depending on how they're used. 'Run' is a verb in 'I run "
                 "every morning' and a noun in 'I went for a run', and 'light' can be a noun (turn on the light), "
                 "a verb (light the candle) or an adjective (a light bag). To tell which one it is, look at what "
                 "the word is doing in that particular sentence."],
     "ask": ""},
    {"id": "school.language.how_many_parts_of_speech",
     "any": ["parts of speech", "part of speech"],
     "also": [["how many", "number of", "list all", "all the", "all of the", "name all", "name the"]],
     "not": _FOREIGN,
     "answers": ["English grammar usually counts eight parts of speech: nouns, pronouns, verbs, adjectives, "
                 "adverbs, prepositions, conjunctions and interjections. Many newer grammar books add determiners "
                 "(the, a, this, some) as a ninth, since words like 'the' don't really behave like adjectives."],
     "ask": ""},
    {"id": "school.language.helping_verbs",
     "any": ["helping verb", "helping verbs", "auxiliary verb", "auxiliary verbs", "modal verb", "modal verbs"],
     "not": _FOREIGN,
     "answers": ["Helping verbs, also called auxiliary verbs, team up with a main verb to show time, possibility or "
                 "emphasis: in 'she is running' and 'I have finished', is and have are the helpers. The common ones "
                 "are forms of be (am, is, are, was, were), have (has, had) and do (does, did), plus the modals "
                 "can, could, will, would, shall, should, may, might and must."],
     "ask": ""},
    {"id": "school.language.linking_verbs",
     "any": ["linking verb", "linking verbs", "copula", "state of being verb*", "being verb", "being verbs"],
     "not": _FOREIGN,
     "answers": ["A linking verb joins the subject to a word that describes or renames it, instead of showing an "
                 "action: in 'She is a teacher' and 'The soup smells good', is and smells link the subject to "
                 "teacher and good. Forms of be are the main ones, plus seem, become, appear, look, feel, sound, "
                 "taste, smell and grow when they mean something like 'is'."],
     "ask": ""},
    {"id": "school.language.gerund",
     "any": ["gerund", "gerunds"],
     "not": _FOREIGN,
     "answers": ["A gerund is a verb with -ing that works as a noun: in 'Swimming is fun' and 'I love reading', "
                 "swimming and reading name activities instead of describing something happening right now. A "
                 "quick test is to swap in 'it': 'It is fun' still makes sense, so swimming there is a gerund, "
                 "while in 'she is swimming' the same word is a verb."],
     "ask": ""},
    {"id": "school.language.participle",
     "any": ["participle", "participles", "past participle", "present participle", "past participles",
             "present participles"],
     "not": _FOREIGN,
     "answers": ["A participle is a verb form that works with helping verbs or as a describing word. The present "
                 "participle ends in -ing (she is running, a running tap), and the past participle usually ends in "
                 "-ed or -en (I have walked, a broken cup). Irregular verbs have their own, like gone, swum, eaten "
                 "and written."],
     "ask": ""},
    {"id": "school.language.infinitive",
     "any": ["infinitive", "infinitives", "split infinitive", "split infinitives"],
     "not": _FOREIGN,
     "answers": ["An infinitive is the basic form of a verb, usually with 'to' in front: to run, to eat, to be. It "
                 "can act like a noun ('To travel is my dream'), an adjective ('a book to read') or an adverb ('She "
                 "came to help'). Putting a word in the middle, like 'to boldly go', is called splitting it, and "
                 "modern style guides say that's fine."],
     "ask": ""},
    {"id": "school.language.why_grammar_matters",
     "any": ["grammar"],
     "also": [["why do we need", "why does grammar matter", "why is grammar important", "important", "importance",
               "matter", "matters", "point of", "purpose of", "need to learn", "bother", "why learn", "why study",
               "why do we learn", "why do we study", "why do schools", "why do teachers", "what is grammar for"]],
     "not": _FOREIGN + ["check", "checker", "checkers", "app", "apps", "grammarly"],
     "answers": ["Grammar is the shared set of rules that lets a listener rebuild exactly what you meant: 'the dog "
                 "bit the man' and 'the man bit the dog' use the same words, and only the order tells you who's in "
                 "trouble. Good grammar makes writing quicker to read and harder to misunderstand, and in emails, "
                 "applications and essays it signals care, which is why teachers and employers notice it."],
     "ask": ""},
]
