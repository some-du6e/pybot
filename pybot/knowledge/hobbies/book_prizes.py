"""Picks from literary prizes: "Any Booker winners worth my time?", "Any Pulitzer
fiction winners worth reading?", "Where should I start with Nobel laureates?". Each entry names two or
three winners with the year and what they're about. A list of the prizes themselves is the leisure
topic's (hobbies.book_awards)."""

_PICK = ["winner", "winners", "won", "winning", "recent", "latest", "best", "good", "great", "recommend*",
         "suggest*", "worth reading", "which", "pick", "picks", "book club", "start with", "where to start",
         "where do i start", "should i read", "to read", "read next", "laureate*", "worth it"]

_NOT = ["peace prize", "nobel peace", "physics", "chemistry", "medicine", "economics", "journalism", "photography",
        "music", "film", "movie*", "oscar*", "grammy*", "emmy*", "how do i win", "submit", "enter", "nominate*",
        "how are", "who decides", "judges", "prize money", "how much money"]

ENTRIES = [
    {"id": "hobbies.book_prizes.booker",
     "any": ["booker", "booker prize*", "man booker", "booker winner*", "booker winning", "booker shortlist*",
             "booker list"],
     "also": [_PICK],
     "not": _NOT + ["international booker"],
     "answers": ["Paul Lynch's Prophet Song (2023) follows a mother as Ireland slides into authoritarian rule, and "
                 "Shehan Karunatilaka's The Seven Moons of Maali Almeida (2022) is a darkly funny afterlife mystery "
                 "set in Sri Lanka's civil war; both give a group plenty to argue about. For something short, "
                 "Samantha Harvey's Orbital (2024), one day aboard the space station, is one of the shortest winners "
                 "ever."],
     "ask": ""},
    {"id": "hobbies.book_prizes.international_booker",
     "any": ["international booker", "booker international", "translated fiction", "books in translation",
             "translated novels", "translated books"],
     "also": [_PICK + ["prize", "award*"]],
     "not": _NOT,
     "answers": ["Kairos by Jenny Erpenbeck (2024) is a love affair that mirrors the fall of East Germany, and Time "
                 "Shelter by Georgi Gospodinov (2023) imagines clinics that recreate past decades for people with "
                 "memory loss. Both are International Booker winners, the prize for fiction translated into English, "
                 "and give a group plenty to discuss."],
     "ask": ""},
    {"id": "hobbies.book_prizes.pulitzer",
     "any": ["pulitzer", "pulitzers", "pulitzer prize*", "pulitzer winner*", "pulitzer winning"],
     "also": [_PICK],
     "not": _NOT + ["poetry", "drama", "history", "biography"],
     "answers": ["James by Percival Everett (2025) retells Huckleberry Finn from Jim's side and is gripping, Demon "
                 "Copperhead by Barbara Kingsolver (2023) moves David Copperfield to Appalachia during the opioid "
                 "crisis, and The Nickel Boys by Colson Whitehead (2020) is a short, powerful novel about a brutal "
                 "reform school in Jim Crow Florida."],
     "ask": ""},
    {"id": "hobbies.book_prizes.national_book_award",
     "any": ["national book award*", "national book awards"],
     "also": [_PICK],
     "not": _NOT,
     "answers": ["James by Percival Everett (2024) is the standout recent fiction winner, and The Rabbit Hutch by Tess "
                 "Gunty (2022), about the residents of one run-down apartment block in Indiana, gives a group lots to "
                 "unpick. Interior Chinatown by Charles Yu (2020) is a clever, funny read written like a TV script."],
     "ask": ""},
    {"id": "hobbies.book_prizes.womens_prize",
     "any": ["women's prize", "womens prize", "women prize", "orange prize", "baileys prize"],
     "also": [_PICK],
     "not": _NOT,
     "answers": ["Hamnet by Maggie O'Farrell (2020) imagines Shakespeare's family after his son's death and is a "
                 "favorite with book clubs, Piranesi by Susanna Clarke (2021) is a short, strange mystery set in an "
                 "endless house, and Demon Copperhead by Barbara Kingsolver (2023) is a big, moving modern Dickens "
                 "story. All three are Women's Prize for Fiction winners."],
     "ask": ""},
    {"id": "hobbies.book_prizes.hugo",
     "any": ["hugo", "hugo award*", "hugo winner*", "hugo winning", "nebula", "nebula award*"],
     "also": [_PICK + ["sci fi", "science fiction", "fantasy"]],
     "not": _NOT + ["victor hugo", "hugo boss", "les miserables"],
     "answers": ["A Memory Called Empire by Arkady Martine (2020) is a smart space-empire mystery, Network Effect by "
                 "Martha Wells (2021) is part of the funny Murderbot series (start with All Systems Red), and Some "
                 "Desperate Glory by Emily Tesh (2024) is a gripping space-war story. All three won the Hugo Award "
                 "for Best Novel."],
     "ask": ""},
    {"id": "hobbies.book_prizes.newbery",
     "any": ["newbery", "newbery medal*", "newbery winner*", "newbery award*"],
     "also": [_PICK + ["kid", "kids", "child", "children", "son", "daughter", "middle grade", "class"]],
     "not": _NOT,
     "answers": ["New Kid by Jerry Craft (2020) is a funny, sharp graphic novel about starting at a new school, The Last "
                 "Cuentista by Donna Barba Higuera (2022) is a sci-fi story about keeping Earth's tales alive, and The "
                 "Eyes and the Impossible by Dave Eggers (2024) is narrated by a free-spirited dog in a city park. "
                 "All three won the Newbery Medal."],
     "ask": ""},
    {"id": "hobbies.book_prizes.nobel",
     "any": ["nobel prize in literature", "nobel literature", "nobel prize for literature", "literature nobel",
             "nobel laureate*", "nobel winner*", "nobel winning", "nobel prize winner*", "nobel prize winning"],
     "also": [_PICK + ["author", "authors", "writer", "writers", "novel", "novels", "book", "books"]],
     "not": _NOT,
     "answers": ["Start with short, readable books: The Vegetarian by Han Kang (Nobel 2024) is a haunting slim novel, "
                 "The Remains of the Day or Never Let Me Go by Kazuo Ishiguro (2017) are quietly devastating, and "
                 "Beloved by Toni Morrison (1993) is a powerful classic. Annie Ernaux's (2022) short memoirs, like "
                 "Happening, read in an evening."],
     "ask": ""},
    {"id": "hobbies.book_prizes.mixed",
     "any": ["award winning", "award winners", "award winner", "prize winning", "prize winners", "prize winner",
             "won awards", "won an award", "won a prize", "won prizes", "won major awards", "acclaimed"],
     "also": [["book", "books", "novel", "novels", "fiction", "read", "reading", "book club", "reads"]],
     "not": _NOT + ["booker", "pulitzer", "hugo", "newbery", "nobel", "national book award*", "women's prize",
                    "womens prize", "film*", "movie*", "show", "shows", "wine*", "restaurant*", "recipe*", "chef*",
                    "cheese*", "beer*"],
     "answers": ["Three award winners that get groups talking: Demon Copperhead by Barbara Kingsolver (Pulitzer, 2023), "
                 "Hamnet by Maggie O'Farrell (Women's Prize, 2020) and Prophet Song by Paul Lynch (Booker, 2023). For "
                 "something short, Orbital by Samantha Harvey won the 2024 Booker and is one of the shortest winners "
                 "ever."],
     "ask": ""},
    {"id": "hobbies.book_prizes.eligibility",
     "any": ["only for american*", "only american*", "american authors", "american writers", "who can win",
             "who is eligible", "who are eligible", "eligible", "eligibility", "can anyone win", "open to",
             "non american", "british authors", "any country", "any nationality", "any writer", "foreign authors",
             "foreign writers", "have to be american", "has to be american", "be american", "be british",
             "written in english", "only english"],
     "also": [["pulitzer", "booker", "nobel", "national book award*", "women's prize", "womens prize", "prize",
               "prizes", "award", "awards"]],
     "not": ["peace prize", "nobel peace", "physics", "chemistry", "medicine", "economics", "oscar*", "grammy*",
             "emmy*", "film*", "movie*", "scholarship*", "grant*", "lottery", "sweepstake*", "raffle*"],
     "answers": ["The Pulitzer Prize for Fiction and the National Book Award are only for American authors. The Booker "
                 "Prize is open to a writer of any nationality whose novel is written in English and published in the "
                 "UK or Ireland, the International Booker covers books translated into English, and the Nobel Prize "
                 "in Literature can go to a writer from any country for their whole body of work."],
     "ask": ""},
]
