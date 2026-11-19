"""Language technology asks (task #134): how machine translation works and how far to trust it,
autocorrect (how it guesses, how to switch it off), next-word suggestions, spell and grammar checkers,
voice assistants and accents, how chatbots answer, whether computers understand language, everyday
uses of NLP, automatic captions and spam filters. The dev twins of "what is natural language
processing" ask how one of these tools works, so each entry needs the tool's name plus a how/why
aspect; setup and shopping asks ("best translation app", "turn off autocorrect" for the how-it-works
entry) are in `not` lists."""

_TRANSLATE = ["google translate", "translation app", "translation apps", "translator app", "translator apps",
              "translate app", "translate apps", "translation tool", "translation tools", "translation software",
              "machine translation", "deepl", "online translator", "online translators", "translation website",
              "translation websites", "automatic translation", "auto translate", "translation engine",
              "translation engines", "ai translation", "ai translator", "ai translators"]
_AUTOCORRECT = ["autocorrect", "auto correct", "autocorrects", "auto corrects", "autocorrected", "auto corrected",
                "autocorrecting", "auto correcting"]
_SWITCH_OFF = ["turn off", "turn it off", "switch off", "switch it off", "shut off", "disable", "deactivate",
               "get rid", "stop it", "stop autocorrect", "stop auto correct", "keeps changing", "keep changing",
               "kept changing", "keeps fixing", "keeps replacing", "changing my words", "changes my words",
               "settings"]
_HOW_WORKS = ["work", "works", "working", "know", "knows", "decide", "decides", "guess", "guesses", "figure out",
              "figures out", "pick", "picks", "choose", "chooses", "learn", "learns", "learned", "trained",
              "come up with", "comes up with", "able to"]

