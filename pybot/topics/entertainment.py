"""Fallback topics: entertainment subtopics, one kind of ask each.

The area default (ent.general) and the broad topics (movies, tv, games, theater, streaming) live
in leisure.py. Most of those are lists of picks, which modules/fallback.py skips for fact asks,
so the records people ask about (highest-grossing film, best-selling game, longest-running show)
have their own topics here. Each keeps its parent's follow-up question, since knowledge and
examples answers close with it too. Format in pybot/topics/__init__.py."""

THEATER = ["broadway", "west end", "musical", "musicals", "theater", "theatre", "theaters", "theatres", "play",
           "plays", "opera", "ballet", "stage show*"]

TOPICS = [
    {"id": "ent.movie_records",
     "any": ["highest grossing", "box office record*", "biggest box office", "top grossing", "most successful",
             "most oscars", "most academy awards", "most awards", "best selling", "most money", "most expensive",
             "biggest movie*", "most watched"],
     "also": [["movie", "movies", "film", "films", "cinema", "box office", "oscar*", "academy award*"]],
     "fact": "Avatar (2009) is the highest-grossing film of all time, at about $2.9 billion worldwide, followed by Avengers: Endgame, Avatar: The Way of Water and Titanic. Ben-Hur, Titanic and The Lord of the Rings: The Return of the King share the record for the most Oscars, 11 each.",
     "ask": "What genre are you in the mood for?"},
    {"id": "ent.game_records",
     "any": ["best selling", "most popular", "most played", "most sold", "of all time", "biggest", "most successful",
             "best console*", "best selling console*"],
     "also": [["video game", "video games", "game", "games", "gaming", "console", "consoles", "playstation", "xbox",
               "nintendo"]],
     "not": ["board game*", "card game*", "sport*", "football", "soccer", "basketball", "baseball", "olympic*"],
     "fact": "Minecraft is the best-selling video game of all time, with over 300 million copies, followed by Grand Theft Auto V and Tetris, while Fortnite and Roblox draw the most players today. The PlayStation 2 is the best-selling console ever, at about 160 million.",
     "ask": "Which console or platform do you play on?"},
    {"id": "ent.tv_records",
     "any": ["longest running", "most watched", "most episodes", "most seasons", "most emmys", "most popular",
             "highest rated", "of all time", "greatest", "best ever"],
     "also": [["tv", "television", "tv show*", "series", "sitcom*", "show", "shows"]],
     "not": THEATER + ["movie*", "film*", "podcast*", "game*"],
     "fact": "The Simpsons is the longest-running American scripted TV series, on the air since 1989 with over 750 episodes. The most-watched episode in US history is the 1983 finale of M*A*S*H, with about 106 million viewers, and Breaking Bad and The Sopranos often top best-ever lists.",
     "ask": "Do you like comedy, drama or something lighter?"},
    {"id": "ent.theater_etiquette",
     "any": ["etiquette", "first time", "first show", "what to wear", "what should i wear", "dress code", "dress up",
             "how to behave", "manners", "applaud*", "clap", "clapping", "phone", "intermission", "arrive",
             "late", "rules"],
     "also": [THEATER],
     "tip": "Arrive 20 to 30 minutes early, switch your phone fully off, and stay quiet and seated during the performance; applaud after songs or scenes and at the curtain call. Smart-casual clothes are fine for most shows, and unwrap any sweets before it starts.",
     "ask": "What are you going to see?"},
]

BACKSTAGE = ("Backstage is mostly corridors, dressing rooms, a catering area and production offices, busy with "
             "crew rather than parties; artists rest, warm up and do meet-and-greets there. Fans usually get in "
             "through VIP or meet-and-greet packages, radio contests or a pass from the artist's team.")
CONCERT = ["concert", "concerts", "gig", "gigs", "show", "shows", "tour", "live music"]

TOPICS += [
    {"id": "ent.festivals",
     "any": ["music festival*", "festival*"],
     "also": [["music", "band*", "lineup*", "line up", "coachella", "glastonbury", "lollapalooza", "bonnaroo",
               "tomorrowland", "headliner*", "wristband*", "stage*", "edm", "rock", "camping"]],
     "not": ["film festival*", "food festival*", "festival of lights", "diwali", "lantern*"],
     "tip": "Famous music festivals include Glastonbury in England, Coachella in California, Lollapalooza in Chicago, Tomorrowland in Belgium and Primavera Sound in Barcelona. Most run three days; buy early-bird tickets, plan which stages you'll catch, and pace yourself with water and breaks.",
     "ask": "Who are you hoping to see?"},
    {"id": "ent.backstage",
     "any": ["backstage", "behind the scenes", "meet and greet*", "meet the band", "meet the artist", "vip pass*",
             "green room"],
     "also": [CONCERT + ["band*", "singer*", "artist*", "musician*", "festival*", "theater", "theatre"]],
     "tip": BACKSTAGE,
     "fact": BACKSTAGE,
     "ask": "Who would you love to meet?"},
    {"id": "ent.concert_tickets",
     "any": ["ticket", "tickets", "presale*", "resale", "ticketmaster", "stubhub", "sold out", "seats"],
     "also": [CONCERT + ["festival*", "band*", "singer*"]],
     "tip": "Buy from the official seller, usually Ticketmaster, AXS or the venue, and sign up for the artist's presale, since the best seats go first. If it sells out, use resale with a buyer guarantee, like StubHub or verified fan resale, and never pay a stranger by bank transfer.",
     "ask": "Who are you going to see?"},
    {"id": "ent.concert_outfit",
     "any": ["wear", "wearing", "what to wear", "outfit*", "dress", "clothes", "shoes", "bring", "what to bring",
             "what should i bring", "what should i wear", "bag", "bags"],
     "also": [["concert", "concerts", "gig", "gigs"]],
     "not": ["festival*"],
     "tip": "Wear comfortable, broken-in shoes and light layers you can tie around your waist, since venues get hot once the crowd fills in; jeans and a band T-shirt are always safe. Bring earplugs, ID and a charged phone in a small bag that fits the venue's bag policy.",
     "ask": "Who are you going to see?"},
]

YESNO = {
    "ent.tv": {
        "worth:netflix|hulu|disney|max|hbo|prime video|paramount|peacock|apple tv|streaming|subscription*": "Yes, if "
            "you watch it most weeks: one service costs about $8 to $23 a month, less than a couple of movie "
            "tickets. Many people rotate, subscribing for a month or two to binge a show, then switching.",
    },
}
