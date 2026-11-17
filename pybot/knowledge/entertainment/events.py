"""Events people ask exist or are coming up: "I'm looking for information about board game tournaments. Do
they exist?", "Are there any food festivals happening soon?", "Do chess tournaments still happen?", "Is
Oktoberfest worth it?". These used to get the ask-for-details reply or a wrong topic (wine styles for wine
festivals, food ideas for food festivals). Each answer says yes, names the big ones with where and when,
and says how to find a local one. Music and film festivals are the venues tables'; fan conventions
(Comic-Con, PAX, anime cons) are insider.py's."""

import re


# The ask is about the events themselves: whether they exist, which ones, where to find or join one.
_INFO = ["any", "are there", "is there", "exist", "exists", "do they", "still happen", "information", "info",
         "know of", "know any", "recommend*", "suggest*", "biggest", "famous", "popular", "good ones", "best",
         "where", "which", "what are", "find", "happening", "coming up", "upcoming", "soon", "tell me about",
         "learn about", "how do i", "how can i", "how to", "join", "enter", "compete", "take part", "sign up",
         "worth", "what is", "what happens", "when", "dates", "do people", "hold", "held", "a thing", "real thing",
         "is it possible", "can i", "can you", "can anyone", "are they"]

_TOURNEY = ["tournament", "tournaments", "competition", "competitions", "championship", "championships",
            "competitive", "compete", "competing", "league", "leagues", "contest", "contests"]

# How to do well at one is a different ask: "How do I prepare for my first chess tournament?"
_PREP = ["prepare", "preparing", "practice", "practise", "improve", "get better", "nervous", "nerves", "train",
         "training", "strategy", "strategies", "tips", "tip", "advice", "rules", "win", "winning", "beat", "what to bring",
         "what should i bring", "etiquette"]

_TIPS = ["tips", "tip", "advice", "bring", "pack", "wear", "prepare", "first time", "going to a", "going to the",
         "heading to", "i am going", "we are going", "survive"]


# A question that opens with one of these is a yes/no one: "Are there any food festivals?", "Do they exist?".
_YES_NO = re.compile(r"(?:^|[.!?]\s+)(?:so |and |but |also |um |hey |hi |okay |ok )?(?:are|is|do|does|did|can|could|will"
                     r"|would|have|has)\b[^.!?]*\?", re.I)


def _yes(lead, body):
    """The answer, opened with `lead` ("Yes, they do.") only when the message asks a yes/no question;
    "Which food festivals are famous?" and "When is the balloon fiesta?" get the body alone."""
    def answer(turn, ctx):
        if any(q == "yesno" for q, _ in turn.asks) or _YES_NO.search(turn.raw):
            return lead + " " + body
        return body[0].upper() + body[1:]
    return answer