ENTRIES = [
    {"id": "school.language.machine_translation_how",
     "any": _TRANSLATE,
     "also": [["how", "what makes", "what lets"],
              _HOW_WORKS + ["translate between", "translate from", "translates", "translate so many",
                            "turn", "turns", "understand", "understands"]],
     "not": ["offline", "download", "install", "camera", "best", "recommend", "recommendation*", "become a",
             "job", "jobs", "career", "hire", "hiring", "certified", "learn a language", "learning a language",
             "learn spanish", "accurate", "accuracy", "reliable", "trust"],
     "answers": ["Google Translate runs on a neural network trained on billions of sentences that people had "
                 "already translated, like multilingual websites, books and UN and EU documents. It turns your "
                 "whole sentence into numbers that capture its meaning, then writes it in the other language one "
                 "word at a time, picking what fits best with everything before it. That's why common phrases "
                 "come out well while slang, idioms and rare languages trip it up."],
     "ask": ""},
    {"id": "school.language.machine_translation_accuracy",
     "any": _TRANSLATE,
     "also": [["accurate", "accuracy", "reliable", "reliability", "trust", "trustworthy", "rely on", "depend on",
               "how good", "good enough", "get things wrong", "gets things wrong", "get it wrong", "gets it wrong",
               "mistake", "mistakes", "errors", "mistranslat*", "funny translations", "weird translations",
               "bad translations", "wrong translations", "correct"]],
     "not": ["offline", "download", "install", "camera", "become a", "job", "jobs", "career"],
     "answers": ["It's good enough for the gist of a menu, a sign or an email, especially between big languages "
                 "like English, Spanish, French, German and Chinese, and DeepL often reads a little more naturally "
                 "for European languages. It still slips on idioms, sarcasm, polite versus casual tone and words "
                 "with several meanings, so keep your sentences short and plain, and have a fluent speaker check "
                 "anything important, like medical, legal or business text."],
     "ask": ""},
    {"id": "school.language.translate_offline",
     "any": ["google translate", "translate app", "translation app", "translation apps", "translator app",
             "translator apps"],
     "also": [["offline", "without internet", "without the internet", "without wifi", "without wi fi",
               "without data", "no internet", "no signal", "no wifi", "no wi fi", "no data", "on a plane",
               "airplane mode", "download a language", "download languages", "downloaded languages"]],
     "answers": ["Open the Google Translate app while you still have Wi-Fi, tap your profile picture and choose "
                 "Downloaded languages, then tap the download arrow next to each language you need. After that, "
                 "typed and camera translations work with no data at all. Each language takes a few dozen "
                 "megabytes, so grab them before you fly."],
     "ask": ""},
    {"id": "school.language.autocorrect_how",
     "any": _AUTOCORRECT,
     "also": [["how", "why", "what makes"], _HOW_WORKS + ["change", "changes", "swap", "swaps", "fix", "fixes"]],
     "not": _SWITCH_OFF,
     "answers": ["Autocorrect checks each word against its dictionary, and when one isn't there it looks for real "
                 "words a letter or two away, favoring keys that sit next to each other on the keyboard, words you "
                 "type often and words that fit the rest of the sentence. That's how 'teh' becomes 'the', and also "
                 "why it sometimes swaps a name or a bit of slang for a common word it knows better."],
     "ask": ""},
    {"id": "school.language.autocorrect_off",
     "any": _AUTOCORRECT,
     "also": [_SWITCH_OFF + ["stop", "annoying", "drives me crazy", "driving me crazy", "hate", "ruins", "ruining",
                             "wrong word", "wrong words"]],
     "answers": ["On an iPhone, go to Settings > General > Keyboard and switch off Auto-Correction. On Android "
                 "with Gboard, hold the comma key, tap the gear, open Text correction and turn off "
                 "Auto-correction. To keep it but stop one word being changed, add that word to your phone's "
                 "dictionary or text replacements, or tap your original spelling in the suggestion bar right "
                 "after it changes; it learns from that."],
     "ask": ""},
    {"id": "school.language.predictive_text_how",
     "any": ["predictive text", "predict the next word", "predicts the next word", "predicting the next word",
             "predict my next word", "predicts my next word", "next word", "word suggestions", "suggested words",
             "suggests words", "suggest words", "text prediction", "keyboard suggestions", "suggestion bar",
             "predict what i am going to type", "predict what i am typing", "predict what i want to type",
             "predicts what i", "predict what i", "going to type", "about to type", "want to type", "type next",
             "typing next", "autocomplete", "auto complete", "autocompletes",
             "quicktype", "smart compose"],
     "also": [["how", "why", "what makes"], _HOW_WORKS + ["predict", "predicts", "suggest", "suggests"]],
     "not": _SWITCH_OFF + ["stop", "address", "password", "passwords", "form", "forms"],
     "answers": ["Your keyboard keeps a statistical model of which words usually follow which, built from huge "
                 "amounts of text, so after 'see you' it ranks words like 'soon', 'later' and 'tomorrow' highest. "
                 "It weighs the last few words, the letters you've started and your own typing history, which is "
                 "why it picks up your friends' names and favorite phrases over time. Chatbots use the same "
                 "next-word idea on a far bigger scale."],
     "ask": ""},
    {"id": "school.language.spell_check_how",
     "any": ["spell check", "spell checks", "spell checker", "spell checkers", "spellcheck", "spellchecker",
             "spellcheckers", "spelling checker", "spelling checkers", "grammar check", "grammar checker",
             "grammar checkers", "grammar checking", "grammarly"],
     "also": [["how", "why", "what makes"],
              _HOW_WORKS + ["catch", "catches", "miss", "misses", "find", "finds", "tell", "tells", "spot",
                            "spots", "underline", "underlines", "flag", "flags", "notice", "notices"]],
     "not": ["turn on", "turn off", "switch on", "switch off", "enable", "disable", "settings", "add a word",
             "worth it", "worth paying", "free", "best", "recommend", "pay", "premium", "language setting*"],
     "answers": ["A spell checker looks up every word in a big word list and underlines anything it can't find, "
                 "then suggests the real words you'd get by changing, adding, dropping or swapping a letter or "
                 "two. Because it only checks that a word exists, 'their' for 'there' slips through; grammar "
                 "checkers like Grammarly read the whole sentence with patterns learned from lots of edited "
                 "writing, so they can catch those mix-ups too."],
     "ask": ""},
    {"id": "school.language.voice_assistant_accents",
     "any": ["voice assistant", "voice assistants", "siri", "alexa", "google assistant", "smart speaker",
             "smart speakers", "voice recognition", "speech recognition", "voice typing", "voice to text",
             "speech to text", "dictation", "voice control", "voice commands", "google home"],
     "also": [["accent", "accents", "mishear*", "misunderstand*", "does not understand", "do not understand",
               "can not understand", "cannot understand", "never understands", "gets it wrong", "get it wrong",
               "gets my words wrong", "gets words wrong", "get my words wrong", "get words wrong", "trouble understanding", "hard time understanding",
               "struggle", "struggles", "struggling", "wrong words", "always gets", "keeps getting"]],
     "not": ["set up", "setup", "connect", "connecting", "wifi", "wi fi", "pair", "pairing", "bluetooth", "reset",
             "spotify", "lights", "speaker volume", "kid", "kids", "child", "children", "toddler", "baby"],
     "answers": ["Voice assistants learned from recordings of people talking, and most of those recordings come "
                 "from a handful of standard accents, so strong regional accents, mixing languages, background "
                 "noise and fast speech all throw them off. Speak at a steady pace a little closer to the "
                 "microphone, cut background noise, and redo the voice setup (Siri's Hey Siri setup, Alexa's Voice "
                 "ID or Google's Voice Match) so it learns how you sound."],
     "ask": ""},
    {"id": "school.language.chatbots_how",
     "any": ["chatgpt", "chat gpt", "chatbot", "chatbots", "chat bot", "chat bots", "ai chatbot", "ai chatbots",
             "large language model", "large language models", "language model", "language models", "llm", "llms",
             "conversational ai", "ai assistant", "ai assistants"],
     "also": [["how", "what makes", "what lets", "why"],
              _HOW_WORKS + ["understand", "understands", "answer", "answers", "write", "writes", "think",
                            "thinks", "generate", "generates", "so smart", "talk like", "sound like"]],
     "not": ["use chatgpt", "use it for", "use it to", "using chatgpt for", "using it for", "help me write",
             "write my", "resume", "cover letter", "homework", "essay", "essays", "cheat*", "safe", "privacy",
             "job", "jobs", "replace", "best", "free", "pay", "subscription", "build a", "make a", "create a",
             "code a", "program a", "customer service", "talk to a human", "real person"],
     "answers": ["Chatbots like ChatGPT are large language models: programs trained on a huge amount of text to "
                 "guess the next word, over and over, which teaches them grammar, facts and how conversations "
                 "tend to go. Your message is split into small chunks called tokens, the model works out how each "
                 "chunk relates to the others, and then it writes its reply one token at a time. It predicts "
                 "rather than knows, so it can sound sure and still be wrong."],
     "ask": ""},
    {"id": "school.language.computers_understand",
     "any": ["understand language", "understand human language", "understand languages", "understand sarcasm",
             "understand jokes", "understand humor", "understand humour", "understand irony", "understand context",
             "understand meaning", "understand what we say", "understand what people say", "understand what i say",
             "understand words", "understand like humans", "understand like people", "understand like we do",
             "understand the way people do", "understand the way humans do", "understand the way we do",
             "get sarcasm", "get jokes", "detect sarcasm", "language so hard", "language hard",
             "language difficult", "language so difficult", "language so tricky", "process language",
             "process human language"],
     "also": [["computer", "computers", "machine", "machines", "ai", "a i", "artificial intelligence", "chatbot*",
               "chat bot*", "chatgpt", "software", "robot", "robots", "alexa", "siri", "voice assistant*",
               "algorithm*", "program", "programs"]],
     "not": ["learn english", "learning english", "my kid", "my child", "my son", "my daughter", "dog", "dogs",
             "cat", "cats", "baby", "babies", "toddler"],
     "answers": ["Not the way people do. Computers learn statistical patterns from enormous amounts of text, which "
                 "lets them translate, summarize and answer questions surprisingly well, but they've never seen, "
                 "tasted or felt the things the words point to. Sarcasm, jokes, words with two meanings like "
                 "'bank', and whatever a speaker leaves unsaid are still where they slip most, because that "
                 "meaning comes from context and shared experience, not the words alone."],
     "ask": ""},
    {"id": "school.language.nlp_everyday",
     "any": ["natural language processing", "nlp"],
     "also": [["example", "examples", "used", "use", "uses", "everyday", "every day", "daily life", "applications",
               "application", "real life", "real world", "where", "around me", "in my life", "come across"]],
     "not": ["neuro linguistic", "neurolinguistic", "therapy", "therapist", "coach", "coaching", "career", "job",
             "jobs", "degree", "course", "courses", "learn nlp", "study nlp", "studying"],
     "answers": ["You use it all day: autocorrect and next-word suggestions on your phone, voice assistants like "
                 "Siri and Alexa, Google Translate, spam filters, search engines that understand a whole "
                 "question, auto-generated captions, shopping-site chatbots, and email apps that suggest quick "
                 "replies. Companies also run it over reviews and social posts to see whether customers sound "
                 "happy or annoyed."],
     "ask": ""},
    {"id": "school.language.auto_captions",
     "any": ["captions", "caption", "subtitles", "closed captioning", "transcripts", "transcript", "transcription",
             "transcriptions"],
     "also": [["automatic", "automatically", "auto", "auto generated", "live", "ai", "real time", "instant",
               "instantly"],
              ["how", "what makes", "what lets"],
              ["work", "works", "made", "make", "generate*", "create*", "know", "knows", "produce*", "come up",
               "figure out", "accurate", "wrong", "mistakes", "funny"]],
     "not": ["turn on", "turn off", "switch on", "switch off", "enable", "disable", "settings", "add captions",
             "add subtitles", "instagram caption*", "photo caption*", "caption for", "captions for", "write a caption",
             "write captions", "transcript of", "transcripts of", "school transcript*", "college transcript*",
             "official transcript*", "language learning"],
     "answers": ["Automatic captions are speech recognition run on the soundtrack: the software slices the audio "
                 "into tiny pieces, matches the sound patterns to likely words using models trained on thousands "
                 "of hours of recorded speech, then uses the surrounding words to pick the most sensible sentence "
                 "and times each line to the audio. Clear speakers come out nearly perfect, while music, strong "
                 "accents, crosstalk and unusual names cause the funny mistakes."],
     "ask": ""},
    {"id": "school.language.spam_filters_how",
     "any": ["spam filter", "spam filters", "spam filtering", "spam detection", "junk filter", "junk filters",
             "email filter", "email filters", "spam folder", "junk folder"],
     "also": [["how", "what makes", "why"],
              ["know", "knows", "decide", "decides", "work", "works", "tell", "tells", "detect", "detects",
               "figure out", "catch", "catches", "spot", "spots", "recognize", "recognizes", "sort", "sorts"]],
     "not": ["my emails go", "my email goes", "my emails are going", "my email is going", "my messages go",
             "going to spam", "go to spam", "goes to spam", "end up in spam", "ends up in spam", "landing in spam",
             "turn off", "set up", "outlook rules", "unsubscribe"],
     "answers": ["Spam filters score each email on many clues at once: whether the sender's address and domain "
                 "check out, whether that server has sent junk before, how many people marked similar messages as "
                 "spam, and the content itself, like suspicious links, all-caps urgency and 'you've won' phrases. "
                 "Machine learning models trained on billions of emails weigh those clues together, and anything "
                 "over a threshold goes to your spam folder."],
     "ask": ""},
]
