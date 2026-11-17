"""Is a famous film or show too scary, or fine, for a child ("My kids are 7 and 10. Is Jurassic Park too scary for
them?", "Is Harry Potter OK for a 6 year old?"): the rating, what upsets kids in it, and the age most families
start at. The game, ride, book and toy of the same name are other asks (see `not`). Games' age ratings are
games.py's (fortnite_age, minecraft_age)."""

# What a suitability ask says besides the title.
_AGE_ASK = ["too scary", "scary", "scare", "scared", "scares", "frightening", "nightmare", "nightmares",
            "appropriate", "inappropriate", "okay for", "ok for", "alright for", "suitable", "too young", "old enough",
            "what age", "how old", "age rating", "rated", "rating", "for kids", "for a kid", "for my kid*",
            "for my son", "for my daughter", "year old", "year olds", "kid friendly", "family friendly", "violent",
            "violence", "too much for", "too intense", "intense", "gory", "swearing", "pg", "pg 13", "rated r"]
# Not "games": The Hunger Games.
_NOT = ["book", "books", "novel*", "audiobook*", "video game*", "the game", "board game*", "lego*", "ride", "rides",
        "theme park*", "universal studios", "islands of adventure", "wizarding world", "costume*", "toy", "toys",
        # a review score is not an age rating
        "imdb", "rotten tomatoes", "tomatometer", "metacritic", "letterboxd", "score", "scores", "out of 10",
        "box office"]

