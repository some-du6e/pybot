"""Glossary: language, grammar, punctuation and reading terms from school language arts
("what is a clause", "what does bilingual mean", "what is the passive voice"). Parts of speech
and figures of speech live in language.py. Format in docs/glossary.md."""

WRITING = ["writing", "write", "story", "stories", "author", "authors", "poem", "poems", "poetry", "essay", "text",
           "book", "books", "literature", "reading", "english", "passage", "letter", "email", "novel", "writer",
           "film", "movie", "narrative"]

TERMS = [
    # ---- Language itself ----
    {"term": "language",
     "def": "A language is a system of words, sounds and grammar rules that people use to share ideas by speaking, "
            "writing or signing. There are about 7,000 languages in the world, from Mandarin and English to Swahili "
            "and American Sign Language."},
    {"term": "linguistics",
     "def": "Linguistics is the scientific study of language: how sounds, words and sentences work, how languages "
            "change over time and how children learn to talk. People who study it are called linguists."},
    {"term": "slang",
     "def": "Slang is very informal language used in casual talk, often by one group or generation, like \"cool\", "
            "\"lit\" or \"no cap\". It changes fast, so today's slang can sound dated in a few years."},
    {"term": "jargon",
     "def": "Jargon is the special vocabulary of a job or field that outsiders may not understand, like "
            "\"bandwidth\" in tech or \"stat\" in a hospital. It's handy among experts but confusing for everyone "
            "else, so good writers explain it or leave it out."},
    {"term": "accent",
     "def": "An accent is the way people from a particular place or group pronounce a language, like a Scottish, "
            "Southern or Australian accent. Everyone has one, shaped by where and from whom they learned to speak."},
    {"term": "accent", "sense": ["music", "musical", "note", "notes", "beat", "beats", "rhythm", "sheet", "drum",
                                 "drums", "piano", "band"],
     "def": "In music, an accent is a note played louder or with more stress than the notes around it, marked with "
            "a > sign above or below the note."},
    {"term": "bilingual", "aka": ["bilingualism"],
     "def": "Bilingual means able to speak two languages well, like a child who speaks Spanish at home and English "
            "at school. Someone who speaks several languages is multilingual."},
    {"term": "multilingual", "aka": ["multilingualism"],
     "def": "Multilingual means able to speak several languages, or using several, like a sign in English, French "
            "and Arabic. More than half the people in the world speak at least two languages."},
    {"term": "native language", "aka": ["mother tongue", "first language", "native tongue"],
     "def": "Your native language, or mother tongue, is the first language you learned as a small child, usually "
            "at home, like Spanish for a child raised by Spanish-speaking parents. Some people grow up with two."},
    {"term": "second language",
     "def": "A second language is any language you learn after your first, like English for a student in Japan. "
            "Children pick one up most easily, but adults can become fluent with steady practice and conversation."},
    {"term": "lingua franca",
     "def": "A lingua franca is a shared language that people with different native languages use to talk to each "
            "other, like English in international business and air traffic control, or Swahili across East Africa."},
    {"term": "etymology",
     "def": "Etymology is the study of where words come from and how their meanings changed over time. For example, "
            "\"goodbye\" began as \"God be with you\", and \"salary\" comes from the Latin word for salt."},
    {"term": "translation",
     "def": "Translation is turning written text from one language into another while keeping its meaning, like "
            "turning a Spanish novel into English. Doing the same for speech in real time is called interpreting."},
    {"term": "translation", "sense": ["math", "maths", "geometry", "shape", "shapes", "graph", "grid",
                                      "transformation", "transformations", "slide", "reflection", "rotation",
                                      "coordinate", "coordinates"],
     "def": "In geometry, a translation slides a shape to a new position without turning, flipping or resizing it, "
            "like moving a triangle 3 squares right and 2 squares up."},
    {"term": "translation", "sense": ["protein", "proteins", "dna", "rna", "mrna", "ribosome", "ribosomes", "cell",
                                      "cells", "biology", "gene", "genes", "codon", "codons"],
     "def": "In biology, translation is the step where a ribosome reads the code on a messenger RNA strand and joins "
            "amino acids in that order to build a protein."},
    # ---- Reading and writing skills ----
    {"term": "vocabulary",
     "def": "Vocabulary is the set of words a person knows and uses, or the words that belong to a language or "
            "subject. A bigger vocabulary helps you read, write and say exactly what you mean, and reading widely "
            "is the best way to grow it."},
    {"term": "literacy",
     "def": "Literacy is the ability to read and write well enough to use them in daily life, like following "
            "instructions or filling in a form. The word also covers related skills, like digital literacy and "
            "financial literacy."},
    {"term": "fluency",
     "def": "Fluency is the ability to speak, read or write a language smoothly, without stopping to think about "
            "each word. In reading, it means reading accurately, at a good pace and with expression."},
    {"term": "cursive", "aka": ["cursive writing", "cursive handwriting"],
     "def": "Cursive is a style of handwriting where the letters of each word are joined in one flowing line, which "
            "makes writing faster. Many schools teach it around second or third grade."},
    {"term": "main idea",
     "def": "The main idea is the most important point a text or paragraph makes, what it's mostly about. It's often "
            "stated in the first or last sentence, and the other sentences give details that support it."},
    # ---- Grammar ----
    {"term": "clause",
     "def": "A clause is a group of words with a subject and a verb. An independent clause can stand alone as a "
            "sentence (\"I ran\"), while a dependent clause can't (\"because I was late\")."},
    {"term": "clause", "sense": ["contract", "contracts", "lease", "agreement", "legal", "law", "lawyer", "policy",
                                 "insurance"],
     "def": "A clause in a contract is one section that sets out a specific rule, right or duty, like a termination "
            "clause that says how either side can end the agreement."},
    {"term": "phrase",
     "def": "A phrase is a small group of words that works as a unit but has no subject and verb of its own, like "
            "\"in the morning\" or \"the big red ball\". People also call a common saying a phrase, like \"break a "
            "leg\"."},
    {"term": "abstract noun",
     "def": "An abstract noun names something you can't see, touch or hear, like an idea, feeling or quality: love, "
            "courage, freedom, happiness. Concrete nouns, like dog or table, name physical things."},
    {"term": "concrete noun",
     "def": "A concrete noun names something you can see, touch, hear, smell or taste, like dog, apple, rain or "
            "music. Abstract nouns, like love or bravery, name ideas and feelings instead."},
    {"term": "past tense",
     "def": "The past tense is the verb form for something that already happened, usually made by adding -ed (walk "
            "becomes walked), though irregular verbs change in other ways, like go to went and eat to ate."},
    {"term": "present tense",
     "def": "The present tense is the verb form for something happening now or regularly, like \"I walk\" or \"she "
            "reads\". The present continuous, \"I am walking\", describes an action going on right now."},
    {"term": "future tense",
     "def": "The future tense describes something that hasn't happened yet, usually made with \"will\" plus a verb, "
            "as in \"I will call you tomorrow\", or with \"going to\", as in \"It's going to rain.\""},
    {"term": "passive voice",
     "def": "In the passive voice, the subject receives the action instead of doing it: \"The cake was eaten by the "
            "dog\" instead of the active \"The dog ate the cake.\" Writers usually prefer the active voice because "
            "it's clearer and shorter."},
    {"term": "active voice",
     "def": "In the active voice, the subject does the action, as in \"The dog ate the cake.\" It's usually clearer "
            "and shorter than the passive voice, \"The cake was eaten by the dog.\""},
    {"term": "sentence fragment", "aka": ["fragment sentence"],
     "def": "A sentence fragment is an incomplete sentence that's missing a subject, a verb or a complete thought, "
            "like \"Because it was raining.\" Fix it by joining it to a full sentence: \"We stayed in because it "
            "was raining.\""},
    {"term": "run on sentence", "aka": ["run on"],
     "def": "A run-on sentence joins two complete sentences without the right punctuation, like \"I love pizza I "
            "eat it every day.\" Fix it with a period, a semicolon, or a comma plus and, but or so."},
    # ---- Punctuation and letters ----
    {"term": "question mark",
     "def": "A question mark (?) is used at the end of a sentence that asks a direct question, like \"Where are you "
            "going?\" It isn't used for indirect questions, like \"She asked where I was going.\""},
    {"term": "exclamation mark", "aka": ["exclamation point"],
     "def": "An exclamation mark (!) is used at the end of a sentence that shows strong feeling, like surprise, "
            "excitement or a warning: \"Watch out!\" or \"We won!\" One is enough; several look shouty."},
    {"term": "quotation marks", "aka": ["quotation mark", "quote marks", "speech marks", "inverted commas"],
     "no_plural": True,
     "def": "Quotation marks (\" \") are used around someone's exact words, as in She said, \"I'm hungry.\" They also "
            "mark the titles of short works, like songs and poems, and words used in an unusual way."},
    {"term": "hyphen", "aka": ["hyphens"], "no_plural": True,
     "def": "A hyphen (-) is used to join words or parts of words, as in well-known, mother-in-law and twenty-one. "
            "It's shorter than a dash, which separates ideas within a sentence."},
    {"term": "capital letter", "aka": ["capital letters", "uppercase letter", "upper case letter",
                                       "uppercase letters"], "no_plural": True,
     "def": "A capital letter is the large form of a letter, like A instead of a. You use one to start a sentence "
            "and for names of people, places, days and months, and for the word I."},
    # ---- Reading literature ----
    {"term": "tone", "sense": WRITING,
     "def": "Tone is the attitude a writer shows toward the subject or the reader, like serious, funny, angry or "
            "hopeful, mostly through word choice. \"Get out!\" and \"Would you mind leaving?\" ask the same thing "
            "in very different tones."},
    {"term": "mood", "sense": WRITING + ["setting", "scene"],
     "def": "Mood is the feeling a story or poem creates in the reader, like suspense, gloom or joy, built through "
            "setting, word choice and imagery. A stormy night in an empty house sets an eerie mood."},
    {"term": "symbolism",
     "def": "Symbolism is using an object, color or character to stand for a bigger idea, like a dove for peace or a "
            "red rose for love. Writers and artists use it to add meaning beneath the surface of a story or image."},
    {"term": "flashback",
     "def": "A flashback is a scene in a story or film that jumps back in time to show something that happened "
            "earlier, often to explain a character's past. In psychology, it's a vivid memory that feels like "
            "reliving a past event, common with PTSD."},
]
