"""Who does what in theater, how competitive board gaming and game stories work, food festivals and the top
superhero film: "What is the role of a theater director?", "What does a stage manager do?", "Are there board
game tournaments?", "What makes a good video game story?", "Are there any food festivals coming up?", "What's
the most popular superhero movie?". These asks got theater history, the 0.01 fallback, a list of story games,
dish ideas or a list of superhero films. Theater history and superstitions are stage_facts.py's; lists of
games and films are the lists' and qualified.py's."""

_THEATER = ["theater*", "theatre*", "play", "plays", "musical*", "stage", "broadway", "west end", "drama",
            "production*", "show", "shows"]
_ROLE = ["role", "roles", "do", "does", "job", "jobs", "responsib*", "what is", "what does", "duties", "duty",
         "mean", "purpose", "in charge"]

ENTRIES = [
    {"id": "ent.scene_facts.theater_director",
     "any": ["director", "directors", "directing", "direction"],
     "also": [_THEATER, _ROLE],
     "not": ["film*", "movie*", "music director*", "musical director*", "casting director*", "artistic director*",
             "funeral director*", "director of marketing", "director of sales", "director of operations",
             "director of finance", "director of photography", "director of hr", "managing director*",
             "board of directors", "directions to",
             "which direction", "career direction", "stage directions"],
     "answers": ["A theater director is the show's artistic leader, who interprets the script, casts the actors, "
                 "plans where everyone moves on stage (the blocking) and rehearses the cast until the performances "
                 "land. The director also works with the set, lighting, costume and sound designers so the whole "
                 "production tells one story, then hands each performance over to the stage manager once it "
                 "opens."],
     "ask": ""},
    {"id": "ent.scene_facts.stage_manager",
     "any": ["stage manager*", "stage management"],
     "also": [_ROLE],
     "answers": ["A stage manager runs the show once it opens: in rehearsals they keep the schedule, note every "
                 "move and prop in the prompt book and pass notes between the director and designers, and during "
                 "performances they call every light, sound and scene cue over a headset from backstage. They're "
                 "first in and last out, and they keep the show the same night after night."],
     "ask": ""},
    {"id": "ent.scene_facts.theater_producer",
     "any": ["producer", "producers", "producing"],
     "also": [_THEATER, _ROLE],
     "not": ["film*", "movie*", "music producer*", "record*", "beat*", "tv", "television", "podcast*", "song*",
             "album*", "hip hop", "rap", "youtube", "egg*", "milk", "dairy", "farm*", "oil", "energy", "country"],
     "answers": ["A theater producer is the business lead of a show: they secure the rights to the script, raise "
                 "the money from investors, hire the director and creative team, book the theater and run the "
                 "marketing and ticket sales. A new Broadway musical can cost $10 million to $25 million to put "
                 "on, and the producer answers to the investors if it closes early."],
     "ask": ""},
    {"id": "ent.scene_facts.theater_jobs",
     "any": ["jobs", "careers", "roles", "positions", "crew jobs", "crew roles", "behind the scenes jobs",
             "jobs behind the scenes", "work behind the scenes", "people who work in theater"],
     "also": [["theater*", "theatre*", "broadway", "backstage", "behind the scenes", "stage crew*", "a play",
               "a musical"],
              ["what", "which", "types", "kinds", "besides", "other than", "apart from", "options", "different",
               "are there", "list"]],
     "not": ["film*", "movie*", "tv", "television", "restaurant*", "hospital*", "operating theater*",
             "acting job*", "acting role*", "audition*", "get cast", "land a role", "land roles", "lead role*"],
     "answers": ["Theater runs on far more than actors: the director shapes the show, the producer raises the "
                 "money and hires the team, the stage manager runs every performance, and designers create the "
                 "sets, lighting, sound and costumes. Backstage, carpenters, stagehands, wardrobe and props crews "
                 "and the sound and lighting operators make it all work each night."],
     "ask": ""},
    {"id": "ent.scene_facts.board_game_tournaments",
     "any": ["tournament*", "competition*", "championship*", "competitive", "compete", "competing", "league*",
             "contest*"],
     "also": [["board game*", "boardgame*", "tabletop", "catan", "scrabble", "monopoly", "carcassonne",
               "game store*", "game cafe*", "card game*", "magic the gathering"]],
     "not": ["video game*", "esport*", "e sport*", "fortnite", "league of legends", "valorant", "poker", "sports",
             "football", "soccer", "basketball", "design contest*", "design competition*", "kickstarter"],
     "answers": ["Yes, competitive board gaming is a real scene: Catan, Carcassonne and Monopoly have held world "
                 "championships with national qualifiers, Scrabble has rated clubs and tournaments through NASPA "
                 "and WESPA, and chess has rated events most weekends. Local game stores and board game cafes run "
                 "regular tournament nights, and conventions like Gen Con and UK Games Expo host dozens of events."],
     "ask": ""},
    {"id": "ent.scene_facts.game_story",
     "any": ["good story", "great story", "good stories", "great stories", "good narrative", "great narrative",
             "storytelling", "story telling", "narrative*", "makes a story", "story good", "a good plot",
             "story great", "game story", "game stories", "games story", "story in a game", "story in games",
             "story of a game", "game plot*", "game narrative*", "game writing", "video game story",
             "video game stories"],
     "also": [["video game*", "game", "games", "gaming", "rpg*"],
              ["what makes", "how do", "how does", "why", "what is", "what are", "important", "elements", "key",
               "makes", "make"]],
     "not": ["best", "recommend*", "suggest*", "list", "examples", "which games", "what games", "some games",
             "good games", "great games", "games with", "games that have", "games to play",
             "board game*", "bedtime", "kids story", "write a story for"],
     "answers": ["A good video game story makes you care about the characters and lets your choices matter: the "
                 "plot sets a clear goal and real stakes, and the best ones tell it through play itself, in the "
                 "world, the missions and the moments you control, not only in cutscenes. Strong pacing, a "
                 "memorable world and gameplay that fits the story's themes, as in The Last of Us or Red Dead "
                 "Redemption 2, tie it together."],
     "ask": ""},
    {"id": "ent.scene_facts.food_festivals",
     "any": ["food festival*", "food fest", "food fests", "food and wine festival*", "food fair*",
             "food truck festival*", "culinary festival*", "food events"],
     "also": [["festival*", "fest", "fests", "fair*", "events", "happening", "soon", "near me", "this year",
               "any", "famous", "best", "popular", "biggest", "upcoming"]],
     "not": ["vendor*", "sell", "selling", "booth", "my food truck", "organize", "organizing", "host", "hosting",
             "start a", "sick", "food poisoning", "allerg*"],
     "answers": ["Food festivals run all year, with the biggest in summer and fall: Taste of Chicago, the Maine "
                 "Lobster Festival in August and EPCOT's International Food & Wine Festival from late summer, plus "
                 "barbecue and chili cook-offs, food truck rallies and harvest fairs in most cities. For what's on "
                 "near you soon, check Eventbrite, your city's tourism site or local news event calendars."],
     "ask": ""},
    {"id": "ent.scene_facts.top_superhero_movie",
     "any": ["most popular", "highest grossing", "biggest", "most successful", "number one", "top grossing",
             "most watched", "most famous", "most loved", "best selling"],
     "also": [["superhero*", "super hero*", "marvel", "mcu", "avengers", "comic book movie*", "comic book film*"],
              ["movie", "movies", "film", "films", "one", "of all time", "ever"]],
     "not": ["character*", "comic book* to read", "show", "shows", "series", "game*", "costume*", "toy*",
             "actor*", "actress*", "villain*"],
     "weight": 0.05,
     "answers": ["Avengers: Endgame (2019) is the most popular superhero movie: it's the highest-grossing one ever, "
                 "at about $2.8 billion worldwide, ahead of Avengers: Infinity War and Spider-Man: No Way Home. "
                 "With critics, The Dark Knight is usually ranked the best."],
     "ask": ""},
]
