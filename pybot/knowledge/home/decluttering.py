"""Decluttering beyond where to start: Swedish death cleaning, what to do with the things you let
go (donate, sell, recycle), selling used stuff, books, keeping a home clutter-free afterwards,
helping parents downsize, what a professional organizer costs, and starting with minimalism.
"Where do I start" for a room or a small apartment is the fallback row home.declutter, the
KonMari method is a glossary term, and closets, garages, toys, paperwork and sentimental items
are in organizing.py (#141)."""

STUFF_WORDS = ["what do i do with", "what should i do with", "what to do with", "what can i do with",
               "where can i", "where do i", "where should i", "where to", "sell", "donate", "recycle", "give away",
               "get rid of"]

ENTRIES = [
    {"id": "home.declutter.death_cleaning",
     "any": ["death cleaning", "swedish death clean*", "death clean"],
     "answers": ["Swedish death cleaning (döstädning) means decluttering gradually, usually from your 50s or 60s on, so "
                 "your family isn't left sorting everything later. You start with big, easy categories like spare "
                 "furniture and clothes, leave photos and letters for last, give treasured things to people while "
                 "you can see them enjoy them, and keep a small box of private items marked to be thrown away. "
                 "Margareta Magnusson's book made it popular."]},

    {"id": "home.declutter.methods",
     "any": ["organizing methods", "organizing method", "organising methods", "decluttering methods",
             "decluttering method", "declutter methods", "methods for decluttering", "methods for organizing",
             "decluttering techniques", "organizing techniques", "organizing systems", "organization methods",
             "organization systems", "decluttering strategies", "organizing strategies", "decluttering rules",
             "decluttering systems", "ways to declutter", "approaches to decluttering"],
     "not": ["digital", "email", "computer", "files", "phone", "work", "office", "school", "study", "notes", "time",
             "schedule", "calendar", "kid*", "child*", "toy*", "closet", "garage", "kitchen", "clothes", "wardrobe",
             "paper*", "photos", "books"],
     "answers": ["The best-known are KonMari (tidy by category, not room, and keep what sparks joy), the four-box "
                 "method (sort each space into keep, donate, trash and relocate boxes), one in, one out (every new "
                 "thing replaces an old one), the 20/20 rule (let go of what you could replace for under $20 in under "
                 "20 minutes) and Swedish death cleaning (paring down gradually so family isn't left with it). Pick "
                 "one and start with a single drawer or shelf."]},

    {"id": "home.declutter.let_go",
     "any": ["decluttered", "declutter*", "stuff i do not need", "stuff i no longer need", "things i no longer need",
             "things i do not need", "stuff i do not use", "things i do not use", "unwanted stuff", "unwanted things",
             "unwanted items", "items i do not need", "stuff i am getting rid of", "things i am getting rid of",
             "all the stuff", "all this stuff", "old stuff", "stuff i want to get rid of",
             "things i want to get rid of", "getting rid of"],
     "also": [STUFF_WORDS],
     "not": ["start", "begin", "first", "clothes", "clothing", "books", "toys", "car", "car's", "food", "medication*",
             "medicine*", "paint", "batteries", "battery", "mattress", "ants", "mice", "pests", "smell", "odor",
             "weeds", "feelings", "habits", "digital", "photos", "files", "email", "phone", "computer"],
     "answers": ["Sort it into donate, sell, recycle and trash as you go, and get it out of the house within a week so "
                 "it doesn't creep back. Charity shops like Goodwill, the Salvation Army and Habitat for Humanity "
                 "ReStore (furniture and building supplies) take most things; Facebook Marketplace, eBay and local "
                 "Buy Nothing groups move furniture, electronics and kids' gear; animal shelters want old towels and "
                 "blankets; and stores like Best Buy recycle old electronics."]},

    {"id": "home.declutter.sell",
     "any": ["sell", "selling", "resell", "reselling"],
     "also": [["old stuff", "my stuff", "used stuff", "things i do not", "stuff i do not", "furniture", "belongings",
               "clutter", "household items", "unwanted", "secondhand", "second hand", "used items", "old things"]],
     "not": ["business", "house", "my home", "car", "car's", "art", "crafts", "etsy", "products", "online store", "shop",
             "real estate", "realtor", "stocks", "photos", "baked", "cookies", "lemonade", "phone", "laptop",
             "clothes", "clothing", "shoes", "books", "tickets"],
     "answers": ["Facebook Marketplace and local Buy Nothing or swap groups are quickest for furniture and bulky "
                 "things, eBay for collectibles, electronics and anything worth shipping, and Decluttr for phones, "
                 "games and DVDs. Price used furniture and household items at about a third to half of what they'd "
                 "cost new, post clear daylight photos with measurements, and for lots of small things, a yard sale "
                 "clears them in a morning."]},

    {"id": "home.declutter.books",
     "any": ["books"],
     "also": [["declutter*", "too many", "get rid of", "purge", "cull", "downsize", "pare down", "thin out",
               "let go of", "so many", "piles of", "overflowing", "no room", "no space"]],
     "not": ["read more", "recommend*", "textbook*", "e book*", "kindle", "write", "writing", "kids to read",
             "reading list", "children's books", "bookshelf ideas", "store", "storage", "organize*", "display",
             "good books", "best books", "books on", "books about", "book on", "book about", "read", "reading"],
     "answers": ["Keep the books you'd truly reread, the ones you use for reference, and a few you love as objects; let "
                 "go of ones you never finished, outgrew or kept out of guilt. A simple test is whether you'd buy it "
                 "again today. Set a limit, like what fits on your shelves, and donate the rest to a library sale, "
                 "a Little Free Library, a school or a used bookstore that pays cash or gives credit."]},

    {"id": "home.declutter.stay_clutter_free",
     "any": ["stay organized", "staying organized", "stay organised", "keep it organized", "keep it organised",
             "keep it tidy", "keep it clean", "keep it from getting messy", "keep it clutter free",
             "stay clutter free", "staying clutter free", "keep it that way", "stay tidy", "messy again",
             "cluttered again", "from coming back", "keep the clutter", "stop clutter", "prevent clutter",
             "keep clutter", "clutter from building", "clutter coming back", "maintain it", "keep things tidy",
             "more organized", "more organised", "be organized", "be organised", "get organized", "get organised",
             "organized at home", "organised at home", "organizing habits", "tidy habits", "clutter free habits"],
     "also": [["house", "home", "apartment", "room", "place", "flat", "closet*", "garage", "kitchen", "declutter*",
               "decluttered", "clutter", "cluttered"]],
     "not": ["desk", "email", "inbox", "files", "computer", "schedule", "calendar", "work*", "job", "office",
             "school*", "homework", "study*", "studies", "class*", "assignment*", "college", "university",
             "student*", "notes", "planner", "garden", "car", "car's", "kid*", "child*", "son", "daughter", "teen*",
             "roommate*", "dog", "cat", "life", "thoughts", "mind", "bills", "finances", "money", "budget*", "meal*",
             "recipe*", "where do i start", "where to start", "where should i start", "how do i start", "start",
             "begin", "first step*"],
     "answers": ["Give everything a home, and use a one in, one out rule so each new thing replaces an old one. Do a "
                 "10-minute reset each evening to put things back, keep a donation bag in a closet so outgrown "
                 "things go straight in, and stop paper at the door by sorting mail over the recycling bin. A quick "
                 "monthly sweep of the spots that collect clutter, like counters and the bedroom chair, stops it "
                 "from building back up."]},

    {"id": "home.declutter.downsizing_parents",
     "any": ["downsiz*", "moving to a smaller", "smaller home", "smaller place", "smaller house", "smaller apartment",
             "retirement home", "assisted living", "senior living", "retirement community", "moving in with us",
             "clear out their house", "clearing out their house", "empty their house"],
     "also": [["parent*", "mom", "mum", "dad", "mother", "father", "grandparent*", "grandma", "grandpa", "elderly",
               "aging", "ageing", "in laws", "mother in law", "father in law"]],
     "not": ["company", "work", "job", "layoff*", "staff", "baby", "newborn", "budget", "afford*", "money"],
     "answers": ["Start early and go one room at a time, beginning with the least sentimental spaces like the garage "
                 "or the linen closet. Measure the new place and decide which furniture fits first, so choices feel "
                 "concrete, and let your parents make the final calls. Photograph sentimental things they can't "
                 "keep, offer family members first pick, and for a big move, a senior move manager can handle the "
                 "sorting, selling and setup."]},

    {"id": "home.declutter.organizer_cost",
     "any": ["professional organizer*", "professional organiser*", "home organizer*", "home organiser*",
             "organizing service*", "organising service*", "declutter coach*", "decluttering service*",
             "decluttering professional*", "organizing professional*"],
     "also": [["cost*", "charge*", "price*", "how much", "rate*", "fee*", "expensive", "afford*", "pay", "worth it",
               "worth the money", "budget"]],
     "answers": ["In the US most professional organizers charge about $50 to $150 an hour, often with a 3 or 4-hour "
                 "minimum, and many sell packages by room or project: a closet might take 3 to 5 hours and a garage "
                 "a day or two. Rates run higher in big cities. Many offer a free phone consultation, and you can "
                 "find vetted ones through NAPO, the National Association of Productivity and Organizing "
                 "Professionals."]},

    {"id": "home.declutter.minimalism",
     "any": ["minimalis*", "minimal lifestyle", "live with less", "living with less", "own less", "fewer things",
             "less stuff", "simplify my life", "simplify my home"],
     "also": [["start*", "begin*", "get into", "how do i", "how can i", "tips", "become", "try*", "first step*",
               "practice", "advice", "where do i"]],
     "not": ["design", "decor*", "style", "aesthetic", "art", "music", "makeup", "shoes", "running", "barefoot",
             # "Which clothing brands should I try? I like minimalist outfits." is a fashion ask
             "outfit*", "fashion*", "brand*", "dress", "dresses", "dressing",
             "app", "apps", "phone", "website", "logo", "wardrobe", "capsule", "painting", "architecture",
             "tattoo*", "workout*", "pack", "packing", "travel*", "trip", "trips", "luggage", "suitcase*", "carry on",
             "backpack*", "vacation", "parent*", "kid*", "baby", "budget*", "money", "financ*", "diet", "eating",
             "meal*", "skincare", "skin care", "photography", "writing"],
     "answers": ["Start with one category you have too much of, like clothes or kitchen gadgets, and keep only what "
                 "you use or love, asking whether you'd buy it again today. Then slow what comes in: wait 30 days "
                 "before non-essential purchases, follow a one in, one out rule, and unsubscribe from store emails. "
                 "The 30-day minimalism game, one item out on day 1, two on day 2 and so on, makes it fun with a "
                 "friend."]},
]
