"""Painting jobs for pybot/modules/home_projects.py: cabinets, furniture, ceilings, trim, doors, brick,
painting over wallpaper, and walls and rooms. Narrow rows come first: a message naming two jobs
goes to the one named earlier, and on a tie to the one listed first ("paint my kitchen cabinets" is
cabinets, not the kitchen walls). Prices are rough US figures."""

PAINT = r"(re)?paint(s|ed|ing)?"
ART = [r"canvas\w*", r"easel", r"watercolou?rs?", r"acrylics", r"oil paints?", r"portraits?", r"landscapes?", r"art class",
       r"artists?", r"murals?", r"paint by numbers?", r"cars?", r"nails?", r"face paint", r"miniatures?", r"models?",
       r"(a|an|this|that) paintings?", r"paintings", r"still life", r"paint night", r"sip and paint", r"painting class\w*",
       r"pictures?"]
WORDS = "paint painting primer coat coats "
FOR = r"paint (should|would|do|can|to) (i|we|you) (use|buy|get|choose|pick) (on|for|in) ~"  # "What paint should I use on..."
FURNITURE = (r"(furniture|dresser|dressers|nightstand|nightstands|night stand|side table|coffee table|end table|dining table"
             r"|kitchen table|table|tables|chair|chairs|desk|bookcase|bookshelf|sideboard|buffet|chest of drawers|bed frame"
             r"|headboard|armoire|wardrobe|hutch)")

