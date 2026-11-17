"""Apps by purpose for home and family life: pets (care, training, sitters, adoption, lost pets, GPS),
babies and pregnancy, babysitters, family calendars, location sharing, chores, home design, plants
and gardens, finding a home, handymen, co-parenting, making friends, meal kits and weddings. Same three-part match as apps.py: an app word, the purpose and a
recommendation ask, with app trouble and look-alike purposes kept out."""

from .apps import APP, APP_TROUBLE, KIDS, LIST_ASK, OTHER_SOFTWARE, PETS, answer, by_subject

_SITES = ["website", "websites", "site", "sites"]
_BABY = ["baby", "babies", "baby's", "newborn", "newborns", "newborn's", "infant", "infants", "infant's"]

_PET_LOST = ("Post your pet on PawBoost and Petco Love Lost, which matches photos against animals turned in to "
             "shelters, and share it in Nextdoor and local Facebook lost-pet groups. Call nearby shelters and vets "
             "with the microchip number, and walk the area calling your pet at dawn and dusk, when lost pets are "
             "most likely to move.")
_PET_GPS = ("A GPS tracker on the collar does the work: Tractive and Fi show your pet's live location in their apps "
            "and alert you if it leaves a safe zone, for a small monthly fee. An Apple AirTag on the collar is a "
            "cheaper option, though it only updates when an iPhone passes nearby.")
_PET_ADOPT = ("Petfinder and Adopt-a-Pet list dogs, cats and other animals from thousands of shelters and rescues, "
              "searchable by breed, age and distance, and your local shelter's own website often has the newest "
              "arrivals. In the UK, the RSPCA, Battersea and Dogs Trust sites list pets near you.")
_PET_SITTERS = ("Rover and Wag! are the biggest apps for booking dog walkers, pet sitters and overnight stays, with "
                "reviews, background-checked sitters and photo updates during each visit. Care.com lists pet "
                "sitters too, and for cats, drop-in visits at home usually beat boarding.")
_PET_TRAINING = ("Dogo and Puppr have short video lessons for everything from sit and stay to tricks, with a "
                 "built-in clicker, and Pupford's free 30-day course is great for new puppies. ZigZag builds a "
                 "puppy plan around your dog's age. Keep sessions to 5 to 10 minutes a day and reward the moment "
                 "your dog gets it right.")
_PET_HEALTH = ("11pets and PetDesk keep vaccinations, medications and vet appointments in one place with "
               "reminders, and many vets use PetDesk for booking. Chewy's app puts food and prescription refills on "
               "autoship, and Airvet and Vetster offer video calls with a vet for quick questions.")
_PET_DEFAULT = ("11pets and PetDesk keep vaccinations, medications and vet appointments in one place with "
                "reminders, and Chewy's app puts food and prescription refills on autoship. Rover and Wag! find "
                "trusted sitters and dog walkers, Dogo and Puppr teach training with short video lessons, and "
                "Petfinder is the go-to for adopting.")
_PET_TABLE = (
    (("lost", "missing", "ran away", "runaway", "escaped", "found a stray"), _PET_LOST),
    (("gps", "tracker", "trackers", "location", "where my dog is", "where my cat is", "collar"), _PET_GPS),
    (("adopt", "adopting", "adoption", "rescue", "rescues", "shelter", "shelters", "rehome", "rehoming"), _PET_ADOPT),
    (("sitter", "sitters", "sitting", "walker", "walkers", "dog walking", "walk my dog", "boarding", "kennel",
      "kennels", "daycare", "while i am away", "on vacation"), _PET_SITTERS),
    (("vet", "vets", "vaccine", "vaccines", "vaccination", "vaccinations", "shots", "medication", "medications",
      "meds", "medicine", "health", "records", "appointments", "symptoms", "sick"), _PET_HEALTH),
)
_TRAINING = ("train", "training", "trick", "tricks", "obedience", "potty", "housebreak", "housebreaking",
             "house train", "house training", "behavior", "behaviour", "clicker", "commands", "leash", "recall")
