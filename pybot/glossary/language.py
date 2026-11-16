"""Language arts terms: parts of speech, grammar and spelling, figures of speech, poetry,
stories and genres, and reference books."""

_GRAMMAR = ["grammar", "sentence", "sentences", "english", "language", "word", "words", "speech", "verb", "noun",
            "writing", "arts", "homework", "parts", "school", "class"]

TERMS = [
    # parts of speech
    {"term": "parts of speech", "aka": ["part of speech", "main parts of speech", "eight parts of speech",
                                        "8 parts of speech"], "no_plural": True,
     "def": "The eight main parts of speech are nouns (people, places, things), pronouns (he, it), verbs (actions), "
            "adjectives (describe nouns), adverbs (describe verbs), prepositions (in, on), conjunctions (and, but) "
            "and interjections (wow!). In \"The happy dog ran quickly,\" happy is an adjective and quickly an adverb."},
    {"term": "noun",
     "def": "A noun is a word that names a person, place, thing or idea, like teacher, London, bicycle or happiness. "
            "Proper nouns name specific ones and start with a capital letter, like Maria or Paris."},
    {"term": "proper noun",
     "def": "A proper noun is the name of a specific person, place or thing, and it always starts with a capital "
            "letter: Sarah, Canada, the Eiffel Tower, Monday. A common noun names a general thing, like girl, "
            "country or tower."},
    {"term": "common noun",
     "def": "A common noun names a general person, place or thing rather than a specific one, like city, dog or "
            "teacher. It isn't capitalized unless it starts a sentence; the specific names (Chicago, Rex, Mr. Lee) "
            "are proper nouns."},
    {"term": "collective noun",
     "def": "A collective noun names a group as a single unit, like a team of players, a flock of birds, a herd of "
            "cows or a pride of lions."},
    {"term": "pronoun",
     "def": "A pronoun is a word that takes the place of a noun so you don't repeat it, like he, she, it, they, we and "
            "you. In \"Maya lost her keys, so she looked for them,\" her, she and them are pronouns."},
    {"term": "verb",
     "def": "A verb is a word that shows an action or a state of being, like run, eat, think, is or seem. Every "
            "complete sentence needs one: in \"The dog barked,\" barked is the verb."},
    {"term": "adjective",
     "def": "An adjective is a word that describes a noun, telling what kind, how many or which one: a red apple, "
            "three cats, a tiny, noisy puppy."},
    {"term": "adverb",
     "def": "An adverb is a word that describes a verb, an adjective or another adverb, often telling how, when or "
            "where. In \"She sang loudly yesterday,\" loudly and yesterday are adverbs; many end in -ly."},
    {"term": "preposition",
     "def": "A preposition is a word that shows how a noun relates to something else, often in place or time: in, on, "
            "under, over, before, after, with. In \"The cat hid under the bed,\" under is the preposition."},
    {"term": "conjunction",
     "def": "A conjunction is a word that joins words, phrases or sentences together, like and, but, or, so and "
            "because. \"I wanted to go, but it was raining\" uses but to connect two ideas."},
    {"term": "interjection",
     "def": "An interjection is a word or short phrase that shows sudden feeling, often followed by an exclamation "
            "mark: wow!, oops!, hooray!, ouch!"},
    {"term": "article", "sense": _GRAMMAR + ["a", "an", "the"],
     "def": "In grammar, an article is a small word that comes before a noun: the definite article the points to "
            "something specific, while the indefinite articles a and an refer to any one (a dog, an apple)."},
    {"term": "subject", "sense": ["sentence", "sentences", "grammar", "predicate", "verb", "english"],
     "def": "The subject of a sentence is who or what the sentence is about, usually the one doing the action. In "
            "\"The tall girl kicked the ball,\" the subject is the tall girl."},
    {"term": "predicate",
     "def": "The predicate is the part of a sentence that tells what the subject does or is, built around the verb. "
            "In \"The tall girl kicked the ball,\" the predicate is kicked the ball."},
    {"term": "sentence", "sense": _GRAMMAR + ["complete", "punctuation", "capital"],
     "def": "A sentence is a complete thought written as a group of words, built around a subject (who or what) and "
            "a verb (the action). It starts with a capital letter and ends with a period, question mark or "
            "exclamation mark, as in \"Birds sing.\""},
    {"term": "compound sentence",
     "def": "A compound sentence joins two complete sentences with a comma and a conjunction like and, but or so, or "
            "with a semicolon: \"I studied hard, so I passed the test.\""},
    {"term": "paragraph",
     "def": "A paragraph is a group of sentences about one main idea, usually starting with a topic sentence and "
            "followed by details that support it. A new paragraph starts on a new, often indented, line."},
    {"term": "topic sentence",
     "def": "A topic sentence is the sentence, usually first in a paragraph, that states the paragraph's main idea. "
            "The sentences after it give details, examples or reasons that support it."},
    {"term": "tense", "aka": ["verb tense"],
     "def": "Tense is the form of a verb that shows when an action happens: past (I walked), present (I walk) or "
            "future (I will walk)."},
    {"term": "plural", "sense": _GRAMMAR + ["singular", "nouns", "spelling", "one"],
     "def": "A plural is the form of a word that means more than one. Most nouns add -s or -es (cat → cats, box → "
            "boxes), but some change completely, like child → children and mouse → mice."},
    {"term": "contraction", "sense": _GRAMMAR + ["apostrophe", "apostrophes", "short", "shortened", "spelling"],
     "def": "A contraction is a shortened word made by joining two words and replacing missing letters with an "
            "apostrophe: do not becomes don't, I am becomes I'm and they are becomes they're."},
    {"term": "compound word",
     "def": "A compound word is made by joining two smaller words into one with a new meaning, like sunflower, "
            "football, toothbrush and rainbow."},
    {"term": "prefix",
     "def": "A prefix is a group of letters added to the start of a word to change its meaning. Un- means not "
            "(unhappy), re- means again (redo) and pre- means before (preview)."},
    {"term": "suffix",
     "def": "A suffix is a group of letters added to the end of a word to change its meaning or word type, like -ful "
            "(hopeful), -less (careless), -ly (quickly) and -er (teacher)."},
    {"term": "root word", "aka": ["base word"],
     "def": "A root word is the basic word that prefixes and suffixes are added to. In unhappiness the root word is "
            "happy; knowing roots helps you work out new words."},
    {"term": "syllable",
     "def": "A syllable is a single beat of sound in a word, built around a vowel sound. Cat has one syllable, "
            "pen-cil has two and ba-na-na has three; clapping along as you say a word helps you count them."},
    {"term": "vowel",
     "def": "A vowel is a speech sound made with an open mouth, and in English the vowel letters are a, e, i, o and u "
            "(and sometimes y, as in gym). Every syllable has a vowel sound."},
    {"term": "consonant",
     "def": "A consonant is a speech sound made by partly blocking the air with your lips, teeth or tongue, and it's "
            "any letter that isn't a vowel, like b, d, m, s and t. English has 21 consonant letters."},
    {"term": "alphabet",
     "def": "An alphabet is a set of letters used to write a language, arranged in a fixed order. The English "
            "alphabet has 26 letters, from A to Z: 5 vowels and 21 consonants."},
    {"term": "punctuation",
     "def": "Punctuation is the set of marks that make writing clear, like periods, commas, question marks, "
            "exclamation marks, apostrophes and quotation marks. Compare \"Let's eat, Grandma!\" with \"Let's eat "
            "Grandma!\""},
    {"term": "apostrophe",
     "def": "An apostrophe (') is a punctuation mark that shows ownership (the dog's bone) or marks missing letters in "
            "a contraction (can't, it's)."},
    {"term": "synonym",
     "def": "A synonym is a word that means the same or almost the same as another word. Happy and joyful are "
            "synonyms, and so are big and large."},
    {"term": "antonym",
     "def": "An antonym is a word that means the opposite of another word, like hot and cold, happy and sad, or up "
            "and down."},
    {"term": "homophone",
     "def": "A homophone is a word that sounds the same as another but has a different meaning and often a different "
            "spelling, like there, their and they're, or flower and flour."},
    {"term": "homonym",
     "def": "A homonym is a word that's spelled and sounds the same as another but means something different. A bat "
            "can be a flying animal or a baseball bat, and a bark can come from a dog or a tree."},
    {"term": "homograph",
     "def": "A homograph is a word spelled the same as another but with a different meaning, and sometimes a "
            "different sound, like lead (to guide) and lead (the metal), or a bow on a gift and to bow to a crowd."},
    {"term": "acronym",
     "def": "An acronym is a word made from the first letters of other words and said as a word: NASA (National "
            "Aeronautics and Space Administration) and scuba (self-contained underwater breathing apparatus)."},
    {"term": "abbreviation",
     "def": "An abbreviation is a shortened form of a word or phrase, like Dr. for doctor, Mon. for Monday or etc. "
            "for et cetera."},
    {"term": "palindrome",
     "def": "A palindrome is a word, phrase or number that reads the same backward as forward, like racecar, level, "
            "noon, \"Never odd or even\" and 12321."},
    {"term": "anagram",
     "def": "An anagram is a word or phrase made by rearranging the letters of another one, like listen and silent, "
            "or earth and heart."},
    # figures of speech
    {"term": "figurative language", "aka": ["figure of speech", "figures of speech"],
     "def": "Figurative language uses words in a non-literal way to create a picture or feeling. It includes similes "
            "(fast as lightning), metaphors (time is money), personification (the wind howled), hyperbole and idioms "
            "(it's raining cats and dogs)."},
    {"term": "simile",
     "def": "A simile compares two unlike things using \"like\" or \"as\": \"busy as a bee,\" \"her smile was like "
            "sunshine.\" A metaphor makes the same kind of comparison without \"like\" or \"as\" (\"her smile was "
            "sunshine\")."},
    {"term": "metaphor",
     "def": "A metaphor describes something by saying it is something else, without using \"like\" or \"as\": \"the "
            "classroom was a zoo\" or \"time is money.\" A simile makes the comparison with \"like\" or \"as\" "
            "instead."},
    {"term": "personification",
     "def": "Personification gives human qualities or actions to animals, objects or ideas: \"the wind whispered "
            "through the trees,\" \"the sun smiled down on us\" or \"my alarm clock yelled at me.\""},
    {"term": "alliteration",
     "def": "Alliteration is repeating the same first sound in words close together, like \"Peter Piper picked a peck "
            "of pickled peppers\" or \"Sally sells seashells.\" Writers and brand names use it because it's catchy."},
    {"term": "onomatopoeia",
     "def": "Onomatopoeia is a word that sounds like the noise it describes: buzz, sizzle, splash, boom, meow and "
            "hiccup."},
    {"term": "hyperbole",
     "def": "Hyperbole is deliberate exaggeration for effect, not meant to be taken literally: \"I've told you a "
            "million times,\" or \"this bag weighs a ton.\""},
    {"term": "idiom",
     "def": "An idiom is a phrase whose meaning is different from the meanings of its words. \"It's raining cats and "
            "dogs\" means it's raining hard, and \"break a leg\" means good luck."},
    {"term": "oxymoron",
     "def": "An oxymoron puts two opposite words side by side, like \"jumbo shrimp,\" \"deafening silence\" or "
            "\"bittersweet.\""},
    {"term": "irony",
     "def": "Irony is when what happens or what's said is the opposite of what you'd expect. A fire station burning "
            "down is situational irony, and saying \"lovely weather\" in a downpour is verbal irony."},
    {"term": "imagery",
     "def": "Imagery is descriptive language that appeals to the senses, helping readers see, hear, smell, taste or "
            "feel a scene: \"the crunchy, golden leaves smelled of woodsmoke.\""},
    {"term": "analogy",
     "def": "An analogy compares two things to explain one through the other, showing how they're alike: \"the heart "
            "is like a pump\" helps explain how it pushes blood around the body."},
    {"term": "foreshadowing",
     "def": "Foreshadowing is a hint or clue a writer drops early in a story about something that will happen later, "
            "like dark storm clouds gathering before something bad occurs."},
    {"term": "rhyme",
     "def": "A rhyme is when words end with the same sound, like cat, hat and bat, or light and night. Poems and songs "
            "often rhyme at the ends of lines."},
    # poetry and stories
    {"term": "poem",
     "def": "A poem is a piece of writing that uses rhythm, sound and carefully chosen words, often arranged in lines "
            "and stanzas, to express feelings or ideas. Some rhyme, like nursery rhymes, and some, like free verse, "
            "don't."},
    {"term": "poetry",
     "def": "Poetry is writing that uses rhythm, sound, imagery and line breaks to express feelings and ideas in a "
            "concentrated way. It includes forms like haiku, sonnets, limericks and free verse."},
    {"term": "stanza",
     "def": "A stanza is a group of lines in a poem, like a paragraph in prose, separated from the next group by a "
            "blank line. A four-line stanza is called a quatrain."},
    {"term": "haiku",
     "def": "A haiku is a short Japanese form of poem with three lines of 5, 7 and 5 syllables, usually about nature "
            "or a season. For example: \"An old silent pond / A frog jumps into the pond / Splash! Silence again\" "
            "(Basho)."},
    {"term": "limerick",
     "def": "A limerick is a funny five-line poem with an AABBA rhyme scheme and a bouncy rhythm, usually starting "
            "\"There once was a...\" Edward Lear made them famous in the 1800s."},
    {"term": "sonnet",
     "def": "A sonnet is a 14-line poem with a set rhyme scheme, usually about love. Shakespeare wrote 154 of them, "
            "each ending with a rhyming couplet."},
    {"term": "free verse",
     "def": "Free verse is poetry that doesn't follow a set rhyme scheme or rhythm, so the lines sound more like "
            "natural speech. Walt Whitman's Leaves of Grass is a famous example."},
    {"term": "narrative",
     "def": "A narrative is a story, true or made up, that tells a sequence of events, usually with characters, a "
            "setting and a plot. Novels, fairy tales and personal stories about your weekend are narratives."},
    {"term": "plot",
     "sense": ["story", "stories", "book", "books", "novel", "movie", "film", "character", "characters", "reading",
               "english", "literature", "writing", "climax"],
     "def": "The plot is the sequence of events in a story. It usually moves through an introduction, rising action "
            "with a conflict, a climax (the turning point), falling action and a resolution."},
    {"term": "climax", "sense": ["story", "stories", "book", "plot", "novel", "movie", "film", "reading", "english",
                                 "literature", "writing"],
     "def": "The climax is the turning point of a story, the most exciting or tense moment, when the main conflict "
            "comes to a head, like the final battle or the big reveal."},
    {"term": "conflict", "sense": ["story", "stories", "book", "plot", "novel", "character", "characters",
                                   "reading", "english", "literature", "writing"],
     "def": "In a story, the conflict is the main problem or struggle the characters face, which drives the plot. It "
            "can be between characters, between a character and nature, or inside a character's own mind."},
    {"term": "setting", "sense": ["story", "stories", "book", "plot", "novel", "movie", "character", "characters",
                                  "reading", "english", "literature", "writing"],
     "def": "The setting is where and when a story takes place, like a castle in medieval times or a city in the "
            "future. It shapes the mood and what the characters can do."},
    {"term": "character", "sense": ["story", "stories", "book", "plot", "novel", "movie", "reading", "english",
                                    "literature", "writing", "main"],
     "def": "A character is a person, animal or creature in a story. The main character drives the plot, and readers "
            "learn about characters through what they say, do and think."},
    {"term": "protagonist",
     "def": "The protagonist is the main character of a story, the one the plot follows and whose goals drive it, "
            "like Harry Potter in the Harry Potter books."},
    {"term": "antagonist",
     "def": "The antagonist is the character or force that works against the main character and creates conflict, "
            "like the Big Bad Wolf in Little Red Riding Hood."},
    {"term": "theme", "sense": ["story", "stories", "book", "books", "novel", "poem", "movie", "reading", "english",
                                "literature", "writing", "message"],
     "def": "The theme of a story is its big underlying message or idea about life, such as friendship, courage or "
            "the cost of greed. It's usually shown through what happens, rather than stated outright."},
    {"term": "moral", "aka": ["moral of the story"],
     "sense": ["story", "stories", "fable", "fables", "lesson", "book", "tale", "reading"],
     "def": "A moral is the lesson a story teaches about how to behave. The moral of The Tortoise and the Hare is "
            "\"slow and steady wins the race.\""},
    {"term": "point of view", "aka": ["first person", "third person", "first person point of view"],
     "def": "Point of view is who is telling a story. In first person the narrator is a character using \"I\"; in "
            "third person an outside narrator describes everyone using \"he,\" \"she\" and \"they.\""},
    {"term": "narrator",
     "def": "The narrator is the voice telling a story. It can be a character inside the story speaking as \"I,\" or "
            "an outside voice describing what happens."},
    {"term": "dialogue",
     "sense": ["story", "stories", "book", "writing", "characters", "character", "quotation", "english", "script",
               "play", "speech"],
     "def": "Dialogue is the conversation between characters in a story, play or film. In writing it's set in "
            "quotation marks, with a new paragraph each time the speaker changes."},
    {"term": "fiction",
     "def": "Fiction is writing about made-up people and events, like novels, short stories and fairy tales. Even "
            "when it's set in a real place, the story itself comes from the author's imagination."},
    {"term": "nonfiction", "aka": ["non fiction", "non-fiction"],
     "def": "Nonfiction is writing about real people, events and facts, like biographies, history books, encyclopedias "
            "and news articles."},
    {"term": "genre",
     "sense": ["book", "books", "story", "stories", "reading", "literature", "writing", "fiction", "novel", "novels",
               "literary", "library"],
     "def": "A genre is a category of writing (or music or film) that shares a style or subject. Book genres include "
            "mystery, fantasy, science fiction, romance, historical fiction, biography and poetry."},
    {"term": "novel",
     "def": "A novel is a long, made-up story written in prose, usually long enough to be a book of its own, with "
            "characters, a plot and a setting. Charlotte's Web, Pride and Prejudice and Harry Potter are novels."},
    {"term": "fable",
     "def": "A fable is a short story, often with talking animals, that teaches a moral lesson. Aesop's fables, like "
            "The Tortoise and the Hare, are the most famous."},
    {"term": "fairy tale", "aka": ["fairytale"],
     "def": "A fairy tale is a traditional story for children with magical creatures, enchantments and a happy "
            "ending, like Cinderella, Snow White or Jack and the Beanstalk. Many were collected by the Brothers "
            "Grimm."},
    {"term": "folktale", "aka": ["folk tale"],
     "def": "A folktale is a traditional story passed down by word of mouth through generations, like Anansi the "
            "spider stories or Johnny Appleseed. Fables, fairy tales and legends are all kinds of folktale."},
    {"term": "myth",
     "def": "A myth is a traditional story, often about gods and heroes, that a culture used to explain nature, "
            "beliefs or history. The Greek myth of Persephone, for instance, explains why we have seasons."},
    {"term": "legend",
     "sense": ["story", "stories", "myth", "myths", "tale", "tales", "folktale", "king", "arthur", "robin", "hood",
               "history", "reading", "literature"],
     "def": "A legend is a traditional story about a hero or event that may be partly based on real history but has "
            "been exaggerated over time, like King Arthur or Robin Hood."},
    {"term": "biography",
     "def": "A biography is a true account of someone's life written by another person, like a book about Abraham "
            "Lincoln or Marie Curie. When people write their own life story, it's an autobiography."},
    {"term": "autobiography",
     "def": "An autobiography is a true story of a person's life written by that person, usually in the first person "
            "(\"I\"). The Diary of a Young Girl by Anne Frank is a famous example; a memoir is a shorter, more focused "
            "version."},
    {"term": "memoir",
     "def": "A memoir is a true story an author writes about a part of their own life, focusing on certain memories "
            "or experiences, like Michelle Obama's Becoming."},
    {"term": "prose",
     "def": "Prose is ordinary written language in sentences and paragraphs, as in novels, essays and articles, as "
            "opposed to poetry with its lines and rhythm."},
    {"term": "essay",
     "def": "An essay is a short piece of nonfiction writing that argues a point or explores a topic. A typical school "
            "essay has an introduction with a thesis, body paragraphs with evidence, and a conclusion."},
    {"term": "thesis statement", "aka": ["thesis"],
     "def": "A thesis statement is the sentence, usually at the end of an essay's introduction, that states the main "
            "argument or point the essay will prove, like \"School should start later because teens need more "
            "sleep.\""},
    {"term": "dictionary",
     "def": "A dictionary is a reference book or website that lists words in alphabetical order with their meanings, "
            "spellings and pronunciations, and often where they come from."},
    {"term": "thesaurus",
     "def": "A thesaurus is a reference book or tool that lists synonyms and antonyms for words, so you can find a "
            "more precise or varied word: look up big and you'll find huge, enormous and vast."},
    {"term": "encyclopedia", "aka": ["encyclopaedia"],
     "def": "An encyclopedia is a reference work with articles on many subjects, usually arranged alphabetically, "
            "like Encyclopaedia Britannica or the online Wikipedia."},
    {"term": "glossary",
     "def": "A glossary is an alphabetical list of special words with their meanings, usually at the back of a book, "
            "to help readers with terms used in the text."},
    {"term": "index", "sense": ["book", "books", "page", "pages", "back", "reading", "textbook"],
     "def": "A book's index is the alphabetical list of topics at the back, with the page numbers where each one is "
            "mentioned, so you can find information quickly."},
    {"term": "table of contents",
     "def": "A table of contents is the list at the front of a book showing its chapters or sections in order, with "
            "the page number where each begins."},
    {"term": "sign language",
     "def": "Sign language is a full language that uses hand shapes, movements and facial expressions instead of "
            "sound, mainly used by deaf and hard-of-hearing people. American Sign Language (ASL) and British Sign "
            "Language are different languages with their own grammar."},
    {"term": "braille",
     "def": "Braille is a reading and writing system for blind and visually impaired people that uses patterns of "
            "raised dots felt with the fingertips. Louis Braille invented it in France in 1824, when he was 15."},
    {"term": "dialect",
     "def": "A dialect is a form of a language spoken in a particular region or by a particular group, with its own "
            "words, grammar and pronunciation. British and American English are dialects, and so are Scots and "
            "Texan English."},
]
