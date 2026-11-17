"""Reading and understanding schoolwork: Shakespeare, long novels, poetry, math word problems,
keeping up with notes in fast lectures and reading faster. Textbook reading and comprehension in
general are the fallback topic edu.reading; reading for fun belongs to Hobbies."""

_TROUBLE = ["trouble", "hard", "difficult", "struggle", "struggling", "confusing", "confused", "understand",
            "understanding", "tips", "how", "help", "get through", "make sense", "easier", "better", "advice"]

ENTRIES = [
    {"id": "education.reading.shakespeare",
     "any": ["shakespeare", "shakespeare's", "romeo and juliet", "macbeth", "hamlet", "julius caesar", "othello",
             "a midsummer night's dream", "king lear", "the tempest"],
     "also": [_TROUBLE + ["read", "reading", "study", "studying", "class", "essay"]],
     "not": ["who was", "who is", "when was", "when did", "born", "die", "died", "wrote", "movie", "film", "watch",
             "tickets", "theater near", "how many plays"],
     "answers": ["Read a short summary of each scene first, then the text, ideally with No Fear Shakespeare, which "
                 "puts modern English beside the original. Read it aloud, since it was written to be performed, and "
                 "watch a filmed version of the play. A few words come up constantly: thou means you, art means "
                 "are, and wherefore means why."]},
    {"id": "education.reading.long_novel",
     "any": ["long novel", "long novels", "long book", "long books", "novel for school", "novels for school",
             "book for school", "books for school", "assigned reading", "reading assignment", "reading assignments",
             "required reading", "novel for class", "book for class", "book for english", "novel for english",
             "summer reading list", "summer reading"],
     "also": [_TROUBLE + ["finish", "keep up", "on time", "boring", "focus", "remember", "read"]],
     "not": ["recommend", "suggest", "what are some", "good books", "my son", "my daughter", "my child", "my kids",
             "for my son", "for my daughter", "writing a novel", "write a novel"],
     "answers": ["Divide the pages by the days you have and read that amount at the same time each day, even 20 "
                 "minutes. Keep a list of characters and a one-line summary of each chapter on a sticky note or in "
                 "the back of the book, and try the audiobook alongside the text when it drags; it keeps you moving "
                 "and helps with old-fashioned language."]},
    {"id": "education.reading.poetry",
     "any": ["poetry", "poems", "a poem", "the poem", "poem"],
     "also": [["trouble", "hard", "difficult", "struggle", "struggling", "confusing", "confused", "understand",
               "understanding", "analyze", "analyzing", "analyse", "analysis", "interpret", "interpreting", "meaning",
               "make sense"]],
     "not": ["write a poem", "writing a poem", "write poetry", "writing poetry", "memorize", "memorise", "recite",
             "what is a poem", "what is poetry", "for my wife", "for my husband", "for my girlfriend",
             "for my boyfriend", "for my mom", "birthday", "wedding", "funeral"],
     "answers": ["Read the poem twice, once out loud, then put each line or stanza into your own words. Ask who is "
                 "speaking, what their mood is, which images and repeated words stand out, and where the tone "
                 "shifts; the TPCASTT method (title, paraphrase, connotation, attitude, shifts, title again, theme) "
                 "walks you through it step by step."]},
    {"id": "education.reading.word_problems",
     "any": ["word problem", "word problems", "story problems", "story problem", "math problems in words"],
     "also": [_TROUBLE + ["solve", "solving", "do", "approach"]],
     "answers": ["Read the problem twice, underline the actual question and circle the numbers you need. Write down "
                 "what you know and what you're looking for, draw a quick picture or table, then turn it into an "
                 "equation. Words like 'total' usually mean add, 'difference' subtract and 'each' or 'per' multiply "
                 "or divide, and always check that the answer makes sense."]},
    {"id": "education.reading.fast_lectures",
     "any": ["talks so fast", "talks too fast", "talks really fast", "speaks so fast", "speaks too fast",
             "goes so fast", "goes too fast", "too fast to", "keep up with taking notes", "keep up with my notes",
             "keeping up with taking notes", "keeping up with notes", "keeping up with my notes",
             "keeping up in class", "keeping up in lectures", "keeping up with the lecture",
             "keep up with notes", "keep up with the lecture", "keep up in lectures", "keep up in class",
             "writing everything down", "write everything down", "fast lectures", "fast lecture"],
     "also": [["notes", "lecture", "lectures", "class", "professor", "teacher", "lesson", "lessons"]],
     "not": ["my boss", "meeting", "meetings", "coworker*", "podcast", "audiobook"],
     "answers": ["Don't try to write everything: note key ideas, terms and examples in short phrases, with "
                 "abbreviations and symbols like w/, b/c and arrows. Skim the slides or reading before class so you "
                 "know what's coming, leave gaps to fill in afterward from the textbook or a classmate, and ask if "
                 "you can record the lecture."]},
    {"id": "education.reading.speed",
     "any": ["reading speed", "read faster", "read more quickly", "read quicker", "speed up my reading",
             "reading faster", "slow reader", "read slowly", "read too slowly", "read so slowly", "read slow"],
     "not": ["my son", "my daughter", "my child", "my kid", "toddler"],
     "answers": ["Preview first: skim the headings, first sentences and bold words so you know where the text is "
                 "going. Then read in phrases rather than word by word, run a finger or pen under the lines to keep "
                 "your eyes moving, and stop rereading sentences you already understood. Reading a little every day "
                 "is what raises your speed most, without losing comprehension."]},
]
