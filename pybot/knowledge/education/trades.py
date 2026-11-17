"""Trade school (task #202): whether to choose it over college, the best trades to learn, what it costs
and how long it takes. Becoming a particular tradesperson (electrician, plumber, welder) is
work.become.* in knowledge/work/become.py."""

_TRADE = ["trade school", "trade schools", "vocational school", "vocational schools", "vocational program",
          "vocational programs", "vocational training", "trade program", "trade programs", "technical school",
          "technical college", "tech school", "votech", "vo tech", "welding school", "hvac school",
          "electrician school", "plumbing school", "cosmetology school", "beauty school", "a trade",
          "learn a trade", "learning a trade", "go into a trade", "the trades", "skilled trade", "skilled trades"]

ENTRIES = [
    {"id": "education.trades.vs_college",
     "any": _TRADE + ["apprenticeship", "apprenticeships"],
     "also": [["instead of college", "or college", "vs college", "versus college", "than college",
               "instead of university", "or university", "instead of going to college", "rather than college",
               "or a four year", "or a 4 year", "or a degree", "instead of a degree", "good idea", "worth it",
               "good choice", "smart", "should i", "skip college", "bad idea", "good option", "good career",
               "good path", "pros and cons", "is it better"]],
     "not": ["my son", "my daughter", "how much", "cost", "how long"],
     "answers": ["It can be a great choice: most trade programs take six months to two years, cost far less than a "
                 "four-year degree, and electricians, plumbers, HVAC techs and welders are in steady demand, often "
                 "earning $50,000 to $80,000 or more with experience. Many apprenticeships pay you while you train. "
                 "College makes more sense if the career you want needs a degree, so choose by the work you'd enjoy "
                 "every day."],
     "weight": 0.1,
     "ask": "Which kind of work appeals to you?"},
    {"id": "education.trades.best",
     "any": ["best trades", "best trade", "trades to learn", "trade to learn", "trades to get into",
             "trade to get into", "highest paying trades", "highest paying trade", "best paying trades",
             "best paying trade", "good trades", "good trade to", "which trade", "what trade", "trades for women",
             "in demand trades", "trades in demand", "trades that pay", "trade jobs", "skilled trades",
             "trades pay the most", "trade pays the most"],
     "not": ["stock", "stocks", "trading", "trade in", "deal", "deals", "pokemon", "cards", "fantasy", "nba",
             "nfl", "mlb", "deadline"],
     "answers": ["Strong picks are electrician, plumber and HVAC technician, which are in steady demand and pay "
                 "well once you're licensed, plus elevator mechanic and power lineworker, two of the best-paid "
                 "trades. Welding, diesel and auto mechanics and dental hygiene are also quick to train for. "
                 "Choose by how you like to work: outdoors or inside, physical or technical."],
     "ask": "Which kind of work appeals to you?"},
    {"id": "education.trades.cost",
     "any": _TRADE,
     "also": [["cost", "costs", "how much", "expensive", "price", "tuition", "afford", "pay for", "financial aid",
               "fafsa", "cheap", "free"]],
     "answers": ["Most trade school programs cost about $5,000 to $20,000 in total, against $100,000 or more for "
                 "many four-year degrees, and community college trade programs are often the cheapest. Federal "
                 "aid covers accredited programs, so fill out the FAFSA, and apprenticeships usually cost little or "
                 "nothing because you're paid while you learn."],
     "weight": 0.05,
     "ask": ""},
    {"id": "education.trades.how_long",
     "any": _TRADE,
     "also": [["how long", "how many years", "how many months", "length", "how quickly", "how fast"]],
     "answers": ["Most trade school programs take six months to two years: welding or HVAC certificates can take "
                 "under a year, while an associate degree in a trade takes about two. Licensed trades like "
                 "electrician and plumber then add a paid apprenticeship of about four to five years before you "
                 "earn a full license."],
     "weight": 0.05,
     "ask": ""},
]
