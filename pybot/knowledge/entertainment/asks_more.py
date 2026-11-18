"""Second round-4 batch (task #669): outing details (birthday perks, tattoos and phones at water parks,
obstructed-view seats, festival volunteering, dogs at festivals, bags at the theater, previews, kabuki
and noh), screen asks (psychological thrillers, coming-of-age films, 4DX, sensory-friendly screenings,
bullet time, movie explosions, docuseries, whether a famous show is worth it, how long a binge takes),
game asks (genre names, skippable cutscenes, how esports teams make money, tournament prizes), social
etiquette (posting people without asking, sharing screenshots, how soon to reply) and group or private
music lessons. Each needs its own ask words, so a title or place alone never fires."""

_WATER = ["water park*", "waterpark*", "water slide*", "waterslide*", "lazy river", "wave pool*", "typhoon lagoon",
          "blizzard beach", "volcano bay", "aquatica", "hurricane harbor", "great wolf lodge", "kalahari",
          "schlitterbahn", "wet n wild"]
_PARK = ["amusement park*", "theme park*", "park", "parks", "disney*", "disneyland", "magic kingdom", "epcot",
         "universal", "universal studios", "six flags", "cedar point", "busch gardens", "seaworld", "legoland",
         "knott's", "knotts", "dollywood", "kings island", "carowinds", "hersheypark", "kennywood", "park's"] + _WATER
_LIVE_THEATER = ["broadway", "west end", "a play", "the play", "a musical", "the musical", "musicals", "opera",
                 "ballet", "playhouse", "live theater", "live theatre", "off broadway", "theater", "theatre",
                 "theaters", "theatres"]
_WHAT = ["what is", "what are", "what does", "what do", "mean", "means", "meaning", "definition", "define", "explain",
         "what makes", "difference", "examples", "example", "like what", "kind of game", "type of game",
         "what exactly", "never heard", "what counts", "how is"]

