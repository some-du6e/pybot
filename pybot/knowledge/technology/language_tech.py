"""Communication technology beyond its definition: what counts as digital communication (social
media, email, video calls, real time or not) and natural language processing for translation.
"What is digital communication?" and "What is NLP used for?" stay in the glossary
(pybot/glossary/communication_community.py)."""

ENTRIES = [
    {"id": "technology.digital_communication.forms",
     "any": ["digital communication", "digital communications", "electronic communication"],
     "also": [["social media", "email", "emails", "texting", "texts", "text messages", "video call*", "real time",
               "instant", "live", "examples", "example", "form", "forms", "type", "types", "kinds", "kind",
               "include", "includes", "count", "counts"]],
     "not": ["degree", "major", "career*", "job", "jobs", "course", "courses", "skills", "etiquette"],
     "answers": ["Digital communication takes many forms: any message sent through electronic devices and the "
                 "internet counts, so email, texting, social media, messaging apps, video calls and online forums "
                 "are all part of it. Some forms happen in real time, like video calls and live chats, while email "
                 "and social media posts can wait until the other person is free to answer."]},
    {"id": "technology.nlp.translation",
     "any": ["natural language processing", "nlp"],
     "also": [["translat*", "another language", "other languages", "different languages", "foreign language*"]],
     "not": ["neuro linguistic", "neurolinguistic", "therapy", "coach*", "hypno*"],
     "answers": ["Yes, translation is one of its biggest uses. Machine translation tools like Google Translate and "
                 "DeepL learn from huge amounts of text that people have already translated, so they pick up how "
                 "words and phrases in one language line up with another. They handle everyday text well but can "
                 "still slip on idioms, jokes and technical wording, so important documents still get a human "
                 "check."]},
]
