"""School writing and reading tasks: thesis statements, book and lab reports, citing sources,
group projects, handwriting, vocabulary, spelling and annotating. Essay types, citation styles
and drafting terms are glossary entries; general essay advice is a fallback topic."""

from .words import HOWTO

_DO = HOWTO + ["write", "writing", "start", "make", "do", "structure", "format", "good", "strong", "better",
               "help", "begin", "steps", "include"]


def _by_style(table, default):
    def answer(turn, ctx):
        for words, text in table:
            if any(turn.has(w) for w in words):
                return text
        return default
    return answer


_CITE = (
    (("mla",),
     "In MLA, cite in the text with the author's last name and page number, like (Smith 42), and list every source "
     "alphabetically on a Works Cited page: Author. Title. Publisher, Year. For a website, add the site name, date "
     "and URL. Free tools like Zotero and MyBib, and the Purdue OWL guide, make it quick."),
    (("apa",),
     "In APA, cite in the text with the author and year, like (Smith, 2020), adding the page number for quotes, and "
     "list sources alphabetically on a References page: Author, A. A. (Year). Title. Publisher. For a website, add "
     "the URL. The Purdue OWL has examples for every source type."),
    (("chicago", "turabian", "footnote", "footnotes"),
     "In Chicago style, put a superscript number after the sentence and give the source in a footnote, like: "
     "1. Jane Smith, Title (City: Publisher, Year), 42. Then list all sources alphabetically in a Bibliography at the "
     "end. The Purdue OWL shows the format for every source type."),
)
_CITE_DEFAULT = ("First check which style your teacher wants: MLA is usual in English and the humanities, APA in "
                 "psychology and the sciences. Both cite briefly in the text, (Smith 42) in MLA or (Smith, 2020) in "
                 "APA, and list full sources alphabetically at the end; free tools like Zotero and MyBib, and the "
                 "Purdue OWL guide, do the formatting for you.")

