"""Outings: comedy, magic and circus shows, escape rooms, drive-ins, arcades, trampoline parks,
theme park rides, concerts and festivals, Vegas shows, and nights out on a budget."""

_COMEDY = ["comedy club*", "comedy show*", "stand up show*", "standup show*", "stand up comedy", "comedy night*",
           "comedy gig*", "open mic*", "improv show*", "stand up set*", "comedy set*", "comedy special*"]
_EXPECT = ["expect", "first time", "never been", "what is it like", "what it is like", "what happens", "tips",
           "etiquette", "know before", "should i know", "need to know", "rules"]
_LENGTH = ["how long", "length", "last", "lasts", "hours", "minutes", "running time", "runtime"]
_COASTER = ["roller coaster*", "rollercoaster*", "coaster", "coasters", "thrill ride*", "big rides", "theme park rides",
            "amusement park rides"]
_CONCERT = ["concert", "concerts", "gig", "gigs", "live show", "live shows", "arena show", "arena shows",
            "stadium show", "stadium shows"]

# Signature rides by park: "What are the best rides at Universal?" (first match wins).
_RIDES = [
    (("epic universe",), "At Epic Universe, the headliners are Harry Potter and the Battle at the Ministry, Stardust "
                         "Racers, Mine-Cart Madness in Super Nintendo World and Monsters Unchained."),
    (("universal studios hollywood", "universal hollywood"),
     "At Universal Studios Hollywood, ride the Studio Tour, Harry Potter and the Forbidden Journey, Mario Kart: "
     "Bowser's Challenge and Jurassic World: The Ride."),
    (("universal",), "At Universal Orlando, the stars are Hagrid's Magical Creatures Motorbike Adventure, Jurassic "
                     "World VelociCoaster and Harry Potter and the Escape from Gringotts, and next door at Epic "
                     "Universe, Harry Potter and the Battle at the Ministry and Stardust Racers."),
    (("disneyland paris",), "At Disneyland Paris, don't miss Big Thunder Mountain, Phantom Manor, Pirates of the "
                            "Caribbean and Crush's Coaster, plus Ratatouille: The Adventure."),
    (("disneyland", "california adventure"),
     "At Disneyland, don't miss Star Wars: Rise of the Resistance, Indiana Jones Adventure, Space Mountain and Pirates "
     "of the Caribbean, plus Radiator Springs Racers and Guardians of the Galaxy: Mission Breakout! at California "
     "Adventure."),
    (("disney world", "magic kingdom", "epcot", "hollywood studios", "animal kingdom", "disney"),
     "At Walt Disney World, the headliners are TRON Lightcycle / Run and Seven Dwarfs Mine Train in Magic Kingdom, "
     "Guardians of the Galaxy: Cosmic Rewind at EPCOT, Star Wars: Rise of the Resistance at Hollywood Studios, and "
     "Avatar Flight of Passage at Animal Kingdom."),
    (("cedar point",), "At Cedar Point, the must-rides are Steel Vengeance, Millennium Force, Top Thrill 2 and "
                       "Maverick."),
    (("magic mountain",), "At Six Flags Magic Mountain, ride X2, Twisted Colossus, Tatsu and Full Throttle."),
    (("six flags",), "At Six Flags parks, ride the signature coasters first, like X2 and Twisted Colossus at Magic "
                     "Mountain or El Toro and Nitro at Great Adventure, before the lines build."),
    (("legoland",), "At Legoland, kids love the Dragon coaster, Lego Ninjago The Ride, the Driving School and Miniland."),
    (("busch gardens",), "At Busch Gardens Tampa, ride Iron Gwazi, SheiKra and Montu, then take the Serengeti safari."),
    (("dollywood",), "At Dollywood, the favorites are Lightning Rod, Thunderhead and the Big Bear Mountain coaster."),
    (("alton towers",), "At Alton Towers, ride Nemesis Reborn, The Smiler, Oblivion and Wicker Man."),
]
_GENERIC_RIDES = ("The rides people rave about are a park's signature roller coasters, its big water ride and its "
                  "newest attraction, plus a drop tower or Ferris wheel for the views. The park's app lists the top "
                  "rides with live wait times, so ride the headliners first thing.")


