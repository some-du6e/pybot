"""Popularity of hobbies, music, games, shows and activities (format in pybot/modules/popular.py)."""

POPULAR = [
    {"id": "knitting", "names": [r"knit\w*", r"crochet\w*"],
     "text": "Yes, knitting and crochet are hugely popular: millions of people do them worldwide, they boomed again "
             "during the pandemic, and Ravelry, the main online community for yarn crafts, has millions of members."},
    {"id": "gardening", "names": [r"garden\w*", r"growing (?:my|your|our) own (?:food|vegetables)"],
     "text": "Yes, gardening is one of the most popular hobbies: more than half of US households do some gardening, "
             "and growing your own vegetables and herbs has boomed in recent years."},
    {"id": "photography", "names": [r"photography", r"taking (?:photos|pictures)"],
     "text": "Yes, photography is one of the world's most popular hobbies, helped by smartphones: more than a trillion "
             "photos are taken every year, and communities like Instagram and Flickr are built around it."},
    {"id": "birdwatching", "names": [r"bird ?watch\w*", r"birding", r"birders?"],
     "text": "Yes, birdwatching is surprisingly popular: the US Fish and Wildlife Service counts about 96 million "
             "Americans who watch birds, and free apps like Merlin and eBird have made it easier than ever."},
    {"id": "fishing", "names": [r"fishing", r"angling", r"fly fishing"],
     "text": "Yes, fishing is one of the most popular outdoor activities: more than 50 million Americans go fishing each "
             "year, and it's a favorite way to relax outdoors in many countries."},
    {"id": "camping", "names": [r"camping", r"glamping"],
     "text": "Yes, camping is very popular: tens of millions of Americans camp each year, and it grew strongly after "
             "2020, with many first-timers and younger campers trying it."},
    {"id": "hiking", "names": [r"hiking", r"backpacking", r"trekking"],
     "text": "Yes, hiking is one of the most popular outdoor activities, with around 60 million participants a year in "
             "the US alone. It's free, good exercise, and there are trails for every level."},
    {"id": "reading", "names": [r"reading", r"books", r"book clubs?"],
     "not": [r"reading glasses", r"meter reading"],
     "text": "Yes, reading is still hugely popular: about three in four American adults read at least one book a year, "
             "and audiobooks, e-readers and BookTok have brought in lots of new readers."},
    {"id": "audiobooks", "names": [r"audiobooks?", r"audible"],
     "text": "Yes, audiobooks are booming: more than half of American adults have listened to one, and sales have grown "
             "by double digits almost every year for over a decade."},
    {"id": "chess", "names": [r"chess"],
     "text": "Yes, chess is hugely popular: an estimated 600 million people play worldwide, and Chess.com alone has more "
             "than 100 million members, many of whom joined during the online chess boom of recent years."},
    {"id": "escape_rooms", "names": [r"escape rooms?"],
     "text": "Yes, escape rooms are very popular: there are thousands of them around the world, and they're a favorite "
             "for birthdays, team building and group nights out."},
    {"id": "bowling", "names": [r"bowling", r"ten pin", r"tenpin"],
     "text": "Yes, bowling is still popular: tens of millions of people bowl in the US each year, and many alleys have "
             "reinvented themselves with food, drinks, music and glow-in-the-dark nights."},
    {"id": "karaoke", "names": [r"karaoke"],
     "text": "Yes, karaoke is popular around the world and hugely so in Japan, where it was invented in the early 1970s "
             "and private karaoke rooms are in every city. Karaoke bars and nights are common in the US and Korea too."},
    {"id": "anime", "names": [r"anime", r"manga"],
     "text": "Yes, anime is hugely popular worldwide: shows like Demon Slayer, One Piece and Attack on Titan are among "
             "the most-watched on Netflix, and Crunchyroll, the biggest anime streamer, has over 15 million subscribers."},
    {"id": "kpop", "names": [r"k ?pop", r"korean pop", r"bts", r"blackpink"],
     "text": "Yes, K-pop is a global phenomenon: groups like BTS, BLACKPINK and Stray Kids top charts and sell out "
             "stadiums worldwide, and their fan communities are among the biggest online."},
    {"id": "jazz", "names": [r"jazz"],
     "text": "It still has a big, loyal following, though it's less mainstream than in its 1930s and 40s heyday: jazz "
             "clubs and festivals thrive in cities like New York, New Orleans and Montreal, and artists like Samara Joy "
             "and Kamasi Washington bring in younger fans."},
    {"id": "classical", "names": [r"classical music", r"classical", r"orchestra\w*", r"opera"],
     "text": "Yes, classical music still has a big audience: orchestras and opera houses play to millions every year, "
             "and it's hugely popular on study, focus and sleep playlists and in film and game scores."},
    {"id": "country", "names": [r"country music", r"country songs?", r"country singers?", r"country artists?"],
     "text": "Yes, country is one of the biggest genres in the US, and it's growing abroad, especially in Canada, "
             "Australia and the UK, with stars like Morgan Wallen, Luke Combs and Kacey Musgraves streaming in the "
             "billions."},
    {"id": "hip_hop", "names": [r"hip ?hop", r"rap music", r"rap"],
     "text": "Yes, hip hop is one of the most popular genres in the world: in the US, hip hop and R&B together have been "
             "the most-streamed genre for years, with stars like Drake, Kendrick Lamar and Travis Scott."},
    {"id": "rock", "names": [r"rock music", r"rock and roll", r"rock"],
     "not": [r"rock climb\w*", r"rocks"],
     "text": "Yes, rock is still one of the most popular genres worldwide: bands like Queen, AC/DC and Fleetwood Mac "
             "stream in the billions and rock festivals still sell out, though pop and hip hop now lead the charts."},
    {"id": "vinyl", "names": [r"vinyl", r"records?", r"record players?", r"turntables?"],
     "not": [r"world records?", r"medical records?", r"criminal records?", r"track records?"],
     "text": "Yes, vinyl is back: record sales have grown for more than 15 years in a row, and in the US records now "
             "outsell CDs, with Taylor Swift among the top sellers."},
    {"id": "ukulele", "names": [r"ukuleles?"],
     "text": "Yes, the ukulele has boomed over the last 20 years: it's cheap, small and one of the easiest instruments "
             "to start, so it's a favorite with beginners, schools and YouTube learners."},
    {"id": "guitar_piano", "names": [r"guitars?", r"pianos?", r"keyboards?"],
     "not": [r"computer keyboards?", r"typing"],
     "text": "Yes, guitar and piano are the two most popular instruments to learn, with millions of beginners every "
             "year, and apps like Yousician and Simply Piano have made starting at home easy."},
    {"id": "broadway", "names": [r"broadway", r"musicals?", r"west end"],
     "text": "Yes, Broadway is very popular: it sells over 12 million tickets a season, with long-running hits like The "
             "Lion King, Wicked and Hamilton, and London's West End draws similar crowds."},
    {"id": "theme_parks", "names": [r"theme parks?", r"amusement parks?", r"disney world", r"walt disney world",
                                    r"disneyland", r"universal studios"],
     "text": "Yes, theme parks are hugely popular: the world's top 25 parks draw about 250 million visits a year, led by "
             "Disney's Magic Kingdom in Florida with around 17 million."},
    {"id": "video_games", "names": [r"video games?", r"gaming", r"gamers?"],
     "text": "Yes, video games are among the most popular kinds of entertainment: over 3 billion people play worldwide, "
             "and the games industry earns more than movies and music combined."},
    {"id": "minecraft", "names": [r"minecraft"],
     "text": "Yes, Minecraft is the best-selling video game of all time, with over 300 million copies sold, and it's "
             "still one of the most played games, especially with kids and teens."},
    {"id": "netflix", "names": [r"netflix"],
     "text": "Yes, Netflix is the world's biggest streaming service, with over 300 million paid memberships in more "
             "than 190 countries."},
    {"id": "tiktok", "names": [r"tiktok", r"tik tok"],
     "text": "Yes, TikTok is one of the most popular apps in the world, with over a billion monthly users, most of them "
             "teens and young adults."},
    {"id": "puzzles", "names": [r"puzzles?", r"jigsaws?", r"crosswords?", r"sudoku", r"wordle"],
     "text": "Yes, puzzles are hugely popular: jigsaw sales boomed during the pandemic, and daily games like Wordle, "
             "Connections and the crossword have millions of players."},
    {"id": "pottery", "names": [r"pottery", r"ceramics?", r"wheel throwing"],
     "text": "Yes, pottery has had a big revival: wheel-throwing classes and studios have waiting lists in many cities, "
             "helped by shows like The Great Pottery Throw Down and lots of social media."},
    {"id": "baking", "names": [r"baking", r"sourdough"],
     "text": "Yes, home baking is very popular, and it boomed during the pandemic, helped by shows like The Great "
             "British Bake Off and endless baking videos online."},
    {"id": "yoga", "names": [r"yoga"],
     "text": "Yes, yoga is very popular: an estimated 300 million people practice it worldwide, including tens of "
             "millions of Americans, and there are classes in nearly every town and online."},
    {"id": "pilates", "names": [r"pilates", r"reformer"],
     "text": "Yes, pilates is one of the fastest-growing workouts: reformer studios have opened in most cities, and "
             "at-home mat workouts have millions of followers online."},
    {"id": "crossfit", "names": [r"crossfit"],
     "text": "Yes, CrossFit has a big following: there are thousands of affiliated gyms worldwide, and hundreds of "
             "thousands of people take part in its yearly Open competition."},
    {"id": "meditation", "names": [r"meditat\w*", r"mindfulness"],
     "text": "Yes, meditation has gone mainstream: millions use apps like Headspace and Calm, and about one in six US "
             "adults meditates."},
    {"id": "climbing", "names": [r"rock climbing", r"climbing", r"bouldering"],
     "text": "Yes, climbing has boomed: indoor climbing and bouldering gyms have opened in most cities, and the sport "
             "joined the Olympics at Tokyo 2020."},
    {"id": "skateboarding", "names": [r"skateboard\w*"],
     "text": "Yes, skateboarding is popular worldwide, with tens of millions of skaters, and it became an Olympic sport "
             "at Tokyo 2020."},
    {"id": "surfing", "names": [r"surfing"],
     "text": "Yes, surfing is popular wherever there are good waves, from California and Hawaii to Australia, Portugal "
             "and Bali, and it became an Olympic sport at Tokyo 2020."},
    {"id": "snowboarding", "names": [r"snowboard\w*"],
     "text": "Yes, snowboarding is popular at nearly every ski resort, with millions of riders worldwide, and it's been "
             "an Olympic sport since 1998."},
    {"id": "paddling", "names": [r"kayak\w*", r"paddle ?board\w*", r"canoe\w*"],
     "text": "Yes, kayaking and paddleboarding are among the fastest-growing water sports, with rentals and tours on "
             "lakes, rivers and coasts almost everywhere."},
    {"id": "tattoos", "names": [r"tattoos?"],
     "text": "Yes, tattoos are mainstream now: about a third of American adults have at least one, and the share is "
             "higher among people under 50."},
]