# The general picks answer only a general ask ("apps for my new puppy", "every cat owner should have"):
# with the subjects above they make the entry's purpose group, so an app for something else ("to keep my
# dog calm during storms") is left to the pet entries.
_PET_GENERAL = ("care", "caring", "take care", "look after", "looking after", "new puppy", "new kitten", "new dog",
                "new cat", "new pet", "just got", "first pet", "owner", "owners", "keep track", "organize", "manage",
                "remind", "reminders", "feeding", "everything", "for my dog", "for my cat", "for my pet",
                "for my puppy", "for my kitten", "for dogs", "for cats", "for pets", "pet app", "pet apps", "dog app",
                "dog apps", "cat app", "cat apps", "puppy app", "puppy apps")
_pet_reply = answer(_PET_DEFAULT, _PET_TABLE)
_pet_training_reply = answer(_PET_TRAINING)


_PET_PURPOSE = [w for words, _ in _PET_TABLE for w in words] + list(_TRAINING + _PET_GENERAL)


def pet_answer(turn, ctx):
    """Training lessons are for dogs; a cat owner's training ask gets the general picks."""
    if by_subject(turn, _PET_TABLE, None) is None and any(turn.has(w) for w in _TRAINING) and not any(
            turn.has(w) for w in ("cat", "cats", "kitten", "kittens")):
        return _pet_training_reply(turn, ctx)
    return _pet_reply(turn, ctx)


_PREGNANCY = ("BabyCenter and What to Expect are the most popular pregnancy apps, with week-by-week updates on your "
              "baby's growth, what you might be feeling and checklists for each stage. Ovia Pregnancy and "
              "Pregnancy+ add kick counters and contraction timers for the later weeks.")
_pregnancy_reply = answer(_PREGNANCY)
_NEWS = ("i am pregnant", "we are pregnant", "i just found out", "we just found out", "my wife is pregnant",
         "my partner is pregnant", "my girlfriend is pregnant", "expecting a baby", "expecting our first",
         "expecting my first")


def pregnancy_answer(turn, ctx):
    text = _pregnancy_reply(turn, ctx)
    return "Congratulations! " + text if any(turn.has(w) for w in _NEWS) else text


_DESIGN_PAINT = ("Sherwin-Williams' ColorSnap, Behr's ColorSmart and Benjamin Moore's Color Portfolio let you "
                 "try paint colors on a photo of your own walls and match a color you snap anywhere. Order a few "
                 "sample pots too, since colors shift with your room's light through the day.")
_DESIGN = ("Planner 5D and Homestyler let you draw your room's floor plan and decorate it in 3D for free, and the "
           "IKEA app's Kreativ feature places furniture in a photo of your own room. magicplan measures a room with "
           "your phone's camera, Houzz has millions of photos for ideas and local pros, and Pinterest is great for "
           "collecting a style you like.")

_PLANT_ID = ("PictureThis and PlantNet name a plant from a photo in seconds (PlantNet is free), and Google Lens "
             "works well too; on an iPhone, open the photo and tap the info button to look it up. iNaturalist and "
             "its sibling Seek are free and also name insects, birds and mushrooms, with experts confirming the "
             "tricky ones.")
_PLANT_GARDEN = ("For planning a vegetable garden, GrowVeg's Garden Planner and From Seed to Spoon show what to "
                 "plant where and when for your area, with sowing and harvest reminders. Planta and Greg remind "
                 "you to water and feed each plant, and PictureThis diagnoses pests and diseases from a photo.")
_PLANT_CARE = ("Planta is the favorite for houseplant care: it sends watering, feeding and repotting reminders "
               "for each plant, tuned to its light and your home, and Greg does much the same for free. PictureThis "
               "diagnoses yellow leaves or pests from a photo, and PlantNet or Google Lens will name a plant you "
               "don't know.")
_PLANT_TABLE = (
    (("identify", "identifying", "identifies", "id", "recognize", "recognise", "what kind of", "what type of",
      "name of", "names", "what plant", "what flower", "what tree", "photo", "picture"), _PLANT_ID),
    (("vegetable", "vegetables", "veggie", "veggies", "veg", "plan", "planning", "planner", "layout", "design",
      "designing", "beds", "allotment", "grow", "growing", "seeds", "sow", "sowing", "harvest"), _PLANT_GARDEN),
    (("care", "caring", "take care", "look after", "water", "watering", "remind", "reminder", "reminders",
      "alive", "dying", "healthy", "houseplant", "houseplants", "house plant", "house plants", "indoor plants",
      "keep track", "fertilize", "fertilizer", "feed", "feeding", "repot", "repotting"), _PLANT_CARE),
)
# Naming, garden planning or care: an app for something else about plants is left to other entries.
_PLANT_PURPOSE = [w for words, _ in _PLANT_TABLE for w in words]

