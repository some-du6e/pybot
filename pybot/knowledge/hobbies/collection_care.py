"""Collections beyond storing and valuing them (hobby_talk's COLLECTIONS): keeping a display out of the sun,
finding other collectors to talk to, and how to order a record collection. The collectors answer names the
communities for the kind of collection the message mentions. Also dusting displays and keeping toys boxed
or loose. Also displaying Lego sets and trading cards."""

_COLLECTION = ["collection", "collections", "collect", "collecting", "collector", "collectors", "covers",
               "album covers", "record covers", "records", "vinyl", "vinyls", "lps", "posters", "prints", "comics",
               "comic books", "trading cards", "cards", "action figures", "figures", "figurines", "toys", "stamps",
               "coins", "display*", "shelf", "shelves", "frame", "frames", "framed", "artwork", "art prints",
               "memorabilia", "autograph*", "signed", "jerseys", "books", "photos", "photographs", "maps",
               "displaying", "showing them off", "show them off"]

# (words that name the collection, online places, in-person places)
_COMMUNITIES = [
    (["vinyl", "record", "records", "lps", "turntable"],
     "Reddit's r/VinylCollectors and r/vinyl, Discogs' community boards and vinyl Discord servers",
     "the record shops in your area, since many run listening parties and in-store gigs, plus record fairs"),
    (["coin", "coins", "numismati*"],
     "Reddit's r/coins and the CoinTalk forum",
     "a local coin club (the American Numismatic Association lists them) and coin shows"),
    (["stamp", "stamps", "philatel*"],
     "Reddit's r/philately and the Stamp Community forum",
     "a local stamp club (the American Philatelic Society lists them) and stamp shows"),
    (["comic", "comics", "manga"],
     "Reddit's r/comicbookcollecting and the CGC forums",
     "your local comic shop, which knows its regulars, and comic conventions"),
    (["card", "cards", "pokemon", "baseball cards", "trading cards"],
     "Reddit communities like r/baseballcards or r/PokemonTCG and collector Discord servers",
     "card shops' trade nights and card shows"),
    (["toy", "toys", "figure", "figures", "figurines", "lego", "funko"],
     "Reddit communities for your line (r/actionfigures, r/lego) and Facebook collector groups",
     "toy shows, flea markets and conventions"),
]
_GENERIC = ("a subreddit for what you collect, Facebook groups and the forums on collector sites",
            "the shops that sell what you collect, collector clubs, swap meets and conventions")


def _collectors(turn, ctx):
    online, local = _GENERIC
    for words, o, l in _COMMUNITIES:
        if any(w.rstrip("*") in turn.wordset or (w.endswith("*") and any(x.startswith(w[:-1]) for x in turn.words))
               or (" " in w and " " + w + " " in turn.padded) for w in words):
            online, local = o, l
            break
    return ("%s are full of people trading finds and tips. Offline, try %s. The regulars there are the quickest "
            "way to learn the hobby and hear about trades and sales." % (online[0].upper() + online[1:], local))


_ITEMS = ["figurine*", "figures", "action figures", "models", "model cars", "model kits", "funko*", "pops",
          "collectibles", "collection", "lego", "legos", "lego sets", "toys", "vintage toys", "statues", "miniatures",
          "minis", "dolls", "die cast", "diecast", "hot wheels", "snow globes", "ornaments", "trinkets", "knick knacks",
          "display shelf", "display shelves", "display case*"]

