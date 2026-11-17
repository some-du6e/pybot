"""Gift ideas by what the person loves (books, cooking, gardening, coffee, travel, fitness, music,
games, art, the outdoors, golf...) and for people the gift lists by relation miss (teens, college
students, teachers, a boss, someone recovering, a host, a friend moving away, a retiree), plus how
much to spend, wrapping, regifting, returning a gift and gift card rules.

The lists by relation (her, him, kids, coworkers, new parents) are examples rows in
pybot/knowledge/lists/tech_work.py, grandparents and anniversaries in pybot/knowledge/family/, and
wedding, baby shower and graduation gifts in pybot/knowledge/family/celebrations.py. An interest is
more specific than a relation ("my grandpa who loves golf" wants golf gifts), so the interest rows
carry a small weight over those lists.
"""

# The message is about choosing a gift.
GIFT = ["gift", "gifts", "present", "presents", "stocking stuffer", "stocking stuffers", "what should i get",
        "what to get", "what can i get", "what do i get", "what should i buy", "what to buy", "what can i buy",
        "what should i give", "what to give", "what can i give", "what do you get", "what do you buy",
        "what do you give", "something to buy", "something to get",
        "birthday ideas", "christmas ideas"]

# The user is shopping for themselves, or the gift is for a pet.
NOT_GIFT = ["for myself", "treat myself", "myself", "my dog", "my cat", "my puppy", "my kitten", "for a dog",
            "for a cat", "grocery", "groceries"]


# Rows whose `any` lists the ask ("what should I get") rather than an interest or a kind of person.
_ASK_ROWS = ("shopping.gift.teacher", "shopping.gift.boss", "shopping.gift.card_ideas")


def _recipient(turn):
    """"kid", "office" or "" for whoever the gift is for, so a time or money row still fits them."""
    if turn.has_any(KID_RECIPIENT) or " year old" in turn.text:  # "a 5 year old's party"
        return "kid"
    if turn.has_any(("coworker", "coworkers", "co worker", "colleague", "colleagues", "boss", "secret santa",
                     "white elephant", "gift exchange", "office", "teacher")):
        return "office"
    return ""


def _last_minute(turn, ctx):
    who = _recipient(turn)
    if who == "kid":
        return ("For a child's gift in a hurry, one Target or toy-store run covers it: a LEGO set, a craft or slime "
                "kit, a board game like Uno or Spot It!, or a book plus a small toy, with a gift bag and card from "
                "the same aisle. Order online for pickup and it's often ready within an hour or two.")
    if who == "office":
        return ("Quick office gifts that still feel thoughtful: a coffee shop or lunch e-gift card, good chocolates, a "
                "small plant, or a nice mug with tea or coffee, all easy to grab on the way in. An e-gift card can be "
                "sent in minutes if you're out of time completely.")
    return ("When time's short, go digital or local: an e-gift card to a favorite store or restaurant, a subscription "
            "like Spotify, Audible or MasterClass, or tickets or a voucher for an experience can all be sent in "
            "minutes. For something to unwrap, use Amazon same-day delivery or order online for pickup at Target, or "
            "grab flowers, good chocolates and a candle, and add a heartfelt card.")


def _amount(turn):
    for w in turn.words:
        if w.isdigit() and 3 <= int(w) <= 1000:
            return int(w)
    return None


def _budget(turn, ctx):
    who, n = _recipient(turn), _amount(turn)
    if who == "kid":
        return ("Kids are easy to please on a budget: a small LEGO or craft kit, a chapter book or graphic novel like "
                "Dog Man, play-dough or slime, a card game like Uno or Spot It!, bubbles and sidewalk chalk, or a "
                "stuffed animal, most for $10 to $20. Add a homemade card they can keep.")
    if who == "office":
        return ("Office-friendly gifts under $20 or so: a nice mug with good coffee or tea, a small succulent, gourmet "
                "chocolates, a cafe gift card, a candle or a quality notebook and pen. For a gift exchange, stick to "
                "the group's limit.")
    if n is not None and n <= 25:
        return ("Lovely gifts for $%d or less: a framed photo of you two, a box of favorite snacks or candy, cozy socks "
                "with hot cocoa, a small plant or succulent, a paperback by an author they love, a scented candle, or "
                "a homemade coupon book. A handwritten card makes any of them feel bigger." % n)
    if n is not None and n <= 60:
        return ("Good gifts for up to $%d: a nice candle or skincare set, a book plus a bookstore gift card, a cozy "
                "throw blanket, a plant in a pretty pot, an insulated tumbler like a Stanley or Hydro Flask, a photo "
                "book, or a class or movie-night voucher. A handwritten card matters more than the price." % n)
    if n is not None:
        return ("With up to $%d you can get something special: wireless earbuds, a cashmere-blend scarf, a quality "
                "skincare set, an everyday piece of jewelry, a cooking or pottery class, or concert tickets. One gift "
                "tied to what they love beats several small ones." % n)
    return ("Thoughtful gifts don't have to cost much: a framed photo or small photo book, favorite snacks in a "
            "homemade gift box, a plant, a paperback by an author they love, cozy socks with hot cocoa, a playlist "
            "with a handwritten letter, or a coupon book of things you'll do together. Homemade baked treats are "
            "always welcome.")


def _send(turn, ctx):
    body = ("at checkout, enter their address for shipping and tick 'this is a gift'. Amazon, Target and most big "
            "stores then add your gift message, leave the price off the packing slip and can include a gift receipt "
            "or gift wrap. Order a few days early and track it; Etsy sellers and local florists or bakeries can "
            "deliver something with a handwritten note too.")
    if turn.qtype == "yesno":
        return "Yes: " + body
    return body[0].upper() + body[1:]