ENTRIES = [
    {"id": "technology.apps.pets",
     "any": APP + _SITES,
     "also": [PETS,
              LIST_ASK + ["help me", "help with", "keep track", "track", "remind", "reminders", "train", "training",
                          "adopt", "adopting", "adoption", "walker", "walkers", "sitter", "sitters", "care",
                          "look after", "take care"],
              _PET_PURPOSE],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["pet peeve*", "hot dog*", "cat 5", "cat 6", "camera*", "cam",
                                            "translator*", "translate", "game", "games", "toy*", "insurance",
                                            "photo*", "picture*", "dating", "calm", "calmer", "anxious", "anxiety",
                                            "scared", "afraid", "storm*", "thunder*", "firework*", "bark*",
                                            "separation"],
     "ask": "",
     "answers": [pet_answer]},
    {"id": "technology.apps.baby_tracker",
     "any": APP + ["baby tracker*", "baby tracking", "baby app*", "newborn app*", "feeding tracker*"],
     "also": [_BABY + ["breastfeeding", "breast feeding", "breastfeed", "pumping", "bottle feeding", "formula",
                       "diaper", "diapers", "nappy", "nappies", "feedings", "nap", "naps"],
              LIST_ASK + ["track", "tracking", "tracker", "log", "logging", "keep track", "help me", "record"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + [
         "pregnan*", "expecting", "due date", "trimester*", "baby shower*", "baby name*", "names", "babysit*",
         "baby sit*", "sitter*", "nanny", "nannies", "music", "song*", "lullab*", "sleep sounds", "white noise",
         "game*", "learn*", "educational", "photo*", "picture*", "camera*", "monitor*", "math", "formula 1",
         "baby steps", "fur baby", "plant*", "toddler*"],
     "ask": "How old is your little one?",
     "answers": [answer("Huckleberry is a favorite for logging feeds, diapers and sleep, and its SweetSpot feature "
                        "predicts the best time for the next nap. Baby Tracker, Glow Baby and Baby Connect let "
                        "both parents log from their own phones and show feeding and sleep patterns at a glance, "
                        "and The Wonder Weeks explains the fussy phases around each developmental leap.")]},
    {"id": "technology.apps.pregnancy",
     "any": APP,
     "also": [["pregnant", "pregnancy", "pregnancies", "expecting a baby", "expecting our first",
               "expecting my first", "due date", "trimester", "first trimester", "second trimester",
               "third trimester", "kick count*", "contraction*"],
              LIST_ASK + ["track", "tracking", "tracker", "follow", "help me", "week by week"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["pregnancy test*", "workout*", "exercise*", "fitness", "yoga",
                                                   "diet", "food*", "eat", "eating", "get pregnant",
                                                   "getting pregnant", "trying to conceive", "trying for a baby",
                                                   "conceive", "ovulation", "fertility", "fertile", "menstrual",
                                                   "period", "periods"],
     "ask": "When is the baby due?",
     "answers": [pregnancy_answer]},
    {"id": "technology.apps.babysitters",
     "any": APP + _SITES + ["service", "services", "agency", "agencies"],
     "also": [["babysitter", "babysitters", "babysitting", "baby sitter", "baby sitters", "baby sitting", "nanny",
               "nannies", "au pair", "au pairs", "childminder", "childminders", "sitter", "sitters"],
              LIST_ASK + ["help me", "where", "trusted", "reliable"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["house sitter*", "house sitting", "plant sitter*", "daycare*",
                                                   "day care", "preschool*", "nursery", "job", "jobs", "become",
                                                   "work as", "earn", "how much", "rates", "pay my"],
     "ask": "",
     "answers": [answer("Care.com and Sittercity are the biggest sites for finding babysitters and nannies, with "
                        "profiles, reviews and optional background checks, and UrbanSitter shows sitters that other "
                        "parents from your school or neighborhood have booked. Bambino is handy for last-minute "
                        "local sitters. Meet a new sitter before the first booking and call a reference or two.")]},
    {"id": "technology.apps.family_organizer",
     "any": APP,
     "also": [["family", "families", "household", "whole family", "everyone in the house"],
              ["schedule", "schedules", "calendar", "calendars", "organized", "organize", "organizing", "organise",
               "organised", "appointments", "keep track", "coordinate", "coordinating", "busy", "plans", "planner",
               "shared", "lists"],
              LIST_ASK + ["help", "help us", "help me"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + _BABY + [
         "game*", "fun", "movie*", "vacation*", "holiday*", "trip*", "travel*", "budget*", "money", "financ*",
         "photo*", "picture*", "family tree", "ancestry", "genealogy", "recipe*", "meal*", "location*", "where my",
         "where everyone", "chore*", "cleaning", "learn*", "educational", "doctor*", "health"],
     "ask": "",
     "answers": [answer("Cozi is the classic family organizer: one color-coded calendar plus shopping and to-do "
                        "lists that everyone sees on their own phone. FamilyWall and TimeTree work much the same "
                        "way, and a shared Google Calendar or Apple's Family Sharing calendar is free if you already "
                        "use them. Set it up together, so everyone actually adds their plans.")]},
    {"id": "technology.apps.location_sharing",
     "any": APP,
     "also": [["location", "locations", "where my", "where they are", "where everyone is", "whereabouts", "gps",
               "locate", "track my kids", "track my child", "track my family", "track my teen", "track my son",
               "track my daughter"],
              KIDS + ["family", "families", "teen", "teens", "teenager", "teenagers", "parents", "mom", "dad",
                      "elderly", "everyone"],
              LIST_ASK + ["share", "sharing", "see where", "keep track", "track", "help me", "lets", "let"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + [
         "lost phone", "find my phone", "stolen", "spy", "spying", "secretly", "without them knowing", "hidden",
         "boyfriend", "girlfriend", "husband", "wife", "partner", "employee*", "car", "vehicle", "luggage", "keys",
         "wallet", "running", "hike", "hiking", "weather", "restaurant*", "location based"],
     "ask": "",
     "answers": [answer("Life360 is the most popular family locator, with live locations, alerts when someone "
                        "arrives at or leaves home or school, and crash detection on paid plans. If everyone has an "
                        "iPhone, Find My is built in and free, and Google Maps location sharing works on any phone. "
                        "Agree on it together, especially with teenagers, so it feels like safety rather than "
                        "spying.")]},
    {"id": "technology.apps.chores",
     "any": APP,
     "also": [["chore", "chores", "housework", "house work", "housekeeping", "cleaning schedule",
               "cleaning routine", "cleaning the house", "clean the house", "household tasks"],
              LIST_ASK + ["keep track", "track", "help me", "help us", "organize", "split", "share", "remind",
                          "reminders", "motivate"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["robot*", "vacuum*", "phone", "storage", "junk", "cache", "virus",
                                            "malware", "computer", "laptop", "pc", "files", "memory", "hire",
                                            "cleaner near", "cleaning service*", "cleaning lady", "maid*"],
     "ask": "",
     "answers": [answer("Sweepy and Tody break cleaning into rooms and tasks and show what's due, so a few minutes a "
                        "day keeps the whole house on track. OurHome and S'moresUp let families split chores, with "
                        "points and rewards for kids, and Cozi or a shared to-do app like Todoist works if you just "
                        "need reminders.")]},
    {"id": "technology.apps.home_design",
     "any": APP + ["software", "program", "programs", "tool", "tools", "website", "websites"],
     "also": [["design", "designing", "decorate", "decorating", "redecorate", "redecorating", "decor", "floor plan",
               "floor plans", "layout", "lay out", "visualize", "visualise", "renovate", "renovating",
               "renovation", "remodel", "remodeling", "remodelling", "makeover", "interior", "interiors",
               "interior design", "arrange", "arranging", "paint color", "paint colors", "paint colour",
               "paint colours"],
              ["room", "rooms", "home", "house", "apartment", "flat", "living room", "bedroom", "kitchen", "bathroom",
               "interior", "interiors", "interior design", "furniture", "walls", "condo", "paint color",
               "paint colors", "paint colour", "paint colours"],
              LIST_ASK + ["help me", "help", "see"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + [
         "home screen", "lock screen", "wallpaper*", "website design", "web design", "design a website",
         "design my website", "designing a website", "logo*", "graphic*", "business", "fashion",
         "clothes", "outfit*", "tattoo*", "nail*", "game*", "minecraft", "sims", "cheap", "sell", "selling",
         "deliver*", "moving", "movers", "garden", "landscap*", "home workout*", "workout*", "fitness", "car",
         "cars"],
     "ask": "What style are you going for?",
     "answers": [answer(_DESIGN, ((("paint color", "paint colors", "paint colour", "paint colours"), _DESIGN_PAINT),))]},
    {"id": "technology.apps.plants",
     "any": APP,
     "also": [["plant", "plants", "houseplant", "houseplants", "house plant", "house plants", "flower", "flowers",
               "tree", "trees", "mushroom", "mushrooms", "garden", "gardening", "gardener", "succulent",
               "succulents", "vegetable garden", "weeds"],
              LIST_ASK + ["identify", "identifying", "id", "recognize", "recognise", "what kind of", "help me",
                          "remind", "reminders", "take care", "care for", "keep track", "water", "watering"],
              _PLANT_PURPOSE],
     "not": APP_TROUBLE + OTHER_SOFTWARE + [
         "power plant*", "plant based", "vegan", "recipe*", "meal*", "diet", "protein", "milk", "factory",
         "workout*", "fitness", "game*", "simulator", "family tree", "ancestry", "genealogy", "deliver*",
         "send flowers", "order flowers", "bouquet*", "florist*", "decision tree", "christmas tree", "tree house"],
     "ask": "",
     "answers": [answer(_PLANT_CARE, _PLANT_TABLE)]},
    {"id": "technology.apps.home_search",
     "any": APP + _SITES,
     "also": [["apartment", "apartments", "rental", "rentals", "place to rent", "house to rent", "home to rent",
               "flat to rent", "houses for sale", "homes for sale", "house hunting", "home search", "new apartment",
               "rent a house", "rent an apartment", "buy a house", "buying a house", "buy a home", "buying a home",
               "first home", "real estate", "property", "properties"],
              LIST_ASK + ["search", "searching", "look", "looking", "browse", "help me", "where"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + [
         "decorat*", "design*", "furniture", "clean*", "chore*", "moving company", "movers", "pack*", "budget*",
         "mortgage*", "insurance", "vacation rental*", "holiday rental*", "airbnb", "car rental*", "rental car*",
         "property tax*", "manage my", "landlord app*", "tenant screening", "split*", "bills", "smart home",
         "security"],
     "ask": "",
     "answers": [answer("Zillow, Apartments.com and Zumper list most US rentals with photos, floor plans and price "
                        "filters, and Zillow, Realtor.com and Redfin are the go-to sites for homes for sale. In the "
                        "UK, Rightmove and Zoopla cover both. Set alerts for your area and price, since good rentals "
                        "often go within days.",
                        ((("buy a house", "buying a house", "buy a home", "buying a home", "first home",
                           "houses for sale", "homes for sale", "house hunting", "real estate"),
                          "Zillow, Realtor.com and Redfin are the go-to sites for homes for sale, with photos, price "
                          "history and estimated values, and Redfin and Zillow show open houses and recent sales "
                          "nearby. In the UK, Rightmove and Zoopla are the big two. Set alerts for your area and "
                          "budget, and get preapproved for a mortgage before you start touring."),))]},
    {"id": "technology.apps.home_services",
     "any": APP + _SITES + ["service", "services"],
     "also": [["handyman", "handymen", "plumber", "plumbers", "electrician", "electricians", "contractor",
               "contractors", "repairman", "tradesman", "tradesmen", "painter", "painters", "roofer", "roofers",
               "someone to fix", "someone to help", "home repair*", "home improvement", "odd jobs",
               "furniture assembly", "mount my tv", "mount a tv"],
              LIST_ASK + ["help me", "hire", "hiring", "book", "trusted", "reliable", "where"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["become a", "work as", "job", "jobs", "career", "learn",
                                                   "how to fix", "diy", "tools", "video*", "youtube"],
     "ask": "",
     "answers": [answer("Angi and Thumbtack let you describe the job and compare quotes, reviews and prices from local "
                        "pros, TaskRabbit is great for quick jobs like assembling furniture or mounting a TV, and "
                        "Nextdoor shows which handymen your neighbors actually use. In the UK, Checkatrade and "
                        "MyBuilder do the same. Get two or three quotes before you pick one.")]},
    {"id": "technology.apps.co_parenting",
     "any": APP + _SITES + ["tool", "tools"],
     "also": [["co parenting", "coparenting", "co parent", "co parents", "my ex", "ex husband", "ex wife",
               "custody", "shared custody", "divorced parents", "separated parents", "two homes", "two households"],
              LIST_ASK + ["help", "help us", "help me", "communicate", "communicating", "schedule", "organize"]],
     "not": APP_TROUBLE + PETS + ["lawyer*", "attorney*", "court date", "file for", "spy", "secretly",
                                  "boyfriend", "girlfriend", "dating"],
     "ask": "",
     "answers": [answer("OurFamilyWizard and TalkingParents are built for co-parents: a shared custody calendar, "
                        "expense tracking and a message record that can't be edited, which courts often accept. "
                        "AppClose is a free alternative, and 2Houses is popular outside the US. Keeping every "
                        "exchange in one app cuts down on misunderstandings for everyone, kids included.")]},
    {"id": "technology.apps.making_friends",
     "any": APP + _SITES,
     "also": [["make friends", "making friends", "new friends", "meet people", "meeting people", "meet new people",
               "meeting new people", "find friends", "finding friends", "friendship", "friendships", "social life",
               "local groups", "like minded"],
              LIST_ASK + ["help", "help me", "where", "join"]],
     "not": APP_TROUBLE + PETS + KIDS + ["dating", "date", "romantic", "relationship", "boyfriend", "girlfriend",
                                         "partner", "game*", "gaming", "online friends", "pen pal*", "language*",
                                         "safe", "scam*", "teen*", "school"],
     "ask": "",
     "answers": [answer("Meetup is the best place to find local groups built around a hobby, from hiking to board "
                        "games, and Bumble For Friends matches you with people nearby who are also looking for "
                        "friends. Nextdoor and Eventbrite show events in your area, and a weekly class, club or "
                        "volunteer shift helps most, because seeing the same faces is how friendships form.")]},
    {"id": "technology.apps.meal_kits",
     "any": APP + _SITES + ["service", "services", "company", "companies", "subscription", "subscriptions",
                            "meal kit", "meal kits"],
     "also": [["meal kit", "meal kits", "meal box", "meal boxes", "recipe box", "recipe boxes", "meal delivery",
               "prepared meals", "ready made meals", "ready meals", "hellofresh", "blue apron", "home chef"],
              LIST_ASK + ["help me", "worth", "options", "cheap", "cheapest", "healthy"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + PETS + ["grocer*", "restaurant*", "takeout", "take out", "takeaway",
                                                   "doordash", "uber eats", "job*", "driver*", "cancel*", "skip"],
     "ask": "",
     "answers": [answer("HelloFresh is the biggest meal kit, with the most recipes each week, while Home Chef and "
                        "EveryPlate are cheaper picks, Green Chef is certified organic with keto and paleo plans, "
                        "and Factor sends ready-made meals you just heat; in the UK, Gousto and Mindful Chef are "
                        "popular. Most have big first-box discounts and let you skip weeks, so try two before you "
                        "commit.")]},
    {"id": "technology.apps.wedding",
     "any": APP + ["website", "websites", "tool", "tools"],
     "also": [["wedding", "weddings", "engaged", "engagement", "bride", "groom", "bride to be"],
              LIST_ASK + ["plan", "planning", "organize", "organizing", "help me", "help us", "keep track", "budget",
                          "guest list"]],
     "not": APP_TROUBLE + OTHER_SOFTWARE + ["gift", "gifts", "dress", "dresses", "outfit*", "what to wear",
                                            "speech", "toast", "vows", "photographer*", "attending", "guest at",
                                            "invited to", "going to a wedding", "ring", "rings", "photo*",
                                            "video*", "music", "songs", "dj"],
     "ask": "When is the big day?",
     "answers": [answer("Zola and The Knot are the most popular all-in-one planners, with checklists, budget "
                        "trackers, guest lists and RSVPs, a free wedding website and a registry, and The Knot has "
                        "the most vendor reviews. Pinterest is the go-to for inspiration, and a shared spreadsheet "
                        "keeps the budget and guest list in one place for both of you.")]},
]
