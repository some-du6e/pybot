"""Aspects of the everyday family topics that the broad entries miss: caring for and dividing
heirlooms, keeping a late relative's tradition or starting a new one, potluck logistics, picnic and
lunchbox food safety, nature walks kids enjoy, keeping a surprise party secret, a graduation card,
a budget anniversary, paying a grandparent for childcare, video calls with grandparents, staying
close to parents far away, politics at the holiday table, a bossy sibling, pets around toddlers and
after a pet dies.

Each one answers a specific ask ("how do I store it", "how much do I bring", "is it too soon"), so
the triggers pair the topic with the aspect in `also` groups.
"""

from .words import GRAND, KIDS, PARENTS, SIB, poss

_FEMALE = {"grandma", "grandmother", "granny", "nana", "gran", "mom", "mum", "mother", "mama", "aunt", "auntie",
           "wife", "sister", "daughter", "niece", "granddaughter", "she", "her", "abuela", "nonna", "oma"}
_MALE = {"grandpa", "grandfather", "grandad", "granddad", "dad", "father", "papa", "uncle", "husband", "brother",
         "son", "nephew", "grandson", "he", "him", "his", "abuelo", "nonno", "opa"}
_PETS = ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "bunny", "rabbit",
         "hamster", "guinea pig"]
_DIED = ["died", "passed away", "passed", "put down", "put to sleep", "euthanized", "death", "rainbow bridge",
         "lost our", "lost my", "loss"]
_POTLUCK = ["potluck", "potlucks", "pot luck"]
_LUNCH = ["lunch", "lunches", "lunchbox", "lunchboxes", "lunch box", "lunch bag", "packed lunch", "school lunch",
          "lunchtime"]
# Subjects that start a fight at the family table.
_CONTESTED = ["politics", "political", "politically", "religion", "election", "elections", "hot topics",
              "hot button", "controversial", "liberal", "conservative", "republican", "democrat"]
_MY_PARENTS = poss(["my parents", "my mom", "my dad", "my mum", "my mother", "my father", "my folks"])


def _gender(turn, among=None):
    """'f', 'm' or '' for the person the message is about, read from its words."""
    words = turn.wordset if among is None else turn.wordset & among
    words = {w[:-2] if w.endswith("'s") else w for w in words}
    f, m = bool(words & _FEMALE), bool(words & _MALE)
    return "f" if f and not m else "m" if m and not f else ""


def _forms(g):
    return {"f": ("she", "her", "her"), "m": ("he", "him", "his")}.get(g, ("they", "them", "their"))


_ELDERS = (_FEMALE | _MALE) - {"son", "daughter", "nephew", "niece", "grandson", "granddaughter"}
_YOUNG = {"son", "daughter", "nephew", "niece", "grandson", "granddaughter", "brother", "sister"}


def _carry_on(turn, ctx):
    she, her, her_ = _forms(_gender(turn, _ELDERS - {"she", "her", "he", "him", "his"}) or _gender(turn))
    was = "were" if she == "they" else "was"
    return ("Keep it on the same day each year and make it a family event in %s name: give each child a job they "
            "can own, and tell stories about %s while you do it, so the kids learn who %s %s and not just the "
            "steps. If it's a recipe, write it down with %s little tricks and a photo, and ask the relatives who "
            "did it with %s to fill in what was never written down." % (her_, her, she, was, her_, her))


def _grad_card(turn, ctx):
    g = _gender(turn, _YOUNG) or _gender(turn)
    he, him, his = _forms(g)
    be = "they've" if he == "they" else he + "'s"
    is_ = "they are" if he == "they" else he + " is"
    return ("Lead with your pride and the reason for it: name one moment from the last few years that showed who "
            "%s, like a hard stretch %s pushed through. Then say what you love about the person %s become, add "
            "one short wish or piece of advice for what's next, and sign off with something only you would say, "
            "an inside joke or 'we're always in your corner.' A few honest lines beat a long letter."
            % (is_, he, be))


def _bossy(turn, ctx):
    g = _gender(turn, {"sister", "brother", "sis", "sisters", "brothers"})
    she, her, her_ = _forms(g)
    return ("Name it calmly at a quiet moment, not mid-argument: 'I know you mean well, but I'm an adult and I "
            "need to make my own calls.' When it happens again, keep your reply short and friendly, like 'Thanks, "
            "I've got it,' and don't argue the details, since defending every choice keeps the old roles alive. "
            "Asking %s advice now and then, on your terms, shows you see %s as an equal too." % (her_, her))