_WRAP = ("Cut paper that reaches about two-thirds up each side of the box, fold the long edge under for a clean line, "
         "and tape the seam along the bottom. Fold the ends in like a triangle and use double-sided tape so none "
         "shows. A ribbon tied both ways and a sprig of greenery make it look polished; for odd shapes, use a gift "
         "bag with tissue.")


def _wrap(turn, ctx):
    if turn.has_any(("without tape", "no tape", "out of tape", "without using tape", "without any tape")):
        return ("Try the furoshiki method: set the gift in the middle of a square scarf or piece of fabric, knot two "
                "opposite corners on top, then knot the other two over them. With paper, fold it snugly and hold it "
                "with ribbon or twine tied both ways, or close the ends with a sticker.")
    if turn.has_any(("without wrapping paper", "no wrapping paper", "out of wrapping paper", "without paper",
                     "instead of wrapping paper", "eco friendly", "eco", "sustainable", "zero waste", "reusable",
                     "newspaper", "brown paper", "kraft paper", "alternative", "alternatives")):
        return ("Wrap it in brown kraft paper, newspaper, an old map or sheet music, or knot it in a tea towel or "
                "scarf, furoshiki style; a jar, basket or tote bag works too. Twine, a sprig of rosemary or pine and a "
                "handwritten tag make it look lovely, and nothing goes to waste.")
    if turn.has_any(("odd shape", "odd shaped", "oddly shaped", "weird shape", "weird shaped", "strange shape",
                     "awkward", "awkwardly", "irregular", "round", "bottle", "lumpy", "bulky", "golf", "bike",
                     "bicycle", "without a box", "no box")):
        return ("Box it if you can, since a box is easy to wrap neatly. Otherwise, cover it in tissue to soften the "
                "shape, then set it in an oversized gift bag with extra tissue on top, or bunch paper or cellophane "
                "around it and tie it off at the top with a generous ribbon, so the odd shape looks like part of "
                "the design.")
    return _WRAP


def _interest(id_, phrases, answer, extra_not=(), ask="What's your budget?"):
    return {"id": "shopping.gift." + id_, "any": phrases, "also": [GIFT], "not": NOT_GIFT + list(extra_not),
            "weight": 0.1, "answers": [answer], "ask": ask}


_WHO_ASK = "What are they into these days?"


def _verb_forms(*things):
    """'loves to read' style phrases for a hobby, in the third person: the recipient loves it."""
    out = []
    for t in things:
        out += ["loves " + t, "likes " + t, "enjoys " + t, "is into " + t, "into " + t, "obsessed with " + t,
                "passionate about " + t]
    return out


_HOW_MUCH = [
    (["coworker", "coworkers", "co worker", "colleague", "colleagues", "office", "secret santa", "gift exchange",
      "white elephant"],
     "For a coworker, $10 to $25 is typical, and for an office gift swap stick to the group's limit. Something "
     "small and useful, like good coffee or a plant, works best."),
    (["boss", "manager", "supervisor"],
     "For a boss, keep it modest, around $10 to $25, or chip in on a group gift from the team, since gifts usually "
     "flow down rather than up. A sincere card is always enough on its own."),
    (["teacher", "teachers", "coach", "tutor", "daycare", "nanny"],
     "For a teacher or coach, $10 to $25 per family is typical, and pooling money for a class gift card goes "
     "furthest. A heartfelt note from the child matters most."),
    (["housewarming", "new home", "new house", "new apartment"],
     "For a housewarming, $20 to $50 is typical: a plant, a nice candle or a good bottle of wine is plenty."),
    (["kid", "kids", "child", "children", "year old", "classmate", "party"],
     "For a child's birthday party, $15 to $30 is usual, a bit more for a close friend or relative."),
    (["baby shower", "new baby", "newborn"],
     "For a baby shower, $30 to $50 is common, and more for close family or a group gift from the registry."),
    (["boyfriend", "girlfriend", "husband", "wife", "partner", "fiance", "fiancee"],
     "There's no set amount for a partner: plenty of couples agree on a range, and a thoughtful gift tied to "
     "something they love beats an expensive one."),
    (["friend", "friends", "best friend", "sister", "brother", "cousin"],
     "For a friend's birthday, $20 to $50 is typical, more for a best friend or close family. Thoughtful beats "
     "pricey, and an experience you share counts too."),
]


def _how_much(turn, ctx):
    for words, answer in _HOW_MUCH:
        if turn.has_any(words):
            return answer
    return ("Most people spend $20 to $50 on a friend or relative, $10 to $25 on coworkers and teachers, and more on "
            "close family and partners. Set a budget per person before you shop, and remember a thoughtful small "
            "gift beats a pricey generic one.")


_HER = ["sister", "mom", "mother", "mum", "wife", "girlfriend", "aunt", "daughter", "grandma", "grandmother", "niece",
        "fiancee", "mother in law", "sister in law", "stepmom", "girl friend", "her birthday", "she", "her"]
_HIM = ["brother", "dad", "father", "husband", "boyfriend", "uncle", "son", "grandpa", "grandfather", "nephew",
        "fiance", "father in law", "brother in law", "stepdad", "his birthday", "he", "him"]
_PARENTS = ["parents", "my mom and dad", "my mother and father", "in laws", "grandparents"]


def _with_possessive(words):
    """The knowledge module matches whole words, so "sister" does not match "sister's"."""
    return words + [w + "'s" for w in words if " " not in w and w not in ("she", "her", "he", "him")]


