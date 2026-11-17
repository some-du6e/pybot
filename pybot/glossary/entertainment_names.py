"""Famous names in entertainment for "Can you tell me about Pixar?", "Have you heard of Hamilton?", "What
is Studio Ghibli?": studios, franchises, shows, musicals, filmmakers and actors, game makers and their
characters, and famous places. Names that are also everyday words (Friends, Survivor, Wicked, Mario)
carry a `sense` list so they fire only in an entertainment message."""

_SHOW = ["show", "shows", "tv", "series", "sitcom", "episode", "episodes", "season", "seasons", "watch", "watching",
         "binge", "netflix", "hbo", "max", "peacock", "streaming", "cast", "character", "characters", "fan", "fans"]
_STAGE = ["musical", "musicals", "broadway", "show", "shows", "theater", "theatre", "tickets", "songs", "song",
          "soundtrack", "cast", "watch", "see", "seeing", "movie", "film", "fan", "fans"]

TERMS = [
    # studios and companies
    {"term": "pixar", "aka": ["pixar animation studios", "pixar studios"],
     "def": "Pixar Animation Studios made the first fully computer-animated feature film, Toy Story, in 1995, then hits "
            "like Finding Nemo, Up, Inside Out and Coco. Disney bought it in 2006, and its films have won 11 Oscars for "
            "Best Animated Feature."},
    {"term": "disney", "aka": ["the walt disney company", "walt disney company", "disney company"],
     "def": "Disney, founded by Walt and Roy Disney in 1923, began with cartoons like Mickey Mouse and made the first "
            "full-length animated feature, Snow White and the Seven Dwarfs, in 1937. It's now the world's biggest "
            "entertainment company, owning Pixar, Marvel, Lucasfilm (Star Wars), ESPN and theme parks worldwide."},
    {"term": "studio ghibli", "aka": ["ghibli", "ghibli studio"],
     "def": "Studio Ghibli is the Japanese animation studio founded in 1985 by Hayao Miyazaki, Isao Takahata and Toshio "
            "Suzuki, famous for hand-drawn films like My Neighbor Totoro, Princess Mononoke and Spirited Away, which won "
            "the Oscar for Best Animated Feature, as did The Boy and the Heron in 2024."},
    {"term": "marvel", "aka": ["marvel studios", "marvel comics", "marvel universe"],
     "def": "Marvel began as a comic book publisher in 1939 and created Spider-Man, Iron Man, the X-Men and the "
            "Avengers. Its Marvel Cinematic Universe of connected films, which began with Iron Man in 2008, is the "
            "highest-grossing film franchise ever, and Disney has owned Marvel since 2009."},
    {"term": "dreamworks", "aka": ["dreamworks animation"],
     "def": "DreamWorks Animation made Shrek, Madagascar, Kung Fu Panda and How to Train Your Dragon, and Shrek won the "
            "first ever Oscar for Best Animated Feature in 2002. The studio grew out of DreamWorks, founded in 1994 by "
            "Steven Spielberg, Jeffrey Katzenberg and David Geffen, and Universal owns it today."},
    {"term": "netflix", "sense": ["company", "streaming", "service", "started", "history", "founded", "originals", "about",
                                  "what", "how"],
     "def": "Netflix is the world's biggest streaming service, with over 300 million paid memberships in about 190 "
            "countries. It started in 1997 renting DVDs by mail, began streaming in 2007, and now makes hit originals "
            "like Stranger Things, Squid Game and Wednesday."},
    {"term": "hbo", "aka": ["hbo max"],
     "def": "HBO is the American premium TV network, launched in 1972, behind acclaimed series like The Sopranos, Game "
            "of Thrones, Succession and The Last of Us, all streaming on HBO Max."},
    {"term": "nintendo",
     "def": "Nintendo is the Japanese video game company from Kyoto, founded in 1889 as a playing-card maker, that "
            "created Mario, Zelda, Donkey Kong and Animal Crossing and consoles like the NES, Game Boy, Wii and Switch; "
            "the Switch 2 came out in 2025."},
    {"term": "playstation", "aka": ["play station", "sony playstation"],
     "def": "PlayStation is Sony's video game brand, which began with the original PlayStation in 1994. The PlayStation "
            "2 is the best-selling console ever, at over 160 million, and the PlayStation 5, from 2020, is known for "
            "exclusives like God of War and Spider-Man."},
    {"term": "xbox", "aka": ["microsoft xbox"],
     "def": "Xbox is Microsoft's video game brand, launched in 2001 with the original Xbox and Halo. Today's Xbox Series "
            "X and S consoles and the Game Pass subscription give you hundreds of games, many also playable on PC."},
    # game characters and series
    {"term": "mario", "aka": ["super mario", "mario bros", "super mario bros"],
     "sense": ["nintendo", "game", "games", "video", "kart", "luigi", "character", "plumber", "bros", "super", "switch",
               "princess", "peach", "bowser"],
     "def": "Mario is Nintendo's mascot, an Italian plumber created by Shigeru Miyamoto who first appeared in Donkey Kong "
            "in 1981. Super Mario Bros. (1985) made him a star, and the Mario series is the best-selling video game "
            "franchise ever."},
    {"term": "pokemon", "aka": ["pokémon"],
     "def": "Pokémon is the Japanese franchise that began with two Game Boy games in 1996, where you catch and train "
            "creatures like Pikachu. It's the highest-grossing media franchise in history, spanning games, the trading "
            "card game, an anime series and Pokémon Go."},
    {"term": "fortnite", "aka": ["fortnite battle royale"],
     "def": "Fortnite is a free online game by Epic Games, released in 2017 and best known for its 100-player battle "
            "royale, where you build structures and fight to be the last one standing. It's also famous for in-game "
            "concerts and crossovers with Marvel and Star Wars."},
    # franchises
    {"term": "star wars", "aka": ["the star wars franchise", "star wars movies", "star wars films"],
     "def": "Star Wars is the space-fantasy saga created by George Lucas, which began with the 1977 film now called A New "
            "Hope. Its nine main films follow the Skywalker family, the Jedi and the Force, with spin-offs like Rogue One "
            "and series like The Mandalorian and Andor; Disney has owned it since 2012."},
    {"term": "harry potter", "aka": ["the harry potter series", "harry potter series", "harry potter books",
                                     "harry potter movies", "harry potter films"],
     "def": "Harry Potter is J.K. Rowling's series of seven fantasy novels (1997 to 2007) about a boy wizard at Hogwarts, "
            "the best-selling book series in history, with over 600 million copies. The eight films (2001 to 2011) are "
            "among the highest-grossing ever."},
    {"term": "james bond", "aka": ["007", "bond movies", "james bond movies", "james bond films"],
     "def": "James Bond, or 007, is the British secret agent created by novelist Ian Fleming in 1953 and star of one of "
            "the longest-running film series, 25 official films since Dr. No in 1962, with Bonds including Sean "
            "Connery, Roger Moore, Pierce Brosnan and Daniel Craig."},
    {"term": "the lord of the rings", "aka": ["lord of the rings", "lotr"],
     "def": "The Lord of the Rings is J.R.R. Tolkien's fantasy epic about the hobbit Frodo's quest to destroy the One "
            "Ring. Peter Jackson's film trilogy (2001 to 2003) won 17 Oscars in all, including 11 for The Return of the "
            "King."},
    # TV
    {"term": "friends", "aka": ["the show friends", "the tv show friends", "tv show friends", "friends tv show",
                                "friends sitcom", "the sitcom friends"],
     "sense": _SHOW + ["chandler", "ross", "rachel", "monica", "joey", "phoebe", "central perk", "1990s", "90s"],
     "def": "Friends is the NBC sitcom (1994 to 2004) about six friends in New York, Rachel, Ross, Monica, Chandler, Joey "
            "and Phoebe, with 10 seasons and 236 episodes, and it's still one of the most-watched shows on streaming."},
    {"term": "the office", "aka": ["the office us", "the office uk"],
     "sense": _SHOW + ["michael scott", "dwight", "jim", "pam", "dunder mifflin", "steve carell", "nbc"],
     "def": "The Office is the mockumentary sitcom about the staff of a paper company: Ricky Gervais's British original "
            "ran from 2001 to 2003, and the US version, with Steve Carell as boss Michael Scott, ran for nine seasons on "
            "NBC from 2005 to 2013."},
    {"term": "breaking bad",
     "def": "Breaking Bad is the AMC crime drama (2008 to 2013) about chemistry teacher Walter White, played by Bryan "
            "Cranston, who turns to making meth after a cancer diagnosis. It's often called one of the best TV shows "
            "ever, and Better Call Saul is its spin-off."},
    {"term": "stranger things",
     "def": "Stranger Things is the Netflix sci-fi horror series set in 1980s Hawkins, Indiana, where a group of kids and "
            "the girl Eleven fight monsters from the Upside Down. It premiered in 2016 and ended with its fifth season "
            "in 2025."},
    {"term": "game of thrones",
     "sense": _SHOW + ["thrones", "westeros", "dragons", "stark", "lannister", "targaryen", "hbo", "books", "fantasy"],
     "def": "Game of Thrones is HBO's fantasy drama (2011 to 2019), based on George R.R. Martin's books, about noble "
            "families fighting for the Iron Throne of Westeros. It won a record 59 Emmys, and House of the Dragon is "
            "its prequel."},
    {"term": "the simpsons", "aka": ["simpsons"],
     "def": "The Simpsons is the animated sitcom about Homer, Marge, Bart, Lisa and Maggie in Springfield, created by "
            "Matt Groening. It premiered in 1989 and is the longest-running American scripted primetime series, with "
            "over 750 episodes."},
    {"term": "saturday night live", "aka": ["snl"],
     "def": "Saturday Night Live (SNL) is NBC's live late-night sketch comedy show, on air since 1975, with a celebrity "
            "host and a musical guest each week; it launched stars like Eddie Murphy, Will Ferrell, Tina Fey and "
            "Kristen Wiig."},
    {"term": "survivor", "aka": ["the show survivor", "survivor tv show"],
     "sense": _SHOW + ["reality", "contestants", "island", "tribe", "tribes", "jeff probst", "cbs", "voted"],
     "def": "Survivor is the CBS reality competition, on air since 2000, where contestants are stranded somewhere remote, "
            "split into tribes and voted out one by one, competing to be the Sole Survivor and win $1 million. Jeff "
            "Probst has hosted every season."},
    {"term": "squid game",
     "def": "Squid Game is the Korean Netflix thriller (2021 to 2025) in which hundreds of people deep in debt play "
            "deadly versions of children's games for a huge cash prize. Its first season is Netflix's most-watched "
            "series ever."},
    # stage
    {"term": "hamilton", "aka": ["hamilton the musical", "hamilton musical"],
     "sense": _STAGE + ["lin manuel", "miranda", "disney", "rap", "hip hop", "founding fathers", "history"],
     "def": "Hamilton is Lin-Manuel Miranda's hip-hop musical about US founding father Alexander Hamilton. It opened on "
            "Broadway in 2015, won 11 Tony Awards and the Pulitzer Prize for Drama, and a filmed version streams on "
            "Disney+."},
    {"term": "wicked", "aka": ["wicked the musical", "wicked musical"],
     "sense": _STAGE + ["elphaba", "glinda", "oz", "witch", "witches", "ariana grande", "cynthia erivo"],
     "def": "Wicked is the Broadway musical, running since 2003, that tells the untold story of the witches of Oz, "
            "Elphaba and Glinda, with songs like Defying Gravity. It became a two-part film starring Cynthia Erivo and "
            "Ariana Grande in 2024 and 2025."},
    {"term": "the lion king", "aka": ["lion king"],
     "def": "The Lion King is Disney's 1994 animated film about the lion cub Simba, with songs by Elton John and Tim "
            "Rice. Its Broadway musical, open since 1997, is the highest-grossing stage show of all time."},
    {"term": "les miserables", "aka": ["les misérables", "les mis"],
     "def": "Les Misérables is the musical based on Victor Hugo's novel about ex-convict Jean Valjean in 19th-century "
            "France, with songs like I Dreamed a Dream. It opened in London in 1985 and is the West End's longest-running "
            "musical."},
    {"term": "the phantom of the opera", "aka": ["phantom of the opera"],
     "def": "The Phantom of the Opera is Andrew Lloyd Webber's musical about a masked genius haunting the Paris Opera "
            "House who falls for the singer Christine. It's Broadway's longest-running show, from 1988 to 2023, and "
            "still plays in London."},
    {"term": "intermission", "aka": ["intermissions"],
     "def": "An intermission is a break of about 15 to 20 minutes between the acts of a play, musical, opera or ballet, "
            "usually around the halfway point, when you can stretch, use the restroom or grab a drink."},
    {"term": "tony awards", "aka": ["tonys", "the tonys", "tony award", "the tony awards"],
     "def": "The Tony Awards are Broadway's top honors, given every June since 1947 for the season's best plays, "
            "musicals, actors, directors and designers. The Producers holds the record with 12 wins, and Hamilton earned "
            "a record 16 nominations."},
    # people
    {"term": "steven spielberg", "aka": ["spielberg"],
     "def": "Steven Spielberg is one of the most successful film directors ever, behind Jaws, E.T., the Indiana Jones "
            "films, Jurassic Park and Schindler's List. He won Best Director Oscars for Schindler's List and Saving "
            "Private Ryan."},
    {"term": "alfred hitchcock", "aka": ["hitchcock"],
     "def": "Alfred Hitchcock (1899 to 1980) was the British-born director known as the Master of Suspense, who made "
            "Psycho, Vertigo, Rear Window, North by Northwest and The Birds."},
    {"term": "tom hanks",
     "def": "Tom Hanks is one of Hollywood's most beloved actors, star of Big, Forrest Gump, Saving Private Ryan and Cast "
            "Away and the voice of Woody in Toy Story. He won back-to-back Best Actor Oscars for Philadelphia and "
            "Forrest Gump."},
    {"term": "meryl streep",
     "def": "Meryl Streep is often called the greatest actress of her generation, with a record 21 Oscar nominations and "
            "three wins, for Kramer vs. Kramer, Sophie's Choice and The Iron Lady; she also starred in The Devil Wears "
            "Prada and Mamma Mia!"},
    {"term": "walt disney",
     "def": "Walt Disney (1901 to 1966) co-founded the Disney company with his brother Roy in 1923, created Mickey Mouse, "
            "made Snow White and the Seven Dwarfs, the first full-length animated feature, and opened Disneyland in "
            "1955. He won 22 Oscars, more than anyone else."},
    {"term": "charlie chaplin", "aka": ["chaplin"],
     "def": "Charlie Chaplin (1889 to 1977) was the silent-film comedian famous as the Tramp, with his bowler hat, cane "
            "and little mustache, in classics like The Kid, The Gold Rush, Modern Times and The Great Dictator."},
    {"term": "christopher nolan",
     "def": "Christopher Nolan is the British-American director of mind-bending blockbusters like Memento, The Dark "
            "Knight trilogy, Inception, Interstellar and Oppenheimer, which won him the Oscars for Best Director and "
            "Best Picture."},
    {"term": "hayao miyazaki", "aka": ["miyazaki"],
     "def": "Hayao Miyazaki is the Japanese animator who co-founded Studio Ghibli and directed My Neighbor Totoro, "
            "Princess Mononoke, Spirited Away and The Boy and the Heron; the last two won the Oscar for Best Animated "
            "Feature."},
    {"term": "quentin tarantino", "aka": ["tarantino"],
     "def": "Quentin Tarantino is the American director of stylish, talky, often violent films like Pulp Fiction, "
            "Reservoir Dogs, Kill Bill, Inglourious Basterds and Once Upon a Time in Hollywood, and he won Oscars for "
            "the screenplays of Pulp Fiction and Django Unchained."},
    {"term": "martin scorsese", "aka": ["scorsese"],
     "def": "Martin Scorsese is the American director of Taxi Driver, Raging Bull, Goodfellas, The Wolf of Wall Street "
            "and Killers of the Flower Moon, and he won the Best Director Oscar for The Departed."},
    {"term": "shigeru miyamoto",
     "def": "Shigeru Miyamoto is the Nintendo designer who created Mario, Donkey Kong and The Legend of Zelda, and he's "
            "often called the father of modern video games."},
    # places and events
    {"term": "hollywood",
     "def": "Hollywood is the Los Angeles neighborhood that became the center of the American film industry in the "
            "1910s, home of the Hollywood Sign, the Walk of Fame and the Dolby Theatre, where the Oscars are held; the "
            "word also means the US movie business as a whole."},
    {"term": "disneyland", "aka": ["disneyland california", "disneyland resort"],
     "def": "Disneyland, in Anaheim, California, is the original Disney theme park, opened by Walt Disney in 1955, with "
            "Sleeping Beauty Castle, Main Street, U.S.A. and lands like Fantasyland and Tomorrowland. There are also "
            "Disneyland parks in Paris, Tokyo, Hong Kong and Shanghai."},
    {"term": "walt disney world", "aka": ["disney world"],
     "def": "Walt Disney World, near Orlando, Florida, is the world's biggest theme park resort, opened in 1971, with "
            "four theme parks (Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom), two water parks and over 25 "
            "hotels; Magic Kingdom is the most visited theme park on Earth."},
    {"term": "coachella", "aka": ["coachella festival", "coachella valley music and arts festival"],
     "def": "Coachella is one of the world's biggest music festivals, held over two weekends each April in Indio, "
            "California, since 1999, with headliners from pop, hip-hop, rock and electronic music; Beyoncé's 2018 "
            "set became the famous Beychella."},
    {"term": "glastonbury", "aka": ["glastonbury festival", "glasto"],
     "def": "Glastonbury is the UK's most famous music festival, held at Worthy Farm in Somerset since 1970, with about "
            "200,000 people over five days and the Pyramid Stage as its main stage. It takes a fallow year every five "
            "or six years to let the farm rest."},
]