def _video(turn, ctx):
    g = _gender(turn, _ELDERS - {"she", "her", "he", "him", "his"}) or _gender(turn)
    she, her, her_ = _forms(g)
    return ("Keep it to one device and one app: a tablet with big icons or a smart display like an Echo Show, "
            "with just WhatsApp or FaceTime on it. Set it up yourself, keep it charged on a stand by %s chair, "
            "make the text large and turn on auto-answer or Drop In if it has it, so %s to tap anything. Leave a "
            "card with big numbered steps next to it, and call at the same time each week so it becomes routine."
            % (her_, "they don't have" if she == "they" else she + " doesn't have"))


def _shelter(turn, ctx):
    words = turn.wordset
    kind = "cat" if words & {"cat", "cats", "kitten", "kittens"} and not words & {"dog", "dogs", "puppy"} else "dog"
    guard = "guards food or toys, is litter-trained" if kind == "cat" else "guards food or toys, is house-trained"
    return ("Ask how the %s has done with children, other pets and visitors, why it was given up, how much "
            "exercise and attention it needs, and whether it %s or has any health problems or medications. Ask "
            "too whether the whole family can meet it before you commit, and whether there's a trial period or a "
            "return policy if it doesn't work out." % (kind, guard))


ENTRIES = [
    {"id": "family.history.textile_care",
     "any": ["quilt", "quilts", "wedding dress", "wedding dresses", "wedding gown", "christening gown",
             "baptism gown", "baby blanket", "lace tablecloth", "embroidery", "needlepoint", "afghan", "veil"],
     "also": [["store", "storing", "storage", "preserve", "preserving", "protect", "protecting", "keep it safe",
               "damage", "damaged", "fragile", "yellowing", "yellow", "moths", "fold", "folding", "display",
               "displaying", "take care", "care for", "look after", "keep it"]],
     "not": ["sew", "sewing", "quilting", "make a quilt", "making a quilt", "pattern", "patterns", "buy", "buying",
             "rent", "renting", "wear", "wearing", "alter", "alterations"],
     "answers": ["Skip plastic, which traps moisture. Fold it loosely with acid-free tissue padding each fold, wrap "
                 "it in a clean cotton sheet or pillowcase or an acid-free box, and keep it flat somewhere cool, dark "
                 "and dry, like a closet shelf rather than an attic or basement. Refold it along new lines every few "
                 "months so the creases don't weaken the fabric, and keep it out of direct sun if you display it."],
     "ask": ""},
    {"id": "family.history.divide_heirlooms",
     "any": ["divide", "dividing", "divided", "split", "splitting", "share out", "who gets", "who should get",
             "distribute", "fairly", "fair way", "fight over", "fighting over", "argue over", "arguing over"],
     "also": [["heirloom", "heirlooms", "jewelry", "jewellery", "belongings", "keepsake", "keepsakes",
               "possessions", "things", "stuff", "estate", "inheritance", "furniture", "china", "antiques", "ring",
               "rings", "watch", "photos"],
              GRAND + PARENTS + ["my late", "passed away", "died", "estate", "heirloom", "heirlooms"]],
     "not": ["divorce", "divorced", "custody", "chores", "bill", "bills", "rent", "check", "time", "holidays"],
     "answers": ["Start by having everyone list the few pieces that matter most to them, since people often want "
                 "different things, and share the stories behind them. For anything two people want, take turns "
                 "choosing in a random order, like a draft, or have valuable pieces appraised so the shares balance "
                 "out. Follow the will first if there is one, and write down who gets what."],
     "ask": ""},
    {"id": "family.history.appraisal",
     "any": ["worth anything", "worth money", "worth much", "how much is it worth", "what is it worth", "valuable",
             "value", "appraise", "appraised", "appraisal", "appraiser"],
     "also": [["heirloom", "heirlooms", "ring", "rings", "jewelry", "jewellery", "necklace", "brooch", "watch",
               "antique", "antiques", "china", "silverware", "silver", "furniture", "painting", "coins", "quilt"],
              GRAND + PARENTS + ["inherited", "heirloom", "heirlooms", "old", "antique", "passed down",
                                 "handed down", "family"]],
     "not": ["car", "cars", "house", "home", "stock", "stocks", "shares", "bitcoin", "crypto", "worth it",
             "sentimental value", "values"],
     "answers": ["For a rough idea, look up sold listings, not asking prices, for similar pieces on eBay or auction "
                 "sites, or ask a local jeweler or antiques dealer, many of whom will give a quick estimate for "
                 "free. For an official value, for insurance or dividing an estate, hire a certified appraiser "
                 "(a GIA-trained gemologist for jewelry), who should charge a flat or hourly fee, never a "
                 "percentage of the value."],
     "ask": ""},
    {"id": "family.traditions.carry_on",
     "any": ["passed away", "passed", "died", "my late", "our late", "lost my", "no longer with us", "death",
             "since she", "since he", "in her memory", "in his memory", "in her honor", "in his honor"],
     "also": [["tradition", "traditions", "always made", "used to make", "always did", "used to do", "every year",
               "every christmas", "every thanksgiving", "every easter", "every december", "every summer",
               "recipe", "recipes"],
              ["keep", "keeping", "carry on", "continue", "going", "alive", "honor", "honour", "pass it on",
               "pass on", "teach", "remember"]],
     "not": _PETS,
     "answers": [_carry_on],
     "ask": ""},
    {"id": "family.traditions.start_new",
     "any": ["start a", "start our", "start my", "start new", "start some", "starting a", "starting our",
             "starting new", "create a", "create our", "create new", "make a new", "begin a", "new tradition",
             "new traditions", "own tradition", "own traditions", "tradition with", "tradition for",
             "traditions with", "traditions for", "own kids", "own children", "own family",
             # "start a gift tradition like that": these lift it over the Christmas customs cell
             "gift tradition", "gift traditions", "giving tradition", "tradition like that",
             "traditions like that", "tradition like hers", "tradition like his"],
     "also": [["tradition", "traditions", "ritual", "rituals"]],
     "not": ["office", "work", "team", "coworker", "coworkers", "company", "classroom", "my class", "students"],
     "answers": ["Choose something small enough to repeat on the same date every year, because steady beats "
                 "elaborate: a new ornament for each child every December, a birthday letter you write and seal "
                 "for them to open at 18, pancakes on the first day of school, or a photo in the same spot every "
                 "summer. Keep a record of each year, and once it sticks, the kids will be the ones reminding you."],
     "ask": ""},
    {"id": "family.gifts.kids_make",
     "any": ["make", "made", "handmade", "homemade", "diy", "craft", "crafts", "draw"],
     "also": [KIDS + ["grandkids", "grandchildren"], GRAND + PARENTS,
              ["gift", "gifts", "present", "presents", "birthday", "christmas", "mother's day", "father's day",
               "grandparents day", "anniversary", "card", "cards"]],
     "not": ["dinner", "lunch", "breakfast", "money", "chores", "friends", "make sure", "made a mistake", "cake",
             "cakes", "cupcake", "cupcakes", "recipe", "bake", "baking", "food", "meal"],
     "answers": ["Handmade gifts from kids are the ones that get kept for years: a handprint or footprint painting "
                 "with the date, a framed drawing, a photo calendar with a picture for each month, a painted flower "
                 "pot with a plant in it, or a jar of little notes on why they love them. A short video of the kids "
                 "singing, reading or telling a favorite memory works beautifully for someone far away."],
     "ask": ""},
    {"id": "family.potluck.organize",
     "any": ["same dish", "same thing", "same food", "duplicate", "duplicates", "organize", "organise",
             "coordinate", "sign up", "signup", "assign", "who brings what", "who is bringing", "everyone bringing",
             "everyone brings", "make sure", "all bring", "bring the same", "too many"],
     "also": [_POTLUCK],
     "answers": ["Make a shared sign-up list, like a Google Sheet, a free SignUpGenius page or a pinned note in the "
                 "family group chat, with slots for drinks, mains, side dishes, salads, bread and dessert, and ask "
                 "people to write the actual dish they're bringing. As host, cover the main and the drinks "
                 "yourself so there's always enough, and nudge anyone who hasn't signed up a week before."],
     "ask": ""},
    {"id": "family.potluck.how_much",
     "any": ["how much", "how many", "enough food", "enough for", "portion", "portions", "servings", "how big"],
     "also": [_POTLUCK],
     "not": ["invite", "inviting", "cost", "costs", "money"],
     "answers": ["You don't need a full serving per guest, since everyone takes a little of everything. One dish "
                 "that feeds about 8 to 12, like a 9x13-inch pan of casserole or pasta, or a big bowl of salad, is "
                 "plenty for a potluck of 20 to 40 people; for dessert, two dozen cookies or a sheet cake covers "
                 "most crowds."],
     "ask": ""},
    {"id": "family.potluck.transport",
     "any": ["warm", "hot", "cold", "cool", "warmer", "temperature"],
     "also": [_POTLUCK + ["casserole", "slow cooker", "crockpot", "crock pot", "dish", "lasagna", "chili"],
              ["transport", "transporting", "travel", "travels", "drive", "driving", "carry", "carrying", "car",
               "on the way", "get there", "arrive", "bring it", "bringing it", "take it", "taking it"]],
     "answers": ["Cook it right before you leave, cover it tightly with foil, and wrap the dish in a couple of "
                 "towels inside an insulated cooler with no ice; it'll stay hot for 2 to 3 hours. A slow cooker is "
                 "even easier: carry it with the lid strapped down and plug it in on 'warm' when you arrive. Cold "
                 "dishes ride in a cooler with ice packs."],
     "ask": ""},
    {"id": "family.picnic.food_safety",
     "any": ["spoil", "spoils", "spoiling", "spoiled", "go bad", "goes bad", "going bad", "food poisoning",
             "food safe", "food safety", "keep the food cold", "keep food cold", "keep it cold", "keep things cold",
             "stay cold", "stay fresh", "keep cool", "keep it cool", "in the heat", "hot day", "hot weather",
             "supposed to be hot", "heat", "left out", "leave out", "leave it out", "sit out", "sitting out",
             "safe to leave", "safe to eat", "how long can"],
     "also": [["picnic", "picnics", "cookout", "barbecue", "bbq", "beach", "park", "camping", "potluck", "outdoor",
               "outdoors", "outside", "road trip", "day trip"],
              ["food", "foods", "salad", "salads", "sandwich", "sandwiches", "meat", "chicken", "mayo",
               "mayonnaise", "dairy", "cooler", "lunch", "snacks", "perishable", "perishables", "eggs"]],
     "answers": ["Keep anything perishable in a cooler packed with ice packs or frozen water bottles, park it in the "
                 "shade with the lid shut, and give drinks their own cooler, since that one gets opened all day. "
                 "Meat, dairy and mayo salads shouldn't sit out more than 2 hours, or 1 hour once it's above 90°F "
                 "(32°C), so bring the rest in small batches and lean on heat-proof foods like vinaigrette pasta "
                 "salad, whole fruit, nuts and crackers."],
     "ask": ""},
    {"id": "family.lunch.soggy",
     "any": ["soggy", "mushy", "gets wet", "falls apart", "stay fresh", "stays fresh", "keep fresh", "fresh until",
             "getting soggy", "get soggy", "go soggy", "goes soggy"],
     "also": [_LUNCH + ["sandwich", "sandwiches", "wrap", "wraps", "bread"]],
     "answers": ["Seal the bread first: a thin layer of butter, mayo or cream cheese spread right to the crusts, "
                 "with lettuce or cheese between the bread and anything wet. Pack tomatoes, cucumber, pickles and "
                 "sauces in a little container to add at lunch, choose sturdier bread like a roll, bagel or "
                 "tortilla, and add a cold pack so everything stays firm."],
     "ask": ""},
    {"id": "family.lunch.keep_temp",
     "any": ["cold", "cool", "chilled", "warm", "hot", "thermos", "ice pack", "ice packs", "insulated",
             "temperature"],
     "also": [_LUNCH, ["keep", "keeps", "keeping", "stay", "stays", "until", "till", "safe"]],
     "not": ["soggy", "picnic", "a cold", "has a cold"],
     "answers": ["For cold food, use an insulated lunch bag with an ice pack, or freeze a water bottle or juice box "
                 "overnight so it's cold, and thawed, by lunch. For hot food, fill a thermos with boiling water for "
                 "five minutes, pour it out, then add the food piping hot; a good one keeps it warm until noon. "
                 "Yogurt, meat and cheese are only safe for about 2 hours without a cold pack."],
     "ask": ""},
    {"id": "family.outdoor.nature_walk_kids",
     "any": ["nature walk", "nature walks", "walk", "walks", "hike", "hikes", "hiking", "trail", "trails"],
     "also": [KIDS, ["bored", "boring", "fun", "exciting", "interesting", "engaged", "entertained", "enjoy",
                     "whine", "whining", "complain", "complains", "keep up", "motivate", "more fun", "excited", "tips",
                     "ideas", "activities", "games", "make it"]],
     "not": ["dog", "dogs", "puppy", "stroller", "pregnant", "weight", "calories", "steps", "to school",
             "walk to school", "baby", "babies", "infant", "newborn", "carrier"],
     "answers": ["Give the walk a mission: a scavenger-hunt list (a feather, a Y-shaped stick, something red, a "
                 "heart-shaped rock), a bug jar or a cheap camera so they can 'collect' finds, and turns at being "
                 "the leader who picks the path. Choose a short trail with a payoff like a creek to throw stones in, "
                 "a bridge or a playground, and promise a snack stop at the halfway point."],
     "ask": ""},
    {"id": "family.party.keep_secret",
     "any": ["surprise", "surprised"],
     "also": [["secret", "secretly", "find out", "finds out", "finding out", "suspect", "suspects", "suspecting", "suspicious",
               "keep it quiet", "without her knowing", "without him knowing", "without them knowing",
               "get her there", "get him there", "get them there", "distract", "ruin the surprise",
               "spoil the surprise", "give it away", "hide", "hidden"]],
     "not": ["gift", "gifts", "present", "presents", "propose", "proposal", "pregnant", "pregnancy", "gender reveal"],
     "answers": ["Invite only people who can keep quiet, run all the planning in a group chat or email thread the "
                 "guest of honor isn't on, and give them a believable plan for the day, like a casual dinner with "
                 "one person who brings them to the venue at a set time. Ask guests to arrive 30 minutes early and "
                 "park out of sight, and have that person text when you're 10 minutes away."],
     "ask": ""},
    {"id": "family.celebrate.graduation_card",
     "any": ["card", "cards", "note", "letter", "message", "toast", "write", "writing", "say"],
     "also": [["graduate", "graduates", "graduating", "graduated", "graduation", "commencement", "finishing college",
               "finishing high school", "finishing school", "finishes college", "finishes school"]],
     "not": ["thank you card", "thank you cards", "thank you note", "thank you notes", "announcement",
             "announcements", "invitation", "invitations", "invite", "invites", "speech", "valedictorian",
             "cover letter", "resume", "cv", "job", "jobs", "interview", "linkedin", "graduate school", "grad school",
             "application", "personal statement", "recent graduate", "new graduate", "essay", "thesis"],
     "answers": [_grad_card],
     "ask": ""},
    {"id": "family.anniversary.budget",
     "any": ["cheap", "cheaply", "budget", "tight", "free", "inexpensive", "low cost", "affordable",
             "not much money", "broke", "frugal", "without spending", "little money", "do not have much money"],
     "also": [["anniversary", "anniversaries"],
              ["date", "dates", "date night", "celebrate", "celebrating", "celebration", "ideas", "idea", "plans",
               "plan", "do", "special", "meaningful", "romantic", "spend", "mark"]],
     "not": ["gift", "gifts", "present", "presents", "my parents", "our parents", "his parents", "her parents"],
     "answers": ["Go back to where you had your first date, or stage it again at home; cook the meal from your "
                 "wedding or a favorite trip and eat by candlelight; or take a picnic at sunset somewhere with a "
                 "view. Write each other a letter about the moments you love most from your years together, and "
                 "look through your wedding photos over dessert."],
     "ask": ""},
    {"id": "family.grandparents.video_chat",
     "any": ["video chat", "video chats", "video chatting", "video call", "video calls", "video calling",
             "facetime", "face time", "zoom", "skype", "whatsapp"],
     "also": [GRAND + ["elderly", "older", "senior", "seniors", "aging"] + _MY_PARENTS,
              ["tech", "technology", "techy", "easier", "easy", "simple", "simpler", "set up", "setup",
               "set her up", "set him up", "teach", "learn", "not good with", "struggle", "struggles", "confused",
               "confusing", "help her", "help him", "help them", "tips"]],
     "answers": [_video],
     "ask": ""},
    {"id": "family.parents.long_distance",
     "any": ["far away", "live far", "lives far", "hours away", "hour away", "miles away", "another state",
             "another country", "different state", "different country", "different city", "across the country",
             "long distance", "between visits", "rarely see", "moved away", "live abroad", "overseas",
             "a few times a year", "once a year"],
     "also": [_MY_PARENTS + ["parents"],
              ["close", "closer", "connected", "in touch", "bond", "relationship", "involved", "stay close",
               "part of"]],
     "not": GRAND + ["boyfriend", "girlfriend", "partner", "husband", "wife", "my kids", "my son", "my daughter"],
     "answers": ["Make contact automatic: a standing video call at the same time each week, plus small things in "
                 "between, like photos, a voice note or a quick 'this made me think of you' text. Doing things "
                 "together while apart helps too: follow the same TV series or team and text during it, play an "
                 "online word game, or cook the same recipe over a call. Book the next visit before the current one "
                 "ends, so there's always a date on the calendar."],
     "ask": ""},
    {"id": "family.holiday_politics",
     "any": _CONTESTED + ["keep the conversation", "change the subject", "steer the conversation", "keep the peace",
                          "keep things friendly", "keep it friendly", "keep it civil", "arguing about",
                          "argue about", "argument about", "arguments about", "fight about", "fighting about",
                          "end up arguing", "end up fighting", "debate", "debates", "heated"],
     "also": [_CONTESTED,
              ["holiday", "holidays", "christmas", "thanksgiving", "dinner", "dinners", "family gathering",
               "family gatherings", "gathering", "get together", "reunion", "family", "relatives", "in laws",
               "table", "uncle", "aunt", "cousin", "cousins", "grandpa", "grandma", "my dad", "my mom",
               "my parents"]],
     "not": ["my kids", "my son", "my daughter", "school", "class", "work", "coworker", "coworkers"],
     "answers": ["Set the tone before anyone sits down: a light 'let's keep politics off the table today' from the "
                 "host works best, with a sibling or partner ready to help steer. Have easy topics and a game on "
                 "hand, like everyone's best holiday memory, travel plans or a quick trivia round, give restless "
                 "debaters a job like carving or refilling drinks, and if it still heats up, a cheerful 'let's "
                 "agree to disagree and enjoy the food' plus a new question usually ends it."],
     "ask": ""},
    {"id": "family.siblings.bossy",
     "any": ["bossy", "bosses me", "boss me", "bossing me", "controlling", "treats me like a kid",
             "treats me like a child", "treat me like a kid", "tells me what to do", "telling me what to do",
             "orders me around", "condescending", "talks down to me", "acts like my mom", "acts like my dad",
             "acts like my parent", "has to be right", "know it all"],
     "also": [SIB + ["cousin", "cousins"]],
     "not": ["girlfriend", "boyfriend", "wife", "husband", "partner", "fiance", "fiancee", "boss", "manager"],
     "answers": [_bossy],
     "ask": ""},
    {"id": "family.pets.toddler_safety",
     "any": ["toddler", "toddlers", "baby", "babies", "newborn", "infant", "little one", "little ones",
             "preschooler", "my kids", "my son", "my daughter", "the kids", "young kids", "small children",
             "young children", "year old"],
     "also": [["kitten", "kittens", "cat", "cats", "puppy", "puppies", "dog", "dogs", "pet", "pets", "bunny",
               "rabbit"],
              ["safe", "safely", "safety", "gentle", "gently", "around each other", "introduce", "introducing",
               "bite", "bites", "biting", "nip", "nips", "nipping", "scratch", "scratches", "grab", "grabs",
               "rough", "hurt"]],
     "not": ["pregnant", "pregnancy", "food", "allergy", "allergic", "allergies", "toxic", "poison", "poisonous",
             "vaccine", "vaccines", "plants", "chocolate", "medicine", "medication", "flea", "fleas", "worms",
             "litter", "toxoplasmosis"],
     "answers": ["Supervise every moment they're together at first, and teach your child to pet gently with an "
                 "open hand along the back, never grabbing tails, ears or fur or picking the animal up. Give the pet "
                 "an escape the little one can't reach, like a tall cat tree, a gated room or a crate, and keep its "
                 "food, toys and litter box out of reach. Step in at the first warning signs: flattened ears, a "
                 "swishing tail, growling or hiding."],
     "ask": ""},
    {"id": "family.pets.shelter_questions",
     "any": ["ask", "questions", "what to ask", "should we ask", "should i ask", "to ask", "ask the", "ask them",
             "ask about"],
     "also": [["shelter", "shelters", "rescue", "rescues", "adopt", "adopting", "adoption"],
              ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets"]],
     "not": ["landlord", "lease", "apartment", "roommate", "roommates", "my parents", "my mom", "my dad", "husband",
             "wife", "partner", "boyfriend", "girlfriend"],
     "answers": [_shelter],
     "ask": ""},
    {"id": "family.pets.new_after_loss",
     "any": ["another dog", "another cat", "another pet", "another puppy", "another kitten", "new dog", "new cat",
             "new puppy", "new kitten", "new pet", "get a dog", "get a cat", "get a puppy", "get a kitten",
             "adopt again", "replace", "replacing", "too soon", "ready for"],
     "also": [_DIED, _PETS + ["bird", "fish", "goldfish"]],
     "weight": 0.1,
     "answers": ["There's no right timeline: some families find a new pet brings life back into the house within "
                 "weeks, others need months. You're probably ready when you can think of your old pet with more "
                 "smiles than pain, and you want a new companion for who it is rather than as a replacement. Let "
                 "the kids grieve first and help choose, and expect the newcomer to be different; that's part of "
                 "the joy."],
     "ask": ""},
    {"id": "family.pets.memorial",
     "any": ["remember", "remembering", "memorial", "memorialize", "honor", "honour", "keepsake", "keepsakes",
             "memory box", "tribute", "urn", "ashes", "paw print"],
     "also": [_PETS + ["bird", "fish", "goldfish"], _DIED + ["dead", "gone"]],
     "answers": ["Plant a tree or flowers where they're buried or in a sunny corner of the garden, frame a favorite "
                 "photo, or keep the collar and tags with a clay paw print, which many vets will make for you. Kids "
                 "can draw pictures or write a letter to the pet for a memory box, and some families mark the day "
                 "each year or donate to a local shelter in the pet's name."],
     "ask": ""},
    {"id": "family.grandparents.pay_childcare",
     "any": ["pay", "paying", "payment", "paid", "money", "compensate", "compensating", "charge", "charging"],
     "also": [GRAND + _MY_PARENTS + ["mother in law", "father in law", "in laws", "my sister", "my aunt",
                                     "relative", "relatives", "family member"],
              ["babysit", "babysits", "babysitting", "childcare", "child care", "watch my", "watches my",
               "watching my", "watch our", "watches our", "watching our", "watch the kids", "watches the kids",
               "look after", "looks after", "looking after", "takes care of", "nanny"]],
     "not": ["pay attention", "allowance", "chores", "my boss", "daycare center"],
     "answers": ["There's no rule, but if it's regular care it's kind to offer something and let them say what "
                 "feels right: some families pay a bit under the going babysitting rate, others cover gas, "
                 "groceries and outings or treat them to a weekend away. Even if they turn money down, keep it fair "
                 "in other ways: stick to the agreed days, give plenty of notice for changes and say thank you "
                 "often."],
     "ask": ""},
    {"id": "family.activities.crafts_together",
     "any": ["craft", "crafts", "crafty", "art project", "art projects", "project", "projects", "make together",
             "build together"],
     "also": [KIDS + ["twins", "my twins", "siblings", "boys", "girls"],
              ["together", "both", "share", "sharing", "fight", "fights", "fighting", "argue", "arguing",
                     "teamwork", "each other", "siblings"]],
     "not": ["school project", "school projects", "science project", "science projects", "science fair",
             "homework", "group project", "group projects", "work project", "my boss"],
     "answers": ["Choose projects where each child has a clear role in one shared result: a puppet show (one makes "
                 "the puppets, the other the stage), a marble run from cardboard tubes and tape, a sidewalk-chalk "
                 "town on the driveway, or pinecone bird feeders rolled in peanut butter and seed. Give each child "
                 "their own cup of supplies with their name on it, so nothing has to be shared mid-project."],
     "ask": ""},
    {"id": "family.reunion.pick_date",
     "any": ["pick a date", "choose a date", "find a date", "set a date", "pick the date", "choose the date",
             "date that works", "dates that work", "best time", "best weekend", "what date", "which date",
             "when to hold", "which weekend", "time of year", "works for everyone", "work for everyone"],
     "also": [["reunion", "reunions", "family gathering", "get together", "cousins weekend"]],
     "answers": ["Poll the family with three or four candidate weekends, in the group chat or a free tool like "
                 "Doodle, and pick whichever gets the most yeses; you'll never get everyone. Summer holiday "
                 "weekends, like the Fourth of July or Labor Day, suit most families because people are off work "
                 "and kids are out of school. Announce it 6 to 12 months ahead, then lock in one weekend and repeat "
                 "it annually so people can plan around it."],
     "ask": ""},
]
