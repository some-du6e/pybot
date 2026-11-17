"""Entertainment trends narrower than pybot/trends/media.py's rows (task #142): a genre asked about
as "popular right now" ("What horror movies are popular right now?", "What sci-fi series are
trending?") should get picks from that genre, not the general film or TV list. Rank 3 beats the
rank-2 media.movies, media.tv and media.video_games rows."""

_NOT_LIVE_SHOWS = ["comedy club*", "stand up", "standup", "comedian*", "tickets", "tonight", "near me", "live comedy"]

TRENDS = [
    {"id": "media.reality_tv", "timely": True, "rank": 3,
     "any": ["reality tv", "reality show*", "reality television", "reality series", "reality program*",
             "reality competition*", "dating show*"],
     "not": ["virtual reality", "augmented reality"],
     "answer": "Reality shows that have been big lately include The Traitors, Love Island, Love Is Blind, "
               "Survivor, Beast Games, The Great British Bake Off and RuPaul's Drag Race. The Traitors is the one "
               "everyone's talking about, while Survivor and Bake Off are long-running favorites."},
    # ---- films by genre ----
    {"id": "media.horror_movies", "timely": True, "rank": 3,
     "any": ["horror movie*", "horror film*", "scary movie*", "scary film*", "horror flick*"],
     "answer": "Horror films people have loved lately include Sinners, Weapons, Nosferatu, 28 Years Later, The "
               "Substance, Longlegs and Final Destination Bloodlines. Sinners and Weapons are the big crowd-pleasers, "
               "and The Substance is the wild one everyone argues about."},
    {"id": "media.comedy_movies", "timely": True, "rank": 3,
     "any": ["comedy movie*", "comedy film*", "funny movie*", "funny film*", "movie comedies", "comedies to watch"],
     "answer": "Comedies people have enjoyed lately include The Naked Gun, Happy Gilmore 2, Freakier Friday, Hit Man, "
               "The Fall Guy and Deadpool & Wolverine, with Barbie still a favorite. For a guaranteed laugh with "
               "friends, The Naked Gun is the pick."},
    {"id": "media.action_movies", "timely": True, "rank": 3,
     "any": ["action movie*", "action film*", "action flick*", "action thriller*", "blockbuster*"],
     "answer": "Action films that have been big lately include Mission: Impossible - The Final Reckoning, F1, "
               "Superman, Jurassic World Rebirth, Furiosa, Deadpool & Wolverine and John Wick: Chapter 4, with Top "
               "Gun: Maverick still the one people rewatch."},
    {"id": "media.scifi_movies", "timely": True, "rank": 3,
     "any": ["sci fi movie*", "sci fi film*", "science fiction movie*", "science fiction film*", "scifi movie*",
             "scifi film*", "space movie*", "superhero movie*", "superhero film*", "marvel movie*"],
     "answer": "Sci-fi and superhero films people have loved lately include Dune: Part Two, Avatar: Fire and Ash, "
               "Alien: Romulus, Mickey 17, Superman and The Fantastic Four: First Steps. Dune: Part Two is the one to "
               "see on the biggest screen you can find."},
    {"id": "media.romance_movies", "timely": True, "rank": 3,
     "any": ["romantic comed*", "rom com*", "romcom*", "romance movie*", "romantic movie*", "romance film*",
             "romantic film*", "love stor*"],
     "not": ["book*", "novel*", "read*", "series", "show", "shows"],
     "answer": "Romantic films people have loved lately include Anyone But You, Materialists, The Idea of You, "
               "Challengers and Past Lives, plus the book adaptation It Ends With Us. Anyone But You is the easy, funny "
               "date-night pick, and Past Lives the one that stays with you."},
    {"id": "media.animated_movies", "timely": True, "rank": 3,
     "any": ["animated movie*", "animated film*", "animation movie*", "cartoon movie*", "pixar", "kids movie*",
             "family movie*", "movies for kids", "films for kids", "movie for kids", "children s movie*"],
     "answer": "Animated and family films that have been huge lately include KPop Demon Hunters, Zootopia 2, Inside "
               "Out 2, The Wild Robot, Moana 2, Flow and A Minecraft Movie. KPop Demon Hunters is the one kids can't "
               "stop singing, and The Wild Robot is a gem for all ages."},
    # ---- TV by genre ----
    {"id": "media.tv_comedy", "timely": True, "rank": 3,
     "any": ["comedy show*", "comedy series", "sitcom*", "funny show*", "comedy tv", "tv comed*"],
     "not": _NOT_LIVE_SHOWS,
     "answer": "Comedy series everyone's been watching lately include Abbott Elementary, The Studio, Hacks, Nobody "
               "Wants This, Only Murders in the Building and The Bear, with The Office and Friends still the comfort "
               "rewatches."},
    {"id": "media.tv_drama", "timely": True, "rank": 3,
     "any": ["drama series", "drama show*", "tv drama*", "dramas"],
     "not": ["crime drama*", "medical drama*", "legal drama*", "period drama*", "k drama*", "korean drama*",
             "teen drama*"],
     "answer": "Dramas people have been hooked on lately include Severance, The Last of Us, The White Lotus, The "
               "Pitt, Adolescence, Slow Horses and Shogun. Severance is the twisty one, and The Pitt is the gripping "
               "hospital show everyone recommends."},
    {"id": "media.tv_crime", "timely": True, "rank": 3,
     "any": ["crime show*", "crime series", "crime drama*", "thriller series", "thriller show*", "detective show*",
             "detective series", "mystery show*", "mystery series", "murder mystery show*", "spy show*", "spy series"],
     "answer": "Crime and mystery shows that have been big lately include Adolescence, Slow Horses, Only Murders in "
               "the Building, Reacher, The Day of the Jackal, Bad Sisters and Dexter: Resurrection, with Breaking Bad "
               "still the one people start next."},
    {"id": "media.tv_scifi", "timely": True, "rank": 3,
     "any": ["sci fi show*", "sci fi series", "science fiction show*", "science fiction series", "scifi show*",
             "scifi series", "fantasy show*", "fantasy series", "superhero show*", "superhero series"],
     "not": ["book*", "novel*", "read*"],
     "answer": "Sci-fi and fantasy series that have been big lately include Severance, Andor, Fallout, Silo, The Last "
               "of Us, House of the Dragon and Stranger Things, which wrapped up its final season. Andor and Severance "
               "are the critics' favorites."},
    # ---- games for kids ----
    {"id": "media.kids_games", "timely": True, "rank": 3,
     "any": ["video game*", "games", "game", "gaming"],
     "also": [["kids", "kid", "children", "child", "my son", "my daughter", "boys", "girls", "tweens", "kid friendly"]],
     "not": ["board game*", "card game*", "party game*", "outdoor*", "car", "road trip", "birthday", "educational",
             "learning", "math*", "reading", "sport*", "soccer", "football", "basketball", "baseball", "hockey"],
     "answer": "Video games kids have loved lately include Mario Kart World, Minecraft, Donkey Kong Bananza, Pokémon "
               "Legends: Z-A, Animal Crossing and Roblox, with Fortnite big among older kids. Mario Kart and "
               "Minecraft are the safest crowd-pleasers for younger players."},
]