PROJECTS = [
    {"id": "paint_cabinets",
     "names": [PAINT + r" ~(kitchen |bathroom )?(cabinets|cabinet doors|cupboards|cupboard doors|kitchen units|vanity"
               r"|vanities)", FOR + r"(cabinets|cupboards|vanity|vanities)", r"(cabinets|cupboards|vanity) (\w+ ){0,2}(re)?paint(ed|ing)?", r"cabinet paint\w*"],
     "not": ART,
     "words": WORDS + "cabinet cabinets cupboards doors kitchen",
     "how": "",  # home.project.paint_cabinets
     "which": "Use a hard-curing cabinet enamel rather than wall paint: a waterborne alkyd or urethane enamel such as "
              "Benjamin Moore Advance or Sherwin-Williams Emerald Urethane, in satin or semi-gloss so it wipes clean. "
              "Under it, use a bonding primer, or a shellac or oil-based one like Zinsser BIN or Cover Stain over "
              "raw wood, stains or a glossy old finish.",
     "tools": "You'll need a screwdriver to take off doors and hardware, painter's tape and labels, a degreaser or TSP "
              "substitute, 220-grit sanding sponges, a tack cloth, bonding primer, cabinet enamel, a good 2 inch angled "
              "brush, a 4 to 6 inch foam or microfiber mini roller for the flat panels, and somewhere to lay the doors "
              "flat while they dry. A paint sprayer gives the smoothest finish.",
     "time": "Plan on four to seven days for an average kitchen: a day to take everything apart, degrease and sand, a "
             "day to prime, and two or three days for two coats on each side of the doors with drying time between. "
             "Enamel feels dry in hours but takes two to four weeks to cure fully, so handle the doors gently at "
             "first.",
     "cost": "Doing it yourself usually costs $200 to $600 for an average kitchen in primer, enamel, sandpaper and "
             "rollers. A professional painter typically charges $2,000 to $7,000, roughly $75 to $200 a door, which "
             "is still far less than new cabinets.",
     "mistakes": "The big ones are skipping the degreasing, since grease makes paint peel, not sanding or priming a "
                 "glossy finish, using wall paint instead of cabinet enamel, and laying it on thick, which leaves drips "
                 "and brush marks. Don't rehang the doors until the paint has hardened for a few days, and number each "
                 "door and its hinge spot so everything goes back where it came from.",
     "diy": "It's a doable DIY job if you're patient: the result comes down to the prep and to painting the doors "
            "flat, off their hinges. Hire a pro if you want a sprayed, factory-smooth finish, have a big kitchen or "
            "can't give up your kitchen for a week; it usually costs a few thousand dollars."},

    {"id": "paint_furniture",
     "names": [PAINT + " ~" + FURNITURE, FURNITURE + r" (\w+ ){0,4}" + PAINT, FOR + FURNITURE, r"(chalk|milk|furniture) paint\w*",
               r"painted furniture"],
     "not": ART,
     "words": WORDS + "furniture wood wooden piece drawers",
     "how": "Take off the hardware, clean the piece with a degreaser and scuff-sand it with 120 to 220-grit until the "
            "shine is gone, then wipe off the dust. Prime with a bonding primer, or a shellac-based one on old wood "
            "that might bleed through, then apply two thin coats of enamel or furniture paint with a brush and a "
            "small foam roller, sanding lightly between coats. Seal tables and dressers with water-based polycrylic.",
     "prep": "Usually a light scuff-sand, yes: 120 to 220-grit just to dull the shine so primer can grip, not down to "
             "bare wood. Clean off grease first and wipe away the dust after. You can skip sanding with chalk paint, or "
             "with a liquid deglosser, but glossy or laminate pieces still need a bonding primer or the paint will "
             "peel.",
     "which": "Chalk paint, like Annie Sloan or Rust-Oleum Chalked, is easiest because it sticks with little sanding, "
              "but it needs a wax or polycrylic topcoat. For a hard, wipeable finish, use a water-based enamel or a "
              "cabinet-and-trim paint such as Benjamin Moore Advance over a bonding primer, in satin or semi-gloss. "
              "Spray paint suits chairs and pieces with spindles.",
     "tools": "You'll need a screwdriver for the hardware, a degreaser, 120 and 220-grit sandpaper or sanding blocks, a "
              "tack cloth, bonding primer, the paint, a good synthetic angled brush, a small foam roller for flat tops "
              "and drawer fronts, a drop cloth, and a clear water-based topcoat for surfaces that get handled.",
     "time": "A dresser or table usually takes a weekend: an hour or two to clean and sand, a few hours for the primer "
             "to dry, two coats a few hours apart, then the topcoat. Give it a few days to a week to cure before heavy "
             "use or setting things on top, because fresh paint stays soft.",
     "mistakes": "Skipping the cleaning and scuff-sanding, painting laminate without a bonding primer so it peels, "
                 "thick coats that drip and show brush marks, and loading it up with things before the paint cures. On "
                 "old wood, prime with shellac first, or tannins can bleed pink or yellow through a light color."},

    {"id": "refinish_furniture",
     "names": [r"(refinish|refinishing|refinished|restore|restoring|strip|stripping|restain|restaining|re stain|stain"
               r"|staining|sand|sanding|redo|redoing) ~" + FURNITURE],
     "not": ART + [r"floors?", r"deck", r"paint\w*"],
     "words": WORDS + "furniture wood wooden piece drawers finish stain varnish",
     "how": "",  # home.furniture.refinish
     "tools": "A screwdriver for the hardware, a chemical stripper with a plastic scraper or a random-orbit sander with "
              "80, 120 and 220-grit discs, steel wool for curved parts, a tack cloth, gloves and a mask. Then stain if "
              "you want a new color, rags or a natural-bristle brush, and a finish such as wipe-on polyurethane, "
              "Danish oil or paste wax.",
     "time": "A dresser usually takes a weekend or two: a day to strip or sand, a few hours to stain, then several "
             "thin coats of finish with drying time between, about a day per coat for oil-based polyurethane. Veneer "
             "and carved pieces take longer because you sand them by hand.",
     "which": "For a natural wood look, use an oil-based or gel stain, then polyurethane: wipe-on poly is easiest and "
              "hides brush marks, and water-based poly stays clear on light woods. Danish or tung oil gives a soft, "
              "low-sheen finish, and paste wax suits antiques you don't want looking plastic."},

    {"id": "paint_ceiling",
     "names": [PAINT + r" ~ceilings?", r"ceiling paint"],
     "not": ART + [r"popcorn"],
     "words": WORDS + "ceiling ceilings",
     "how": "Paint the ceiling before the walls. Cut in a 5 to 8 cm (2 to 3 inch) band along the edges with an angled "
            "brush, then roll flat ceiling paint with an extension pole in straight rows across the shorter side of "
            "the room, always rolling back into the wet edge. Don't overload the roller, wear glasses for spatter, "
            "and do two thin coats rather than one heavy one.",
     "which": "Use a flat or matte ceiling paint: it hides bumps and roller marks and doesn't throw glare. Plain white "
              "is classic, a white tinted with a little of the wall color looks softer, and a color-changing ceiling "
              "paint that goes on pink and dries white shows you any missed spots. In a bathroom, pick a "
              "mildew-resistant one.",
     "tools": "An extension pole matters most, plus a roller frame with 1/2 inch nap covers, a tray, an angled brush "
              "for cutting in, drop cloths over the floor and furniture, painter's tape along the walls if you're not "
              "repainting them, a sturdy step ladder and safety glasses.",
     "time": "A bedroom ceiling takes about two to three hours per coat, including cutting in, plus two to four hours "
             "of drying before the second coat, so plan on most of a day. Textured ceilings take longer and soak up "
             "more paint."},

    {"id": "paint_trim",
     "names": [PAINT + r" ~(trim|baseboards?|skirting( boards?)?|door frames?|window frames?|window sills?|moldings?"
               r"|mouldings?|crown molding|banisters?|stair railings?|railings|spindles|wainscoting)", r"trim paint"],
     "not": ART,
     "words": WORDS + "trim baseboards",
     "how": "Clean the trim with a degreaser, fill dents and nail holes with wood filler, sand with 180 to 220-grit and "
            "caulk the gap between the trim and the wall. Tape the wall side if you're not repainting it, then brush "
            "on thin coats of semi-gloss trim enamel with a 2 to 2.5 inch angled brush in long strokes along the "
            "length, with a light sand between coats.",
     "which": "Semi-gloss is the standard for trim, baseboards and doors because it's tough and wipes clean; satin is "
              "a softer look. A water-based alkyd or urethane trim enamel such as Benjamin Moore Advance or "
              "Sherwin-Williams Emerald Urethane levels out brush marks and dries hard. Over old oil paint, sand and "
              "use a bonding primer first."},

    {"id": "paint_door",
     "names": [PAINT + r" ~(front door|front doors|doors|door|garage door|back door|entry door|interior doors)",
               FOR + r"(front door|doors|door|garage door|back door|entry door|interior doors)"],
     "not": ART,
     "words": WORDS + "door doors",
     "how": "Take the door off its hinges and lay it flat if you can, and remove the handle and lock. Clean it, sand "
            "lightly with 220-grit and prime bare or glossy spots. Paint the panels first, then the horizontal rails "
            "and finally the vertical stiles, with a brush or small foam roller, in two thin coats. For a front door, "
            "pick a dry day so you can close it by evening.",
     "which": "For a front door, use an exterior acrylic latex or a urethane-modified alkyd enamel in satin or "
              "semi-gloss, which stands up to sun, rain and constant handling. Interior doors take the same trim "
              "enamel as the baseboards, usually semi-gloss. On a metal or fiberglass door, scuff-sand and use a "
              "bonding primer first."},

    {"id": "paint_brick",
     "names": [PAINT + r" ~(brick|bricks|brickwork|fireplace|fireplaces|mantel|mantle|stone)",
               r"(whitewash|limewash|lime wash)\w* ~(brick|bricks|fireplace|wall|walls)"],
     "not": ART,
     "words": WORDS + "brick fireplace",
     "how": "Scrub the brick with a stiff brush and soapy water or a TSP substitute, rinse and let it dry for a day or "
            "two, and repair any crumbling mortar. Prime with a masonry or stain-blocking primer, then apply two coats "
            "of masonry or heat-resistant latex paint with a thick 3/4 inch nap roller and a brush for the mortar "
            "lines. Paint only the outside of a fireplace, never inside the firebox.",
     "which": "Use a masonry primer, or a stain-blocking one if there's soot, then a latex or masonry paint rated for "
              "the heat around a fireplace, in matte or eggshell. For a softer look that lets the brick breathe, "
              "limewash or a mineral paint such as Romabio soaks in instead of sitting on top. Inside the firebox, "
              "only high-heat stove paint is safe.",
     "worth": "It can transform a dated fireplace or wall, but it's close to permanent: paint is very hard to strip "
              "out of brick, and it can trap moisture on exterior walls. If you're unsure, try limewash, which looks "
              "softer and can be partly scrubbed off, and test a hidden patch first."},

    {"id": "paint_wallpaper",
     "names": [r"paint(ing)? over ~wallpaper", r"paint(ing)? (the |my |our |old |existing )?wallpaper"],
     "words": WORDS + "wallpaper",
     "how": "You can if the paper is firmly stuck and smooth: glue down loose seams and edges, sand lightly, then seal "
            "it with an oil-based or shellac primer, since water-based paint can soak in and make it bubble or peel. "
            "Skim the seams with joint compound if you don't want them to show, then apply two coats of paint. If "
            "it's peeling or heavily textured, strip it instead.",
     "yesno": "You can if the paper is firmly stuck and smooth: glue down loose seams and edges, sand lightly, then "
              "seal it with an oil-based or shellac primer, since water-based paint can soak in and make it bubble or "
              "peel. Skim the seams with joint compound if you don't want them to show, then paint. If it's peeling "
              "or heavily textured, strip it instead."},

    {"id": "paint_room",
     "names": [PAINT + r" ~(rooms?|bedrooms?|living rooms?|dining rooms?|family rooms?|walls?|kitchens?|bathrooms?"
               r"|hallways?|hall|office|home office|nursery|basement|apartment|interior|stairwell|den|guest room|kids room"
               r"|playroom|closet|laundry room|accent wall|lounge|study|entryway|foyer|house)",
               r"(room|bedroom|wall|walls|interior) paint(ing)? (job|project)", r"(a |the )?paint job",
               r"(fresh|new) coat of paint", r"paint(ing)? the inside"],
     "not": ART + [r"exterior", r"outside of (my|the|our) house", r"siding", r"fence", r"deck"],
     "words": WORDS + "walls wall room sleep sleeping baby babies nursery pregnant newborn",
     "how": "Clear and cover the room, wash the walls, fill holes with spackle and sand them smooth, then tape the "
            "trim. Cut in along the ceiling, corners and trim with a 2 to 2.5 inch angled brush, then roll the walls "
            "in sections from top to bottom, keeping a wet edge so you don't get lap marks. Let the first coat dry, "
            "about two to four hours for latex, before the second.",
     "prep": "Move the furniture to the middle and cover it, wash the walls with mild soapy water (degreaser in a "
             "kitchen), fill holes and cracks with spackle and sand the patches smooth once dry. Wipe off the dust, "
             "take off switch plates, tape the trim with painter's tape, and spot-prime the patches, stains or a dark "
             "old color so they don't show through.",
     "tools": "You'll need the paint (a gallon covers about 350 to 400 square feet per coat), a 2 to 2.5 inch angled "
              "brush for cutting in, a 9 inch roller frame with 3/8 inch nap covers, a tray, an extension pole, "
              "painter's tape, drop cloths, spackle and a putty knife, fine sandpaper, a step ladder, and primer if "
              "you're covering patches or a dark color.",
     "which": [(r"kitchens?|bathrooms?|baths?|laundry|mud ?rooms?|powder rooms?",
                "For a kitchen or bathroom, use a satin or semi-gloss acrylic latex labeled for kitchens and baths, "
                "with mildew resistance: it wipes clean of grease and splashes and stands up to steam. Use semi-gloss "
                "on the trim and a flat, mildew-resistant paint on a bathroom ceiling, and run the fan while it "
                "cures."),
               ("", "Use a good acrylic latex interior paint: matte or eggshell for living rooms and bedrooms, since it "
                    "hides flaws and touches up well, and satin for hallways, kids' rooms and walls that get scuffed. "
                    "Ceilings take flat paint, and trim and doors semi-gloss. A paint-and-primer in one is fine over "
                    "clean, light-colored walls.")],
     "safety": "Modern water-based paint is low risk once it's dry: keep the windows open and a fan running, and most "
               "people can sleep in the room after a day or two, longer for oil-based paint. For a nursery, pick a "
               "zero-VOC paint such as Benjamin Moore Natura or Sherwin-Williams Harmony and paint a few weeks ahead. "
               "If you're pregnant, let someone else paint, and never sand old paint in a pre-1978 house.",
     "time": "Most people paint an average bedroom in a day: an hour or two of prep, about an hour per coat to cut in "
             "and roll, and two to four hours of drying between coats. Allow a weekend if you're also doing the "
             "ceiling and trim, patching a lot, or covering a dark color. A pro crew often finishes a room in four to "
             "six hours.",
     "cost": "Doing it yourself costs about $100 to $300 for an average room: $30 to $70 a gallon for good paint, "
             "usually two gallons for two coats, plus $30 to $60 for brushes, rollers, tape and drop cloths. A "
             "painter usually charges roughly $400 to $1,000 for a 12 by 12 foot room, more with ceilings, trim and "
             "wall repairs.",
     "budget": "Painting is one of the cheapest makeovers: doing it yourself costs about $100 to $300 a room. Save by "
               "buying mid-range paint rather than the cheapest, which needs extra coats, washing and reusing rollers, "
               "and checking the store's mistint shelf for neutral colors at a big discount. Painting one accent wall "
               "costs even less.",
     "mistakes": "The big ones are skipping prep, so paint goes over dust, grease and holes, using cheap brushes and "
                 "rollers, and pressing hard or overloading the roller, which leaves lines and drips. Others are "
                 "letting edges dry before rolling next to them (lap marks), recoating too soon, and peeling the tape "
                 "after the paint has dried hard. Test a sample of the color first.",
     "diy": "Painting a room is one of the easiest DIY jobs: with good prep and some patience a beginner gets a clean "
            "result, and since most of a painter's price is labor, you save a lot. Consider a pro for high ceilings "
            "and stairwells, walls that need a lot of repair, or when you're short on time."},
]