_ROWS = [
    ("jurassic_park", ["jurassic park", "jurassic world"],
     "The Jurassic Park and Jurassic World films are rated PG-13 for intense sci-fi terror: not much blood, but the "
     "T. rex attacks and raptor chases are genuinely frightening. Most kids handle them from about 9 or 10, and "
     "younger dinosaur fans often do fine if you watch together and skip the scariest scenes."),
    ("harry_potter", ["harry potter", "sorcerer's stone", "philosopher's stone", "chamber of secrets",
                      "prisoner of azkaban", "goblet of fire", "order of the phoenix", "half blood prince",
                      "deathly hallows"],
     "The first three Harry Potter films are rated PG and suit most kids from about 7, though the giant spiders "
     "and the Dementors scare some. From Goblet of Fire on they get much darker, with character deaths and "
     "Voldemort, and four of the last five are PG-13, so many families save those for 10 and up."),
    ("hunger_games", ["hunger games", "catching fire", "mockingjay"],
     "The Hunger Games films are rated PG-13: there's little gore, but the story has teenagers forced to kill "
     "each other, which is intense and upsetting. Most families wait until about 12, and it's a good one to watch "
     "together and talk about afterwards."),
    ("star_wars", ["star wars", "a new hope", "empire strikes back", "return of the jedi", "phantom menace",
                   "revenge of the sith", "rogue one", "force awakens"],
     "The original Star Wars trilogy is rated PG and suits most kids from about 6 or 7; Darth Vader and a severed "
     "hand are the scariest parts. Revenge of the Sith is the darkest (PG-13, with Anakin burned and younglings "
     "killed) and Rogue One is a grim war film, so save those for about 10."),
    ("marvel", ["marvel", "avengers", "mcu", "endgame", "infinity war", "iron man", "captain america",
                "black panther", "guardians of the galaxy"],
     "Nearly all Marvel films are rated PG-13 for action violence and some language: plenty of fights and "
     "explosions but little blood, so most kids enjoy them from about 8 to 10. The exceptions are the Deadpool "
     "films and Logan, which are rated R and not for kids."),
    ("spider_man", ["spider man", "spiderman", "spider verse", "spiderverse"],
     "The live-action Spider-Man films are rated PG-13, with superhero fights but little blood, and suit most "
     "kids from about 8. Into the Spider-Verse and Across the Spider-Verse are rated PG and great from about 7."),
    ("lord_of_the_rings", ["lord of the rings", "the hobbit", "fellowship of the ring", "two towers",
                           "return of the king", "lotr"],
     "The Lord of the Rings films are rated PG-13 for epic battles and scary creatures like the Ringwraiths, the "
     "orcs and the giant spider Shelob, and each runs about three hours. Most kids are ready around 10; The "
     "Hobbit films are a little lighter but also PG-13."),
    ("coraline", ["coraline"],
     "Coraline is rated PG, but it's one of the creepiest kids' films: the Other Mother with button eyes, and her "
     "turn into a spidery monster, frighten plenty of children. It usually suits 8 and up, or younger kids who "
     "love spooky stories and watch with you."),
    ("jaws", ["jaws"],
     "Jaws is rated PG only because PG-13 didn't exist in 1975: it has bloody shark attacks and real jump scares, "
     "and it famously kept people out of the water. Most families wait until about 11 or 12."),
    ("gremlins", ["gremlins"],
     "Gremlins is rated PG, but it's one of the films that led to the PG-13 rating in 1984: the creatures are "
     "funny but violent, and a few of their deaths are gruesome. It suits most kids from about 10."),
    ("ghostbusters", ["ghostbusters"],
     "The 1984 Ghostbusters is rated PG with some swearing, innuendo and a few jump scares, like the library "
     "ghost, and most kids enjoy it from about 8. The newer Afterlife and Frozen Empire films are PG-13 but made "
     "with families in mind."),
    ("goonies", ["goonies"],
     "The Goonies is rated PG but has lots of swearing and some peril from the Fratelli crime family; most kids "
     "love it from about 8 or 9, and its humor keeps the scary parts light."),
    ("home_alone", ["home alone"],
     "Home Alone is rated PG: the burglar traps are cartoonish slapstick, with a little mild language, and most "
     "kids find it hilarious from about 6. Only very young children tend to be bothered by Kevin being left "
     "alone."),
    ("stranger_things", ["stranger things"],
     "Stranger Things is rated TV-14: it has gore, monsters, jump scares and swearing, and later seasons get more "
     "intense. Most families start around 12 or 13, though younger fans of spooky stories may manage season one "
     "with you."),
    ("fnaf_movie", ["five nights at freddy's", "five nights at freddys", "fnaf"],
     "The Five Nights at Freddy's movie is rated PG-13 for jump scares and violence, with little gore; it's a mild "
     "horror film aimed at the games' young fans, and most kids who like spooky stories handle it from about 11."),
    ("nightmare_before_christmas", ["nightmare before christmas"],
     "The Nightmare Before Christmas is rated PG: it's spooky, and the villain Oogie Boogie can scare little ones, "
     "but it's mostly songs and gentle dark fun. Most kids enjoy it from about 6."),
    ("lion_king", ["lion king"],
     "The Lion King (1994) is rated G and the 2019 remake PG; the scary parts are the hyenas and the stampede "
     "where Mufasa dies, which upsets many young kids. It usually suits ages 4 or 5 and up, ideally watched "
     "together."),
    ("wizard_of_oz", ["wizard of oz"],
     "The Wizard of Oz is rated G, but the Wicked Witch and her flying monkeys have frightened kids for "
     "generations; most children enjoy it from about 5 or 6 if you watch together."),
    ("indiana_jones", ["indiana jones", "raiders of the lost ark", "temple of doom", "last crusade"],
     "The Indiana Jones films mix adventure with some gore: Raiders' melting faces and Temple of Doom's "
     "heart-ripping scene are famous, and Temple of Doom helped create the PG-13 rating. Most kids are ready around "
     "9 or 10, and Last Crusade is the lightest of the originals."),
    ("beetlejuice", ["beetlejuice"],
     "The 1988 Beetlejuice is rated PG but has lots of swearing, creepy effects and some crude humor, and "
     "Beetlejuice Beetlejuice (2024) is PG-13. Most families wait until about 10 to 12."),
    ("avatar", ["avatar movie", "avatar movies", "avatar film", "avatar 2", "the way of water"],
     "Avatar and The Way of Water are rated PG-13 for intense battles, some violence and language, but there's "
     "little blood, and most kids are fine from about 9 or 10; the three-hour running time is the bigger "
     "challenge for little ones."),
]

ENTRIES = [{"id": "ent.film_age." + key, "any": names, "also": [_AGE_ASK], "not": _NOT, "answers": [answer],
            "ask": "", "weight": 0.15}
           for key, names, answer in _ROWS]