def _best_rides(turn, ctx):
    from . import _match_first
    return _match_first(turn, _RIDES + [((), _GENERIC_RIDES)]) if any(
        (" " + n + " ") in turn.padded for names, _ in _RIDES for n in names) else _GENERIC_RIDES


def _disney_days(turn, ctx):
    padded = turn.padded
    if " disney world " in padded or " walt disney world " in padded or " orlando " in padded or " florida " in padded:
        return ("Plan four to five days for Walt Disney World: one for each of the four parks, plus a spare day for "
                "favorites or a water park. Park hopper tickets let you split days between parks.")
    if " paris " in padded:
        return "Two days covers both Disneyland Paris parks comfortably, with a third if you want to redo favorites."
    return ("Two days covers Disneyland's two parks, Disneyland Park and Disney California Adventure, at a comfortable "
            "pace, and three lets you redo favorites. Walt Disney World in Florida, with four parks, needs four to "
            "five days.")


ENTRIES = [
    # ---- comedy ----
    {"id": "ent.outings.comedy_expect",
     "any": _COMEDY,
     "also": [_EXPECT],
     "not": ["comedy movie*", "comedy film*", "comedy series"],
     "answers": ["Expect a host who warms up the room, then a couple of comics doing 10 to 20 minutes each before "
                 "the headliner, so a club show runs about 90 minutes. Many clubs have a two-drink minimum, phones "
                 "stay in your pocket, and the front rows are where comics chat with the crowd."],
     "ask": "Who are you going to see?"},
    {"id": "ent.outings.comedy_length",
     "any": _COMEDY,
     "also": [_LENGTH],
     "not": ["comedy movie*", "comedy film*"],
     "answers": ["A comedy club show usually runs 60 to 90 minutes: an emcee, one or two openers for 10 to 20 "
                 "minutes each, then the headliner for 45 minutes to an hour. Theater tours and comedy specials "
                 "are about the same, an hour to 90 minutes of the main act."]},
    {"id": "ent.outings.comedy_crowd_work",
     "any": ["front row*", "pick on", "picks on", "picked on", "roast*", "crowd work", "make fun of", "single out",
             "singled out", "called out", "talk to the audience", "interact with the audience"],
     "also": [["comedian*", "comic", "comics", "comedy", "stand up", "standup"]],
     "answers": ["Sometimes: crowd work is part of many comics' sets, and the front rows are where they look first, "
                 "usually asking your name or job and riffing on it. It's almost always good-natured, so smile and "
                 "keep your answers short. If you'd rather stay out of it, sit a few rows back or off to the side."]},
    {"id": "ent.outings.hecklers",
     "any": ["heckl*"],
     "also": [["comedian*", "comic", "comics", "comedy", "stand up", "standup", "show", "club"]],
     "answers": ["Comics usually shut a heckler down with one quick put-down and move on, and club staff remove "
                 "anyone who keeps shouting. Talking or yelling during a set is the one big no at a comedy show, "
                 "even if you mean it kindly."]},
    # ---- magic and circus ----
    {"id": "ent.outings.magic_show",
     "any": ["magic show*", "magician*", "illusionist*", "magic act*"],
     "also": [_EXPECT + ["good for", "kids", "children", "worth", "like", "see"]],
     "not": ["how do magicians", "how does a magician", "trick work*", "tricks work*", "secret*", "learn*",
             "become a magician"],
     "answers": ["A magic show mixes close-up tricks with cards and coins, big stage illusions and a lot of comedy, "
                 "and most run about an hour to 90 minutes. Magicians love volunteers, so sit near the front if "
                 "you'd like to be picked, and keep an eye on the hand that isn't moving."],
     "ask": "Is it for a family outing or a night out?"},
    {"id": "ent.outings.learn_magic",
     "any": ["magic trick*", "card trick*", "learn magic", "learning magic", "doing magic", "coin trick*",
             "sleight of hand", "magic tricks", "become a magician", "becoming a magician"],
     "also": [["learn*", "start*", "begin*", "easy", "simple", "teach*", "practice", "practise", "how do i",
               "how can i", "first", "become", "becoming", "get into"]],
     "not": ["how do magicians", "how does a magician"],
     "answers": ["Start with self-working card tricks, which run on math rather than sleight of hand, then learn a "
                 "basic false shuffle and the double lift. The Royal Road to Card Magic and Mark Wilson's Complete "
                 "Course in Magic are the classic books, and practice in front of a mirror until each move looks "
                 "natural."],
     "ask": "Do you want to do card tricks or a show for kids?"},
    {"id": "ent.outings.magic_secrets",
     "any": ["how do magicians", "how does a magician", "how do magic tricks work", "how magic tricks work",
             "how do card tricks work", "how are magic tricks done", "how is a magic trick done",
             "how do they do magic", "how do illusionists"],
     "answers": ["Most tricks rest on a few hidden techniques: sleight of hand like palming or the double lift, "
                 "forcing a card on you while you think you chose freely, a secretly arranged or gimmicked deck, "
                 "and misdirection, which steers your eyes away at the key moment. Years of practice make the "
                 "moves invisible."]},
    {"id": "ent.outings.circus",
     "any": ["circus", "circuses", "big top"],
     "not": ["cirque*", "media circus", "circus music", "piccadilly circus", "oxford circus", "like a circus",
             "is a circus", "a total circus", "an absolute circus"],
     "answers": ["A modern circus is a two-hour show with an intermission, packed with acrobats, trapeze and aerial "
                 "silks, jugglers, clowns and daredevil acts like the motorcycle globe. Most big circuses no longer "
                 "use wild animals; Ringling Bros. came back in 2023 with human performers only. Arrive early to "
                 "find your seats, and bring a little cash for popcorn."],
     "ask": "Are you taking kids along?"},
    {"id": "ent.outings.cirque_du_soleil",
     "any": ["cirque du soleil", "cirque"],
     "answers": ["Cirque du Soleil is a Canadian circus company with no animals, just acrobats, aerialists, clowns "
                 "and live music woven into a dreamlike story, and most shows run 90 minutes to two hours. Kids "
                 "from about 5 usually love it, and the touring big-top shows and Las Vegas favorites like Mystère "
                 "and \"O\" work for all ages."]},
    # ---- escape rooms, drive-ins, arcades, trampoline parks ----
    {"id": "ent.outings.escape_room_tips",
     "any": ["escape room*", "escape game*"],
     "also": [["tip*", "advice", "first time", "strategy", "strategies", "win", "beat", "good at", "succeed",
               "never done", "never been", "hint*", "prepare", "coworkers", "team", "how do we", "how can we"]],
     "answers": ["Search the whole room first and pile every key, clue and code in one spot, then call out "
                 "everything you find, since puzzles often need pieces from different corners. Split up to cover "
                 "ground, don't force anything, and ask for a hint once you're stuck for five minutes; most "
                 "groups that escape use a couple."]},
    {"id": "ent.outings.drive_in_how",
     "any": ["drive in movie*", "drive in theater*", "drive in theatre*", "drive in cinema*", "drive ins",
             "a drive in", "the drive in", "drive in screen*"],
     "also": [["movie*", "theater*", "theatre*", "cinema*", "film*", "screen*"]],
     "not": ["bring", "pack", "take with", "restaurant*", "burger*", "food"],
     "answers": ["You pay per car or per person, park facing a giant outdoor screen, and tune your car radio to the "
                 "FM station they give you for the sound. Films start after sunset, often as a double feature, and "
                 "there's usually a snack bar, so arrive 30 to 60 minutes early for a central spot."]},
    {"id": "ent.outings.drive_in_bring",
     "any": ["drive in movie*", "drive in theater*", "drive in theatre*", "drive in cinema*", "drive ins",
             "a drive in", "the drive in"],
     "also": [["bring", "pack", "take with", "what to take", "need"]],
     "not": ["restaurant*", "burger*", "bank*", "pharmac*"],
     "answers": ["Bring blankets and pillows, camping chairs if you'd like to sit outside, bug spray, a phone "
                 "charger and a portable radio so you don't drain the car battery. Check whether outside food is "
                 "allowed, since many drive-ins rely on their snack bar, and arrive early for a central spot."]},
    {"id": "ent.outings.arcades",
     "any": ["arcade", "arcades", "barcade*", "dave and busters", "dave and buster", "dave busters", "round1"],
     "not": ["arcade game history", "first arcade game"],
     "answers": ["Yes, arcades are back in a big way: barcades pair retro cabinets like Pac-Man and Street Fighter "
                 "with drinks, and family centers like Dave & Buster's and Round1 add prize games, VR, air hockey "
                 "and bowling. Most now use a reloadable game card instead of tokens, so set a budget before you "
                 "start."]},
    {"id": "ent.outings.trampoline_park",
     "any": ["trampoline park*", "jump park*", "sky zone", "urban air", "trampoline place*"],
     "answers": ["Book the party package a few weeks ahead, and have every parent sign the online waiver before the "
                 "day, since nobody jumps without one. Most parks require their grip socks and give about an hour "
                 "of jumping plus 30 to 45 minutes in a party room, with a separate zone for little ones."],
     "ask": "How old is the birthday kid?"},
    {"id": "ent.outings.activity_first_date",
     "any": ["first date*", "date idea*", "good date", "fun date"],
     "also": [["mini golf", "minigolf", "crazy golf", "putt putt", "bowling", "arcade*", "escape room*", "karaoke",
               "trivia", "axe throwing", "go kart*", "ice skating", "roller skating", "museum*", "zoo",
               "aquarium"]],
     "answers": ["Yes, activity dates like that make great first dates: there's something to do and laugh about, so "
                 "the conversation flows on its own, and a little friendly competition breaks the ice. Plan a "
                 "drink or a bite afterward so you can actually talk."]},
    # ---- theme parks ----
    {"id": "ent.outings.coaster_fear",
     "any": _COASTER + ["drop tower*", "big drops"],
     "also": [["scared", "afraid", "fear*", "nervous", "anxious", "terrified", "phobia", "get over", "panic*",
               "brave"]],
     "answers": ["Work up to it: start with a family coaster with no loops, then try a bigger one, and sit in the "
                 "middle of the train, where the ride feels smoothest. Keep your eyes open, breathe out or scream "
                 "on the drops, and hold the bar. Coasters are extremely safe; the drive to the park is far "
                 "riskier."]},
    {"id": "ent.outings.coaster_height",
     "any": _COASTER + ["theme park ride*", "amusement park ride*", "park rides", "rides at", "disney rides",
                        "ride at disney", "universal rides", "ride the big"],
     "also": [["how tall", "height", "inches", "tall enough", "minimum height", "too short", "big enough"]],
     "not": ["bike*", "bicycle*", "horse*", "car seat*", "booster*"],
     "answers": ["Most big roller coasters need riders to be at least 48 inches (122 cm) tall, and the biggest "
                 "thrill rides ask for 52 to 54 inches, while family and kiddie coasters start at about 36 to 42 "
                 "inches. Every park lists each ride's minimum in its app and measures kids at the entrance."]},
    {"id": "ent.outings.coaster_records",
     "any": _COASTER,
     "also": [["fastest", "tallest", "biggest", "longest", "highest", "scariest", "craziest", "record", "records",
               "most extreme", "most intense", "fastest ride*"]],
     "answers": ["The fastest roller coaster is Formula Rossa at Ferrari World Abu Dhabi, which launches to 149 mph "
                 "(240 km/h) in under five seconds, and Falcon's Flight in Saudi Arabia was built to beat it. In "
                 "the US, Top Thrill 2 at Cedar Point is the tallest and fastest, at 420 feet and 120 mph."]},
    {"id": "ent.outings.express_pass",
     "any": ["express pass*", "fast pass*", "fastpass*", "lightning lane*", "flash pass*", "fast track pass*",
             "skip the line pass*", "line skip*", "genie plus"],
     "answers": ["It's worth it on busy days: on weekends, holidays and in summer, an Express Pass or Lightning Lane "
                 "can save hours of waiting and let you ride everything in a day. On a quiet weekday, arriving at "
                 "opening and riding the headliners first often works just as well, so check a crowd calendar "
                 "before you pay."]},
    {"id": "ent.outings.rides_little_kids",
     "any": ["rides", "ride", "attractions"],
     "also": [["toddler*", "little ones", "little kids", "young kids", "small kids", "preschool*", "2 year old",
               "3 year old", "4 year old", "5 year old", "small children", "young children", "little one",
               "6 year old", "7 year old", "kids are", "my kids", "our kids", "year olds"],
              ["park", "parks", "disney*", "universal", "legoland", "fair", "carnival", "theme park*",
               "amusement park*", "six flags", "funfair", "sesame place", "dollywood"]],
     "not": ["bike*", "bicycle*", "car seat*", "scooter*", "horse*", "car ride*", "long drive*", "teen*",
             "thrill*", "scariest", "fastest", "biggest", "intense", "coaster fan*"],
     "answers": ["Little ones love carousels, teacups, kiddie coasters, boat rides and gentle dark rides; at Disney, "
                 "Dumbo, Peter Pan's Flight, It's a Small World and Winnie the Pooh are classics. Check height "
                 "limits before you go, use rider switch so adults can take turns on the big rides, and plan the "
                 "day around naps."]},
    {"id": "ent.outings.theme_park_food",
     "any": ["own food", "outside food", "bring food", "bring snacks", "bring our own", "bring my own", "pack a lunch",
             "packed lunch", "bring a cooler", "bring lunch"],
     "also": [["theme park*", "amusement park*", "disney*", "universal studios", "universal orlando", "six flags",
               "water park*", "legoland", "cedar point", "busch gardens", "seaworld", "knott s"]],
     "not": ["dog park*", "national park*", "state park*", "car park*"],
     "answers": ["Most theme parks let you bring snacks and sealed water, and Disney's parks allow your own food and "
                 "non-alcoholic drinks, even a small soft cooler, as long as there's no glass. Some parks allow only "
                 "baby food and medical needs, so check the park's website; packing lunch saves a lot, since park "
                 "meals cost $15 to $25 each."]},
    {"id": "ent.outings.zoo_with_kids",
     "any": ["zoo", "zoos", "aquarium", "safari park", "wildlife park"],
     "also": [["tips", "kids", "children", "toddler*", "family", "first time", "plan*", "bring", "visit", "expect"]],
     "not": ["job", "work at", "volunteer*", "ethic*", "cruel", "animal rights", "keeper", "zookeeper", "pet"],
     "answers": ["Go early, when the animals are most active and it's cooler, grab a map to plan around feeding times "
                 "and keeper talks, and let the kids pick a few must-see animals. Pack water, snacks, sunscreen and a "
                 "stroller for little ones, and plan a break at the playground or splash area."],
     "ask": "How old are the kids?"},
    {"id": "ent.outings.symphony",
     "any": ["symphony", "orchestra", "classical concert*", "classical music concert*", "philharmonic",
             "chamber music concert*"],
     "also": [["first time", "etiquette", "expect", "tips", "rules", "clap", "applaud", "wear", "know", "never been"]],
     "not": ["join", "joining", "play in", "playing in", "school orchestra", "youth orchestra", "audition*",
             "instrument*", "conduct", "conducting", "practice", "practise", "band"],
     "answers": ["Arrive 15 minutes early, silence your phone, and hold your applause until the whole piece ends: most "
                 "works have several movements with pauses between them, and the program lists them. Smart casual "
                 "is fine, and if you're unsure when to clap, wait until the conductor lowers their arms and turns "
                 "around."]},
    {"id": "ent.outings.ballet",
     "any": ["ballet", "ballets"],
     "also": [["first time", "expect", "etiquette", "never been", "see", "watch", "performance", "tickets",
               "show"]],
     "not": ["class", "classes", "lesson*", "dancer", "dancing", "shoes", "flats", "barre", "workout", "learn",
             "learning", "start", "starting", "my daughter", "my son", "kids", "adult"],
     "answers": ["A ballet tells its story through dance and music alone, so read the synopsis in the program first. "
                 "Arrive early, silence your phone, applaud after big solos and at the curtain call, and wear smart "
                 "casual clothes. The Nutcracker, Swan Lake and Giselle are wonderful first ballets."]},
    {"id": "ent.outings.group_activity",
     "any": ["group of friends", "group activit*", "big group", "with friends", "friends group", "group outing*",
             "group of us", "bunch of friends"],
     "also": [["activity", "activities", "something fun", "things to do", "fun ideas", "outing", "what can we do",
               "what should we do", "day out"]],
     "not": ["game", "games", "trip", "vacation", "travel", "kids", "children", "work", "coworkers", "team building"],
     "answers": ["Great group activities are an escape room, bowling or mini golf, a trivia or karaoke night, a cooking "
                 "class, axe throwing, go-karts, a hike and picnic, or a game night at home with Codenames and "
                 "Jackbox."],
     "ask": "How many of you are there, and what's the budget?"},
    {"id": "ent.outings.karaoke_gear",
     "any": ["karaoke"],
     "also": [["equipment", "machine", "speaker*", "microphone*", "mic", "mics", "set up", "setup", "app", "apps",
               "at home", "need"]],
     "not": ["bar", "bars", "song", "songs", "sing"],
     "answers": ["You need a screen, the tracks and microphones: karaoke videos on YouTube or an app like KaraFun on a "
                 "smart TV, plus a Bluetooth karaoke speaker with two wireless mics, covers it for under $100. A "
                 "console sing-along game works too, and print a song list so nobody hogs the remote."]},
    {"id": "ent.outings.vinyl_collecting",
     "any": ["vinyl", "vinyl records", "record collection", "collecting records", "record player*", "turntable*"],
     "also": [["start", "starting", "begin*", "collect*", "where", "first", "tips", "get into", "new to"]],
     "not": ["broken", "fix", "will not", "not working", "repair", "skipping", "floor*", "flooring", "plank*",
             "siding", "fence", "window*", "wrap",
             # keeping a collection is hobby_talk's (pybot/knowledge/hobbies/collections.py)
             "organiz*", "organis*", "store", "stored", "storing", "storage", "clean*", "display*", "shelf", "shelves",
             "worth", "value", "valuable", "out of hand", "protect*", "condition", "warp*", "mess", "sort*"],
     "answers": ["Start with a decent turntable that has a built-in preamp, like the Audio-Technica AT-LP120X, and "
                 "powered speakers, then buy records you'll actually play: albums you love new, and classics from used "
                 "record shops and thrift stores. Store them upright away from heat, and clean them with a "
                 "carbon-fiber brush."],
     "ask": "What kind of music do you want to collect?"},
    {"id": "ent.outings.best_rides",
     "any": ["best rides", "top rides", "must do rides", "must ride", "best attractions", "top attractions",
             "most popular rides", "best ride", "rides to do", "favorite rides", "rides are the best",
             "rides should", "rides we should", "rides i should", "coolest rides", "must do attractions"],
     "also": [["park", "parks", "disney*", "universal", "six flags", "cedar point", "legoland", "busch gardens",
               "seaworld", "epic universe", "magic kingdom", "epcot", "hollywood studios", "animal kingdom",
               "dollywood", "alton towers", "amusement", "theme", "magic mountain"]],
     "not": ["toddler*", "little ones", "little kids", "young kids", "small kids", "preschool*", "national park*",
             "water park*"],
     "answers": [_best_rides]},
    {"id": "ent.outings.disney_days",
     "any": ["disneyland", "disney world", "walt disney world", "disney parks", "disney park", "disneyland paris"],
     "also": [["how many days", "how long should", "how many nights", "days do we need", "days do i need",
               "enough time", "one day enough", "two days", "three days", "how long do we need", "how long do i need",
               "days should"]],
     "answers": [_disney_days]},
    {"id": "ent.outings.vip_tickets",
     "any": ["vip ticket*", "vip package*", "meet and greet*", "vip experience*", "vip pass*", "vip access",
             "vip concert*"],
     "answers": ["VIP packages are sold through the artist's official site or Ticketmaster at presale, and usually "
                 "bundle premium seats or early entry with exclusive merch, a lounge and sometimes a meet-and-greet. "
                 "Join the artist's fan club or mailing list for presale codes, and expect two to five times the "
                 "regular price."]},
    {"id": "ent.outings.concert_ticket_cost",
     "any": ["concert ticket*", "concert tickets", "tickets to a concert", "ticket prices", "ticket price",
             "tickets cost", "tickets usually cost", "ticket cost", "cost to go to a concert", "concerts cost"],
     "also": [["how much", "cost", "costs", "price", "prices", "expensive", "average", "cheap*"]],
     "not": ["movie*", "cinema", "film*", "broadway", "musical*", "theater", "theatre", "flight*", "train", "bus",
             "museum*", "park*", "game", "games", "match*", "trains", "buses", "plane*", "airline*", "fly",
             "flying", "airfare*", "one way", "round trip*", "roundtrip*", "return ticket*", "subway", "metro",
             "ferry"],
     "answers": ["Tickets for big-name artists usually run about $50 to $150, while stadium tours by the biggest stars "
                 "often cost $150 to $500 or more for good seats, and small club shows can be $20 to $40. Dynamic "
                 "pricing pushes popular dates up, so buy at the presale and skip resale markups."]},
    # ---- concerts and festivals ----
    {"id": "ent.outings.concert_bring",
     "any": _CONCERT + ["first concert"],
     "also": [["bring", "pack", "take with", "take in", "what to take", "need to take", "allowed in", "bag"]],
     "not": ["festival*"],
     # "What should I bring?" reads as a list ask, and a list row for the word "show" or "stadium" (0.62)
     # beat this at 0.59 on "my first big stadium show".
     "weight": 0.05,
     "answers": ["Bring your ticket on your phone (screenshot it in case the signal is bad), ID, a charged phone and "
                 "a small power bank, earplugs, and a card or a little cash. Check the venue's bag policy first: "
                 "many arenas allow only small or clear bags and don't let in water bottles."],
     "ask": "Who are you going to see?"},
    {"id": "ent.outings.concert_arrive",
     "any": _CONCERT,
     "also": [["how early", "what time should", "when should i arrive", "when to arrive", "when should i get",
               "arrive", "get there", "doors open", "line up", "queue", "start time"]],
     "answers": ["With an assigned seat, getting there 30 to 45 minutes before the opener is plenty, and the "
                 "headliner usually comes on an hour or more after that. For a general admission floor, fans line "
                 "up hours early to get close, so aim for when doors open or earlier if you want the front."],
     "ask": "Do you have a seat or a standing ticket?"},
    {"id": "ent.outings.biggest_music_festival",
     "any": ["biggest", "largest", "most famous", "most popular", "best known", "oldest"],
     "also": [["music festival*", "rock festival*", "edm festival*", "festival", "festivals"],
              ["music", "musical", "rock", "edm", "concert*", "bands", "lineup", "coachella", "glastonbury"]],
     "not": ["film festival*", "food festival*"],
     "answers": ["The most famous music festivals are Glastonbury in England, Coachella in California, Tomorrowland "
                 "in Belgium and Rock in Rio, while Vienna's free Donauinselfest draws around 3 million people over "
                 "three days, and Milwaukee's Summerfest bills itself as the world's largest music festival."]},
    {"id": "ent.outings.biggest_festival_world",
     "any": ["biggest", "largest"],
     "also": [["festival", "festivals", "gathering", "celebration"], ["world", "earth", "planet", "ever"]],
     "not": ["music", "film*", "food", "beer", "wine"],
     "answers": ["The Kumbh Mela in India is the biggest gathering on Earth: the 2025 Maha Kumbh at Prayagraj drew "
                 "hundreds of millions of pilgrims over six weeks. For music, the biggest names are Glastonbury, "
                 "Coachella, Tomorrowland and Rock in Rio."]},
    {"id": "ent.outings.pick_festival",
     "any": ["festival", "festivals", "music festival*"],
     "also": [["pick", "choose", "which one", "decide", "first festival", "first music festival", "right one",
               "how do i find", "which festival"],
              ["music", "lineup", "concert*", "bands", "artists", "camping", "edm", "rock"]],
     # Finding friends in the crowd is safety (venues); which sets to see is concert_facts.festival_schedule.
     "not": ["film festival*", "food festival*", "separated", "lose each other", "my friends", "which acts",
             "what acts", "acts to see", "sets to see", "bands to see", "who to see", "schedule", "clash*"],
     "answers": ["Start with the lineup: pick the one where you'd happily see at least five acts, then weigh size, "
                 "camping or day tickets, and travel costs. A smaller festival is easier for a first time, with "
                 "shorter lines and less walking, and early-bird tickets are always the cheapest."],
     "ask": "What kind of music do you like?"},
    {"id": "ent.outings.film_festival_tickets",
     "any": ["film festival*", "movie festival*", "sundance", "tribeca", "tiff", "toronto international film festival",
             "berlinale", "venice film festival", "cannes film festival"],
     "also": [["ticket*", "pass", "passes", "attend", "attending", "get in", "public", "can anyone", "badge*"]],
     "answers": ["Most film festivals sell passes and single tickets to the public on their website: Sundance, "
                 "Toronto (TIFF) and Tribeca all have public screenings, while Cannes is mostly industry-only apart "
                 "from free open-air beach screenings. Tickets go on sale weeks ahead and premieres sell out fast, "
                 "but standby lines at the door often get you in."]},
    {"id": "ent.outings.karaoke_songs",
     "any": ["karaoke"],
     "also": [["song", "songs", "sing", "what to sing", "tune", "tunes", "track*", "pick"]],
     "answers": ["Karaoke crowd-pleasers are Don't Stop Believin', Bohemian Rhapsody, Livin' on a Prayer, I Will "
                 "Survive, Dancing Queen, Mr. Brightside and Sweet Caroline. For an easy solo, try I Want It That "
                 "Way, Valerie or Mamma Mia, and group songs like Wannabe take the pressure off nervous singers."]},
    {"id": "ent.outings.cosplay_start",
     "any": ["cosplay*"],
     "also": [["start*", "begin*", "how do i", "first", "new to", "get into", "tips", "how to", "ideas"]],
     "answers": ["Pick a character you love with a simple, recognizable outfit, and start by closet cosplaying: "
                 "build the look from thrifted clothes, a wig and a prop or two made from EVA foam or cardboard. "
                 "Kamui Cosplay's tutorials are a great guide, and a local convention is the friendliest place to "
                 "debut your first costume."],
     "ask": "Which character are you thinking of?"},
    # ---- Las Vegas shows ----
    {"id": "ent.outings.vegas_shows",
     "any": ["vegas", "las vegas"],
     "also": [["shows", "a show", "show to see", "show tickets", "entertainment", "residenc*", "performance*", "cirque",
               "magic", "concert*"]],
     "not": ["weather", "hotel*", "flight*", "wedding*", "gambl*", "casino*"],
     "answers": ["Vegas classics are Cirque du Soleil's \"O\" at the Bellagio and Mystère at Treasure Island, "
                 "Absinthe at Caesars Palace, and Blue Man Group at the Luxor. Check which singers have a "
                 "residency while you're there, and the free Bellagio fountains are a great extra."],
     "ask": "Are you after a big production or a comedy or magic show?"},
    # ---- nights out ----
    {"id": "ent.outings.cheap_fun",
     "any": ["cheap", "for free", "free things", "free activities", "free fun", "free stuff", "free ideas",
             "free events", "free or cheap", "cheap or free", "on a budget", "without spending", "low cost",
             "inexpensive", "not much money", "no money", "broke", "budget friendly", "frugal", "spend much",
             "costs nothing"],
     "also": [["fun", "things to do", "something to do", "weekend", "activities", "activity", "entertain*",
               "bored", "night out", "date"]],
     "not": ["app", "apps", "software", "game*", "flight*", "hotel*", "trip*", "vacation*", "travel*",
             "spending a whole weekend", "spending the whole weekend", "spending all weekend", "spending a whole day",
             "spending the whole day", "spending all day", "spending hours", "spending days", "spending forever",
             "spending ages", "spending a weekend"],
     "answers": ["Plenty is free or nearly free: a hike or picnic in a park, a museum's free day, your library "
                 "(books, films, games and events), a farmers' market, an outdoor concert or movie night, a game "
                 "night or potluck at home, or a bike ride through a part of town you've never explored."],
     "ask": "Is it for you, a date or the family?"},
    {"id": "ent.outings.night_ideas",
     "any": ["friday night", "saturday night", "weekend night", "night out", "evening out"],
     "also": [["fun", "something to do", "things to do", "what to do", "what can we do", "what can i do", "ideas",
               "not a bar", "instead of a bar", "besides a bar", "other than", "isn't a bar",
               "is not a bar"]],
     "not": ["watch", "movie*", "film*", "cook*", "dinner", "eat", "recipe*", "sleep*", "kids", "baby", "work",
             "study", "homework", "date", "dates", "partner", "boyfriend", "girlfriend", "wife", "husband",
             "anniversary"],
     "answers": ["Pick something with a built-in activity: bowling, an escape room, a comedy club, karaoke, a trivia "
                 "night, a late museum opening, axe throwing or mini golf. For a night in, a game night or a themed "
                 "movie and pizza night works, and local listings show live music and pop-up events."],
     "ask": "Is it for a group of friends or a date?"},
]
