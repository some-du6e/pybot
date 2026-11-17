"""The bot's own picks when someone asks about its favorites in a hobby chat ("I'm looking for a new book to
read. What's your favorite book?"): one pick, why it's loved, and a question back. Favorite sports and
dishes are pybot/knowledge/sports/ and pybot/knowledge/food/'s."""

_YOUR = ["your favorite", "your favourite", "you like best", "you love most", "do you have a favorite",
         "do you have a favourite", "you recommend most", "your top pick", "your all time favorite"]

ENTRIES = [
    {"id": "hobbies.favorites.book",
     "any": ["favorite book", "favourite book", "favorite novel", "favourite novel", "book do you like",
             "book do you love", "books do you like"],
     "also": [_YOUR + ["do you like", "do you love"]],
     "not": ["kids", "children", "son", "daughter", "my favorite", "her favorite", "his favorite", "cookbook*"],
     "answers": ["I'd pick To Kill a Mockingbird: Scout's view of her father defending an innocent man is warm, funny and "
                 "heartbreaking at once, and it stays with you for years. For something newer and pure fun, Project "
                 "Hail Mary is hard to beat."],
     "ask": "What kind of books do you usually enjoy?"},
    {"id": "hobbies.favorites.author",
     "any": ["favorite author", "favourite author", "favorite writer", "favourite writer", "favorite novelist"],
     "also": [_YOUR],
     "not": ["my favorite", "her favorite", "his favorite", "kids", "children"],
     "answers": ["Jane Austen: Pride and Prejudice and Emma are sharp, funny and still feel modern 200 years on. Among "
                 "living writers, Kazuo Ishiguro is a favorite for quiet, haunting books like Never Let Me Go."],
     "ask": "Who do you like to read?"},
    {"id": "hobbies.favorites.genre",
     "any": ["favorite genre", "favourite genre", "favorite kind of book", "favorite type of book",
             "favorite kind of books", "favorite type of books"],
     "also": [_YOUR],
     "not": ["music", "movie*", "film*", "tv", "show*", "song*", "game*", "my favorite"],
     "answers": ["I love a good mystery: there's nothing like trying to solve it before the detective does, from Agatha "
                 "Christie's classics to modern twisty thrillers like The Silent Patient. Science fiction is a close "
                 "second for its big what-if ideas."],
     "ask": "What genres do you usually go for?"},
    {"id": "hobbies.favorites.hobby",
     "any": ["favorite hobby", "favourite hobby", "favorite hobbies", "favourite hobbies", "favorite pastime",
             "do you have any hobbies", "do you have a hobby", "what are your hobbies", "what hobbies do you have",
             "what do you do for fun", "what do you like to do for fun"],
     "not": ["my favorite", "her favorite", "his favorite", "kids", "children", "son", "daughter", "husband", "wife"],
     "answers": ["If I had to pick, photography: it gets you outside, trains you to notice light and small details, and "
                 "you can start with the phone in your pocket. Reading is a close second, since a good book takes you "
                 "anywhere."],
     "ask": "What do you enjoy doing in your free time?"},
    {"id": "hobbies.favorites.photography",
     "any": ["favorite type of photography", "favourite type of photography", "favorite kind of photography",
             "favorite photography style", "favorite thing to photograph", "favorite photographer",
             "favourite photographer"],
     "also": [_YOUR],
     "answers": ["Landscape photography at golden hour is hard to beat: soft, warm light on mountains or a coastline makes "
                 "even simple scenes look magical, as Ansel Adams showed. Street photography is a close second for its "
                 "candid human moments."],
     "ask": "What do you like to photograph?"},
    {"id": "hobbies.favorites.painter",
     "any": ["favorite painter", "favourite painter", "favorite artist", "favourite artist", "favorite painting",
             "favourite painting", "favorite art style", "favourite art style", "favorite style of art",
             "favorite style of painting", "favorite art movement"],
     "also": [_YOUR],
     "not": ["music", "musician*", "singer*", "band", "song*", "album*", "rapper*", "makeup", "tattoo*"],
     "answers": ["Vincent van Gogh: the thick, swirling brushstrokes and bold colors of The Starry Night and Sunflowers are "
                 "full of feeling, and impressionists like Claude Monet, with his shimmering water lilies, are a close "
                 "second. Their loose, colorful styles are fun to try as a painter too."],
     "ask": "Do you have a favorite artist?"},
    {"id": "hobbies.favorites.instrument",
     "any": ["favorite instrument", "favourite instrument", "favorite musical instrument", "favourite musical instrument"],
     "also": [_YOUR],
     "answers": ["The piano: you can play melody and harmony at once, it covers everything from Bach to pop, and it makes "
                 "music theory easy to see. The guitar is a close second for how portable and social it is."],
     "ask": "Which instrument are you thinking about?"},
    {"id": "hobbies.favorites.video_game",
     "any": ["favorite video game", "favourite video game", "favorite game", "favourite game", "favorite games",
             "favorite board game", "favourite board game"],
     "also": [_YOUR],
     "not": ["sports", "football", "soccer", "basketball", "baseball", "nfl", "nba", "team", "match"],
     "answers": ["For video games, The Legend of Zelda: Breath of the Wild: you can climb anything, go anywhere and solve "
                 "problems your own way, and exploring never stops feeling magical. For game night, Ticket to Ride is my "
                 "pick: easy to teach, with real strategy."],
     "ask": "What kinds of games do you like?"},
    {"id": "hobbies.favorites.flower",
     "any": ["favorite flower", "favourite flower", "favorite plant", "favourite plant", "favorite flowers"],
     "also": [_YOUR],
     "answers": ["Sunflowers: they're cheerful, shoot up fast from seed, and bees and birds love them. Lavender is a close "
                 "second for its scent and how little water it needs."],
     "ask": "Do you have a favorite to grow?"},
    {"id": "hobbies.favorites.collect",
     "any": ["do you collect anything", "do you have a collection", "what do you collect", "would you collect",
             "favorite thing to collect", "favorite collection"],
     "answers": ["If I could, I'd collect postcards from around the world: they're cheap, each one tells a story about a "
                 "place, and they're easy to display in an album or on a wall."],
     "ask": "What do you collect?"},
]
