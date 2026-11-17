"""Organizing one space at a time: closets, kitchen cabinets, garages, toys, pantries, under the sink,
paperwork, junk drawers, entryways and small-room storage, plus letting go of sentimental things.
General decluttering is the fallback topic home.declutter; digital files are home.digital_files."""

import re

from .words import ORGANIZE

_SPACES = ("garage", "closet", "basement", "attic", "pantry", "kitchen", "bedroom", "living room", "office", "wardrobe",
           "shed", "playroom", "bathroom", "house", "home", "apartment", "room")
_SPACE_RX = re.compile(r"(?:^| )(?:my|our|the) (" + "|".join(_SPACES) + r")(?= |$)")


def _done(turn, ctx):
    """A finished project: cheer it with the user's own space, then one tip that keeps it that way."""
    m = _SPACE_RX.search(turn.text)
    place = ("the " + m.group(1)) if m else "it"
    return ("Well done, that's a big job finished, and it's so satisfying to walk into an organized space. "
            "A 10-minute tidy each week and a rule that anything new gets a home right away will keep %s that way. "
            "What made the biggest difference?" % place)

ENTRIES = [
    {"id": "home.organize.closet",
     "any": ["closet", "closets", "wardrobe", "wardrobes", "walk in closet"],
     "also": [ORGANIZE + ["storage", "where do i start", "where to start", "disaster"]],
     "not": ["pantry", "linen closet", "coat closet", "capsule", "outfit*", "what to wear", "style", "smell*",
             "musty", "damp", "mold", "mould", "moth*", "seasonal", "out of season", "winter clothes",
             "summer clothes", "build a", "basics", "essentials", "door", "doors", "paint*", "install*"],
     "answers": ["Empty it completely, then sort everything into keep, donate and toss piles; anything you haven't worn "
                 "in a year can usually go. Hang clothes by type and then by color, fold heavy knits on shelves, and "
                 "switch to matching slim velvet hangers to save space. Add shelf dividers, a hanging organizer for "
                 "shoes or bags, and labeled bins up top for off-season things."]},
    {"id": "home.organize.kitchen",
     "any": ["kitchen cabinet*", "kitchen cupboard*", "cabinets", "cupboards", "pots and pans", "tupperware",
             "food containers", "food storage containers", "lids", "kitchen drawers", "kitchen", "mugs",
             "baking sheets", "cutting boards"],
     "also": [ORGANIZE],
     "not": ["pantry", "pantries", "bathroom", "under the sink", "under my sink", "under the kitchen sink",
             "under my kitchen sink", "remodel*", "renovat*", "design", "layout", "island", "paint*", "spice*",
             "leftovers", "food safety", "freezer", "fridge", "refrigerator", "clean*", "gadget*", "appliance*",
             "medicine", "filing cabinet*", "garage", "toy*", "closet", "wardrobe", "office", "desk", "papers",
             "paperwork"],
     "answers": ["Group things by use and keep them where you use them: pots and pans by the stove, mugs and glasses "
                 "near the sink or coffee maker, and everyday dishes at the easiest height. Add shelf risers and "
                 "stackable bins to use the vertical space, a rack that files pans and lids upright, a lazy Susan in "
                 "corner cabinets, and tension rods to stand baking sheets and cutting boards on their edges."]},
    {"id": "home.organize.garage",
     "any": ["garage", "garages", "shed", "tool shed", "garden shed"],
     "also": [ORGANIZE + ["too much stuff", "full of", "junk", "shelving", "shelves", "pegboard", "hooks",
                          "storage", "store", "where do i start", "where to start", "disaster"]],
     "not": ["garage door*", "garage sale*", "yard sale*", "garage band", "parking garage", "car park",
             "convert*", "conversion", "insulat*", "heat*", "gym", "workshop", "dog", "cat", "shedding",
             "shed pounds", "shed weight", "shed light", "shed tears", "smell*", "damp", "mold", "mould"],
     "answers": ["Pick a dry weekend, pull everything out onto the driveway and sort it into keep, donate, sell and "
                 "trash. Zone what's left by use (tools, garden, sports, car, holiday) and get it off the floor with "
                 "sturdy wall shelving, a pegboard for tools and hooks for bikes, ladders and hoses. Clear, labeled "
                 "bins make things easy to find, and keep the floor clear for the car if you can."]},
    {"id": "home.organize.toys",
     "any": ["toy", "toys", "lego", "legos", "stuffed animals", "playroom", "play room"],
     "also": [ORGANIZE + ["put away", "too many", "everywhere", "clean up", "pick up", "tidy up", "taking over",
                          "bins", "baskets", "storage", "store"]],
     "not": ["dog toy*", "cat toy*", "pet", "pets", "dog", "cat", "puppy", "kitten", "buy", "best toys", "gift*",
             "christmas", "birthday", "educational", "age", "year old", "years old", "safe toys", "toy safety",
             "fidget", "sex", "adult", "collect*", "donate"],
     "answers": ["Keep fewer toys out at once: store about half out of sight and rotate them every few weeks, which also "
                 "makes old toys feel new. Use low open shelves with clear bins or baskets labeled with a picture, one "
                 "category per bin (blocks, cars, dolls, art supplies), so kids can put things away themselves, and "
                 "make a five-minute pickup part of the bedtime routine."]},
    {"id": "home.organize.pantry",
     "any": ["pantry", "pantries", "food cupboard*", "larder"],
     "also": [ORGANIZE + ["small", "shelves", "shelf", "storage", "where do i start"]],
     "not": ["stock*", "staples", "what to keep", "what should i keep", "essentials", "list", "moth*", "bugs",
             "weevil*", "pest*", "recipe*", "meal*"],
     "answers": ["Take everything out, toss anything expired and group what's left by type: baking, breakfast, snacks, "
                 "cans, pasta and grains. Decant staples like flour, rice and cereal into clear airtight containers "
                 "with labels, add a tiered riser for cans and spices, and use door racks and stackable bins to make "
                 "the most of a small space. Keep everyday things at eye level and move older food to the front."]},
    {"id": "home.organize.sentimental",
     "any": ["attached to", "get attached", "sentimental", "hard to let go", "hard to get rid", "hard to throw",
             "let go of", "letting go of", "keep everything", "throwing things away", "throw things away",
             "throw stuff away", "throwing stuff away", "feel guilty", "guilt", "hoard*", "parting with",
             "part with", "keepsakes", "memorabilia", "inherited"],
     "also": [["declutter*", "clutter*", "get rid", "stuff", "things", "belongings", "items", "possessions",
               "keepsakes", "memorabilia", "throw", "throwing", "toss", "donate", "furniture", "clothes", "boxes"]],
     "not": ["relationship", "ex", "boyfriend", "girlfriend", "partner", "grudge", "anger", "friend", "friends",
             "pet", "dog", "cat", "feelings", "job", "work", "money", "debt", "will", "estate", "taxes"],
     "answers": ["Start with the easy, non-sentimental things, like expired food, duplicates and old paperwork, to "
                 "build momentum, and leave keepsakes for last. Ask whether you use it or love it, not whether it "
                 "might be useful someday. Keep the best few sentimental pieces in one memory box and photograph the "
                 "rest, and put maybes in a dated box: if you haven't opened it in six months, donate it unopened."]},
    {"id": "home.organize.small_room_storage",
     "any": ["more storage", "storage space", "storage solutions", "add storage", "extra storage", "store more",
             "more space", "maximize space", "maximise space", "make the most of the space", "save space",
             "space saving", "lack of storage", "no storage", "not enough storage", "little storage",
             "limited storage", "no closet", "tiny closet", "small closet"],
     "also": [["small bedroom", "bedroom", "small room", "small apartment", "apartment", "studio", "tiny", "small",
               "room", "flat", "dorm", "bathroom", "small bathroom", "kitchen", "small kitchen", "closet"]],
     "not": ["phone", "laptop", "iphone", "storage on", "icloud", "cloud", "computer", "hard drive", "disk", "backpack",
             "car", "trunk", "suitcase", "luggage", "carry on", "fridge", "freezer", "photos", "pictures"],
     "answers": ["Go vertical and use the dead space: a bed with drawers or risers plus under-bed bins, tall bookshelves "
                 "or floating shelves up to the ceiling, over-the-door hooks and organizers, and a bench or ottoman "
                 "with storage inside. In the closet, add a second hanging rod and shelf dividers, and use wall hooks "
                 "for bags and jackets."]},
    {"id": "home.organize.under_sink",
     "any": ["under the sink", "under my sink", "under the bathroom sink", "under my bathroom sink",
             "under the kitchen sink", "under my kitchen sink", "under sink", "vanity", "bathroom cabinet*",
             "bathroom vanity", "bathroom drawers", "bathroom counter*", "toiletries"],
     "also": [ORGANIZE + ["storage", "store"]],
     "not": ["leak*", "drip*", "wet", "water", "smell*", "mold", "mould", "trip", "travel", "packing", "pack"],
     "answers": ["Take everything out, toss old products and wipe it down. Then use the height: a two-tier sliding "
                 "organizer or stackable clear bins on the cabinet floor, a tension rod across the top to hang spray "
                 "bottles by their triggers, and adhesive hooks or a small caddy on the inside of the door. A "
                 "U-shaped under-sink shelf fits around the pipes, and lock up cleaners if you have small children."]},
    {"id": "home.organize.paperwork",
     "any": ["paperwork", "paper clutter", "papers", "mail", "documents", "receipts", "important documents",
             "filing system", "bills piling up", "piles of paper"],
     "also": [ORGANIZE + ["pile*", "piling", "keep", "manage", "file", "files", "filing", "sort", "sorting",
                          "under control", "everywhere", "drowning", "on top of"]],
     "not": ["email", "e mail", "emails", "inbox", "digital", "computer", "files on", "gmail", "outlook", "phone",
             "app", "apps", "mail order", "post office", "mailing list", "send", "ship", "shipping", "package",
             "school", "essay", "research", "paper towel*", "toilet paper", "wrapping paper", "work", "job",
             "scan*", "shred*", "how long should i keep", "how long to keep"],
     "answers": ["Give paper one landing spot, like a tray or wall file by the door where all mail goes, and sort it "
                 "daily over the recycling bin so junk never gets set down. Keep three folders for action, to file "
                 "and to shred, and empty the action folder in a 10-minute session once a week. Switch bills and "
                 "statements to paperless, and keep passports, deeds and tax records in a labeled fireproof box."]},
    {"id": "home.organize.keep_papers",
     "any": ["how long should i keep", "how long to keep", "how long do i need to keep", "how long do i keep",
             "what papers should i keep", "which documents should i keep", "what documents should i keep",
             "what paperwork should i keep", "papers to keep", "documents to keep", "safe to shred",
             "okay to shred", "ok to shred", "what can i shred", "what should i shred", "throw away old"],
     "also": [["papers", "paperwork", "documents", "records", "tax*", "receipts", "bank statements", "statements",
               "bills", "pay stubs", "shred"]],
     "answers": ["Keep tax returns and their supporting records for at least 3 years (7 to be safe), pay stubs until "
                 "you match them to your annual tax form, and monthly bank and utility statements for about a year. "
                 "Keep birth certificates, passports, Social Security cards, property deeds, wills and car titles "
                 "forever in a fireproof box, and shred anything with account numbers before throwing it out."]},
    {"id": "home.organize.junk_drawer",
     "any": ["junk drawer*", "messy drawer*", "drawer organizer*", "drawer dividers", "kitchen drawer*", "drawer",
             "drawers"],
     "also": [ORGANIZE + ["divider*", "dump"]],
     "not": ["stick*", "stuck", "jam*", "slide*", "dresser", "underwear", "socks", "clothes", "fold*", "bathroom",
             "desk"],
     "answers": ["Dump it all out, toss dead batteries, dried-up pens and mystery keys, and move anything that belongs "
                 "somewhere else. Then add a drawer organizer or small boxes, even old phone or jewelry boxes, sized "
                 "for what you keep: pens, tape and scissors, batteries, chargers, a small screwdriver. Keep only what "
                 "you actually reach for, and give it a two-minute clear-out every month."]},
    {"id": "home.organize.entryway",
     "any": ["entryway", "entry way", "entrance", "hallway", "front door", "mudroom", "mud room", "foyer",
             "shoes by the door", "shoe pile", "pile of shoes"],
     "also": [ORGANIZE + ["shoes", "coats", "keys", "bags", "backpacks", "drop zone", "hooks"]],
     "not": ["paint*", "decorat*", "lock*", "security", "camera*", "doorbell", "wreath", "porch"],
     "answers": ["Give everything that comes through the door its own spot: wall hooks for coats and bags, a bench "
                 "with cubbies or a shoe rack underneath, a bowl or tray for keys and a small basket per person for "
                 "hats and gloves. A wall-mounted mail sorter stops paper piling up, and a washable mat catches dirt "
                 "before it spreads."]},
    {"id": "home.organize.linen_closet",
     "any": ["linen closet*", "linen cupboard*", "towels and sheets", "sheets and towels", "bedding storage",
             "store sheets", "store towels", "fold fitted sheet*", "fold a fitted sheet"],
     "answers": ["Keep two sets of sheets and about two towels per person and donate the rest. Fold each sheet set and "
                 "tuck it inside one of its own pillowcases so the whole set stays together, sort shelves by room or "
                 "by type, and put labeled baskets on top for spare toiletries and the things you rarely use."]},
    {"id": "home.organize.finished",
     "any": ["finally finished", "just finished", "finished organizing", "finished organising", "finished decluttering",
             "done organizing", "done decluttering", "finally organized", "finally organised", "finally cleaned out",
             "finally decluttered", "just organized", "just organised", "just decluttered", "just cleaned out",
             "finished cleaning out", "finally sorted out", "finished sorting out"],
     "also": [["garage", "closet", "basement", "attic", "pantry", "kitchen", "bedroom", "living room", "office",
               "wardrobe", "shed", "playroom", "bathroom", "house", "home", "apartment", "room", "drawers", "cabinets"],
              ["organiz*", "organis*", "declutter*", "cleaned out", "cleaning out", "sorted out", "sorting out",
               "tidied", "tidying", "cleared out", "clearing out"]],
     "not": ["how do i", "how can i", "how should i", "what should i", "tips", "help me", "?"],
     "answers": [_done]},

    {"id": "home.organize.combine_households",
     "any": ["combine our stuff", "combining our stuff", "combine our things", "combining our things", "merge our stuff",
             "merging our stuff", "combine households", "combining households", "merge households", "merging households",
             "two of everything", "combine our furniture", "combining our furniture", "combine our homes",
             "combining our homes", "his stuff and my stuff", "her stuff and my stuff", "my stuff and his",
             "my stuff and her", "both of our stuff", "all of our stuff together"],
     "not": ["finances", "bank account*", "money", "budget", "taxes", "wedding"],
     "answers": ["Walk through both places together and list the big pieces, then keep the better of each duplicate, like "
                 "the comfier sofa or the sharper knives, and sell or donate the rest. Give each of you a few "
                 "non-negotiable items and a space that's yours, and plan the new place room by room before moving "
                 "day so boxes go straight where they belong."]},
    {"id": "home.organize.bookshelf",
     "any": ["bookshelf", "bookshelves", "bookcase", "bookcases", "book shelf", "book shelves", "my books"],
     "also": [ORGANIZE + ["style", "styling", "display", "decorate", "decorating", "look nice", "look good"]],
     "not": ["read", "reading", "recommend*", "kindle", "e reader", "library card", "school", "textbook*",
             "accounting", "bookkeeping", "books for", "good books", "best books", "build", "assemble", "ikea"],
     "answers": ["Pick a system you'll keep up: by genre or subject to find things fast, by color for a striking look, or "
                 "by height for neat rows. Stand most books upright, stack a few on their sides to break up the line, "
                 "and leave about a third of each shelf for a plant, a framed photo or a small object. Donate books you "
                 "won't reread, and keep the ones you reach for most at eye level."]},
]