ENTRIES = [
    {"id": "education.write.thesis",
     "any": ["thesis statement", "thesis statements", "thesis"],
     "also": [_DO + ["come up with", "examples", "example"]],
     "not": ["phd", "master's", "masters", "dissertation", "defense", "defence", "what is a thesis",
             "what is the thesis", "graduate thesis", "senior thesis"],
     "answers": ["A strong thesis is one or two sentences that make a specific, arguable claim and preview your "
                 "reasons, so someone could disagree with it. Compare 'Social media affects teens' with 'Social media "
                 "harms teens' sleep, focus and self-esteem, so schools should teach healthy habits.' Put it at the "
                 "end of your introduction and make every paragraph support it."]},
    {"id": "education.write.sources",
     "any": ["credible sources", "reliable sources", "good sources", "trustworthy sources", "find sources",
             "finding sources", "credible source", "reliable source", "academic sources", "scholarly sources",
             "is a source reliable", "source is credible", "source is reliable"],
     "also": [["research", "paper", "essay", "project", "report", "school", "class", "assignment", "find", "finding",
               "how", "where"]],
     "answers": ["Start with your library's databases, like JSTOR or EBSCO, and Google Scholar, then government (.gov) "
                 "and university (.edu) sites and established news outlets. Check each source with the CRAAP test: "
                 "currency, relevance, authority of the author, accuracy of the evidence, and purpose, and skip pages "
                 "with no author or date."]},
    {"id": "education.write.conclusion",
     "any": ["conclusion", "conclusions", "concluding paragraph", "end my essay", "ending my essay", "end an essay"],
     "also": [["essay", "essays", "paper", "report", "write", "writing", "speech", "research"]],
     "not": ["jump to conclusion*", "draw a conclusion", "lab report", "lab reports"],
     "answers": ["Restate your thesis in fresh words, sum up your main points in a sentence or two, and end with why it "
                 "matters: a final thought, a call to action or a link to the bigger picture. Don't bring in new "
                 "evidence, and skip 'in conclusion'; your last line should feel like a natural close."]},
    {"id": "education.write.introduction",
     "any": ["introduction", "introductions", "intro paragraph", "opening paragraph", "start my essay",
             "begin my essay", "start an essay", "begin an essay", "first paragraph", "hook"],
     "also": [["essay", "essays", "paper", "report", "write", "writing", "research"]],
     "not": ["introduce myself", "introduction to", "dating", "date"],
     "answers": ["Open with a hook, like a striking fact, a question or a very short story, give a sentence or two of "
                 "background, and end the paragraph with your thesis. Many writers draft the introduction last, once "
                 "they know exactly what the essay argues."]},
    {"id": "education.write.writers_block",
     "any": ["writer's block", "writers block", "writer block", "stuck on my essay", "stuck writing",
             "can not start writing", "can not start my essay", "do not know how to start my essay",
             "staring at a blank page", "blank page"],
     "not": ["novel", "book", "my book", "screenplay", "song", "songs", "lyrics", "blog"],
     "answers": ["Lower the bar: freewrite for ten minutes without stopping or fixing anything, start with the easiest "
                 "section instead of the introduction, or talk your ideas into a voice memo and type them up. A quick "
                 "bullet outline, a short walk or a change of place usually gets the words moving."]},
    {"id": "education.write.second_language",
     "any": ["second language", "not my first language", "english learner", "esl student", "non native",
             "non-native", "learning english"],
     "also": [["writing", "write", "essay", "essays", "grammar", "improve", "better"]],
     "not": ["spanish", "french", "japanese", "german", "chinese", "korean", "italian", "learn a second language",
             "learning a second language", "benefits"],
     "answers": ["Read a lot in English and copy useful sentence patterns into a notebook, then write a little every day, "
                 "even a short journal entry. Run drafts through Grammarly or LanguageTool to see which mistakes you "
                 "repeat, and take essays to your school's writing center or a tutor; short, clear sentences beat "
                 "complicated ones."]},
    {"id": "education.write.book_report",
     "any": ["book report", "book reports", "book review for school", "book review for class",
             "reading report"],
     "also": [_DO],
     "not": ["what is a book report"],
     "answers": ["Open with the title, author and genre and a sentence that hooks the reader. Then summarize the plot "
                 "briefly without giving away the ending, describe the main characters and setting, explain the "
                 "theme with an example from the book, and finish with your opinion and who you'd recommend it to. "
                 "Jot down page numbers for good quotes as you read. What book are you writing about?"]},
    {"id": "education.write.lab_report",
     "any": ["lab report", "lab reports", "laboratory report", "lab write up", "lab writeup", "science report"],
     "also": [_DO + ["sections", "section", "parts", "goes in", "go in", "layout", "outline", "template"]],
     "not": ["what is a lab report"],
     "answers": ["Use the standard sections: title, purpose or question, hypothesis, materials, procedure in "
                 "numbered steps, results with labeled tables and graphs, and a conclusion that says whether the data "
                 "supported your hypothesis and what might have caused errors. Write in the past tense and keep "
                 "opinions out of the results. What was your experiment about?"]},
    {"id": "education.write.cite",
     "any": ["cite", "citing", "citation", "citations", "works cited", "bibliography", "reference page",
             "references page", "reference list", "in text citation*", "footnote*"],
     "also": [["mla", "apa", "chicago", "turabian", "source", "sources", "website", "websites", "book", "books",
               "article", "articles", "paper", "essay", "research", "how", "format", "properly", "correctly"]],
     "not": ["what is a citation", "what is mla", "what is apa", "traffic", "ticket", "police", "speeding",
             "parking", "court"],
     "answers": [_by_style(_CITE, _CITE_DEFAULT)]},
    {"id": "education.write.group_project",
     "any": ["group project", "group projects", "group work", "group assignment", "group assignments",
             "team project", "school project with", "project partner*"],
     "also": [["school", "class", "classmates", "classmate", "students", "student", "teacher", "college",
               "professor", "lazy", "doing all", "do all", "not doing", "not helping", "does not help",
               "tips", "how", "handle", "deal with", "what should i do", "what do i do", "their part",
               "their share", "fair share", "does nothing", "slacking", "slacker"]],
     "not": ["at work", "my job", "coworker*", "colleague*", "my boss", "manager", "employee*", "teacher here",
             "i am a teacher", "my students", "my classroom", "my pupils", "as a teacher", "i teach"],
     "answers": ["Meet early to split the work into clear pieces, give each person a task and a deadline a few days "
                 "before the real one, and keep everything in a shared doc so progress is visible. If someone isn't "
                 "pulling their weight, talk to them privately first, then tell the teacher with specifics if nothing "
                 "changes."]},
    {"id": "education.write.handwriting",
     "any": ["handwriting", "hand writing", "penmanship", "write neater", "write neatly", "write more neatly",
             "messy writing", "neater writing", "messy handwriting", "cursive"],
     "also": [["improve", "better", "neater", "messy", "fix", "practice", "tips", "how", "learn", "help", "bad",
               "ugly", "illegible", "hard to read"]],
     "answers": ["Slow down first, since most messy handwriting comes from rushing. Hold the pen loosely, rest your "
                 "forearm on the desk, keep letters the same size and sitting on the line, and practice ten minutes a "
                 "day by copying a paragraph or using free handwriting worksheets. Lined paper and a smooth gel pen "
                 "make a quick difference. Is it your print or your cursive you'd like to tidy up?"]},
    {"id": "education.write.vocabulary",
     "any": ["vocabulary", "vocab", "new words", "more words", "bigger words", "word power"],
     "also": [["improve", "improving", "build", "building", "expand", "expanding", "increase", "better", "grow",
               "tips", "how", "boost", "richer"]],
     "not": ["spanish", "french", "german", "japanese", "chinese", "korean", "italian", "portuguese", "language",
             "languages", "baby", "babies", "toddler", "toddlers", "my son", "my daughter", "vocabulary test",
             "vocab test"],
     "answers": ["Read a lot, especially books and long articles a little above your level, since that's where most "
                 "new words come from. When you meet a new word, guess it from context, look it up, then use it in a "
                 "sentence of your own; reviewing those in a flashcard app like Anki and using one new word a day in "
                 "conversation makes them stick."]},
    {"id": "education.write.spelling",
     "any": ["spelling", "spell words", "spell better", "spell correctly", "speller", "spell things"],
     "also": [["improve", "improving", "better", "help", "tips", "learn", "remember", "practice", "how", "bad",
               "terrible", "struggle", "struggling", "trouble"]],
     "not": ["spelling bee", "spelling test", "spelling tests", "spells", "magic", "harry potter",
             "baby", "toddler", "spell check*"],
     "answers": ["Use look, say, cover, write, check: look at the word, say it, cover it, write it from memory and "
                 "check it. Break long words into syllables (Wed-nes-day), learn the common rules like 'i before e "
                 "except after c' along with their exceptions, and keep a list of the words you often get wrong to "
                 "practice a few each day."]},
    {"id": "education.write.annotate",
     "any": ["annotate", "annotating", "annotation", "annotations", "mark up a book", "take notes in a book",
             "write in my books"],
     "also": [["how", "tips", "best way", "should i", "help", "properly", "good", "start", "book", "books",
               "novel", "text", "textbook", "article"]],
     "not": ["what is annotating", "what does annotate", "what is annotation", "image*", "photo*", "data",
             "pdf"],
     "answers": ["Read a section first, then mark it: underline main ideas, circle unfamiliar words, star key "
                 "passages and write short notes in the margins, like questions, reactions or one-line summaries. "
                 "Use a simple color key, say one highlighter for characters and another for themes, and sticky notes "
                 "if you can't write in the book. What are you reading for class?"]},
]