ENTRIES = [
    {"id": "hobbies.collection.sun_fading",
     "any": ["fading", "fade", "fades", "faded", "faded out", "sun damage", "sun damaged", "sunlight", "direct sun",
             "afternoon sun", "morning sun", "the sun", "uv", "uv light", "uv rays", "discolor*", "discolour*",
             "bleach*", "yellowing"],
     "also": [_COLLECTION],
     "not": ["hair", "skin", "tan", "tanning", "sunscreen", "sunburn*", "jeans", "clothes", "clothing", "shirt*",
             "fabric", "carpet*", "rug*", "sofa", "couch", "curtain*", "blinds", "tattoo*", "car", "paint job",
             "teeth", "tooth", "plant*", "leaves", "lawn", "grass", "eyes", "solar", "panel*", "screen*", "tv", "dry",
             "drying", "wet", "water damage*", "photograph my",
             "phone", "monitor", "flag", "deck", "fence", "siding", "sunset", "sunrise", "photography", "pillow*",
             "cushion*", "seat*", "bed", "bedding", "duvet*",
             "photograph the", "take photos", "taking photos", "how to photograph"],
     "answers": ["Sunlight is the main culprit, so shift the shelf somewhere direct rays never reach, or stick "
                 "UV-blocking film on the window. Put favorite covers, posters and prints in UV-protective frames or "
                 "cases, swap what's on show a few times a year with pieces kept in sleeves in the dark, and use LED "
                 "lighting, which gives off almost no UV."],
     "ask": ""},
    {"id": "hobbies.collection.find_collectors",
     "any": ["other collectors", "fellow collectors", "collectors to talk", "collectors to chat", "collector friends",
             "meet collectors", "meet other collectors", "find collectors", "find other collectors",
             "collectors near me", "collectors in my area", "collecting community", "collector community",
             "collecting communities", "collector communities", "collectors club*", "collector club*",
             "collecting club*", "coin club*", "stamp club*", "people who collect", "others who collect",
             "anyone who collects", "people into", "others into", "anyone else into", "do not know anyone",
             "do not know anybody", "meet people who", "find people who", "connect with other", "connect with people",
             "talk to other", "chat with other", "share my collection with", "collectors", "collector",
             "groups for", "group for", "clubs for", "club for", "online groups", "facebook group*", "discord*",
             "subreddit*", "reddit"],
     "also": [["collect*", "vinyl", "records", "lps", "stamps", "coins", "comics", "comic books", "trading cards",
               "cards", "action figures", "figures", "toys", "memorabilia", "numismati*", "philatel*"],
              ["find", "meet", "where", "connect", "talk", "chat", "join", "share", "anyone", "people", "other",
               "others", "fellow", "club", "clubs", "group", "groups", "forum*"]],
     "not": ["sell", "selling", "worth", "value", "valuable", "appraise*", "appraisal", "insur*", "garbage",
             "trash", "recycl*", "debt", "debt collector*", "bill collector*", "rain", "rainwater", "dust", "store",
             "storing", "storage", "donation*", "fundrais*", "money", "data", "eggs", "seeds", "taxes", "rent",
             "toddler*", "baby", "babies", "playgroup*", "play group*", "daycare", "preschool*", "donat*", "give away",
             "library", "litter"],
     "answers": [_collectors],
     "ask": ""},
    {"id": "hobbies.collection.record_order",
     "any": ["alphabetical*", "alphabetic", "alphabetize*", "alphabetise*", "a to z", "by genre", "by artist",
             "by color", "by colour", "by year", "by decade", "by release", "chronological*", "by label",
             "genre or", "artist or", "how should i sort", "how should i organize", "how should i organise",
             "how do i sort", "how do i organize", "how do i organise", "best way to sort", "best way to organize",
             "best way to organise", "find the one i want", "find the record", "find a record", "find records"],
     "also": [["records", "vinyl", "vinyls", "lps", "albums", "record collection", "cds", "cd collection"]],
     "not": ["photos", "pictures", "files", "music library", "spotify", "playlist*", "digitize*", "digitise*",
             "rip", "ripping", "sell", "selling", "worth", "value", "medical records", "records request",
             "tax records", "paperwork", "documents", "ancestor*", "genealogy", "birth", "census", "marriage",
             "court", "public records", "criminal", "school records", "dental", "vet", "bank", "financial",
             "sales records", "business records", "employee*", "receipts"],
     "answers": ["Most collectors combine them: group the records by genre, then run A to Z by artist inside each "
                 "section, with an artist's albums in the order they came out. Tabbed dividers for each genre and "
                 "your biggest artists make it quick to pull one out, and a free Discogs catalog shows what you own."],
     "ask": ""},

    {"id": "hobbies.collection.dust",
     "any": ["dust", "dusty", "dusting", "dust free", "keep dust off", "keep the dust off", "gather dust",
             "gathering dust", "collect dust", "collecting dust"],
     "also": [_ITEMS],
     "not": ["allerg*", "asthma", "mites", "vacuum cleaner*", "air purifier*", "furnace", "hvac", "vents",
             "computer", "pc", "laptop", "fan", "tv", "ceiling fan*", "blinds", "books", "bookshelf", "bookshelves",
             "dust collection", "dust collector*", "woodshop", "shop vac", "sawdust", "table saw", "sander"],
     "answers": ["The easiest fix is a glass-door cabinet, like the IKEA Detolf or Fabrikor, or clear acrylic cases for "
                 "your favorite pieces. For open shelves, dust weekly with a soft makeup or paint brush and a "
                 "microfiber cloth, use a camera blower or canned air for tiny details, and keep displays away from "
                 "doors, windows and the kitchen, where most dust and grease come from."],
     "ask": ""},
    {"id": "hobbies.collection.in_box",
     "any": ["in the box", "in their box", "in their boxes", "in the boxes", "original box", "original boxes",
             "original packaging", "in the packaging", "in package", "in the package", "unopened", "sealed",
             "mint in box", "out of the box", "out of box", "take them out", "open them", "opening them",
             "unbox*", "loose or boxed", "boxed or loose", "loose figures", "loose toys", "loose cards"],
     "also": [["figures", "action figures", "toys", "funko*", "pops", "dolls", "lego*", "collectibles", "model*",
               "hot wheels", "diecast", "die cast", "cards", "card packs", "comics", "statues"],
              ["should i", "keep", "worth", "value", "better", "or", "open", "display"]],
     "not": ["gift*", "return*", "refund*", "moving", "storage unit", "ship*", "mail*", "sell my house", "recycl*"],
     "answers": ["If value matters, keep them sealed: figures and toys still mint in their original box are usually "
                 "worth several times more than loose ones, and opening a box is permanent. If you collect for fun, "
                 "open and display them, since that's the point. Many collectors split it, keeping rare pieces "
                 "boxed and opening the rest, or buying a second copy to play with."],
     "ask": ""},
    {"id": "hobbies.collection.display_lego_cards",
     "any": ["display my lego", "display lego", "displaying lego", "display my legos", "display legos", "lego display*",
             "show off my lego", "show off my legos", "display my cards", "display cards", "displaying cards",
             "display my baseball cards", "display my trading cards", "display my pokemon cards", "card display*",
             "display my card collection", "display my sports cards", "show off my cards"],
     "not": ["sell*", "worth", "value", "store", "storing", "storage", "binder only", "box them"],
     "answers": ["For Lego, floating wall shelves or a glass cabinet like the IKEA Detolf keep sets visible and "
                 "dust-free, and clear acrylic cases protect your favorite builds. For cards, put the best ones in "
                 "top loaders or magnetic one-touch holders on small stands or wall frames, and keep the rest in a "
                 "binder with 9-pocket pages. Keep either display out of direct sun so colors don't fade."],
     "ask": ""},
]
