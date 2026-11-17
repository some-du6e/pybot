"""The bot's take on popular pastimes: food, garden, games, outdoors, learning and making
(format in __init__.py). Most names here are loose: "cooking" or "running" alone is about a
hobby only when the message says so, and the specific asks stay with their own areas."""

HOBBIES = [
    {"id": "cooking",
     "names": ["cooking as a hobby", "cooking classes", "learning to cook", "learn to cook"],
     "loose": ["cooking", "to cook"],
     "take": "Cooking is a great creative hobby: you can play with flavors, plating and whole new cuisines, and you get "
             "to eat the results. Start by mastering a few dishes you love, then try one new recipe or cuisine a week "
             "and put your own twist on it.",
     "start": "Start with five or six simple dishes you love, like an omelet, a stir-fry, a pasta sauce, "
              "roast chicken with vegetables and a soup, and make each a few times until you don't need "
              "the recipe. Learn basic knife skills, keep olive oil, salt, garlic, onions and lemons on "
              "hand, and try one new recipe a week.",
     "supplies": "A sharp chef's knife, a big cutting board, a 10 to 12 inch nonstick or cast-iron "
                 "skillet, a large pot, a sheet pan, measuring cups and spoons, a wooden spoon, a spatula"
                 " and tongs cover almost every beginner recipe. Add other tools only when a recipe needs"
                 " them.",
     "first": "Great first dishes are scrambled eggs or an omelet, pasta with garlic and olive oil, a "
              "vegetable stir-fry with rice, sheet-pan chicken and vegetables, chili and banana bread: "
              "each teaches a core skill and is hard to ruin.",
     "hard": "Not at all: if you can follow a recipe, you can cook. Start with simple dishes, taste as "
             "you go, and within a few weeks you'll make weeknight dinners with confidence.",
     "cost": "Cooking at home is cheaper than eating out from day one. A basic kit of a chef's knife, "
             "cutting board, skillet, pot and sheet pan costs about $100, or less from thrift stores, and"
             " pantry staples like rice, beans, pasta, eggs and spices keep everyday meals cheap.",
     "time": "You can cook simple, tasty dinners within a few weeks: an omelet, pasta sauce or stir-fry "
             "takes one or two tries. Most people feel confident improvising after six months to a year "
             "of cooking a few times a week.",
     "improve": "Cook often and repeat dishes until you can make them without a recipe, then change one "
                "thing at a time. Learn knife skills and how to season with salt and acid, taste as you "
                "go, watch technique videos from cooks like J. Kenji Lopez-Alt or Pro Home Cooks, and try"
                " one new cuisine or skill each month.",
     "ask": "What kind of food do you like to cook?"},
    {"id": "baking",
     "names": ["baking as a hobby", "bread baking", "baking bread", "sourdough baking"],
     "loose": ["baking", "to bake"],
     "not": ["baking soda", "baking powder", "baking sheet", "baking sheets", "baking dish", "baking pan",
             "baking paper", "baking tray", "baking time", "baking temperature"],
     "take": "Baking is a lovely creative hobby: you can experiment with flavors and decorating, and everyone loves "
             "tasting the results. Start with forgiving bakes like banana bread, cookies or muffins, weigh your "
             "ingredients, then move on to bread and layer cakes.",
     "start": "Start with forgiving bakes like banana bread, chocolate chip cookies, brownies and "
              "muffins, then move on to a simple loaf of bread and a pie. Measure by weight with a "
              "kitchen scale if you can, use room-temperature butter and eggs, and preheat the oven "
              "fully: baking rewards following the recipe exactly.",
     "supplies": "A kitchen scale, measuring cups and spoons, two mixing bowls, a whisk and spatula, two "
                 "sheet pans, a 9 by 13 inch pan, a loaf pan, a muffin tin, parchment paper and an oven "
                 "thermometer cover most recipes. A hand or stand mixer is the first upgrade worth "
                 "buying.",
     "first": "Great first bakes are chocolate chip cookies, banana bread, brownies, blueberry muffins "
              "and a simple no-knead bread: they're forgiving and teach measuring, mixing and judging "
              "when something is done.",
     "hard": "It's easy to start and takes practice to master: cookies, brownies, muffins and banana "
             "bread turn out well on the first try if you follow the recipe exactly. Bread, pastry and "
             "macarons are harder, so build up to them once you're comfortable measuring and judging "
             "doneness.",
     "cost": "Baking is affordable: flour, sugar, butter and eggs are cheap, and a basic set of bowls, "
             "measuring cups, sheet pans, a loaf pan and a kitchen scale costs about $60 to $100. A stand"
             " mixer is a nice upgrade later but not essential.",
     "time": "Simple bakes like cookies, muffins and quick breads come out well within a few tries, and "
             "most people get comfortable with yeast bread after a few weeks of weekend baking. Pastry, "
             "laminated dough and decorated cakes take months of practice.",
     "ask": "What would you like to bake first?"},
    {"id": "gardening",
     "names": ["gardening as a hobby"],
     "loose": ["gardening", "growing vegetables", "growing my own vegetables", "growing herbs", "a garden"],
     "take": "Gardening is a wonderful hobby: it gets you outside, it's calming, and you can grow your own herbs, "
             "flowers or vegetables. Start small with a few pots or one raised bed and easy plants like basil, "
             "lettuce, cherry tomatoes or marigolds.",
     "ask": "Do you have a yard or a balcony?"},
    {"id": "reading",
     "names": ["reading as a hobby"],   # book clubs are their own row below
     "loose": ["reading", "to read", "books"],
     "not": ["reading glasses", "meter reading", "reading comprehension", "reading level", "reading to my",
             "reading to kids", "reading to children", "read to my"],
     "take": "Reading is a wonderful hobby: it's cheap, relaxing and takes you anywhere. Your library lends free books, "
             "e-books and audiobooks through the Libby app, and a book club makes it social.",
     "start": "Pick books you'd genuinely enjoy, not ones you think you should read: a gripping thriller,"
              " a funny memoir or a book a friend loved. Read 10 to 20 minutes a day at a set time, like "
              "in bed, keep a book or the Libby app on your phone, and let yourself quit books that bore "
              "you.",
     "supplies": "All you need is a library card: libraries lend print books, e-books and audiobooks "
                 "free, through apps like Libby. An e-reader like a Kindle or Kobo is nice if you read a "
                 "lot, and Goodreads or StoryGraph help you track books and find the next one.",
     "ask": "What kind of books do you enjoy?"},
    {"id": "hiking",
     "names": ["hiking as a hobby", "hillwalking"],
     "loose": ["hiking", "to hike", "hikes"],
     "take": "Hiking is a great hobby: it's free, good exercise and a calming way to get outdoors. Start with short, "
             "well-marked trails of 3 to 5 km, wear comfortable shoes with good grip, and use an app like AllTrails "
             "to find routes and read recent reviews.",
     "ask": ""},
    {"id": "rock_climbing",
     "names": ["rock climbing", "bouldering", "indoor climbing", "climbing gym"],
     "loose": ["climbing"],
     "not": ["stairs", "mountain everest", "everest", "kilimanjaro"],
     "take": "Rock climbing is a great hobby: it's a full-body workout, a mental puzzle and a very friendly community. "
             "Start at an indoor climbing gym with bouldering, which needs only rented shoes and chalk, and take an "
             "intro class to learn the basics.",
     "ask": ""},
    {"id": "yoga",
     "names": ["yoga as a hobby"],
     "loose": ["yoga"],
     "take": "Yoga is a great hobby: it builds flexibility and strength and is wonderfully calming. Start with a "
             "beginner or hatha class, or free videos like Yoga With Adriene, two or three times a week for 20 to 30 "
             "minutes.",
     "ask": ""},
    {"id": "running",
     "names": ["running as a hobby"],
     "loose": ["running", "jogging"],
     "not": ["running late", "running out", "running a business", "running errands", "running nose", "runny nose"],
     "take": "Running is a great hobby: it's cheap, flexible and does wonders for fitness and mood. Start with a "
             "run-walk plan like Couch to 5K three times a week, go slowly enough to talk, and get proper running "
             "shoes fitted.",
     "ask": ""},
    {"id": "cycling",
     "names": ["cycling as a hobby"],
     "loose": ["cycling", "biking", "bike riding", "riding a bike"],
     "take": "Cycling is a great hobby: it's easy on the joints, gets you exploring and is good exercise. Start with "
             "short rides on quiet roads or bike paths, wear a helmet, and join a local group ride once you're "
             "comfortable.",
     "ask": ""},
    {"id": "swimming",
     "names": ["swimming as a hobby"],
     "loose": ["swimming"],
     "take": "Swimming is a great hobby: it works your whole body, is gentle on your joints and is very relaxing. Start "
             "with two or three sessions a week at your local pool, and take adult lessons if you want to improve "
             "your stroke.",
     "ask": ""},
    {"id": "chess",
     "names": ["chess", "playing chess", "learning chess"],
     "take": "Chess is a great hobby: it sharpens memory and problem-solving, and there's always more to learn. "
             "Chess.com and Lichess let you play people at your level for free, with lessons and puzzles, and many "
             "towns have chess clubs.",
     "start": "Learn how each piece moves and the basic rules, like check, checkmate and castling, then "
              "play lots of games for free on Chess.com or Lichess, which also have beginner lessons and "
              "puzzles. Three opening principles take you far: control the center, bring out your knights"
              " and bishops early, and castle.",
     "supplies": "Nothing at all to start: Chess.com and Lichess are free in a browser or on your phone. "
                 "If you want a real set, a roll-up vinyl board with plastic tournament-size Staunton "
                 "pieces costs about $20, and a chess clock is handy later for timed games.",
     "hard": "The rules take an afternoon to learn, and getting good takes years, which is part of the "
             "fun. A few tactics puzzles a day is the fastest way to improve.",
     "ask": ""},
    {"id": "board_games",
     "names": ["board games", "board gaming", "tabletop games", "tabletop gaming", "card games"],
     "take": "Board games are a great social hobby: they bring friends and family together and there's a game for "
             "every taste. Try modern classics like Ticket to Ride, Catan or Codenames, or visit a board game cafe to "
             "try lots before you buy.",
     "start": "Start with easy 'gateway' games that teach in 15 minutes, like Ticket to Ride, "
              "Carcassonne, Codenames, Sushi Go! or Catan, and play with friends, at a board game cafe or"
              " at a library game night. Watching a how-to-play video before your first game makes "
              "learning much easier.",
     "supplies": "Just a couple of games and some friends: one or two gateway games like Ticket to Ride, "
                 "Codenames or Carcassonne cost $20 to $50 each. Board game cafes and library game nights"
                 " let you try lots of games before you buy.",
     "first": "Great first board games are Ticket to Ride, Carcassonne, Codenames, Sushi Go!, Splendor, "
              "Azul and Catan: each teaches in about 15 minutes and plays in under an hour. For two "
              "players, try Patchwork or 7 Wonders Duel.",
     "ask": ""},
    {"id": "video_games",
     "names": ["video games", "video gaming", "playing video games"],
     "loose": ["gaming"],
     "take": "Video games can be a great hobby: they're fun, social online, and many are creative or full of puzzles. "
             "Cozy games like Stardew Valley, building games like Minecraft and puzzle games like Portal are great "
             "picks, and setting a time limit keeps it balanced.",
     "start": "Pick a platform you already have, like a phone, PC or console, and start with forgiving, "
              "beginner-friendly games such as Minecraft, Stardew Valley, Mario Kart, Animal Crossing or "
              "Portal 2. Play on easy mode at first, and ask friends what they play so you can join them "
              "online.",
     "supplies": "A Nintendo Switch is the easiest, most family-friendly start, a PlayStation 5 or Xbox "
                 "Series X|S plugs into your TV for big new games, and a gaming PC with a graphics card "
                 "like an RTX 4060 or better plays the widest range. Add a controller or headset, and "
                 "free games like Fortnite let you try before you buy.",
     "first": "Great games for beginners are Minecraft, Stardew Valley, Animal Crossing: New Horizons, "
              "Mario Kart 8 Deluxe, Portal 2, It Takes Two and Super Mario Odyssey: they're forgiving, "
              "easy to control and fun from the first minute.",
     "improve": "Play a little most days and work on one skill at a time, like aim, movement or map "
                "awareness. Watch replays of your own games and guides from skilled players on YouTube or"
                " Twitch, play against people slightly better than you, and tune your settings, like "
                "sensitivity and button layout.",
     "cost": "Gaming can be cheap or pricey: free-to-play games like Fortnite, Rocket League and Genshin "
             "Impact cost nothing, a console costs about $300 to $500, and new games $20 to $70. Steam "
             "and console sales, and subscriptions like Xbox Game Pass, make it much cheaper.",
     "hard": "Not at all: many games are made for beginners, with easy modes, tutorials and forgiving "
             "controls, like Minecraft, Stardew Valley, Animal Crossing and Mario Kart. Competitive "
             "shooters and fighting games take more practice, so start relaxed and work up.",
     "ask": ""},
    {"id": "puzzles",   # jigsaws, crosswords and sudoku have their own rows in puzzles.py
     "names": ["puzzles as a hobby", "doing puzzles", "puzzle books", "logic puzzles", "brain teasers"],
     "loose": ["puzzles"],
     "take": "Puzzles are a great relaxing hobby: jigsaws, crosswords and sudoku keep your mind sharp and give you a "
             "screen-free break. A 500-piece jigsaw is a nice start, and many newspapers and free apps have a daily "
             "crossword.",
     "ask": ""},
    {"id": "book_club",
     "names": ["book club", "book clubs", "reading group", "reading groups", "book group", "book groups",
               "reading club"],
     "take": "A book club is a lovely hobby: it keeps you reading, gives you a regular evening with friends, and "
             "you end up reading books you'd never pick yourself. Keep it small, about five to ten people, and "
             "meet once a month.",
     "start": "Invite five to ten people, friends, coworkers or neighbors, or post in a local Facebook group or on "
              "Meetup, and agree on a monthly date and place, like rotating homes, a cafe or the library. Pick the "
              "first book yourself, then take turns choosing, and bring three or four discussion questions.",
     "ask": "What kind of books do you want to read together?"},
    {"id": "birdwatching",
     "names": ["birdwatching", "bird watching", "birding"],
     "take": "Birdwatching is a lovely, relaxing hobby: it gets you outdoors, it's cheap, and you can start in your "
             "own backyard. The free Merlin app identifies birds by sound and photo, and a pair of 8x42 binoculars is "
             "all the gear you need.",
     "start": "Start in your own backyard or a local park: put up a feeder, learn the dozen or so common birds "
              "near you, and use the free Merlin Bird ID app, which names birds from a photo or their song. Go "
              "out early in the morning, when birds are most active, and log what you see on eBird.",
     "supplies": "All you need is a pair of 8x42 binoculars, bright and easy to hold steady (the Nikon Prostaff or "
                 "Vortex Diamondback are good starters at about $100 to $250), plus a regional field guide like "
                 "Sibley or Peterson, or the free Merlin Bird ID app.",
     "hard": "Not at all: you can start with a dozen common backyard birds and the free Merlin app, which "
             "identifies them by photo or song. Telling similar sparrows, warblers or gulls apart takes years, "
             "but that is part of the fun.",
     "cost": "No, it is one of the cheapest hobbies: decent 8x42 binoculars cost about $100 to $250, the Merlin "
             "and eBird apps are free, and a feeder with seed costs about $30. Travel to see rare birds is where "
             "it adds up.",
     "ask": ""},
    {"id": "fishing",
     "names": ["fly fishing", "fishing as a hobby"],
     "loose": ["fishing"],
     "take": "Fishing is a relaxing hobby: it gets you outdoors and teaches patience, and it's easy to start. A simple "
             "spinning rod and reel combo, a few hooks, bobbers and live bait are enough, and you'll need a fishing "
             "license in most places.",
     "start": "Get a medium spinning rod and reel combo, a few hooks, bobbers and sinkers, and worms, then fish a pond "
              "or lake from shore for bluegill, perch or bass. Buy a fishing license first, usually online, and ask at "
              "a local tackle shop what's biting and where.",
     "supplies": "Beginner fishing gear is a medium spinning rod and reel combo, 6 to 10 lb line, a few hooks, sinkers and "
                 "bobbers, soft plastic lures or live bait like worms, needle-nose pliers and a small tackle box. Most "
                 "places also require a fishing license for adults.",
     "hard": "Not hard to start: with a simple spinning rod, a bobber and worms, most people catch panfish like "
             "bluegill on their first trip. Bigger fish take knowing where and when they feed, and fly fishing is the "
             "hardest to learn, mostly the casting, which a lesson speeds up a lot.",
     "cost": "It's cheap to start: a decent spinning rod and reel combo costs about $30 to $60, basic tackle $15 to "
             "$20, and a yearly fishing license roughly $10 to $60 depending on where you live. Boats and fly gear are "
             "where it gets expensive.",
     "ask": ""},
    {"id": "camping",
     "names": ["camping as a hobby"],
     "loose": ["camping"],
     "take": "Camping is a great hobby: it's a cheap way to travel and a great reset from screens. Start with one or "
             "two nights at an established campground with toilets and water, close to home, and borrow or rent gear "
             "before you buy.",
     "ask": ""},
    {"id": "astronomy",
     "names": ["astronomy", "stargazing", "star gazing", "astrophotography", "amateur astronomy"],
     "take": "Astronomy is a fascinating hobby: you can see the Moon's craters, Jupiter's moons and Saturn's rings "
             "from your own yard. Start with binoculars and a free sky map app like Stellarium, then a beginner "
             "telescope such as a 6 or 8 inch Dobsonian.",
     "ask": ""},
    {"id": "language",
     "names": ["learning a language", "learning a new language", "learn a language", "learn a new language",
               "language learning", "learning languages", "learning another language", "learn another language"],
     "take": "Learning a language is a great hobby: it opens up travel, culture and new friendships, and it keeps your "
             "brain sharp. Do 15 minutes a day with an app like Duolingo, then add podcasts, shows and a "
             "conversation partner on italki or Tandem.",
     "ask": "Which language are you thinking of?"},
    {"id": "coding",
     "names": ["learning to code", "learn to code", "coding as a hobby", "programming as a hobby"],
     "loose": ["coding", "programming"],
     "take": "Coding is a great creative hobby: you can build games, websites and little tools that solve your own "
             "problems. Python is the friendliest first language, and free courses like freeCodeCamp, CS50 and "
             "Codecademy take you from zero.",
     "ask": ""},
    {"id": "volunteering",
     "names": ["volunteer work", "volunteering as a hobby"],
     "loose": ["volunteering", "to volunteer"],
     "take": "Volunteering is a rewarding way to spend free time: you help your community, meet people and learn new "
             "skills. Animal shelters, food banks, libraries and parks always need help, and sites like VolunteerMatch "
             "list local roles.",
     "ask": ""},
    {"id": "genealogy",
     "names": ["genealogy", "family tree", "family history", "tracing my family", "my ancestors"],
     "take": "Genealogy is a fascinating hobby: you uncover where your family came from and the stories behind old "
             "photos and records. Start by interviewing older relatives, then build your tree on FamilySearch, which "
             "is free, or Ancestry.",
     "ask": ""},
    {"id": "collecting",
     "names": ["collecting as a hobby", "starting a collection", "start a collection"],
     "loose": ["collecting"],
     "take": "Collecting is a fun, absorbing hobby: hunting for pieces takes you to flea markets, shops and online "
             "communities, and you learn a lot about your subject. Pick a focus you love, like stamps, coins, vinyl "
             "or vintage toys, and set a monthly budget.",
     "ask": "What would you like to collect?"},
    {"id": "lego",
     "names": ["lego", "legos", "lego sets", "building lego"],
     "take": "LEGO is a great hobby for adults too: building a set is relaxing and absorbing, and the adult lines like "
             "Icons, Botanicals and Architecture make lovely displays. Start with a mid-size set on a theme you love, "
             "or build your own designs from bulk bricks.",
     "start": "Start with a set in a theme you love, like Icons, Technic, Star Wars or Botanicals, and "
              "follow the step-by-step booklet or the free LEGO Builder app; the age on the box shows how"
              " detailed it is. Then mix bricks from your sets to build your own creations.",
     "supplies": "Just a set to begin, a few trays or small bins to sort bricks, and a brick separator, "
                 "which many sets include. For your own designs, BrickLink sells single pieces and its "
                 "free Studio software lets you plan builds on a computer.",
     "ask": ""},
    {"id": "3d_printing",
     "names": ["3d printing", "3 d printing"],
     "take": "3D printing is a fun hobby for makers: you design or download models and print toys, organizers, "
             "replacement parts and gifts. Beginner printers like the Bambu Lab A1 Mini or Creality Ender 3 cost a "
             "few hundred dollars, and Printables and Thingiverse have free models.",
     "start": "Start with a reliable, self-calibrating printer like the Bambu Lab A1 Mini or Prusa Mini and easy PLA "
              "filament. Download ready-made models from Printables or Thingiverse, slice them in your printer's free "
              "slicer, and print small things first, like a test cube, a phone stand or a hook.",
     "supplies": "You need a printer, PLA filament (the easiest material), a scraper or flexible build plate, flush "
                 "cutters for trimming supports, and a free slicer like Bambu Studio, PrusaSlicer or Cura. Isopropyl "
                 "alcohol for cleaning the bed helps prints stick.",
     "first": "Good first prints are a calibration cube or the Benchy boat to test your settings, then small useful "
              "things like a phone stand, cable clips, hooks, a planter or a toy. Printables and Thingiverse have "
              "millions of free models.",
     "hard": "It's much easier than it used to be: modern printers level themselves and come with tuned settings, so a "
             "first print can work within an hour of unboxing. Designing your own models in Tinkercad or Fusion takes "
             "longer, and failed prints are part of learning.",
     "cost": "A good beginner 3D printer, like the Bambu Lab A1 Mini, Prusa Mini or Creality Ender 3 V3, costs about "
             "$200 to $500, and a 1 kg spool of PLA filament about $15 to $25, enough for dozens of small prints.",
     "ask": ""},
    {"id": "flower_arranging",
     "names": ["flower arranging", "floral arranging", "flower arrangements", "floristry", "ikebana",
               "pressed flowers", "pressing flowers"],
     "take": "Flower arranging is a lovely creative hobby: you play with color, shape and texture, and brighten your "
             "home every week. Start with supermarket flowers, a simple vase and floral snips, and try the classic "
             "mix of a focal flower, filler and greenery.",
     "start": "Start with grocery-store or garden flowers and one vase: cut the stems at an angle, strip the leaves "
              "below the waterline, and build with a focal flower, a filler and some greenery, in odd numbers. Keep the "
              "arrangement about one and a half times the height of the vase, and turn it as you work.",
     "supplies": "For flower arranging you need sharp floral shears or a knife, a few vases in different shapes, and "
                 "something to hold stems in place, like a flower frog (kenzan), a grid of clear tape across the vase "
                 "mouth, or chicken wire. Flower food and floral tape round it out.",
     "hard": "Not at all: a simple arrangement takes about 15 minutes, and a few rules get you most of the way: odd "
             "numbers, one focal flower, greenery for shape and a height about one and a half times the vase. Ikebana "
             "and wedding work take real study.",
     "ask": ""},
    {"id": "bonsai",
     "names": ["bonsai", "bonsai trees", "bonsai tree"],
     "take": "Bonsai is a calm, patient hobby: you shape a small tree over years, and it teaches a lot about plants. "
             "Start with a hardy species like a juniper outdoors or a ficus indoors, and learn watering, pruning and "
             "wiring before you buy expensive trees.",
     "start": "Start with a hardy, forgiving tree, like a juniper or Chinese elm outdoors or a ficus indoors, bought as "
              "a nursery or pre-bonsai plant. Learn to water when the soil surface starts to dry, give it plenty of "
              "light, and prune new growth back, and a local bonsai club or Bonsai Empire's free guides will teach you "
              "shaping.",
     "supplies": "To start you need a young tree, a shallow bonsai pot with drainage holes, a free-draining bonsai soil "
                 "(akadama, pumice and lava rock), sharp pruning shears or concave cutters, and aluminum wire for shaping. "
                 "A watering can with a fine rose is a nice extra.",
     "hard": "Not hard to start, but it rewards patience: the main skill is watering at the right time, and a "
             "forgiving tree like a ficus or Chinese elm survives beginner mistakes. Shaping a tree takes years, which "
             "is part of the appeal.",
     "cost": "Bonsai can be cheap: a starter tree from a nursery costs about $20 to $50, and a pot, soil and basic "
             "tools another $30 to $60. Older trained trees and Japanese tools are where it gets expensive.",
     "time": "A minute or two a day to check the watering, and an hour or so every few weeks for pruning and wiring in "
             "the growing season. A tree takes years to look like a mature bonsai, and the shaping never really ends.",
     "ask": ""},
    {"id": "beekeeping",
     "names": ["beekeeping", "keeping bees", "bee keeping", "backyard bees", "beehive", "beehives", "bee hive",
               "bee hives", "keep bees", "raise bees", "raising bees"],
     "take": "Beekeeping is a fascinating hobby: you help pollinators and harvest your own honey. Join a local "
             "beekeeping club or take a beginner course first, check local rules, and start with two hives so you can "
             "compare them.",
     "start": "Join a local beekeeping club and take a beginner course, often run in winter, and check local rules on "
              "keeping hives. Order a package of bees or a nucleus colony (nuc) in winter for spring pickup, set up one "
              "or two hives in a sunny, sheltered spot, and ask a mentor to join your first inspections.",
     "supplies": "To start you need a hive (a 10-frame or 8-frame Langstroth is the standard), a bee suit or jacket with a "
                 "veil, gloves, a smoker, a hive tool, and the bees, a package or a nucleus colony. A feeder and a bee "
                 "brush are handy extras, and many suppliers sell beginner kits.",
     "hard": "It takes some learning but isn't hard: most of the work is an inspection every week or two in spring and "
             "summer. The tricky parts are spotting disease, controlling varroa mites and getting the colony through "
             "winter, which a local club and a mentor help with most.",
     "cost": "Expect about $500 to $800 for a first year with one hive: $200 to $400 for the hive and tools, $100 to "
             "$200 for a suit and gloves, and $150 to $250 for the bees. Later years cost much less, and the honey "
             "pays some of it back.",
     "time": "In spring and summer a hive needs about 30 minutes to an hour every week or two for inspections, plus a "
             "few long days to harvest honey, and almost nothing in winter. Most colonies give little or no honey in "
             "their first year.",
     "ask": ""},
    {"id": "upcycling",
     "names": ["upcycling", "upcycle", "furniture flipping", "flipping furniture", "refurbishing furniture",
               "restoring furniture", "painting furniture", "thrift flipping"],
     "take": "Upcycling is a great creative hobby: you turn thrift-store and curbside finds into something new, save "
             "money and keep things out of landfill. Start with a small piece like a side table: clean, sand, prime "
             "and paint it with chalk paint.",
     "ask": ""},
    {"id": "podcasting",
     "names": ["podcasting", "starting a podcast", "start a podcast", "my own podcast", "making a podcast"],
     "take": "Podcasting is a fun creative hobby: you get to talk about something you love and meet interesting "
             "guests. Start with a USB microphone like the Samson Q2U, free editing software like Audacity, and a "
             "host like Spotify for Creators; aim for a short, regular schedule.",
     "ask": ""},
    {"id": "blogging",
     "names": ["blogging", "starting a blog", "start a blog", "my own blog", "writing a blog"],
     "take": "Blogging is a good creative hobby: it gives your writing or photos a home and connects you with people "
             "who share your interest. Start free on WordPress.com, Substack or Medium, pick one topic, and post on a "
             "regular schedule.",
     "ask": ""},
    {"id": "geocaching",
     "names": ["geocaching"],
     "take": "Geocaching is a fun outdoor hobby: it's a real-world treasure hunt where you use GPS on your phone to "
             "find hidden containers. Download the free Geocaching app, pick an easy cache near you, and bring a pen "
             "to sign the log.",
     "start": "Download the free Geocaching app, make an account and pick a nearby cache rated difficulty 1 or 1.5 "
              "and terrain 1, the easiest finds. Walk to the coordinates, look for a container hidden in plain "
              "sight, sign the logbook, put it back exactly where it was, and log your find in the app.",
     "supplies": "All you need is the free Geocaching app on your phone and a pen to sign the logs. Bring small "
                 "trinkets to trade if a cache has swag, plus water, a flashlight for dark hiding spots and gloves "
                 "for rough places.",
     "cost": "Geocaching is basically free: the Geocaching app's basic membership costs nothing and shows "
             "thousands of caches, and Premium, about $40 a year, unlocks more caches and offline maps.",
     "hard": "Not at all: caches are rated for difficulty and terrain from 1 to 5, so start with 1s and 1.5s, which "
             "are usually quick finds. Tiny micro caches and puzzle caches are the tricky ones.",
     "ask": ""},
    {"id": "metal_detecting",
     "names": ["metal detecting", "metal detector", "metal detectors", "metal detectorist", "detectorist",
               "detectorists", "go detecting"],
     "not": ["airport", "airports", "security", "tsa", "pacemaker", "implant", "implants", "walk through"],
     "take": "Metal detecting is a fun outdoor treasure hunt: you'll mostly find coins, jewelry and old relics, it keeps "
             "you walking for hours, and every signal is a little mystery. Start with an entry-level detector like "
             "the Garrett Ace 300 or Minelab Vanquish 340.",
     "start": "Get an entry-level detector, like the Garrett Ace 300 or Minelab Vanquish 340, plus a pinpointer and a "
              "small digging tool, and practice in your yard or a park or beach where detecting is allowed. Always ask "
              "permission on private land, check local rules, fill every hole, and join a local club.",
     "supplies": "You need a beginner detector (the Garrett Ace 300 and Minelab Vanquish 340 are popular, about $200 to "
                 "$300), a handheld pinpointer, a digging trowel or small shovel, a finds pouch, and headphones, which "
                 "help you hear faint signals.",
     "cost": "An entry-level detector costs about $150 to $300 and a pinpointer $50 to $130, so you can start for under "
             "$400. Mid-range detectors run about $500 to $1,000.",
     "hard": "Not hard to start: you can learn the basic signals in a weekend, but reading the tones well and telling "
             "good targets from junk takes a few months of digging everything. Expect lots of bottle caps and pull "
             "tabs at first.",
     "ask": ""},
]