# (names, verdict) rows for "Is <show> worth watching?"; Breaking Bad's spinoff, Game of Thrones' ending,
# The Wire and The Office have their own entries.
_WORTH = [
    (("succession",),
     "Yes, if you like sharp, dark comedy-drama: Succession follows the Roy family fighting over their media empire "
     "across four seasons, with brutal, funny writing and a superb cast led by Brian Cox and Jeremy Strong. The "
     "characters are awful on purpose, so give it three or four episodes; it won the Emmy for best drama three times "
     "and has a widely praised ending."),
    (("the sopranos", "sopranos"),
     "Yes, it still holds up: The Sopranos, about New Jersey mob boss Tony Soprano juggling his crime family, his real "
     "family and his therapist, kicked off the modern era of prestige TV, and its writing and James Gandolfini's "
     "performance feel as sharp today. It runs six seasons, mixes dark comedy with real tension, and is best watched "
     "without looking up the famous final scene."),
    (("mad men",),
     "Yes, if you like slow, character-driven drama: Mad Men follows 1960s ad man Don Draper over seven seasons, with "
     "gorgeous period detail, sharp writing and Jon Hamm superb in the lead. It's more about people than plot, so give "
     "it a few episodes; it won the Emmy for best drama four years running."),
    (("lost",),
     "Yes, for the ride: Lost, about plane-crash survivors on a mysterious island, has gripping characters, big "
     "cliffhangers and some of TV's best early seasons. Fans still argue about how the final season wraps up the "
     "mysteries, so watch it for the characters rather than expecting every answer."),
    (("stranger things",),
     "Yes, especially if you like 80s nostalgia: Stranger Things mixes small-town kids, government secrets and monsters "
     "from the Upside Down, with a great young cast and lots of heart. Season 1 is the tightest, and later seasons get "
     "bigger and longer, but most fans think the whole run is worth it."),
    (("the crown",),
     "Yes, if you like lavish historical drama: The Crown follows Queen Elizabeth II's reign from the 1940s on, "
     "recasting the royals every two seasons, with superb acting and production. Much of it is dramatized, so treat it "
     "as drama rather than history; the first two seasons with Claire Foy are often called the best."),
    (("ozark",),
     "Yes, if you like tense crime drama: Ozark follows financial adviser Marty Byrde, played by Jason Bateman, "
     "laundering money for a cartel in the Missouri Ozarks, with Julia Garner's Emmy-winning Ruth as the standout. It's "
     "dark and slow-burning, and Breaking Bad fans usually love it."),
    (("peaky blinders",),
     "Yes, if you like stylish gangster drama: Peaky Blinders follows Tommy Shelby's crime family in 1920s Birmingham, "
     "England, over six seasons, with Cillian Murphy magnetic in the lead and a great modern rock soundtrack. The "
     "accents take an episode or two to get used to, so turn on subtitles."),
    (("severance",),
     "Yes: Severance is a gripping, darkly funny mystery about office workers whose memories are surgically split "
     "between work and home, with striking design and one of TV's best season finales. It starts slowly and strangely, "
     "so give it two or three episodes; most viewers are hooked by then."),
    (("the bear",),
     "Yes, especially the first two seasons: The Bear follows a fine-dining chef who comes home to Chicago to run his "
     "late brother's sandwich shop, with chaotic kitchen scenes, great acting and short episodes. Later seasons slow "
     "down and split fans, but the early ones are widely loved and won a pile of Emmys."),
    (("yellowstone",),
     "Yes, if you like big Western family drama: Yellowstone follows Kevin Costner's John Dutton defending Montana's "
     "largest ranch, with beautiful landscapes, soapy feuds and violent twists. It's more melodrama than prestige TV, "
     "but fans of the genre binge it happily, and it has several spinoffs, like 1883 and 1923."),
    (("dexter",),
     "Yes, at least the first four seasons: Dexter, about a Miami blood-spatter analyst who secretly kills other "
     "killers, is gripping and darkly funny and peaks with season 4's Trinity Killer. Later seasons dip and the "
     "original finale is widely disliked, so many fans stop after season 4 or follow it with Dexter: New Blood."),
    (("house of the dragon",),
     "Yes, if you liked Game of Thrones: House of the Dragon is a prequel set about 170 years earlier, following the "
     "Targaryen family's civil war, with strong acting, plenty of dragons and big political drama. Season 1 jumps ahead "
     "in time and recasts characters, so stick with it past the early episodes."),
    (("the last of us",),
     "Yes, even if you haven't played the game: HBO's The Last of Us follows smuggler Joel and teenager Ellie across a "
     "post-pandemic America, with Pedro Pascal and Bella Ramsey superb, and episode 3 is one of the best hours of "
     "recent TV. It's more about people than zombies, and it stays close to the game while expanding it."),
    (("breaking bad",),
     "Yes, it's one of the best shows ever made: Breaking Bad follows chemistry teacher Walter White turning into a drug "
     "kingpin over five seasons, with tight plotting and Bryan Cranston brilliant in the lead. Season 1 is short and a "
     "little slower, so give it until season 2, when it really takes off."),
    (("friends",),
     "Yes, it still works as easy comfort TV: Friends follows six twenty-somethings in New York over ten seasons, with "
     "quick jokes, lovable characters and Ross and Rachel's on-off romance. Some jokes feel dated now, but its warmth "
     "makes it one of the most rewatched sitcoms ever."),
    (("downton abbey",),
     "Yes, if you like cozy period drama: Downton Abbey follows the aristocratic Crawley family and their servants in "
     "an English country house from 1912 into the 1920s, with romance, scandal and Maggie Smith's withering one-liners. "
     "It's gentle and soapy, and three films follow the six seasons."),
    (("fargo",),
     "Yes: Fargo is an anthology, so each season is a new crime story in the snowy Midwest with a new cast, full of "
     "dark humor in the spirit of the Coen brothers' film. Seasons 1 and 2 are the most loved, and you can start with "
     "either."),
    (("true detective",),
     "Season 1 is a must: Matthew McConaughey and Woody Harrelson play detectives hunting a ritual killer in Louisiana, "
     "with haunting atmosphere and writing. It's an anthology, so later seasons tell new stories with new casts; season "
     "3, with Mahershala Ali, is the next best."),
    (("the boys",),
     "Yes, if you like dark, violent satire: The Boys imagines superheroes as corrupt celebrities owned by a "
     "corporation, with Antony Starr's terrifying Homelander and a gang of vigilantes trying to expose them. It's very "
     "graphic and crude, so not for everyone, but sharp and funny."),
    (("ted lasso",),
     "Yes, especially if you want something warm: Ted Lasso follows an American football coach hired to manage an "
     "English soccer team, with kind, funny writing and a great ensemble. Season 1 is the most loved; later seasons get "
     "longer and more dramatic."),
    (("schitt's creek", "schitts creek"),
     "Yes: Schitt's Creek follows a rich family who lose everything and move to a small town they once bought as a "
     "joke, and it gets better every season, ending with a record-breaking Emmy sweep in 2020. Give it at least four or "
     "five episodes, since season 1 is the weakest."),
    (("the walking dead", "walking dead"),
     "The early seasons are great: The Walking Dead follows sheriff Rick Grimes and other survivors after a zombie "
     "outbreak, with tense first seasons, especially 1, 2 and 4. It runs 11 seasons and many fans feel it drags later "
     "on, so it's fine to stop when it stops grabbing you."),
    (("black mirror",),
     "Yes, and you can start anywhere, since each episode is a standalone story about technology gone wrong. Good first "
     "episodes are 'San Junipero', 'The Entire History of You', 'Nosedive' and 'USS Callister'."),
]

