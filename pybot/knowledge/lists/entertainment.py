"""Games, movies, TV, shows, festivals and parks."""

LISTS = [
    {"id": "ent.board_games",
     "any": ["board game*", "tabletop game*", "family game*"],
     "not": ["video"],
     "answers": ["Catan, Ticket to Ride, Carcassonne, Pandemic and Codenames are some of the most popular "
                 "board games. Ticket to Ride and Codenames are the easiest to teach new players, Catan is "
                 "great for trading and strategy, and in Pandemic everyone works together as a team."]},
    {"id": "ent.card_games",
     "any": ["card game*"],
     "not": ["trading card*"],
     "answers": ["Classic card games include Uno, Go Fish and Crazy Eights for kids, Rummy, Hearts and Spades "
                 "for adults, and poker or blackjack if you like betting games. Exploding Kittens and Sushi Go! "
                 "are fun modern picks for a group, and Solitaire is the go-to when you are on your own."]},
    {"id": "ent.party_games",
     "any": ["party game*", "group game*", "games for parties", "games to play at a party"],
     "answers": ["Great party games are charades, Pictionary, Codenames, Telestrations, Two Truths and a Lie, "
                 "and Heads Up! on a phone. For a big group, Mafia or Werewolf works brilliantly and needs "
                 "nothing more than a few cards or slips of paper."]},
    {"id": "ent.video_game_genres",
     "any": ["genre*", "type of game", "types of game*", "kinds of game*", "kind of game"],
     "also": [["game", "games", "gaming", "video game*", "gamer"]],
     "not": ["board game*", "card game*"],
     "answers": ["Popular video game genres are action-adventure (The Legend of Zelda), role-playing games "
                 "(The Witcher 3, Final Fantasy), shooters (Call of Duty), sports (EA Sports FC), strategy "
                 "(Civilization), sandbox games (Minecraft), battle royale (Fortnite) and cozy life sims "
                 "(Stardew Valley). If you love stories, try an RPG; for quick fun with friends, a shooter "
                 "or Mario Kart."]},
    {"id": "ent.video_games",
     "any": ["video game*", "computer game*", "pc game*", "console game*", "switch game*",
             "playstation game*", "xbox game*", "game to play", "games to play", "new game", "mobile game*"],
     "not": ["board game*", "card game*", "party game*", "genre*"],
     "answers": ["Some hugely popular games that stay fun for years are Minecraft, The Legend of Zelda: "
                 "Breath of the Wild, Mario Kart 8 Deluxe, Stardew Valley, Fortnite, Red Dead Redemption 2 "
                 "and Elden Ring. For something relaxing, Stardew Valley is hard to beat; for playing with "
                 "friends, Mario Kart or Fortnite."],
     "now": "For this month's big releases, the Steam top sellers page or your console store's charts are the quickest check."},
    {"id": "ent.esports",
     "any": ["esport*", "e sport*", "competitive gaming", "pro gaming"],
     "answers": ["The biggest esports are League of Legends, Counter-Strike 2, Dota 2, Valorant and Fortnite, "
                 "with Rocket League and EA Sports FC for sports fans. The League of Legends World "
                 "Championship is the most-watched event, and you can stream most tournaments free on Twitch "
                 "or YouTube."]},
    {"id": "ent.movie_genres",
     "any": ["genre*", "type of movie", "types of movie*", "kinds of movie*", "kind of movie",
             "types of film*", "kinds of film*", "film genre*", "movie genre*"],
     "also": [["movie*", "film*", "cinema"]],
     "answers": ["The main movie genres are action, comedy, drama, thriller, horror, science fiction, fantasy, "
                 "romance, animation and documentary. For an easy crowd-pleaser pick an action comedy or an "
                 "animated film; for something gripping, a thriller like Gone Girl or a sci-fi film like "
                 "Inception."]},
    {"id": "ent.movies",
     "any": ["movie*", "film*"],
     "not": ["genre*", "festival*", "theater*", "theatre*", "snack*", "director*", "studio*",
             "streaming", "camera*", "actor*", "actress*"],
     "weight": -0.02,
     "answers": ["Modern favorites that almost everyone enjoys are The Shawshank Redemption, The Dark Knight, "
                 "Inception, Parasite, Spider-Man: Into the Spider-Verse, Top Gun: Maverick and Everything "
                 "Everywhere All at Once. Tell me your mood, funny, scary or feel-good, and I can narrow "
                 "it down."],
     "now": "For what's in theaters this week, Rotten Tomatoes or your local cinema's app shows the lineup."},
    {"id": "ent.family_movies",
     "any": ["movie*", "film*"],
     "also": [["family", "kids", "kid", "children", "animated", "animation", "pixar", "disney"]],
     "not": ["genre*", "festival*"],
     "answers": ["Great family movies include Toy Story, Finding Nemo, Coco, Frozen, The Incredibles, Paddington "
                 "2, Moana and Spider-Man: Into the Spider-Verse. Paddington 2 and Coco are wonderful for all "
                 "ages, and Pixar films reliably work for both kids and grown-ups."]},
    {"id": "ent.horror_movies",
     "any": ["movie*", "film*"],
     "also": [["horror", "scary", "spooky", "halloween"]],
     "not": ["genre*", "festival*"],
     "answers": ["Popular horror movies include The Shining, Get Out, Hereditary, A Quiet Place, The Conjuring, "
                 "It, Scream and Halloween. A Quiet Place and Scream are great if you want scares with fun; "
                 "Hereditary is for when you really want to be unsettled."]},
    {"id": "ent.comedy_movies",
     "any": ["movie*", "film*"],
     "also": [["comedy", "comedies", "funny", "laugh"]],
     "not": ["genre*", "festival*"],
     "answers": ["Comedies people love include Superbad, Bridesmaids, The Grand Budapest Hotel, Groundhog Day, "
                 "Monty Python and the Holy Grail, Mean Girls, Step Brothers and Paddington 2. Groundhog Day "
                 "and The Grand Budapest Hotel are funny and clever at the same time."]},
    {"id": "ent.christmas_movies",
     "any": ["movie*", "film*"],
     "also": [["christmas", "holiday", "festive", "xmas"]],
     "not": ["genre*", "festival*"],
     "answers": ["Classic Christmas movies include Home Alone, Elf, It's a Wonderful Life, Love Actually, The "
                 "Polar Express, How the Grinch Stole Christmas, A Christmas Story and The Muppet Christmas "
                 "Carol. Elf and Home Alone are perfect for a family movie night."]},
    {"id": "ent.scifi_movies",
     "any": ["movie*", "film*"],
     "also": [["sci fi", "science fiction", "space", "scifi"]],
     "not": ["genre*", "festival*"],
     "answers": ["Great science fiction movies include Star Wars, Interstellar, Blade Runner 2049, The Matrix, "
                 "Arrival, Alien, Back to the Future and Dune. The Matrix and Back to the Future are pure fun, "
                 "while Arrival and Interstellar are big, thoughtful stories."]},
    {"id": "ent.tv_shows",
     "any": ["tv show*", "television show*", "tv series", "show", "shows", "series", "sitcom*",
             "something to binge", "binge watch*", "shows to watch", "show to watch"],
     "not": ["cooking", "baking", "reality", "talk show*", "game show*", "car show*", "dog show*",
             "kids", "children", "anime", "fashion show*", "trade show*", "book*", "novel*", "broadway",
             "theater*", "theatre*", "musical*", "world series"],
     "answers": ["Shows that almost everyone enjoys include Breaking Bad, Stranger Things, The Office, "
                 "Friends, Game of Thrones, Ted Lasso and The Crown. For something light, try Ted Lasso or "
                 "The Office; for a gripping binge, Breaking Bad or Stranger Things."],
     "now": "To see what's trending this week, check the Top 10 row on Netflix or your streaming app."},
    {"id": "ent.kids_shows",
     "any": ["tv show*", "show", "shows", "series", "cartoon*"],
     "also": [["kids", "kid", "children", "child", "toddler*", "preschool*", "family"]],
     "answers": ["Popular shows for kids include Bluey, Peppa Pig, Paw Patrol and Sesame Street for little ones, "
                 "and Avatar: The Last Airbender, SpongeBob SquarePants and The Magic School Bus for older "
                 "kids. Bluey is a favorite with parents too, since it's funny and kind."]},
    {"id": "ent.cooking_shows",
     "any": ["cooking show*", "baking show*", "food show*", "cooking competition*", "cooking series",
             "culinary show*", "chef show*", "cooking program*"],
     "answers": ["Popular cooking shows include The Great British Bake Off, MasterChef, Top Chef, Chopped, "
                 "Hell's Kitchen and Nailed It!. If you'd rather relax than watch a competition, Chef's Table "
                 "and Salt Fat Acid Heat on Netflix are beautiful looks at food and the people who make it."]},
    {"id": "ent.reality_shows",
     "any": ["reality show*", "reality tv", "reality series", "reality television", "reality program*"],
     "not": ["cooking", "baking"],
     "answers": ["Popular reality shows include Survivor, The Amazing Race, Love Island, The Great British Bake "
                 "Off, Queer Eye, Shark Tank, RuPaul's Drag Race and The Bachelor. Queer Eye and Bake Off are "
                 "the feel-good picks; Survivor and The Amazing Race are best for competition fans."]},
    {"id": "ent.anime",
     "any": ["anime*"],
     "answers": ["Popular anime series include Attack on Titan, Demon Slayer, One Piece, My Hero Academia, "
                 "Fullmetal Alchemist: Brotherhood, Death Note, Spy x Family and Jujutsu Kaisen. Studio Ghibli "
                 "films like Spirited Away and My Neighbor Totoro are a great start too."],
     "now": "Crunchyroll's Popular tab shows what's airing and trending each season."},
    {"id": "ent.streaming_services",
     "any": ["streaming service*", "streaming platform*", "streaming app*", "streaming site*",
             "streaming option*", "streaming subscription*", "streaming"],
     "not": ["music", "song*", "podcast*", "game*", "stream on twitch"],
     "answers": ["The big streaming services are Netflix (the largest library), Disney+ (Disney, Pixar, Marvel "
                 "and Star Wars), Max (HBO shows), Amazon Prime Video, Hulu, Apple TV+ and Paramount+. "
                 "Disney+ is the best pick for families, and Max has many of the most acclaimed series."],
     "pick": "If you pick just one, Netflix has the biggest library, and Disney+ is the best value for families."},
    {"id": "ent.podcasts",
     "any": ["podcast*"],
     "answers": ["Some of the most popular podcasts are The Daily (news), Stuff You Should Know (fun "
                 "explainers), Serial (true crime), Radiolab (science), Conan O'Brien Needs a Friend (comedy), "
                 "The Joe Rogan Experience and Freakonomics Radio. Stuff You Should Know is a great start if "
                 "you like learning something new."],
     "now": "Apple Podcasts and Spotify both show a Top Podcasts chart that updates daily."},
    {"id": "ent.musicals",
     "any": ["musical", "musicals", "broadway show*", "west end show*", "broadway"],
     "answers": ["Some of the most popular musicals are Hamilton, The Lion King, Wicked, Les Miserables, The "
                 "Phantom of the Opera, Mamma Mia! and Chicago. The Lion King and Wicked are great first "
                 "musicals: spectacular staging and songs that are easy to love."]},
    {"id": "ent.plays",
     "any": ["play", "plays", "stage play*"],
     "also": [["theater*", "theatre*", "stage", "shakespeare", "broadway", "watch", "see"]],
     "not": ["video", "game*", "sport*", "instrument*", "music*"],
     "answers": ["Famous plays worth seeing include Shakespeare's Romeo and Juliet, Hamlet and A Midsummer "
                 "Night's Dream, Death of a Salesman, A Streetcar Named Desire, The Importance of Being "
                 "Earnest, The Mousetrap and Our Town. A Midsummer Night's Dream is a fun first Shakespeare."]},
    {"id": "ent.theme_parks",
     "any": ["amusement park*", "theme park*", "fun park*"],
     "answers": ["Some of the most popular theme parks are Walt Disney World and Universal Orlando in Florida, "
                 "Disneyland in California, Cedar Point in Ohio (famous for roller coasters) and the Six Flags "
                 "parks. In Europe, Disneyland Paris and Europa-Park in Germany are favorites, and Tokyo "
                 "Disneyland is huge in Asia."]},
    {"id": "ent.water_parks",
     "any": ["water park*", "waterpark*"],
     "answers": ["Famous water parks include Disney's Typhoon Lagoon and Blizzard Beach and Universal's "
                 "Volcano Bay in Orlando, Schlitterbahn in Texas, Aquaventure at Atlantis in Dubai and the "
                 "Bahamas, and Kalahari and Great Wolf Lodge indoor parks for year-round fun."]},
    {"id": "ent.film_festivals",
     "any": ["film festival*", "movie festival*", "cinema festival*"],
     "answers": ["The biggest film festivals are Cannes (France, May), Venice (late summer), Berlin "
                 "(February), Toronto (September) and Sundance (Utah, January), the top showcase for "
                 "independent films. Toronto and Sundance sell plenty of tickets to the public, so they are "
                 "the easiest to attend as a fan."]},
    {"id": "ent.music_festivals",
     "any": ["music festival*", "rock festival*", "concert festival*"],
     "answers": ["Famous music festivals include Coachella (California), Glastonbury (England), Lollapalooza "
                 "(Chicago), Tomorrowland (Belgium, electronic music), Bonnaroo (Tennessee), Austin City "
                 "Limits and Primavera Sound (Barcelona). Tickets often sell out months ahead, so sign up "
                 "for presale alerts."]},
    {"id": "ent.festivals",
     "any": ["festival*", "celebration*"],
     "also": [["world", "culture*", "cultural", "countries", "country", "international", "famous", "traditional",
               "around the globe"]],
     "not": ["film", "movie*", "music", "food festival*", "anniversar*", "birthday*", "wedding*", "graduat*"],
     "answers": ["Famous festivals around the world include Diwali (India's festival of lights), Chinese New "
                 "Year, Carnival in Rio de Janeiro, Holi (the festival of colors), Day of the Dead in Mexico, "
                 "Oktoberfest in Munich, La Tomatina in Spain and Songkran, Thailand's water festival."]},
    {"id": "ent.comedians",
     "any": ["comedian*", "stand up comed*", "comedy special*"],
     "answers": ["Popular stand-up comedians include Dave Chappelle, John Mulaney, Ali Wong, Trevor Noah, "
                 "Jerry Seinfeld, Hasan Minhaj, Taylor Tomlinson and Kevin Hart. John Mulaney's and Ali Wong's "
                 "Netflix specials are great places to start."]},
    {"id": "ent.magic_tricks",
     "any": ["magic trick*", "card trick*"],
     "answers": ["Easy magic tricks to learn are the classic 'pick a card' force, the rising card, a coin "
                 "vanish (the French drop), the rubber band jump and the disappearing pen. Practice in front "
                 "of a mirror, and never repeat the same trick for the same audience."]},
    {"id": "ent.puzzles",
     "any": ["puzzle*", "brain teaser*", "word game*", "logic game*"],
     "not": ["jigsaw"],
     "answers": ["Popular puzzles and word games include crosswords, sudoku, Wordle, jigsaw puzzles, the "
                 "Rubik's Cube, logic grid puzzles, word searches and the NYT Connections game. Sudoku and "
                 "Wordle are quick daily habits that keep your brain sharp."]},
    {"id": "ent.outdoor_games",
     "any": ["outdoor game*", "lawn game*", "backyard game*", "yard game*", "games to play outside"],
     "answers": ["Fun outdoor games include cornhole, giant Jenga, ladder toss, croquet, badminton, frisbee or "
                 "ultimate frisbee, kickball, capture the flag and water balloon fights. Cornhole and "
                 "frisbee work for all ages and are easy to set up anywhere."]},
    {"id": "ent.theater_etiquette",
     "any": ["rule*", "etiquette", "thing* to know", "thing* i should know", "dos and donts", "manners",
             "thing* to keep in mind"],
     "also": [["theater*", "theatre*", "broadway", "opera", "ballet", "symphony", "orchestra", "musical*", "play"]],
     "answers": ["Basic theater etiquette: arrive 15 to 30 minutes early, switch your phone off (no photos or "
                 "filming), stay quiet during the show and save noisy snacks for intermission, don't leave or "
                 "squeeze past people mid-scene, and applaud after songs and at the curtain call. Smart casual "
                 "clothes are fine almost everywhere."]},
    {"id": "ent.two_player_games",
     "any": ["board game*", "game*", "card game*", "tabletop game*"],
     "also": [["two player*", "2 player*", "for two", "for 2", "two people", "couple*", "my partner", "my wife",
               "my husband", "my boyfriend", "my girlfriend", "date night*", "a date", "first date*"]],
     "not": ["video", "online", "xbox", "playstation", "switch", "pc"],
     "answers": ["Great two-player board games are 7 Wonders Duel, Jaipur, Patchwork, Lost Cities, Codenames: "
                 "Duet, Azul and Splendor (both play well with two), plus classics like chess, backgammon and "
                 "cribbage. 7 Wonders Duel and Jaipur were designed just for two."]},
    {"id": "ent.date_movies",
     "any": ["movie*", "film*"],
     "also": [["date night", "romantic", "romance", "couple*", "valentine*", "date"]],
     "not": ["genre*", "festival*", "release date*", "up to date"],
     "answers": ["Great date-night movies are La La Land, Crazy, Stupid, Love, The Princess Bride, About Time, "
                 "10 Things I Hate About You, Crazy Rich Asians, Before Sunrise and The Notebook. La La Land and "
                 "The Princess Bride please almost everyone."]},
    {"id": "ent.halloween_costumes",
     "any": ["costume*", "fancy dress", "dress up idea*"],
     "answers": ["Popular Halloween costumes are witches, vampires, superheroes like Spider-Man and Wonder Woman, "
                 "pirates, ghosts, zombies, princesses, dinosaurs, Wednesday Addams and Harry Potter characters. "
                 "Group costumes, like the Scooby-Doo gang or the Ghostbusters, are fun for friends and "
                 "families."]},
    {"id": "ent.conversation_starters",
     "any": ["conversation starter*", "topics to talk about", "things to talk about", "ice breaker*",
             "icebreaker*", "conversation topic*", "questions to ask"],
     "not": ["interview*", "doctor*", "vet*", "landlord*", "teacher*"],
     "answers": ["Good conversation starters are 'What's been the best part of your week?', 'Working on anything "
                 "exciting lately?', 'What do you like to do on weekends?', 'Been anywhere fun recently?', 'Read "
                 "or watched anything good?' and 'How do you know the host?'. Open questions about their "
                 "interests keep things flowing."]},
    {"id": "ent.science_podcasts",
     "any": ["podcast*"],
     "also": [["science", "space", "nature", "learn*", "educational", "interesting"]],
     "answers": ["Great science podcasts are Radiolab, Science Vs (myth-busting with evidence), Ologies with Alie "
                 "Ward (a different -ology every episode), StarTalk with Neil deGrasse Tyson, Hidden Brain "
                 "(psychology), Short Wave from NPR (10-minute episodes) and The Infinite Monkey Cage."]},
    {"id": "ent.true_crime_podcasts",
     "any": ["podcast*"],
     "also": [["true crime", "crime", "mystery", "murder*"]],
     "answers": ["Popular true crime podcasts are Serial, Crime Junkie, My Favorite Murder, Casefile, Up and "
                 "Vanished, In the Dark and Morbid. Serial's first season is the classic that started the "
                 "boom."]},
    {"id": "ent.comedy_podcasts",
     "any": ["podcast*"],
     "also": [["comedy", "funny", "laugh*", "hilarious"]],
     "answers": ["Funny podcasts worth a listen are Conan O'Brien Needs a Friend, SmartLess, My Brother, My Brother "
                 "and Me, Comedy Bang! Bang!, How Did This Get Made? and Off Menu. SmartLess is an easy favorite "
                 "with celebrity guests."]},
    {"id": "ent.documentaries",
     "any": ["documentar*", "docuseries", "docs"],
     "answers": ["Popular documentaries are Planet Earth and Our Planet (nature), Free Solo (climbing), The Last "
                 "Dance (Michael Jordan), My Octopus Teacher, Making a Murderer (true crime), 13th, Won't You Be My "
                 "Neighbor? and Jiro Dreams of Sushi. Planet Earth II is a stunning place to start."]},
    {"id": "ent.classic_movies",
     "any": ["movie*", "film*"],
     "also": [["classic*", "old", "black and white", "all time", "greatest", "must see", "everyone should see"]],
     "not": ["genre*", "festival*", "horror", "christmas"],
     "answers": ["Classic movies everyone should see include Casablanca, The Godfather, Citizen Kane, Singin' in "
                 "the Rain, The Wizard of Oz, Psycho, 12 Angry Men, Star Wars, Jaws and Back to the Future. The "
                 "Godfather and Casablanca top most all-time lists."]},
    {"id": "ent.action_movies",
     "any": ["movie*", "film*"],
     "also": [["action", "thriller*", "adventure"]],
     "not": ["genre*", "festival*", "horror"],
     "answers": ["Great action movies include Mad Max: Fury Road, Die Hard, The Dark Knight, John Wick, Mission: "
                 "Impossible - Fallout, Top Gun: Maverick, Gladiator and Raiders of the Lost Ark. Mad Max: Fury "
                 "Road is often called the best action film of the century."]},
    {"id": "ent.disney_movies",
     "any": ["movie*", "film*"],
     "also": [["disney", "pixar", "marvel", "animated"]],
     "not": ["genre*", "festival*"],
     "answers": ["Popular Disney and Pixar movies are The Lion King, Frozen, Moana, Encanto, Coco, Toy Story, "
                 "Finding Nemo, Up, Inside Out and Beauty and the Beast. Coco and Inside Out are favorites with "
                 "kids and grown-ups alike."]},
    {"id": "ent.museums",
     "any": ["museum*"],
     "not": ["near me", "local", "new york", "nyc", "london", "paris"],
     "answers": ["The world's most famous museums include the Louvre in Paris (home of the Mona Lisa), the British "
                 "Museum in London, the Metropolitan Museum of Art in New York, the Vatican Museums, the Prado in "
                 "Madrid, the Uffizi in Florence, the Smithsonian museums in Washington and the Rijksmuseum in "
                 "Amsterdam."]},
    {"id": "ent.youtube_channels",
     "any": ["youtube channel*", "youtubers", "channels"],
     "also": [["youtube", "youtuber*", "channel*"]],
     "not": ["workout*", "fitness", "exercise*", "yoga", "history", "cooking", "recipe*", "tv"],
     "answers": ["Popular YouTube channels worth following are Kurzgesagt (beautiful science explainers), "
                 "Veritasium, Mark Rober (engineering fun), Crash Course, MrBeast, Binging with Babish (cooking), "
                 "Marques Brownlee (tech reviews) and Yes Theory. Kurzgesagt and Mark Rober are great for curious "
                 "minds."]},
    {"id": "ent.game_shows",
     "any": ["game show*", "quiz show*", "talk show*"],
     "answers": ["Popular game shows are Jeopardy!, Wheel of Fortune, Family Feud, The Price Is Right, Who Wants to "
                 "Be a Millionaire? and Deal or No Deal, and popular talk shows include The Tonight Show, Jimmy "
                 "Kimmel Live!, The Graham Norton Show and The Kelly Clarkson Show."]},
    {"id": "ent.nintendo_games",
     "any": ["game*"],
     "also": [["nintendo", "switch", "mario", "zelda"]],
     "not": ["board*", "card*", "outdoor"],
     "answers": ["Popular Nintendo Switch games are Mario Kart 8 Deluxe, The Legend of Zelda: Breath of the Wild "
                 "and Tears of the Kingdom, Super Mario Odyssey, Animal Crossing: New Horizons, Super Smash Bros. "
                 "Ultimate, Pokemon Scarlet and Violet, and Stardew Valley. Mario Kart is perfect for families."]},
    {"id": "ent.mobile_games",
     "any": ["mobile game*", "phone game*", "games for my phone", "app games", "iphone game*", "android game*",
             "games on my phone"],
     "answers": ["Popular mobile games are Candy Crush, Clash of Clans and Clash Royale, Pokemon GO, Wordle-style "
                 "word games, Monument Valley, Among Us, Genshin Impact, Subway Surfers and chess on Chess.com. "
                 "Monument Valley is a beautiful puzzle game with no ads."]},
]