_ORDINALS = ["first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"]
# A child is the one getting the gift: an age, "for a kid", "a kid's birthday" (not "my kids want to buy...").
KID_RECIPIENT = (["year old", "year olds", "toddler", "toddlers", "preschooler", "preschoolers", "for a kid",
                  "for kids", "for a child", "for children", "for my kids", "for the kids", "kid's birthday",
                  "kids birthday", "kids' birthday", "child's birthday", "children's birthday", "boy's birthday",
                  "girl's birthday", "little boy", "little girl", "classmate", "godson", "goddaughter"]
                 + ["turning %d" % n for n in range(1, 13)] + ["turns %d" % n for n in range(1, 13)]
                 + ["%s birthday" % o for o in _ORDINALS]
                 + ["%d%s birthday" % (n, "st" if n == 1 else "nd" if n == 2 else "rd" if n == 3 else "th")
                    for n in range(1, 11)])


def _kids(turn, ctx):
    if turn.has_any(("toddler", "toddlers", "1 year old", "2 year old", "one year old", "two year old",
                     "first birthday", "second birthday", "1st birthday", "2nd birthday", "turning 1", "turning 2",
                     "turns 1", "turns 2", "18 month")):
        return ("Toddlers love chunky board books, stacking and shape-sorter toys, Duplo blocks, a push or ride-on toy, "
                "a toy kitchen with play food, bath toys and a sturdy art easel with chunky crayons.")
    if turn.has_any(("3 year old", "4 year old", "5 year old", "three year old", "four year old", "five year old",
                     "third birthday", "fourth birthday", "fifth birthday", "3rd birthday", "4th birthday",
                     "5th birthday", "turning 3", "turning 4", "turning 5", "turns 3", "turns 4", "turns 5",
                     "preschooler", "preschoolers", "preschool")):
        return ("Preschoolers love Magna-Tiles, play-dough sets, dress-up costumes, picture books, a balance bike, "
                "a doctor or toolkit play set, and simple cooperative games like Hoot Owl Hoot.")
    return ("Kids that age love LEGO sets, art and craft kits, science kits like slime or crystal growing, chapter "
            "books like Dog Man or Magic Tree House, board games like Ticket to Ride First Journey or Outfoxed, and "
            "outdoor toys like a scooter or kite.")


def _relation_words(turn):
    return {w[:-2] if w.endswith("'s") else w for w in turn.words}  # "sister's" names sister


def _for_person(turn, ctx):
    words = _relation_words(turn)
    if turn.has_any(_PARENTS):
        return ("For parents: a framed family photo or photo book, a digital photo frame you can load from your phone, "
                "a nice dinner or a class you do together, a weekend getaway, or something for their home or hobby, "
                "like a good coffee maker or new garden tools.")
    if words & set(_HER):
        return ("Gift ideas she'll likely love: a cozy cashmere scarf or robe, a nice candle or skincare set, dainty "
                "jewelry, a good book, a framed photo or photo book, an experience like a pottery class, concert or "
                "spa day, or a basket of her favorite treats. Think about what she's mentioned wanting lately.")
    if words & set(_HIM):
        return ("Gift ideas he'll likely enjoy: a quality wallet or watch, wireless earbuds, a grilling or coffee "
                "gadget, a whiskey or craft beer sampler, a good book or vinyl record, tickets to a game or concert, a "
                "cozy hoodie, or gear for his hobby. Think about what he's mentioned wanting lately.")
    return ("For a friend: something tied to an inside joke or a shared memory, a cozy blanket, a good candle, a book "
            "you loved, a plant, a gift card to their favorite cafe, or an experience you can share, like a concert "
            "or a class. Think about what they've mentioned wanting lately.")