# (names, title, episodes, hours) rows for "How long would it take to binge <show>?"
_BINGE = [
    (("the office",), "The Office (US)", "201", 74),
    (("friends",), "Friends", "236", 85),
    (("parks and rec", "parks and recreation"), "Parks and Recreation", "125", 46),
    (("brooklyn nine nine", "brooklyn 99", "b99"), "Brooklyn Nine-Nine", "153", 56),
    (("how i met your mother", "himym"), "How I Met Your Mother", "208", 76),
    (("big bang theory",), "The Big Bang Theory", "279", 93),
    (("seinfeld",), "Seinfeld", "180", 66),
    (("breaking bad",), "Breaking Bad", "62", 49),
    (("game of thrones",), "Game of Thrones", "73", 70),
    (("the sopranos", "sopranos"), "The Sopranos", "86", 80),
    (("the wire",), "The Wire", "60", 60),
    (("gilmore girls",), "Gilmore Girls", "153", 112),
    (("grey's anatomy", "greys anatomy"), "Grey's Anatomy", "more than 400", 320),
    (("supernatural",), "Supernatural", "327", 230),
    (("lost",), "Lost", "121", 87),
    (("mad men",), "Mad Men", "92", 72),
    (("schitt's creek", "schitts creek"), "Schitt's Creek", "80", 29),
    (("succession",), "Succession", "39", 39),
    (("the simpsons", "simpsons"), "The Simpsons", "more than 750", 280),
    (("modern family",), "Modern Family", "250", 90),
    (("the walking dead", "walking dead"), "The Walking Dead", "177", 130),
    (("downton abbey",), "Downton Abbey", "52", 45),
]

# (names, definition) rows for game genres the other tables lack.
_GENRES = [
    (("immersive sim*",),
     "An immersive sim is a first-person game built from systems you can combine freely, so every problem has many "
     "solutions: sneak, hack, fight, talk your way through or use physics and powers in ways nobody scripted. Deus Ex, "
     "Dishonored, Prey (2017) and System Shock are the classics."),
    (("visual novel*",),
     "A visual novel is an interactive story told mostly through text over character art and backgrounds, with music "
     "and occasional choices that branch the plot toward different endings. Doki Doki Literature Club, Phoenix Wright: "
     "Ace Attorney, Steins;Gate and Danganronpa are popular examples."),
    (("extraction shooter*",),
     "An extraction shooter drops you into a map with your gear to grab loot and then reach an exit before time runs "
     "out; if you die, you lose everything you brought in. Escape from Tarkov made it popular, and Hunt: Showdown and "
     "Arc Raiders work the same way."),
    (("4x", "4x game*", "4x strategy"),
     "4X stands for explore, expand, exploit and exterminate: strategy games where you grow a civilization or space "
     "empire from one city into a world power through exploration, building, diplomacy and war. Civilization, "
     "Stellaris, Humankind and Endless Space are the best-known."),
    (("looter shooter*",),
     "A looter shooter mixes a shooter with RPG-style loot: enemies drop guns and gear with random stats and rarities, "
     "so you keep running missions to find better ones. Borderlands, Destiny 2, The Division and Warframe are the big "
     "examples."),
    (("walking sim*", "walking simulator*"),
     "A walking simulator is a story-driven exploration game with little or no combat or puzzles: you wander a place "
     "and piece together its story from objects, notes and voices. Gone Home, Firewatch, What Remains of Edith Finch and "
     "Dear Esther are the classics, and the name began as a joke but stuck."),
    (("survival horror",),
     "Survival horror games run on scarcity and fear: little ammo or healing, a vulnerable hero and enemies you often "
     "have to avoid rather than fight. Resident Evil, Silent Hill, Dead Space and Alien: Isolation are the classics."),
    (("survival game*", "survival crafting", "crafting game*"),
     "A survival game drops you in a hostile world where you gather resources, craft tools, build shelter and manage "
     "hunger, thirst and health to stay alive. Minecraft's survival mode, Valheim, The Forest, Don't Starve and "
     "Subnautica are popular examples."),
    (("deckbuilder*", "deck building game*"),
     "A deckbuilder is a game where building your deck during play is the main challenge: you start with a weak deck "
     "and add better cards and combos as you go. Slay the Spire and Balatro are video game favorites, and Dominion "
     "started the genre as a board game in 2008."),
    (("city builder*", "city building game*"),
     "A city builder puts you in charge of growing a settlement: zoning land, laying roads, providing water, power and "
     "services, and balancing the budget as the population grows. SimCity, Cities: Skylines, Frostpunk and Anno are "
     "well-known examples."),
    (("tower defense", "tower defence"),
     "In a tower defense game, waves of enemies march along a path while you place and upgrade towers to stop them "
     "before they reach your base. Bloons TD, Kingdom Rush and Plants vs. Zombies are the classics."),
    (("hero shooter*",),
     "A hero shooter is a team shooter where each player picks a character with unique abilities and a role, like "
     "tank, damage or support, so teamwork matters as much as aim. Overwatch 2, Valorant, Apex Legends and Marvel "
     "Rivals are the big ones."),
    (("gacha", "gacha game*"),
     "A gacha game is a free-to-play game where you spend in-game currency, often bought with real money, on random "
     "draws for characters or items, like a capsule-toy machine. Genshin Impact, Honkai: Star Rail and Fire Emblem "
     "Heroes are popular examples, and rare pulls have low odds, so spending can add up."),
    (("rhythm game*",),
     "A rhythm game has you press buttons, tap or move in time with music, scoring points for accuracy as notes "
     "scroll toward you. Guitar Hero, Beat Saber, Dance Dance Revolution and Just Dance are popular examples."),
]


