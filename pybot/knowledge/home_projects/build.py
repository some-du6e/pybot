"""Building and assembling for pybot/modules/home_projects.py: flat-pack furniture, bookshelves, raised
garden beds, decks and deck staining. home.garden.raised_beds and home.project.deck keep the steps and
permits for beds and decks; these rows add the other aspects. Prices are rough US figures."""

PIECE = (r"(furniture|dresser|dressers|wardrobe|wardrobes|bookcase|bookcases|bookshelf|bookshelves|desk|desks|bed frame"
         r"|bed|crib|cabinet|cabinets|table|tables|chairs?|shelving unit|chest of drawers|nightstand|nightstands|tv stand"
         r"|kitchen|sofa|couch|bunk beds?|loft bed)")
NOT_DECK = [r"cards?", r"tarot", r"pokemon", r"magic", r"cruise", r"ship", r"boat", r"skateboards?", r"slides?",
            r"presentation", r"powerpoint", r"pitch", r"hand", r"tape deck"]

PROJECTS = [
    {"id": "flatpack",
     "names": [r"(assemble|assembling|assembled|put together|putting together|build|building|set up|setting up|put up"
               r"|putting up) ~(ikea|flat pack|flatpack|self assembly|ready to assemble)",
               r"(ikea|flat pack|flatpack|ready to assemble|self assembly) (\w+ ){0,2}" + PIECE,
               r"(assemble|assembling|assembled|put together|putting together) ~" + PIECE,
               PIECE + r" assembly", r"flat pack", r"flatpack", r"ikea (instructions|furniture)"],
     "not": [r"computer", r"pc", r"lego", r"model kits?", r"gundam", r"robot", r"engine", r"bikes?", r"bicycles?",
             r"school assembly", r"assembly line", r"packing", r"suitcase", r"backpack"],
     "words": "furniture pieces piece parts screws instructions dresser wardrobe bookcase desk ikea",
     "how": "Unpack everything onto a rug or the flattened box, check the parts against the list, and sort the "
            "screws and dowels into small bowls. Read the steps once before you start, keep the finished sides of "
            "the panels facing the right way, and only hand-tighten cam locks and screws until the frame is square, "
            "then tighten fully. Fix tall pieces like dressers and bookcases to the wall with the anti-tip kit.",
     "tools": "Most flat-pack furniture comes with an Allen key, but a Phillips screwdriver, a cordless drill or driver "
              "on a low clutch setting, a rubber mallet for dowels, a tape measure and a level make it much faster. "
              "A muffin tin or small bowls keep the screws sorted, and a dab of wood glue on the dowels makes it "
              "sturdier.",
     "time": "A small piece like a nightstand or bookshelf takes 30 minutes to an hour, a dresser or desk one to three "
             "hours, and a big wardrobe or bed four hours or more, ideally with two people. Allow longer the first "
             "time, plus a few minutes to fit the wall anchor.",
     "mistakes": "Starting without checking the parts, mixing up similar screws or panels, putting a panel in back to "
                 "front, over-tightening with a drill so the particleboard strips, and skipping the anti-tip strap. "
                 "Hand-tighten everything until the piece is square, then tighten fully.",
     "diy": "Most people manage flat-pack furniture on their own with patience, and a second pair of hands for big "
            "pieces. Hire an assembler, often $40 to $100 an hour through a handyman or an app like TaskRabbit, for "
            "big wardrobes, beds, full kitchens or anything that hangs on the wall."},

    {"id": "build_bookshelf",
     "names": [r"(build|building|make|making|built|construct|constructing|diy) ~(bookshelf|bookshelves|bookcase"
               r"|bookcases|book case|shelving unit|built in shelves|built ins|built in bookshelves|built in bookcase"
               r"|wall of shelves)"],
     "not": [r"ikea", r"flat pack", r"flatpack", r"assembl\w*"],
     "words": "bookshelf bookcase shelves shelf wood boards plywood",
     "which": "For a first bookshelf, use 3/4 inch (19 mm) plywood, birch or maple, which is smooth and paints or "
              "stains well, or common pine boards; both are cheap and easy to cut. Avoid MDF and particleboard for "
              "long shelves, since they sag under books, and keep spans under about 80 cm (32 inches) or add a center "
              "support. Oak and walnut look lovely but cost more and are harder to work.",
     "how": "Cut two sides, a top, a bottom and the shelves from 3/4 inch plywood or pine, then join them with pocket "
            "screws, dadoes, or glue and screws, and nail a 1/4 inch plywood back on to keep it square. Sand to "
            "220-grit, finish with paint or stain and polyurethane, and anchor it to a wall stud so it can't tip.",
     "tools": "A circular saw or miter saw (or have the store cut the boards), a drill and driver, a pocket-hole jig "
              "such as a Kreg, wood glue, clamps, a square, a tape measure, 120 and 220-grit sandpaper, and paint or "
              "stain with a clear finish."},

    {"id": "raised_bed",
     "names": [r"raised (garden |vegetable |veggie |planter |flower )?beds?", r"(build|building|make|making|built) "
               r"~(garden bed|garden beds|planter box|planter boxes|garden box|garden boxes|veggie bed|vegetable bed)"],
     "words": "bed beds garden soil wood boards lumber cedar vegetables",
     "how": "",  # home.garden.raised_beds
     "cost": "A DIY 4 by 8 foot bed costs about $60 to $250 for the lumber and screws, cheapest in untreated pine and "
             "dearest in cedar, plus $50 to $200 for soil, since it holds about a cubic yard at 30 cm (12 inches) "
             "deep. Metal kits run about $70 to $250 and last the longest.",
     "which": "Cedar and redwood are the best woods: naturally rot-resistant, safe for food, and good for 10 to 20 "
              "years. Untreated pine is cheapest but rots in three to five years. Modern pressure-treated lumber is "
              "considered safe for vegetables, unlike old arsenic-treated wood, and galvanized steel lasts longest. "
              "Skip railway sleepers, which can hold creosote.",
     "time": "A simple 4 by 8 foot wooden bed takes one to three hours to build, and a metal kit about an hour. "
             "Filling it with soil is often the longer job, so get the soil delivered close to the bed.",
     "tools": "A saw (or have the lumber yard cut the boards), a drill with exterior screws, a tape measure, a square, "
              "a level, a shovel and rake, and cardboard to lay on the grass inside the frame before you add the "
              "soil."},

    {"id": "deck_stain",
     "names": [r"(stain|staining|stained|restain|restaining|seal|sealing|sealed|reseal|resealing|refinish|refinishing"
               r"|treat|treating|oil|oiling|paint|painting|power wash|power washing|pressure wash|pressure washing"
               r"|restore|restoring|sand|sanding) ~(deck|decks|decking|porch floor)", r"deck (stain|sealer|sealant)\w*",
               r"(deck|decks|decking) (\w+ ){0,3}(stained|staining|sealed|sealing|resealed|resealing|restained|restaining"
               r"|refinished|refinishing|treated|oiled|painted)"],
     "not": NOT_DECK,
     "words": "deck decks decking boards wood stain sealer",
     "how": "Clean the deck with a deck cleaner or oxygen bleach and a stiff brush, or a pressure washer on a low "
            "setting, rinse, and let it dry for a day or two. Sand any rough spots, then apply a penetrating stain "
            "with a pad or brush a few boards at a time along their full length, and back-brush it in. Pick two dry "
            "days between about 10 and 32 C (50 and 90 F).",
     "often": "Most wood decks need resealing every two to three years: clear sealers sooner, every year or two, and "
              "solid stains lasting up to about five. Sprinkle some water on the boards: if it soaks in instead of "
              "beading, it's time.",
     "which": "A penetrating semi-transparent oil-based stain is the most popular choice: it shows the grain, soaks "
              "in rather than peeling, and is easy to recoat. Clear sealers look natural but need redoing every year "
              "or two, and solid stains hide worn boards and last longest but can peel. Use a stain made for decks, "
              "not a film-forming varnish.",
     "time": "Most decks take a weekend: half a day to clean, a day or two to dry, then a few hours to stain an "
             "average 12 by 16 foot deck, plus railings, which take as long as the floor."},

    {"id": "deck",
     "names": [r"(build|building|built|add|adding|put in|putting in|install|installing|replace|replacing) ~(deck|decks"
               r"|decking)", r"deck (build|building|project|installation)", r"new deck"],
     "not": NOT_DECK,
     "words": "deck decks decking backyard boards wood composite",
     "how": "",  # home.project.deck
     "which": "The main choices are pressure-treated pine, the cheapest, which needs sealing every two to three years, "
              "cedar or redwood, prettier and naturally rot-resistant at a middle price, composite such as Trex, "
              "which costs more up front but needs no staining and lasts 25 years or more, and tropical hardwoods "
              "like ipe, very tough but expensive. Most people pick pressure-treated or composite.",
     "cost": "Most decks cost about $15 to $35 a square foot installed in pressure-treated wood and $30 to $60 in "
             "composite, so a 12 by 16 foot deck usually runs $4,000 to $10,000 depending on materials, height and "
             "railings. Building it yourself can roughly halve that, and the permit adds a few hundred dollars.",
     "time": "A contractor builds a simple ground-level deck in about two to five days once the permit is approved. "
             "Doing it yourself usually takes several weekends: footings, framing, decking, then stairs and "
             "railings.",
     "diy": "A low, ground-level deck is a reasonable DIY project if you're handy and can dig footings. Hire a pro for "
            "raised decks, decks attached to the house, where the ledger board must be bolted and flashed properly "
            "to avoid rot, or if your area requires engineered plans."},

    {"id": "diy_projects",
     "names": [r"diy (projects|jobs|ideas|upgrades)", r"do it yourself (projects|jobs)",
               r"(home|house) (improvement )?projects", r"projects (around|for) the (house|home)",
               r"(easy|simple|quick|small|weekend|beginner|fun|cheap|first) (diy |home |house )?(improvement )?project",
               r"projects? to (improve|update|upgrade|spruce up|fix up) (my|our|the) (home|house|place)"],
     "words": "diy project projects home house beginners beginner easy simple",
     "ideas": "Good first DIY projects are painting a room or an accent wall, swapping cabinet hardware and light "
              "fixtures, hanging shelves and art, recaulking the tub, a peel-and-stick backsplash, replacing a faucet, "
              "and building a raised garden bed. Each takes a day or a weekend with basic tools, and the skills carry "
              "over to bigger jobs."},
]