ENTRIES = [
    # ---- by what they love
    _interest("readers",
              ["loves to read", "loves reading", "likes to read", "likes reading", "enjoys reading", "loves books",
               "book lover", "book lovers", "bookworm", "avid reader", "big reader", "reads a lot", "into books",
               "into reading"],
              "For a book lover: a new release or a beautiful edition of a favorite, a bookstore gift card, a Kindle "
              "Paperwhite or Kobo e-reader, a rechargeable book light, bookends or a literary candle, or a Book of the "
              "Month subscription. Personalized bookplates or an embosser make it feel special."),
    _interest("cooks",
              ["loves to cook", "loves cooking", "likes to cook", "likes cooking", "enjoys cooking", "loves to bake",
               "loves baking", "likes to bake", "enjoys baking", "home cook", "foodie", "is a chef", "into cooking",
               "into baking", "passionate about cooking"],
              "For someone who loves to cook: a quality chef's knife, an enameled Dutch oven, a cookbook from a chef "
              "they admire, good olive oil and spices, an instant-read thermometer, or a cooking class. Bakers love a "
              "digital kitchen scale, nice baking pans or a stand mixer attachment.",
              ["recipe", "recipes", "dinner", "for dinner", "cook for"]),
    _interest("gardeners",
              _verb_forms("gardening", "plants", "his garden", "her garden", "their garden") +
              ["loves to garden", "likes to garden", "gardener", "gardeners", "green thumb", "plant lover",
               "plant parent", "plant mom", "plant dad"],
              "For a gardener: quality pruners like Felco, a kneeling pad, sturdy gloves, a good watering can, "
              "heirloom seed packets or an unusual houseplant, a raised-bed kit, or a gift card to a local nursery. "
              "A garden journal for planting notes is a sweet extra."),
    _interest("coffee",
              _verb_forms("coffee") + ["coffee lover", "coffee lovers", "coffee addict", "coffee snob", "coffee fan",
                                       "coffee drinker", "coffee person", "drinks a lot of coffee"],
              "For a coffee lover: beans from a good local roaster or a coffee subscription like Trade, a burr "
              "grinder, an AeroPress, Chemex or French press, a temperature-control mug like Ember, or a handmade mug "
              "from a local potter."),
    _interest("tea",
              _verb_forms("tea") + ["tea lover", "tea lovers", "tea drinker", "tea person"],
              "For a tea lover: a loose-leaf sampler from a specialty tea shop, a glass teapot with an infuser, an "
              "electric kettle with temperature settings, local honey, a tea subscription, or a pretty cup and "
              "saucer."),
    _interest("travelers",
              _verb_forms("travel", "traveling", "travelling", "to travel") +
              ["travel lover", "traveler", "travelers", "traveller", "travellers", "frequent flyer", "wanderlust",
               "always traveling", "travels a lot"],
              "For a traveler: packing cubes, a comfortable neck pillow, noise-cancelling earbuds, a universal "
              "adapter, an Apple AirTag or Tile for their luggage, a scratch-off world map or a leather passport "
              "holder. A voucher toward their next trip is a lovely bigger gift.",
              ["for my trip", "for the trip", "souvenir", "souvenirs", "bring back"]),
    _interest("fitness",
              _verb_forms("fitness", "working out", "the gym", "running", "to run", "yoga", "pilates", "crossfit",
                          "cycling", "exercise") +
              ["gym rat", "fitness lover", "fitness fanatic", "fitness buff", "runner", "marathoner", "yogi",
               "athletic"],
              "For someone into fitness: sport earbuds, a massage gun or foam roller, a fitness tracker, a big "
              "insulated water bottle, quality workout clothes, or a class pack at a studio they like. Runners love "
              "good running socks and a running belt; yoga fans a quality mat or blocks."),
    _interest("music",
              _verb_forms("music", "vinyl", "records", "concerts") +
              ["music lover", "music lovers", "musician", "plays guitar", "plays the guitar", "plays piano",
               "plays the piano", "plays drums", "plays the drums", "plays violin", "plays the violin",
               "collects records", "collects vinyl"],
              "For a music lover: vinyl records or a turntable, concert tickets, good headphones or a Bluetooth "
              "speaker, a framed print of a favorite album cover, or a streaming subscription. For musicians, a "
              "lesson, fresh strings, a capo or a nice instrument stand."),
    _interest("gamers",
              _verb_forms("gaming", "video games", "games", "playing video games", "fortnite", "minecraft") +
              ["gamer", "gamers", "plays video games", "plays games", "plays xbox", "plays playstation",
               "plays nintendo", "plays fortnite", "plays minecraft"],
              "For a gamer: a gift card for their platform (PlayStation Store, Xbox, Nintendo eShop or Steam), a game "
              "they've been eyeing, a comfortable headset or controller, a gaming mouse, or LED light strips for "
              "their setup. Check which console they play on first.",
              ["board game", "board games", "card game", "card games"]),
    _interest("artists",
              _verb_forms("art", "drawing", "to draw", "painting", "to paint", "crafts", "crafting", "knitting",
                          "sewing", "crochet", "scrapbooking") +
              ["artist", "artists", "artsy", "crafty", "crafter", "knitter", "knits", "sews", "crochets",
               "is creative", "very creative"],
              "For an artist: good sketchbooks, artist-grade markers, watercolors or gouache, a portable easel, a "
              "class or workshop, or a gift card to an art supply store. Crafters love quality yarn, a project bag, or "
              "a kit for a new craft like embroidery or candle making."),
    _interest("outdoors",
              _verb_forms("hiking", "to hike", "camping", "the outdoors", "being outdoors", "nature", "backpacking",
                          "climbing", "rock climbing") +
              ["hiker", "hikers", "camper", "outdoorsy", "outdoor person", "nature lover"],
              "For a hiker or camper: a headlamp, an insulated water bottle, merino wool socks, a packable camping "
              "hammock, trekking poles, a national parks pass, or a gift card to REI. A trail guidebook for their "
              "area is a thoughtful extra."),
    _interest("fishing",
              _verb_forms("fishing", "to fish", "fly fishing") + ["fisherman", "angler", "goes fishing"],
              "For someone who loves fishing: a tackle box stocked with lures, a good fillet knife, polarized "
              "sunglasses, a fishing hat or quick-dry shirt, a new reel, or a guided trip on a lake or river they "
              "haven't fished."),
    _interest("golfers",
              _verb_forms("golf", "golfing", "playing golf") + ["golfer", "golfers", "plays golf"],
              "For a golfer: a dozen premium balls like Titleist Pro V1, a rangefinder, a monogrammed golf towel, a "
              "putting mat for home, a round at a course they've wanted to play, or a lesson with a pro."),
    _interest("photographers",
              _verb_forms("photography", "taking pictures", "taking photos") +
              ["photographer", "photographers", "takes a lot of pictures", "takes a lot of photos"],
              "For a photographer: a comfortable camera strap, fast SD cards, a compact tripod, a lens-cleaning kit, a "
              "good camera bag, a printed photo book of their best shots, or a photo workshop."),
    _interest("sports_fans",
              _verb_forms("football", "basketball", "baseball", "soccer", "hockey", "sports", "watching sports") +
              ["sports fan", "sports fans", "huge fan of the", "big fan of the", "die hard fan", "season tickets"],
              "For a sports fan: tickets to a game, a jersey or cap from their team, a framed print of a famous "
              "moment, a streaming subscription for their league, or team-themed tailgating gear.",
              ["plays", "playing", "team mom", "coach"]),
    _interest("movie_lovers",
              _verb_forms("movies", "films", "watching movies", "cinema") +
              ["movie lover", "movie lovers", "movie buff", "film buff", "cinephile", "movie fan", "film lover"],
              "For a movie lover: a mini projector, a movie-night basket with popcorn, candy and a cozy blanket, a "
              "streaming or Criterion Channel subscription, a framed poster of a favorite film, or tickets to a nice "
              "cinema."),
    _interest("tech_lovers",
              _verb_forms("tech", "technology", "gadgets", "computers") +
              ["tech lover", "techie", "tech geek", "gadget lover", "gadget guy", "gadget girl", "tech guy",
               "tech savvy"],
              "For a tech lover: a wireless charging stand, an Apple AirTag or Tile, a portable SSD or power bank, "
              "smart plugs or a smart speaker, good earbuds, or a mechanical keyboard. Check which phone they use so "
              "it fits their setup."),
    _interest("wine_lovers",
              _verb_forms("wine") + ["wine lover", "wine lovers", "wine snob", "wine enthusiast", "drinks wine"],
              "For a wine lover: a nice bottle from a region they like, a wine aerator or preserver, good stemless "
              "glasses, a tasting at a local winery, or a wine club subscription."),
    _interest("beauty",
              _verb_forms("makeup", "skincare", "skin care", "beauty products", "beauty") +
              ["makeup lover", "beauty lover", "skincare junkie"],
              "For someone into makeup or skincare: a Sephora or Ulta gift card, a skincare set from a brand they "
              "already use, a silk pillowcase, a nice makeup bag, a LED face mask or a spa day."),

    _interest("experiences",
              ["experience gift", "experience gifts", "an experience", "experiences", "something experiential",
               "not a thing", "not stuff", "instead of things", "instead of stuff", "no more stuff",
               "do not want more stuff", "has everything"],
              "Experience gifts people love: concert or theater tickets, a cooking, pottery or wine-tasting class, a "
              "hot-air balloon ride, a spa day, a weekend getaway, a food tour, a museum membership or a national "
              "parks pass. Pick something they'd never book for themselves.",
              ["work experience", "experience in", "years of experience", "experienced"], _WHO_ASK),

    # ---- by who they are
    # By relation, when no interest or occasion row fits. The examples lists by relation answer the
    # same people when the ask names the gift ("any gift ideas?"), so this row and the coworker and
    # kids rows sit under them even when "gift" and "gifts" both match.
    {"id": "shopping.gift.for_person",
     "any": GIFT + ["help me find something", "help me pick something", "help me choose something",
                    "something she would like", "something he would like", "something they would like",
                    "something she will like", "something he will like", "something they will like",
                    "something she would love", "something he would love"],
     "also": [_with_possessive(_HER + _HIM + _PARENTS + ["friend", "friends", "best friend", "bff", "cousin",
                                                          "neighbor", "roommate", "partner"])],
     "not": NOT_GIFT + ["how much", "wedding", "graduat", "graduation", "baby shower", "housewarming", "anniversary",
                        "wrap", "wrapping", "return", "returning", "exchange", "regift", "regifting", "registry",
                        "gift card", "gift cards", "card", "party", "throw", "surprise party", "coworker",
                        "coworkers", "co worker", "colleague", "colleagues", "boss", "teacher", "client", "clients",
                        "what should i get at", "what to get at", "grocery store", "store for", "for dinner",
                        "she got me", "he got me", "they got me", "gave me"] + KID_RECIPIENT,
     "weight": -0.2,
     "answers": [_for_person],
     "ask": _WHO_ASK},

    _interest("teens",
              ["teen", "teens", "teenager", "teenagers", "teenage", "13 year old", "14 year old", "15 year old",
               "16 year old", "17 year old", "thirteen year old", "fourteen year old", "fifteen year old",
               "sixteen year old", "seventeen year old", "sweet sixteen", "sweet 16", "tween", "tweens"],
              "Teens usually love wireless earbuds, a portable speaker or phone accessories, gift cards (Amazon, "
              "Sephora, Steam or a favorite store), a hoodie from a brand they like, an instant camera like a "
              "Fujifilm Instax, LED room lights, or tickets to a concert or game. Ask one of their friends for a "
              "hint if you can.",
              ["teen pregnancy", "parenting"], _WHO_ASK),
    _interest("college",
              ["college student", "college students", "starting college", "off to college", "going to college",
               "goes to college", "leaving for college", "heading to college", "freshman", "dorm", "dorm room",
               "university student", "starting university", "off to university", "going to university",
               "started college", "just started college", "away at college", "started university",
               "away at university"],
              "For a college student: a mattress topper, noise-cancelling headphones, a shower caddy and robe, a mini "
              "fridge or electric kettle, a laptop bag, and gift cards for food delivery, coffee or textbooks. A care "
              "package of snacks and a handwritten note means a lot during exams.", (), _WHO_ASK),
    _interest("subscription_box",
              ["subscription box", "subscription boxes", "subscription", "subscriptions", "monthly box",
               "box of the month", "of the month club", "monthly club", "gift subscription", "gift subscriptions"],
              "Popular subscription boxes: Book of the Month for readers, Ipsy or FabFitFun for beauty lovers, Bokksu "
              "or Universal Yums for snack fans, Atlas Coffee Club or Sips by for coffee and tea, KiwiCo for curious "
              "kids, BarkBox for dog owners and HelloFresh for home cooks. Most let you prepay three to six months "
              "as a gift.",
              ["cancel", "cancelling", "canceling", "streaming", "netflix", "spotify", "my subscription"], _WHO_ASK),
    {"id": "shopping.gift.teacher",
     "any": ["something to buy", "something to get", "what to buy", "what should i buy", "what to get",
             "what should i get", "what can i get", "thank you gift", "end of year gift", "end of the year gift",
             "appreciation gift", "teacher appreciation", "christmas gift", "holiday gift"],
     "also": [["teacher", "teachers", "teacher's", "my child's teacher", "coach", "tutor", "daycare", "nanny"]],
     "not": NOT_GIFT + ["student teacher", "as a teacher", "i am a teacher", "for my students", "my students",
                        "how much"],
     "weight": 0.1,
     "answers": ["Teachers love a handwritten note from the student most of all, plus gift cards for coffee, books "
                 "or a big store, a nice tumbler, a plant, hand cream or a candle, and classroom supplies they can "
                 "use. Pooling with other parents for one bigger gift card goes furthest."],
     "ask": ""},
    {"id": "shopping.gift.boss",
     "any": GIFT + ["appropriate", "okay to give", "ok to give", "should i give", "should i get"],
     "also": [["boss", "manager", "supervisor", "my boss's", "boss's"]],
     "not": NOT_GIFT + ["how much", "what my boss", "boss gave", "boss got me", "from my boss"],
     "weight": 0.1,
     "answers": ["It's fine to give your boss a gift, but keep it modest and not too personal, around $10 to $25, "
                 "or join a group gift from the team: good coffee or tea, a plant, a nice notebook, or a card with a "
                 "sincere note. Gifts usually flow down rather than up, so a heartfelt card alone is always "
                 "appropriate."],
     "ask": ""},
    {"id": "shopping.gift.coworker",
     "any": GIFT,
     "also": [_with_possessive(["coworker", "coworkers", "co worker", "colleague", "colleagues", "office",
                                "secret santa", "gift exchange", "white elephant", "team"])],
     "not": NOT_GIFT + ["how much", "boss", "manager", "retiring", "retirement", "leaving", "farewell", "baby",
                        "wedding", "gave me", "got me"],
     "weight": -0.2,
     "answers": ["Easy wins for coworkers are a nice mug with good coffee or tea, a small plant or succulent, "
                 "gourmet chocolates, a desk organizer, a cafe gift card, a candle, or a good notebook and pen. "
                 "Around $10 to $25 is the norm, and for a swap, stick to the group's limit."],
     "ask": ""},
    {"id": "shopping.gift.kids",
     "any": GIFT,
     "also": [KID_RECIPIENT],
     "not": NOT_GIFT + ["how much", "teen", "teens", "teenager", "teenage", "13 year old", "14 year old",
                        "15 year old", "16 year old", "17 year old", "baby shower", "newborn", "new baby",
                        "teacher", "parents of", "for the parents", "dog", "cat"],
     "weight": -0.2,
     "answers": [_kids],
     "ask": "What are they into these days?"},
    _interest("get_well",
              ["surgery", "operation", "in the hospital", "in hospital", "recovering", "recovery", "get well",
               "get well soon", "is sick", "been sick", "feeling unwell", "chemo", "chemotherapy", "cancer",
               "broke her leg", "broke his leg", "broken leg", "broken arm", "injury", "injured", "bed rest"],
              "For someone recovering: a cozy blanket or soft robe, grippy socks, an extra-long phone charger, a "
              "tablet stand, audiobooks or a streaming subscription, a meal delivery gift card, or a care package "
              "with tea, lip balm and snacks. An offer to help with meals or errands is often the best gift.",
              (), _WHO_ASK),
    _interest("host",
              ["thank you gift", "thank you present", "host gift", "hostess gift", "host present", "for the host",
               "for my host", "for our host", "for our hosts", "for the hosts", "dinner party gift",
               "to say thank you", "to thank them", "to thank her", "to thank him", "helped us move",
               "helped me move", "house sitting", "watched our dog", "watched my dog", "dog sitting"],
              "A nice bottle of wine or olive oil, good chocolates, a candle, flowers already in a vase (so nobody "
              "has to hunt for one), local honey or jam, or a small plant all make good thank-you gifts. Add a short "
              "handwritten note saying what you appreciated.", (), ""),
    _interest("farewell",
              ["moving away", "moving abroad", "moving overseas", "moving to another", "moving across",
               "farewell gift", "going away gift", "going away present", "leaving gift", "goodbye gift",
               "leaving the company", "leaving our team", "leaving the team", "last day at work"],
              "A framed photo or photo book of your time together, a print of a map of the place you shared, a "
              "travel journal, a gift card for a shop in their new city, or a moving-day care package with snacks "
              "and coffee all work well. A card everyone signs is a lovely add-on.", (), _WHO_ASK),
    _interest("retirement",
              ["retiring", "retirement", "retiree", "retired", "about to retire", "going to retire"],
              "For a retiree: something for the hobby they'll finally have time for (golf lessons, gardening tools, "
              "a cooking class), a travel voucher, a personalized photo book, an engraved watch or pen with their "
              "dates, or a group gift from colleagues. A card full of messages from the team is often the favorite.",
              ["retirement plan", "retirement savings", "401k", "ira", "pension", "invest"], _WHO_ASK),

    # ---- the practical side
    {"id": "shopping.gift.how_much",
     "any": ["how much should i spend", "how much to spend", "how much do people spend", "how much should we spend",
             "how much is appropriate", "how much is too much", "how much is enough", "how much money should i",
             "price range", "budget for a gift", "spending limit", "how much should a gift", "how much should i give"],
     "also": [GIFT + ["housewarming", "secret santa", "gift exchange", "white elephant", "baby shower"]],
     "not": ["wedding", "graduat", "graduation", "graduate", "tip", "tipping", "groceries", "rent", "car"],
     "answers": [_how_much],
     "ask": ""},
    {"id": "shopping.gift.wrapping",
     "any": ["wrap a gift", "wrap a present", "wrap gifts", "wrap presents", "wrap the gift", "wrap the present",
             "wrapping a gift", "wrapping a present", "wrapping gifts", "wrapping presents", "gift wrap",
             "gift wrapping", "wrap it nicely", "wrap something"],
     "not": ["wrapping paper on sale", "cheapest", "where can i buy"],
     "answers": [_wrap],
     "ask": ""},
    {"id": "shopping.gift.regift",
     "any": ["regift", "regifting", "regifted", "re gift", "re gifting", "pass on a gift", "give away a gift",
             "give someone a gift i got", "gift i do not want", "unwanted gift"],
     "not": ["return", "returning", "exchange", "refund"],
     "answers": ["Regifting is fine if the gift is new and unused, suits the new person and won't get back to the "
                 "original giver: avoid passing it on within the same circle, remove any tags or notes, and never "
                 "regift something handmade or personalized."],
     "ask": ""},
    {"id": "shopping.gift.return_gift",
     "any": ["return a gift", "return the gift", "returning a gift", "exchange a gift", "exchange the gift",
             "return a present", "return the present", "return gifts", "return presents", "gift i received",
             "gift i got", "present i got", "present i received", "gave me", "got me"],
     "also": [["return", "returning", "exchange", "exchanging", "refund", "store credit", "without them knowing",
               "without the giver", "without telling"]],
     "not": ["regift", "regifting", "favor", "favour"],
     "answers": ["Take it back with a gift receipt if you have one, or with the item unused in its original "
                 "packaging: most stores give store credit or an exchange at the current price. Gift receipts don't "
                 "show the price, and Amazon and many big stores let you return a gift without the giver being "
                 "told."],
     "ask": ""},
    {"id": "shopping.gift.card_or_gift",
     "any": ["gift card or", "gift card instead", "a gift card or", "or a gift card", "or just a gift card",
             "gift cards impersonal", "gift card impersonal", "gift card tacky", "gift cards tacky", "is a gift card",
             "are gift cards", "giving a gift card", "give a gift card", "get a gift card", "just get a gift card"],
     "also": [["or", "instead", "impersonal", "tacky", "lazy", "okay", "ok", "rude", "better", "should i",
               "good idea", "bad idea", "good gift", "a good choice", "thoughtful", "personal enough", "appropriate",
               "acceptable", "too impersonal", "enough"]],
     "not": ["expire", "expires", "expiration", "balance", "scam", "scams", "lost"],
     "answers": ["A physical gift feels more personal when you know what they love; a gift card is better when you're "
                 "unsure, or they're saving for something specific. A nice middle ground is a gift card to a favorite "
                 "store or restaurant, paired with a small treat and a handwritten note."],
     "ask": ""},
    {"id": "shopping.gift.card_ideas",
     "any": ["suggest some gift cards", "suggest a gift card", "recommend a gift card", "recommend some gift cards",
             "good gift cards", "best gift cards", "popular gift cards", "gift card ideas", "which gift card",
             "what gift card", "what gift cards", "what kind of gift card", "kinds of gift cards", "types of gift cards"],
     "not": ["expire", "expires", "expiration", "balance", "scam", "scams", "lost"],
     # Gift cards are the ask, not the person: the lists by relation would answer with presents instead.
     "weight": 0.1,
     "answers": ["Popular gift cards are Amazon, Target, Starbucks, Sephora or Ulta, Apple or Google Play, a favorite "
                 "restaurant or DoorDash, and Visa prepaid cards if you want them to spend it anywhere. Experience "
                 "cards for a spa, a cinema or Airbnb feel a little more special."],
     "ask": ""},
    {"id": "shopping.gift.gift_cards",
     "any": ["expire", "expires", "expiration", "expiry", "expired", "how do gift cards work", "how does a gift card",
             "fees", "inactivity fee", "unused balance", "leftover balance", "lost a gift card",
             "lost my gift card", "cash out", "cash it out"],
     "also": [["gift card", "gift cards", "gift certificate", "gift certificates", "store card", "store credit"]],
     "not": ["credit card", "debit card", "visa gift card scam", "scam", "scams"],
     "answers": ["In the US, federal law says store gift cards can't expire for at least five years after they're "
                 "bought or last loaded, and inactivity fees are limited, though some states protect you even more. "
                 "Treat them like cash: register them if the store lets you, keep the receipt, and use them while "
                 "the store is still around."],
     "ask": ""},

    # How to get or give a gift rather than what it is: time, money, homemade, baskets, wrapping, sending, the card.
    {"id": "shopping.gift.last_minute",
     "any": ["last minute", "forgot", "forgotten", "tomorrow", "today", "tonight", "in a hurry", "running out of time",
             "no time", "short on time", "short notice", "quick gift", "quick gifts", "quick ideas", "same day",
             "in a rush"],
     "also": [GIFT],
     "not": NOT_GIFT + ["wedding", "registry", "card balance"],
     "weight": 0.1,
     "answers": [_last_minute],
     "ask": ""},
    {"id": "shopping.gift.budget",
     "any": ["tight budget", "on a budget", "small budget", "low budget", "limited budget", "budget friendly",
             "cheap", "inexpensive", "affordable", "not much money", "do not have much money", "not a lot of money",
             "broke", "low cost", "without spending much", "without spending a lot", "without breaking the bank",
             "for under", "dollars or less", "or less"]
            + ["under %d" % n for n in (5, 10, 15, 20, 25, 30, 40, 50, 75, 100)]
            + ["less than %d" % n for n in (5, 10, 15, 20, 25, 30, 40, 50, 75, 100)],
     "also": [GIFT],
     "not": NOT_GIFT + ["wedding", "registry", "how much should i spend", "how much to spend"],
     "weight": 0.1,
     "answers": [_budget],
     "ask": ""},
    {"id": "shopping.gift.homemade",
     "any": ["diy", "do it yourself", "homemade", "home made", "handmade", "hand made", "make myself",
             "make it myself", "make her something", "make him something", "make them something", "make something",
             "make a gift", "make my own", "what can i make", "what should i make", "something i can make",
             "something to make", "things i can make", "crafty", "handcrafted"],
     "also": [GIFT + ["birthday", "christmas", "mother's day", "father's day", "valentine's", "anniversary"]],
     "not": NOT_GIFT + ["dinner", "lunch", "breakfast", "brunch", "cake", "dessert", "recipe", "recipes", "cook",
                        "party", "decorations", "card", "cards", "money", "make money", "make friends"],
     "weight": 0.1,
     "answers": ["Homemade gifts that feel special: a photo book or a jar of notes about favorite memories, baked "
                 "treats or jam in a pretty jar, a hand-poured candle or bath salts, a knitted scarf, a framed print "
                 "of a place that matters to you both, or a coupon book of things you'll do together. Tie it to a "
                 "shared memory or inside joke; personal beats perfect."],
     "ask": "What are they into these days?"},
    {"id": "shopping.gift.basket",
     "any": ["gift basket", "gift baskets", "gift box", "gift boxes", "gift hamper", "gift hampers", "hamper",
             "hampers", "care package", "care packages", "pamper box", "self care box", "self care basket",
             "spa basket", "basket of"],
     "also": [GIFT + ["make", "put in", "fill", "build", "assemble", "ideas", "theme"]],
     "not": NOT_GIFT + ["picnic", "laundry", "basketball", "easter egg hunt"],
     "weight": 0.1,
     "answers": ["Pick a theme they love, like a spa night, movie night, coffee break or baking day, then build it "
                 "around one main gift (a cozy blanket, a nice mug or a candle) with four to six smaller treats, "
                 "padded with tissue or crinkle paper. Wrap it in cellophane with a ribbon and a handwritten tag: a "
                 "movie-night basket might hold popcorn, candy, fuzzy socks and a streaming gift card."],
     "ask": ""},
    {"id": "shopping.gift.wrap_it",
     "any": ["wrap it", "wrap this", "wrap them", "how to wrap", "how do i wrap", "how should i wrap",
             "best way to wrap", "way to wrap", "wrapping ideas", "creative wrapping", "wrap it nicely",
             "wrap it up nicely", "wrapping paper", "present it nicely"],
     "also": [GIFT + ["birthday", "christmas"]],
     # Phrases that name the gift itself are shopping.gift.wrapping's, which needs no `also` group.
     "not": ["ankle", "wrist", "knee", "bandage", "sprain", "hair", "hands", "burrito", "sandwich", "food",
             "leftovers", "meeting", "presentation", "speech", "essay", "where can i buy", "on sale", "cheapest",
             "wrap a gift", "wrap a present", "wrap gifts", "wrap presents", "wrap the gift", "wrap the present",
             "wrapping a gift", "wrapping a present", "wrapping gifts", "wrapping presents", "gift wrap",
             "gift wrapping"],
     "answers": [_WRAP],
     "ask": ""},
    {"id": "shopping.gift.special",
     "any": ["make it special", "make it more special", "make the gift special", "make it extra special",
             "make it memorable", "make it meaningful", "make it more meaningful", "more meaningful", "more personal",
             "make it personal", "make it feel special", "personal touch", "thoughtful touch", "special touch",
             "stand out", "unforgettable", "how should i give it", "how should i give", "how to give it",
             "best way to give", "present it"],
     "also": [GIFT],
     "not": NOT_GIFT + ["wedding", "registry"],
     "answers": ["Make it personal: wrap it with care, add a handwritten card about a favorite memory or what they mean "
                 "to you, and give it in person, maybe over their favorite meal or with a small surprise like flowers "
                 "or a cupcake. Tying the gift to an inside joke, or pairing it with something you'll do together, is "
                 "what people remember."],
     "ask": ""},
    {"id": "shopping.gift.send",
     "any": ["delivered to her", "delivered to him", "delivered to them", "deliver it to her", "deliver it to him",
             "deliver it to them", "send it to her", "send it to him", "send it to them", "ship it to her",
             "ship it to him", "ship it to them", "ship it directly", "send it directly", "have it delivered",
             "have it shipped", "get it delivered", "send a gift", "send gifts", "mail a gift", "ship a gift",
             "ship gifts", "send her a gift", "send him a gift", "send them a gift", "send a present", "mail it",
             "gift message", "gift note", "gift receipt", "include a note", "add a note", "add a message",
             "hide the price", "a different address", "another address", "her address", "his address",
             "straight to", "directly to", "ship a birthday", "send a birthday", "mail a birthday",
             "ship a christmas", "send a christmas", "mail a christmas", "send it", "ship it", "mail it to"],
     "also": [GIFT],
     "not": NOT_GIFT + ["return", "returning", "exchange", "refund", "card balance"],
     "answers": [_send],
     "ask": ""},
    {"id": "shopping.gift.card_message",
     "any": ["what should i write", "what to write", "what do i write", "what can i write", "what should i say in",
             "what to say in", "write in the card", "write in her card", "write in his card", "write in their card",
             "write in a card", "write in a birthday card", "write in the birthday card", "write on the card",
             "card message", "birthday message", "message for the card", "message in the card", "note to go with",
             "sign the card"],
     "also": [["card", "cards", "note", "gift", "gifts", "present", "presents", "birthday"]],
     "not": ["cover letter", "essay", "resume", "email", "speech", "eulogy", "toast", "sympathy", "condolence",
             "condolences", "funeral", "thank you card", "thank you note", "thank you notes", "business card",
             "report card", "credit card", "postcard", "wedding", "graduation", "bio", "profile", "dating"],
     "answers": ["Keep it short and personal: a warm wish, one specific memory or thing you love about them, and a hope "
                 "for the year ahead. For example: 'Happy birthday! I still laugh about our disastrous camping trip, "
                 "and I'm so lucky to have you. Here's to your best year yet.' Two or three lines in your own words "
                 "mean more than a long poem."],
     "ask": ""},
]


# An interest or recipient row ("loves to read", "teenager", "off to college") is more specific than the rows by
# relation, coworkers or kids, but the knowledge module ranks entries that touch the ask clause first, so "What can I
# get my brother? He's obsessed with video games." would pick the brother row. Keep those rows out instead.
_SPECIFIC = [p for e in ENTRIES if e.get("weight", 0) > 0 and e["id"] not in _ASK_ROWS for p in e["any"]]
for _e in ENTRIES:
    if _e["id"] in ("shopping.gift.for_person", "shopping.gift.kids", "shopping.gift.coworker"):
        _e["not"] = _e["not"] + [p for p in _SPECIFIC if p not in _e["not"]]