def _named(turn, rows):
    """The first row whose name is in the ask clause ("I loved Breaking Bad. Is Ozark worth it?" is about
    Ozark), else the first row named anywhere in the message, else None."""
    ask = " " + (turn.focus or "") + " "
    for text in (ask, turn.padded):
        for row in rows:
            if any((" " + n + " ") in text for n in row[0]):
                return row
    return None


def _worth(turn, ctx):
    row = _named(turn, _WORTH)
    return row[1] if row else ""


def _binge(turn, ctx):
    row = _named(turn, _BINGE)
    if not row:
        return ""
    _, title, eps, hours = row
    weeks = max(1, int(round(hours / 14.0)))
    return ("%s runs %s episodes, about %d hours in all, so it takes roughly %s nonstop, or about %d weeks at two "
            "hours a night. Plan breaks between seasons and skip the recaps and credits to save time."
            % (title, eps, hours, _days(hours), weeks))


def _days(hours):
    days = hours / 24.0
    if days < 1.5:
        return "a day and a half" if days > 1.2 else "a full day"
    return "%d days" % int(round(days))


def _genre(turn, ctx):
    from ..entertainment import _match_first
    return _match_first(turn, _GENRES)


ENTRIES = [
    {"id": "ent.asks_more.park_birthday",
     "any": ["birthday*", "bday"],
     "also": [_PARK, ["free", "discount*", "deal*", "perk*", "special", "anything", "celebrate", "celebrating",
                      "do they", "get"]],
     "not": ["party", "parties", "host", "book", "gift*", "present*", "cake"],
     "weight": 0.2,
     "answers": ["Free entry is rare, but most parks make a fuss: at Disney and Universal, Guest Services gives you a free "
                 "'Happy Birthday' button so staff wish you a happy birthday all day, and some restaurants add a free "
                 "dessert if you mention it when you book. A few smaller parks and water parks run birthday deals, like "
                 "free or discounted entry on or around your birthday, so check the park's website or sign up for its "
                 "emails."],
     "ask": ""},
    {"id": "ent.asks_more.water_park_tattoo",
     "any": ["tattoo*", "new piercing", "piercing*"],
     "also": [_WATER + ["pool", "pools", "swim*", "slides"],
              ["can i", "safe", "okay", "ok", "go", "swim", "how long", "wait", "allowed", "should i", "is it"]],
     "not": ["remov*", "cover up a", "laser"],
     "weight": 0.2,
     "answers": ["It's best to wait: a new tattoo is an open wound, and soaking it in pool or lake water can cause an "
                 "infection and fade the ink, so most artists say no swimming for 2 to 4 weeks, until it's fully healed "
                 "and no longer peeling or scabbing. If you go anyway, stay out of the water, keep it covered from the "
                 "sun with loose clothing, and don't trust a waterproof bandage on the slides."],
     "ask": ""},
    {"id": "ent.asks_more.water_park_phone",
     "any": ["phone*", "valuables", "wallet*", "keys", "car keys", "cash"],
     "also": [_WATER, ["safe", "keep", "store", "where", "protect", "lose", "waterproof", "what do i do with",
                       "what to do with", "bring", "leave"]],
     "not": ["glasses", "contacts", "call", "app"],
     "weight": 0.2,
     "answers": ["Rent a locker near the entrance for your phone, wallet and keys, or keep your phone in a waterproof pouch "
                 "on a lanyard for photos, but zip it into a pocket or leave it with someone on the slides, since most "
                 "rides ban loose items. Bring one card or a little cash in a waterproof case, and some parks let you "
                 "pay with a wristband instead."],
     "ask": ""},
    {"id": "ent.asks_more.obstructed_view",
     "any": ["obstructed view", "limited view", "partial view", "restricted view", "side view", "obstructed",
             "view is blocked", "blocked view"],
     "also": [["ticket*", "seat*", "concert*", "show*", "theater", "theatre", "broadway", "arena*", "stadium*",
               "venue*", "section*"]],
     "weight": 0.2,
     "answers": ["It means something partly blocks your view of the stage, like a pillar, a sound or lighting tower, a "
                 "railing, or a sharp side angle, so you may miss part of the show or watch some of it on the screens. "
                 "That's why those seats are cheaper; the music sounds the same, so they can be a bargain if you mostly "
                 "want to be there. Look up your section on A View From My Seat before buying."],
     "ask": ""},
    {"id": "ent.asks_more.festival_volunteer",
     "any": ["volunteer*"],
     "also": [["festival*", "sundance", "tiff", "tribeca", "sxsw", "cannes", "glastonbury", "coachella", "bonnaroo"],
              ["how", "can i", "become", "sign up", "apply", "want to", "worth", "what do", "is it", "get", "free"]],
     "not": ["food bank", "shelter", "hospital", "church", "school"],
     "weight": 0.2,
     "answers": ["Most festivals recruit volunteers a few months ahead through a form on their website: you work a set "
                 "number of shifts as an usher, at ticketing, the info desk or guest services, and in return get free "
                 "entry, often with passes or vouchers for screenings or shows, a T-shirt and sometimes meals. Big film "
                 "festivals like Sundance, TIFF and Tribeca fill up fast, so apply early, and many music festivals "
                 "staff stewards through charities like Oxfam in exchange for a ticket."],
     "ask": ""},
    {"id": "ent.asks_more.dog_at_festival",
     "any": ["dog", "dogs", "puppy", "pet", "pets"],
     "also": [["festival*", "food fair*", "street fair*", "fair", "fairs"],
              ["bring", "take", "allowed", "can i", "can we", "okay", "ok", "dog friendly", "pet friendly"]],
     "not": ["dog show*", "hot dog*", "corn dog*", "service dog*", "pet show*", "film festival*"],
     "weight": 0.2,
     "answers": ["Check the festival's website first: many food and street festivals welcome leashed, friendly dogs, but "
                 "most music festivals and anything with big crowds or lots of alcohol ban pets, apart from service "
                 "animals. If dogs are allowed, go early before it gets crowded and hot, keep the leash short, bring "
                 "water and a bowl, watch for dropped food and skewers, and head home if your dog seems stressed."],
     "ask": ""},
    {"id": "ent.asks_more.theater_bag",
     "any": ["backpack*", "bag", "bags", "purse*", "handbag*", "luggage", "suitcase*", "large bag*"],
     "also": [_LIVE_THEATER, ["bring", "allowed", "take", "can i", "carry", "check", "policy", "rules", "size"]],
     "not": ["movie*", "cinema*", "concert*", "stadium*", "arena*", "festival*", "popcorn"],
     "weight": 0.2,
     "answers": ["Usually yes, if it's small: most Broadway and West End theaters search bags at the door and allow purses "
                 "and small backpacks, but large backpacks, suitcases and luggage aren't allowed, and many theaters "
                 "have no coat check to store them. Bring something that fits under your seat, since legroom is tight, "
                 "and leave bulky shopping at your hotel."],
     "ask": ""},
    {"id": "ent.asks_more.kabuki",
     "any": ["kabuki"],
     "not": ["syndrome", "makeup tutorial"],
     "weight": 0.2,
     "answers": ["Kabuki is traditional Japanese theater from the early 1600s, famous for bold makeup, elaborate costumes, "
                 "stylized acting and dramatic frozen poses called mie, with stories of history, love and revenge. Since "
                 "women were banned from it in 1629, all roles, including female ones, are played by men called "
                 "onnagata. You can still see it at Tokyo's Kabuki-za theater, where single-act tickets make a good "
                 "first taste."],
     "ask": ""},
    {"id": "ent.asks_more.noh",
     "any": ["noh", "noh theater", "noh theatre", "noh play*"],
     "also": [["theater", "theatre", "japan*", "play", "plays", "drama", "mask*", "what is", "kabuki"]],
     "weight": 0.2,
     "answers": ["Noh is Japan's oldest surviving theater, from the 1300s: slow, ritual-like drama performed by masked "
                 "actors in rich robes, with chanting, a small chorus and flute and drum music, usually telling stories "
                 "of ghosts, gods and warriors. Its spare, stylized movement is the opposite of kabuki's flashy style, "
                 "and short comic plays called kyogen are performed between pieces."],
     "ask": ""},
    {"id": "ent.asks_more.preview_performance",
     "any": ["preview*"],
     "also": [_LIVE_THEATER + ["show", "shows", "performance*"],
              ["what is", "what are", "what does", "mean", "means", "worth", "difference", "cheaper", "should i"]],
     "not": ["movie*", "trailer*", "netflix", "film*", "game*", "app", "email*", "print"],
     "weight": 0.2,
     "answers": ["Previews are the first weeks of public performances before a show's official opening night, while the "
                 "creative team is still fine-tuning it, so scenes, songs and jokes can change from night to night, and "
                 "critics usually wait for opening night to review. Tickets are often a little cheaper, and you get to "
                 "see the show before almost anyone else."],
     "ask": ""},
    {"id": "ent.asks_more.psych_thriller",
     "any": ["psychological thriller*", "psychological horror"],
     "not": ["book*", "novel*"],
     "weight": 0.2,
     "answers": ["A psychological thriller gets its suspense from the mind rather than action: unreliable narrators, "
                 "paranoia, manipulation and characters whose grip on reality slips, with twists that change what you "
                 "thought you saw. Gone Girl, Shutter Island, Black Swan, The Silence of the Lambs and Memento are "
                 "classic examples."],
     "ask": ""},
    {"id": "ent.asks_more.coming_of_age",
     "any": ["coming of age"],
     "also": [["movie*", "film*", "story", "stories", "genre", "what is", "what makes", "mean", "show*", "tv"]],
     "not": ["book*", "novel*", "ceremony", "ceremonies", "tradition*", "bar mitzvah", "quinceanera"],
     "weight": 0.2,
     "answers": ["A coming-of-age film follows a young person, usually a teenager, through the experiences that push them "
                 "toward adulthood, like first love, friendship, family conflict and loss, so the real story is how "
                 "they change and figure out who they are. Stand by Me, The Breakfast Club, Lady Bird, Boyhood and Eighth "
                 "Grade are well-loved examples."],
     "ask": ""},
    {"id": "ent.asks_more.motion_seats",
     "any": ["4dx", "d box", "dbox", "screenx", "4d movie*", "4d cinema", "4d theater", "4d theatre", "4d screening*",
             "motion seats", "moving seats"],
     "also": [["worth", "fun", "good", "what is", "what are", "how", "difference", "like", "seats", "is it",
               "should i", "price", "cost*", "experience", "vs", "or"]],
     "weight": 0.2,
     "answers": ["4DX adds motion seats that tilt and shake with the action, plus wind, water spray, scents, fog and "
                 "flashing lights, so it's worth it as a fun ride for a big action or adventure film, but tiring and "
                 "distracting for anything dialogue-heavy, and it costs about $8 to $10 more than a regular ticket. "
                 "D-Box has motion seats only, and ScreenX extends the picture onto the side walls. Skip it if you get "
                 "motion sick."],
     "ask": ""},
    {"id": "ent.asks_more.sensory_friendly",
     "any": ["sensory friendly", "sensory sensitive", "autism friendly", "autistic", "autism", "sensory issues",
             "sensory processing", "relaxed screening*", "relaxed performance*", "sensory needs"],
     "also": [["movie theater*", "the movies", "cinema*", "theater*", "theatre*", "screening*", "broadway",
               "musical*", "performance*", "showing*"]],
     "weight": 0.2,
     "answers": ["Yes: AMC's Sensory Friendly Films, run with the Autism Society, show family films on select Saturday "
                 "mornings, plus some weekday evenings, with the lights up, the sound lower, no ads and freedom to move, "
                 "talk or sing. Many other cinemas, including UK chains, run 'autism-friendly' or 'relaxed' screenings, "
                 "and Broadway's Theatre Development Fund hosts autism-friendly performances of shows like The Lion "
                 "King."],
     "ask": ""},
    {"id": "ent.asks_more.bullet_time",
     "any": ["bullet time", "matrix effect", "matrix scene", "dodge the bullets", "dodging bullets", "dodges bullets"],
     "weight": 0.2,
     "answers": ["Bullet time in The Matrix used about 120 still cameras in a curve around Keanu Reeves on a green-screen "
                 "set, triggered one after another in a split second while he hung on wires, with movie cameras at "
                 "each end. Software blended the stills into a smooth sweep, so the camera seems to circle him while the "
                 "action almost freezes, and the rooftop background was added digitally."],
     "ask": ""},
    {"id": "ent.asks_more.movie_explosions",
     "any": ["explosion*", "blow up", "blowing up", "blown up", "fireball*", "pyrotechnic*", "pyro"],
     "also": [["movie*", "film*", "filmed", "set", "shoot*", "scene*", "hollywood", "tv", "action"],
              ["how", "safe", "safely", "do they", "real", "done", "fake"]],
     "not": ["firework*", "battery", "phone", "microwave", "pressure cooker", "volcano", "star*", "big bang",
             "population"],
     "weight": 0.2,
     "answers": ["Movie explosions are mostly fire, not blast: pyrotechnicians use small charges to throw fuels like "
                 "gasoline or naphtha into the air, making a big fireball with little shockwave, often with lightweight "
                 "breakaway debris like cork and balsa. Actors stay a rehearsed, safe distance away, stunt doubles wear "
                 "fire-retardant gel and suits for close shots, and many explosions are filmed separately and combined "
                 "with the actors digitally."],
     "ask": ""},
    {"id": "ent.asks_more.docuseries",
     "any": ["docuseries", "docu series", "documentary series", "docuserie"],
     "also": [_WHAT + ["good", "recommend*", "best", "watch"]],
     "weight": 0.2,
     "answers": ["A docuseries is a documentary told over several episodes instead of one film, so it can follow a true "
                 "story, person or event in depth, often with cliffhangers like a drama. True-crime hits like Making a "
                 "Murderer and The Jinx, sports series like Formula 1: Drive to Survive and The Last Dance, and nature "
                 "series like Planet Earth are well-known examples."],
     "ask": ""},
    {"id": "ent.asks_more.show_worth_it",
     "any": ["worth watching", "worth the hype", "worth starting", "still worth watching", "should i watch",
             "worth my time", "worth a watch", "live up to the hype", "should i start watching", "worth bingeing",
             "worth binging", "good show", "is it worth watching", "worth getting into", "worth sticking with"],
     "also": [[n for names, _ in _WORTH for n in names]],
     "not": ["better call saul", "el camino", "spinoff", "spin off", "prequel", "sequel", "reboot", "revival",
             "book*", "novel*", "game", "video game*", "the last of us part", "playstation", "ps5", "movie", "film",
             "musical", "broadway", "tour", "concert", "lost my", "lost weight", "lost a", "i lost", "we lost",
             "friends with", "my friends", "a friend", "friends and", "and friends", "my friend", "your friends",
             "friends who", "with friends", "our friends", "her friends", "his friends", "their friends",
             "new friends", "make friends", "the crown jewels", "dental crown*", "tooth"],
     "weight": 0.2,
     "answers": [_worth],
     "ask": ""},
    {"id": "ent.asks_more.binge_length",
     "any": ["how long would it take", "how long does it take", "how long to binge", "how many hours", "how long to watch",
             "how many days", "how long will it take", "total runtime", "how long would it take me",
             "how long is the whole", "hours of"],
     "also": [[n for names, _, _, _ in _BINGE for n in names],
              ["binge*", "watch*", "all of", "whole", "entire", "every episode", "all the episodes", "start to finish",
               "all seasons", "runtime", "finish"]],
     "not": ["book*", "read", "audiobook*", "lost weight", "i lost", "we lost", "lost sleep", "lost track",
             "have lost", "lost hours", "lost time", "my friends", "with friends", "game", "sleep"],
     "weight": 0.2,
     "answers": [_binge],
     "ask": ""},
    {"id": "ent.asks_more.game_genres",
     "any": [n for names, _ in _GENRES for n in names],
     "also": [_WHAT + ["game", "games", "genre*"],
              ["game", "games", "gaming", "genre*", "strategy", "steam", "pc", "console", "play*"]
              + [n for names, _ in _GENRES for n in names if n != "4x"]],
     "weight": 0.2,
     "answers": [_genre],
     "ask": ""},
    {"id": "ent.asks_more.skip_cutscenes",
     "any": ["cutscene*", "cut scene*", "cinematics"],
     "also": [["skip", "skippable", "skipping", "why", "too long", "long", "boring"]],
     "weight": 0.2,
     "answers": ["Because players often see the same scene more than once, after dying before a boss, replaying a level or "
                 "starting a new game, and sitting through it again is frustrating; others just want to get back to "
                 "playing. Most story-heavy games let you pause or skip and keep a codex, journal or recap so you can "
                 "catch up on the plot later, and some only allow skipping on a replay."],
     "ask": ""},
    {"id": "ent.asks_more.esports_team_money",
     "any": ["make money", "makes money", "earn money", "earn their money", "revenue", "profitable", "profit", "funded",
             "income", "money come from"],
     "also": [["esports team*", "esports organization*", "esports org*", "gaming team*", "gaming org*",
               "esports compan*", "team liquid", "faze", "faze clan", "100 thieves", "cloud9", "fnatic", "t1",
               "esports"]],
     "not": ["players make", "player make", "pro players", "pro gamers", "streamer*", "how much do"],
     "weight": 0.2,
     "answers": ["Mostly from sponsors: brands like Red Bull, Logitech, Mercedes-Benz and energy-drink and gaming-gear "
                 "makers pay to put their logos on jerseys and streams, usually the biggest share. Teams also earn from "
                 "league revenue sharing, prize money, merchandise, content creators and streamers on their roster, and "
                 "selling player contracts, though many big organizations still lose money."],
     "ask": ""},
    {"id": "ent.asks_more.tournament_prizes",
     "any": ["prize*", "win money", "prize money", "cash prize*", "trophy", "trophies", "what do you win",
             "what do winners get", "what can you win"],
     "also": [["board game*", "catan", "scrabble", "carcassonne", "ticket to ride", "monopoly", "tabletop"],
              ["tournament*", "championship*", "competition*", "event*", "win"]],
     "weight": 0.2,
     "answers": ["Mostly small prizes: local board game tournaments usually hand out trophies, gift cards, store credit or "
                 "new games, and the real reward is often a qualifying spot for a bigger event. National championships "
                 "for games like Catan, Carcassonne and Ticket to Ride send winners to the world championship, often "
                 "with travel covered, and big Scrabble events pay cash prizes in the thousands."],
     "ask": ""},
    {"id": "ent.asks_more.post_without_asking",
     "any": ["without asking", "without permission", "without their permission", "without consent",
             "without their consent", "without telling them", "without her permission", "without his permission",
             "without asking them", "without asking her", "without asking him"],
     "also": [["post*", "share*", "upload*", "tag*"], ["photo*", "picture*", "pic", "pics", "video*", "someone",
                                                     "friend*", "people"]],
     "not": ["screenshot*", "my kid*", "my child*", "my son", "my daughter", "copyright", "business", "logo",
             "stock photo*", "artist*"],
     "weight": 0.2,
     "answers": ["It's polite to ask first, especially for unflattering shots, photos of kids, or anything that shows where "
                 "someone lives or is right now. Group photos from public events are usually fine, but many people care "
                 "how they look online or keep a low profile for work or safety reasons, so a quick 'Mind if I post "
                 "this?' avoids hurt feelings, and take it down quickly if anyone asks."],
     "ask": ""},
    {"id": "ent.asks_more.share_screenshot",
     "any": ["screenshot*", "screen shot*", "screencap*", "screen cap*"],
     "also": [["private message*", "dm", "dms", "text", "texts", "message*", "chat*", "conversation*",
               "group chat*"],
              ["share", "sharing", "post", "posting", "send", "sending", "show", "showing", "okay", "ok", "rude",
               "allowed", "should i", "is it", "wrong"]],
     "not": ["how to take", "how do i take", "how do you take", "take a screenshot", "taking a screenshot",
             "scrolling screenshot", "keyboard", "windows", "mac", "chromebook"],
     "weight": 0.2,
     "answers": ["Usually not without asking: people write private messages expecting only you to see them, so sharing a "
                 "screenshot can break their trust, even if you crop out the name. Sharing something kind, like a "
                 "compliment, is fine with their okay, and keeping screenshots of harassment or threats to show a "
                 "moderator, a school or the police is always fine."],
     "ask": ""},
    {"id": "ent.asks_more.reply_timing",
     "any": ["wait before replying", "wait to reply", "wait to text back", "wait before texting back",
             "wait before responding", "wait to respond", "how long to reply", "how fast should i reply",
             "how quickly should i reply", "how soon should i reply", "how soon should i text", "reply too fast",
             "replying too fast", "text back too fast", "how long should i wait to text", "how long to wait to text",
             "respond too quickly", "reply too quickly", "texting back right away", "text back right away"],
     "not": ["email*", "job offer", "interview", "recruiter", "boss", "landlord", "customer*"],
     "weight": 0.2,
     "answers": ["There's no rule to follow: reply when you naturally have the time and something to say, which for "
                 "friends or someone you're dating is usually within a few hours. Waiting on purpose to seem less keen "
                 "tends to backfire, and matching the other person's pace and message length keeps things comfortable. "
                 "If you'll be a while, a quick 'Busy now, will message later!' helps."],
     "ask": ""},
    {"id": "ent.asks_more.group_or_private_lessons",
     "any": ["private or group", "group or private", "private lessons or group", "group lessons or private",
             "group lessons", "group classes", "group class", "private lessons vs", "one on one lessons",
             "private vs group", "group vs private", "private lesson or", "individual lessons", "group piano",
             "group guitar", "group music", "group violin", "group singing", "group drum*", "group ukulele"],
     "also": [["music", "piano", "guitar", "violin", "cello", "lesson*", "instrument*", "singing", "voice", "drum*",
               "ukulele", "flute"]],
     "not": ["swim*", "tennis", "golf", "dance", "math*", "tutor*", "ski*", "driving", "karate", "language*",
             "spanish", "french"],
     "weight": 0.2,
     "answers": ["For most kids, private lessons teach faster, since the teacher works at their pace and fixes habits "
                 "early, but group classes are cheaper, more social and great for young beginners under about 7 or for "
                 "testing interest. A common path is group classes first, then private lessons once they're keen, or a "
                 "mix: weekly private lessons plus a band, choir or ensemble."],
     "ask": ""},
]
