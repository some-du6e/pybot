"""Glossary: school writing and research terms (essay types, reports, citation styles, sources,
drafting). Grammar and literary terms live in language.py. Format in docs/glossary.md."""

WRITING = ["essay", "essays", "writing", "write", "paper", "papers", "speech", "report", "story", "introduction",
           "paragraph", "english", "class", "homework", "assignment", "teacher", "draft"]

TERMS = [
    # ---- Kinds of essay and report ----
    {"term": "five paragraph essay", "aka": ["five-paragraph essay", "5 paragraph essay"],
     "def": "A five-paragraph essay has an introduction that ends with a thesis statement, three body paragraphs that "
            "each make one supporting point with evidence, and a conclusion that sums up and restates the thesis in "
            "new words."},
    {"term": "persuasive essay", "aka": ["persuasive essays", "persuasive writing"],
     "def": "A persuasive essay tries to convince the reader to agree with your opinion, using reasons, evidence, "
            "examples and appeals to the reader's feelings, and it often ends with a call to action."},
    {"term": "argumentative essay", "aka": ["argumentative essays", "argumentative writing"],
     "def": "An argumentative essay takes a clear position on a debatable issue and defends it with evidence such as "
            "facts, statistics and expert sources, then answers the strongest counterargument before the "
            "conclusion."},
    {"term": "expository essay", "aka": ["expository essays", "expository writing", "informative essay",
                                         "informational writing"],
     "def": "An expository essay explains a topic objectively, without your opinion, using facts, examples, "
            "definitions or step-by-step processes; 'how volcanoes form' or 'the causes of World War I' are typical "
            "topics."},
    {"term": "narrative essay", "aka": ["narrative essays", "personal narrative", "narrative writing"],
     "def": "A narrative essay tells a true story from your own life, with a beginning, middle and end, vivid details "
            "and some dialogue, and it closes by reflecting on what the experience meant to you."},
    {"term": "descriptive essay", "aka": ["descriptive writing"],
     "def": "A descriptive essay paints a picture of a person, place, object or event using sensory details, what "
            "you see, hear, smell, taste and feel, so the reader can imagine being there."},
    {"term": "compare and contrast essay", "aka": ["compare-and-contrast essay",
                                               "comparative essay"],
     "def": "A compare-and-contrast essay explains the similarities and differences between two things, organized "
            "either subject by subject or point by point, and ends with what the comparison shows."},
    {"term": "book report", "aka": ["book reports"],
     "def": "A book report summarizes a book and gives your view of it: the title, author and genre, the main "
            "characters and setting, a short plot summary, the main theme, and what you thought of it and why."},
    {"term": "lab report", "aka": ["lab reports", "laboratory report", "science lab report"],
     "def": "A lab report describes a science experiment in a set order: title, purpose, hypothesis, materials, "
            "procedure, results with tables or graphs, and a conclusion that says whether the data supported the "
            "hypothesis and why."},

    # ---- Citations and sources ----
    {"term": "mla format", "aka": ["mla", "mla style", "mla citation", "mla citations", "mla formatting"],
     "def": "MLA format, from the Modern Language Association, is the usual style for English and humanities papers: "
            "12-point Times New Roman, double-spaced, one-inch margins, your last name and page number at the top "
            "right, in-text citations like (Smith 42) and a Works Cited page at the end."},
    {"term": "apa format", "aka": ["apa", "apa style", "apa citation", "apa citations", "apa formatting"],
     "def": "APA style, from the American Psychological Association, is the usual format for psychology, education "
            "and science papers: a title page, in-text citations with the author and year, like (Smith, 2020), and "
            "an alphabetical References list at the end."},
    {"term": "chicago style", "aka": ["chicago manual of style", "chicago format", "turabian"],
     "def": "Chicago style, from The Chicago Manual of Style, is common in history and some humanities: it cites "
            "sources in footnotes or endnotes with a bibliography at the end, or uses an author-date system in the "
            "sciences."},
    {"term": "annotated bibliography", "aka": ["annotated bibliographies"],
     "def": "An annotated bibliography is a list of sources in citation format, each followed by a short paragraph, "
            "often 100 to 200 words, that summarizes the source and says how useful or reliable it is for your "
            "research."},
    {"term": "primary source", "aka": ["primary sources"],
     "def": "A primary source is firsthand evidence from the time or person you're studying, like a diary, letter, "
            "photograph, speech, interview or original data. A secondary source, like a textbook or biography, "
            "interprets primary sources."},
    {"term": "secondary source", "aka": ["secondary sources"],
     "def": "A secondary source discusses or analyzes events or research secondhand, like a textbook, biography, "
            "documentary or review article, rather than coming straight from the time or person being studied."},
    {"term": "peer review", "aka": ["peer reviewed", "peer editing", "peer edit"],
     "def": "Peer review means having others read and comment on work before it's final: classmates swap drafts in "
            "school, and science journals send papers to independent experts who check the methods and conclusions "
            "before publishing them."},

    # ---- Drafting ----
    {"term": "rough draft", "aka": ["rough drafts", "first draft"],
     "def": "A rough draft is the first full version of a piece of writing, where you get your ideas down without "
            "worrying about perfect wording or spelling. You improve it in later drafts by revising and editing."},
    {"term": "proofreading", "aka": ["proofread", "proof reading"],
     "def": "Proofreading is the final check of finished writing for spelling, grammar, punctuation and typing "
            "mistakes. Reading it aloud, or one sentence at a time from the end, catches errors your eye skips."},
    {"term": "brainstorming", "aka": ["brainstorm"],
     "def": "Brainstorming is coming up with as many ideas as you can on a topic in a short time without judging "
            "them, through lists, mind maps or quick writing, then picking the strongest ones to develop."},
    {"term": "freewriting", "aka": ["free writing"],
     "def": "Freewriting means writing nonstop for a set time, like 10 minutes, without stopping to fix spelling or "
            "judge your ideas, to get past writer's block and find out what you want to say."},
    {"term": "paraphrase", "aka": ["paraphrasing", "paraphrased"],
     "def": "To paraphrase is to restate someone else's idea in your own words and sentence structure while keeping "
            "the meaning, and you still cite the source. A summary does the same but much shorter, with only the main "
            "points."},
    {"term": "summary", "aka": ["summaries", "summarizing", "summarising"],
     "sense": WRITING + ["text", "book", "chapter", "article", "read", "reading", "school", "student"],
     "def": "A summary is a short restatement of the main ideas of a text in your own words, usually a fraction of "
            "its length, leaving out minor details, examples and your own opinion."},
    {"term": "outline", "aka": ["outlines", "essay outline"],
     "sense": WRITING + ["notes", "points", "plan", "planning"],
     "def": "An outline is a plan for a piece of writing or a speech that lists the main points in order, with "
            "supporting details indented under each, often numbered I, II, III and A, B, C."},
    {"term": "hook", "sense": WRITING + ["opening", "sentence", "first", "reader", "readers", "narrative"],
     "def": "In writing, a hook is the opening line of an essay or story that grabs the reader's attention, like a "
            "surprising fact, a question, a short anecdote or a bold claim."},
    {"term": "transition words", "aka": ["transition word", "transitional words", "transitional phrases",
                                         "transition phrases"],
     "def": "Transition words link ideas between sentences and paragraphs: first, next and finally for order, "
            "however and on the other hand for contrast, and therefore and as a result for cause and effect."},
]