ENTRIES = [
    # ---- tournaments ----
    {"id": "ent.events.board_game_tournaments",
     "any": _TOURNEY,
     "also": [["board game", "board games", "boardgame*", "tabletop game*", "catan", "settlers of catan", "scrabble",
               "carcassonne", "monopoly", "ticket to ride"], _INFO],
     "not": _PREP + ["video game*", "chess", "esports", "e sports", "card game*", "pokemon", "magic the gathering",
             "online casino*"],
     "weight": 0.1,
     "answers": [_yes("Yes, they do.", "Catan, Scrabble and Carcassonne have national and world championships, Monopoly has held world "
                          "championships too, and big conventions like Gen Con in Indianapolis every August and Spiel in "
                          "Essen, Germany, every October run hundreds of tournaments. Local game stores and board game "
                          "cafes also host regular tournament nights, the easiest way to start.")],
     "ask": ""},
    {"id": "ent.events.chess_tournaments",
     "any": _TOURNEY + ["olympiad", "rated games", "rated game", "chess club*"],
     "also": [["chess"], _INFO],
     "not": _PREP + ["video game*", "board game cafe*"],
     "weight": 0.1,
     "answers": [_yes("Yes,", "chess tournaments run every weekend around the world, from local club events and weekend opens "
                          "to the World Championship and the Chess Olympiad. In the US, US Chess (uschess.org) lists rated "
                          "tournaments near you, national federations do the same elsewhere, and Chess.com and Lichess run "
                          "free online tournaments every hour.")],
     "ask": ""},
    {"id": "ent.events.video_game_tournaments",
     "any": _TOURNEY + ["esports", "e sports", "lan party", "lan parties", "bracket*"],
     "also": [["video game*", "videogame*", "gaming", "gamer", "gamers", "fortnite", "smash bros", "super smash bros",
               "street fighter", "tekken", "mario kart", "rocket league", "valorant", "league of legends",
               "call of duty", "ea sports fc", "fifa", "madden", "overwatch", "dota", "counter strike", "halo",
               "apex legends", "minecraft"], _INFO],
     "not": _PREP + ["board game*", "card game*", "pokemon card*", "trading card*", "chess", "scholarship*"],
     "weight": 0.1,
     "answers": [_yes("Yes,", "video game tournaments run at every level. Pros play events like the League of Legends World "
                          "Championship, Evo in Las Vegas for fighting games and the Call of Duty League, while amateurs "
                          "can join open online brackets on start.gg or Battlefy, local game-store nights and college "
                          "esports leagues. Most open events let anyone sign up, often for free.")],
     "ask": ""},
    {"id": "ent.events.card_game_tournaments",
     "any": _TOURNEY + ["prerelease", "prereleases", "friday night magic", "pro tour", "regionals", "nationals",
                        "worlds"],
     "also": [["pokemon card*", "pokemon tcg", "pokemon trading card*", "magic the gathering", "mtg", "yu gi oh",
               "yugioh", "trading card game*", "card game", "card games", "lorcana", "tcg"], _INFO],
     "not": _PREP + ["video game*", "board game*", "poker", "blackjack", "casino*"],
     "weight": 0.1,
     "answers": [_yes("Yes,", "trading card games have big tournament scenes. Pokemon runs league nights plus regional, "
                          "international and world championships, Magic: The Gathering goes from Friday Night Magic at "
                          "local game stores up to the Pro Tour, and Yu-Gi-Oh! has its own championship series. Your local "
                          "game store is the place to start; most run weekly events for every level.")],
     "ask": ""},
    {"id": "ent.events.poker_tournaments",
     "any": _TOURNEY + ["world series of poker", "wsop"],
     "also": [["poker", "texas hold em", "hold em"], _INFO],
     "not": _PREP + ["video game*"],
     "weight": 0.1,
     "answers": [_yes("Yes,", "most casinos and card rooms run daily poker tournaments with buy-ins from about $20 to a few "
                          "hundred dollars, and the World Series of Poker in Las Vegas each summer has events anyone 21 or "
                          "older can enter. Where it's legal, sites like PokerStars and WSOP.com run online tournaments "
                          "around the clock, and many bars host free poker leagues.")],
     "ask": ""},
    # ---- festivals ----
    {"id": "ent.events.food_festivals",
     "any": ["food festival*", "food fest", "food fests", "food fair*", "culinary festival*", "street food festival*",
             "food truck festival*", "food truck rall*", "bbq festival*", "barbecue festival*", "chili cook off*",
             "taste of chicago", "food event*", "foodie event*", "foodie festival*"],
     "also": [_INFO],
     "not": _TIPS + ["vendor*", "sell", "selling", "booth", "stall", "permit*"],
     "weight": 0.15,
     "answers": [_yes("Yes,", "food festivals run all year, mostly from spring to fall. Big US ones include the Taste of "
                          "Chicago, Epcot's International Food & Wine Festival in Florida from late summer into fall and "
                          "the Memphis in May barbecue contest, and most cities hold food truck, barbecue and street-food "
                          "festivals. Your city's events calendar or Eventbrite lists the next ones near you.")],
     "ask": ""},
    {"id": "ent.events.food_festival_tips",
     "any": ["food festival*", "food fest", "food fests", "food fair*", "street food festival*", "food truck festival*",
             "taste of chicago", "bbq festival*", "barbecue festival*"],
     "also": [_TIPS + ["how do i", "how should i", "what should i", "make the most"]],
     "not": ["vendor*", "sell", "selling", "booth", "stall", "permit*"],
     "weight": 0.1,
     "answers": ["Go early or late to beat the lines, bring cash and a refillable water bottle, and wear comfy shoes. "
                 "Walk a full lap before you buy anything, share small plates with friends so you can try more "
                 "stalls, and check the map or app for the vendors you most want to hit."]},
    {"id": "ent.events.beer_festivals",
     "any": ["beer festival*", "beer fest", "beer fests", "beerfest*", "oktoberfest", "craft beer festival*",
             "great american beer festival"],
     "also": [_INFO],
     "not": _TIPS[:3] + ["vendor*", "brewery license*", "homebrew*"],
     "weight": 0.15,
     "answers": [_yes("Yes,", "beer festivals are everywhere. Oktoberfest in Munich is the world's biggest, running about 16 "
                          "days from late September into early October, the Great American Beer Festival in Denver shows "
                          "off US craft brewers every fall, and most cities have local craft beer fests in summer. A "
                          "ticket usually gets you a tasting glass and small pours, so eat first and plan a ride home.")],
     "ask": ""},
    {"id": "ent.events.wine_festivals",
     "any": ["wine festival*", "wine fest", "wine fests", "wine fair*", "wine event*", "wine tasting festival*",
             "food and wine festival*", "food and wine classic"],
     "also": [_INFO],
     "not": _TIPS[:3] + ["vendor*"],
     "weight": 0.15,
     "answers": [_yes("Yes,", "wine festivals run all year, especially around the grape harvest from late summer to fall: the "
                          "Food & Wine Classic in Aspen each June, Epcot's International Food & Wine Festival in Florida, "
                          "and harvest celebrations in Napa, Sonoma and regions like Bordeaux and Rioja. Local wineries "
                          "also host tasting days, so check your nearest wine trail or Eventbrite.")],
     "ask": ""},
    {"id": "ent.events.comedy_festivals",
     "any": ["comedy festival*", "comedy fest", "comedy fests", "stand up festival*", "stand up comedy festival*",
             "just for laughs"],
     "also": [_INFO],
     "not": _TIPS[:3],
     "weight": 0.15,
     "answers": [_yes("Yes,", "comedy festivals run all over the world: Just for Laughs in Montreal every July is the most "
                          "famous, the Edinburgh Festival Fringe in August has thousands of comedy shows, and the "
                          "Melbourne International Comedy Festival each autumn there is one of the biggest. Many cities "
                          "also hold smaller festivals with cheap tickets to up-and-coming comics.")],
     "ask": ""},
    {"id": "ent.events.fringe_festivals",
     "any": ["fringe festival*", "edinburgh fringe", "arts festival*", "theater festival*", "theatre festival*",
             "art festival*", "arts and crafts festival*", "street festival*"],
     "also": [_INFO],
     "not": _TIPS[:3] + ["vendor*", "booth", "sell", "selling"],
     "weight": 0.1,
     "answers": [_yes("Yes,", "the biggest is the Edinburgh Festival Fringe every August, the world's largest arts festival, "
                          "with thousands of theater, comedy, dance and music shows across the city. Adelaide, New York, "
                          "Toronto and many other cities hold their own fringe and arts festivals, with cheap tickets to "
                          "new work, and most towns have summer street and arts festivals listed on their events calendar.")],
     "ask": ""},
    {"id": "ent.events.renaissance_faires",
     "any": ["renaissance fair*", "renaissance faire*", "renaissance festival*", "ren fair*", "ren faire*",
             "ren fest*", "renfest*", "medieval fair*", "medieval festival*", "medieval faire*"],
     "also": [_INFO],
     "not": _TIPS[:3] + ["costume idea*", "outfit*"],
     "weight": 0.15,
     "answers": [_yes("Yes,", "renaissance faires run across the US, mostly on weekends from late spring to fall. Big ones "
                          "include the Texas Renaissance Festival near Houston in October and November, the Maryland "
                          "Renaissance Festival near Annapolis from late summer, and the Bristol Renaissance Faire near "
                          "Chicago in summer. Expect jousting, costumed performers, crafts, giant turkey legs and plenty "
                          "of visitors in costume.")],
     "ask": ""},
    {"id": "ent.events.balloon_festivals",
     "any": ["balloon festival*", "balloon fiesta*", "hot air balloon festival*", "balloon fest", "balloon fests",
             "balloon race*"],
     "also": [_INFO],
     "not": _TIPS[:3] + ["party", "birthday", "decoration*"],
     "weight": 0.15,
     "answers": [_yes("Yes,", "the biggest is the Albuquerque International Balloon Fiesta in New Mexico every October, where "
                          "around 500 hot air balloons lift off together at dawn. Others include the Great Reno Balloon "
                          "Race in September and the Bristol International Balloon Fiesta in England in August. Arrive "
                          "before sunrise for the mass ascension and dress in layers.")],
     "ask": ""},
]
