"""More jobs for pybot/modules/home_projects.py: new kitchen cabinets, a kitchen island, removing a wall,
garage and attic conversions, sheds, patios, switches and outlets, toilets, ceiling fans, painting wood
paneling, and soundproofing a music room. home.appliance.ceiling_fan_install keeps the steps and the
DIY verdict for fans. Prices are rough US figures."""

DONE = " (\\w+ ){0,2}(installed|put in|put up|fitted|replaced|redone|laid|done)"  # "have a ceiling fan installed", "get the floors done"

PROJECTS = [
    {"id": "kitchen_cabinets",
     "names": [r"(install|installing|replace|replacing|new|get|getting|buy|buying|choose|choosing|reface|refacing|refinish"
               r"|refinishing|update|updating|upgrade|upgrading|redo|redoing) ~(kitchen )?(cabinets|cupboards|cabinetry)",
               r"(new )?(kitchen )?(cabinets|cabinetry)" + DONE],
     "not": [r"paint\w*", r"clean\w*", r"organi[sz]\w*", r"knobs?", r"pulls?", r"handles?", r"hardware"],
     "words": "cabinet cabinets cupboards kitchen doors",
     "choose": "Refinish or reface when the boxes are solid, ideally plywood, and you like the layout: painting costs a "
               "few hundred dollars yourself or a few thousand from a pro, and refacing with new doors and veneer costs "
               "about half the price of new cabinets. Replace them when the boxes are water-damaged or sagging, or when "
               "you want a different layout or more storage.",
     "plan": "Decide between stock cabinets, the cheapest and quickest, semi-custom and custom, which fit odd spaces. "
             "Plywood boxes outlast particleboard, and soft-close hinges and full-extension drawers are worth paying "
             "for. Measure carefully, choose deep drawers over doors for the lower cabinets, and order early, since "
             "lead times run from two to twelve weeks.",
     "cost": "Installed, stock cabinets for an average kitchen usually cost $4,000 to $10,000, semi-custom $8,000 to "
             "$20,000 and custom $15,000 to $40,000 or more. Refacing runs about $5,000 to $12,000, and painting the "
             "existing cabinets is the cheapest refresh."},

    {"id": "kitchen_island",
     "names": [r"(add|adding|install|installing|put in|putting in|build|building|get|getting|want) ~(kitchen )?island",
               r"kitchen islands?"],
     "words": "island kitchen counter seating",
     "worth": "An island is worth it if the kitchen has room for it: you need about 105 cm (42 inches) of walkway on "
              "every side, so the room should be at least about 3.6 m (12 feet) wide, and the island itself at least "
              "1.2 by 0.6 m (4 by 2 feet). If it's tight, a rolling cart or a peninsula adds counter space without "
              "blocking the path between sink, stove and fridge.",
     "cost": "A simple island built from stock cabinets with a countertop costs about $1,000 to $5,000 installed, while "
             "a custom one with a sink, outlets or seating usually runs $5,000 to $15,000 or more, mostly for the "
             "plumbing and electrical. A freestanding island or butcher-block cart costs a few hundred.",
     "plan": "Plan the clearance first, about 105 cm (42 inches) of walkway on each side, then decide what the island "
             "is for: prep space, storage, seating (allow about 60 cm, 24 inches, per stool and a 30 cm, 12 inch, "
             "overhang), or a sink or cooktop, which means plumbing or venting. Building codes also want an outlet in "
             "it."},

    {"id": "remove_wall",
     "names": [r"(knock|knocking|tear|tearing|take|taking|bring|bringing) (down|out) ~(wall|walls)", r"(remove|removing"
               r"|demolish|demolishing) ~(wall|walls)", r"load bearing", r"open (up )?(the |my |our )?(floor plan|layout)",
               r"open (concept|plan) (layout|kitchen|living)"],
     "not": [r"(climbing|rock|great|berlin|firewall|pay ?wall|retaining) walls?", r"wallpaper", r"wall (art|decor|paint)"],
     "words": "wall walls kitchen living room open plan",
     "plan": "First find out whether the wall is load-bearing: walls that run across the floor joists, sit over a beam or "
             "have another wall stacked above often are, and only a structural engineer or contractor can say for "
             "sure. Taking one out needs a permit and a beam sized by the engineer. Also check for wiring, plumbing, "
             "ducts or gas inside, and budget to patch the floor and ceiling where it stood.",
     "cost": "Removing a non-load-bearing wall typically costs $500 to $3,000. A load-bearing wall with a new beam "
             "usually runs $5,000 to $20,000 or more, including the engineer, permit, temporary supports and "
             "finishing the floor and ceiling.",
     "diy": "Only a non-load-bearing wall with nothing inside it is a DIY job, and even then switch off the power and "
            "check for wires and pipes before you cut. A load-bearing wall needs an engineer, a permit and a "
            "contractor, because removing it without a beam can make the floor or roof above sag."},

    {"id": "garage_convert",
     "names": [r"(convert|converting|turn|turning|transform|transforming|remodel|remodeling|finish|finishing) ~(garage"
               r"|garages)( into)?", r"garage (conversion|remodel|apartment|suite|bedroom)"],
     "not": [r"gym", r"workshop", r"organi[sz]\w*", r"door opener"],
     "words": "garage living space room bedroom",
     "plan": "Check zoning and permits first, since many towns limit garage conversions or require replacement parking. "
             "Then plan insulation for the walls, ceiling and the concrete floor, often a raised subfloor, plus heating "
             "and cooling, an egress window if it will be a bedroom, and how you'll replace or frame in the garage "
             "door. Matching the outside to the house helps resale.",
     "how": "Check zoning and permits first, since many towns limit garage conversions or require replacement parking. "
             "Then plan insulation for the walls, ceiling and the concrete floor, often a raised subfloor, plus heating "
             "and cooling, an egress window if it will be a bedroom, and how you'll replace or frame in the garage "
             "door. Matching the outside to the house helps resale.",
     "cost": "Converting a garage into a living space usually costs about $10,000 to $50,000, depending on size and "
             "finishes, and adding a bathroom or kitchenette, which needs plumbing, often pushes it past $50,000. "
             "Insulation, flooring, windows and the garage door infill are the main costs.",
     "time": "A garage conversion usually takes one to three months once permits are approved: framing in the door, "
             "insulation, electrical and HVAC, drywall and flooring, with inspections along the way."},

    {"id": "attic_convert",
     "names": [r"(convert|converting|turn|turning|finish|finishing|remodel|remodeling|use|using|make|making|renovate"
               r"|renovating) ~(attic|attics|loft space|attic space)", r"attic (conversion|remodel|bedroom|room|space"
               r"|renovation)"],
     "not": [r"insulat\w*", r"fan", r"bats?", r"squirrels?", r"mice", r"leak\w*", r"storage"],
     "words": "attic loft space room bedroom usable",
     "plan": "Check three things first: headroom, since most codes want about 2.1 m (7 feet) over at least half the "
             "floor, whether the floor joists can carry a living space, which often needs an engineer, and access, "
             "because a bedroom needs a real staircase. Then plan roof insulation and ventilation, heating and "
             "cooling, and an egress window.",
     "how": "Check three things first: headroom, since most codes want about 2.1 m (7 feet) over at least half the "
             "floor, whether the floor joists can carry a living space, which often needs an engineer, and access, "
             "because a bedroom needs a real staircase. Then plan roof insulation and ventilation, heating and "
             "cooling, and an egress window.",
     "cost": "A basic attic conversion usually costs about $20,000 to $60,000, more with dormers, a bathroom or a new "
             "staircase. Simply insulating and boarding the attic floor for storage costs a few thousand dollars."},

    {"id": "shed",
     "names": [r"(build|building|put up|putting up|install|installing|add|adding|get|getting|buy|buying) ~(shed|sheds)",
               r"shed kits?", r"(garden|storage|backyard) shed"],
     "not": [r"(shed|shedding) (hair|fur|weight|pounds|skin|tears|light)", r"dogs?", r"cats?"],
     "words": "shed backyard yard garden storage",
     "plan": "Check your town's rules first: many allow small sheds, often up to about 120 square feet (11 square "
             "meters), without a permit, but HOA rules and setbacks from the property line still apply. Pick a level, "
             "well-drained spot, build on a gravel pad, concrete blocks or a slab, and leave room to open the doors "
             "and get a mower in.",
     "cost": "A resin or metal shed kit costs about $300 to $2,500, a wooden kit $1,000 to $5,000, and a custom-built "
             "shed $4,000 to $10,000 or more, plus $500 to $1,500 for a gravel or concrete base.",
     "diy": "A kit shed is a good DIY weekend for two people with a drill and a level; the base is the part to get "
            "right, since a shed on uneven ground racks and the doors stick. Hire a builder for big or custom sheds, "
            "or ones that need electricity."},

    {"id": "patio_build",
     "names": [r"(build|building|put in|putting in|install|installing|add|adding|lay|laying|make|making|diy) ~(patio"
               r"|patios|paver patio|pavers)", r"(paver|flagstone|concrete|brick|gravel|stone) patio"],
     "not": [r"furniture", r"umbrella", r"heater", r"cushions?"],
     "words": "patio pavers backyard yard stone",
     "which": "The main choices are concrete pavers, affordable and easy to replace one at a time, poured concrete, "
              "cheapest per square foot but prone to cracking unless reinforced, natural stone like flagstone or "
              "bluestone, beautiful but pricier, brick, and gravel, the cheapest and easiest to lay yourself. Pavers "
              "and gravel drain best.",
     "cost": "Roughly, installed: gravel $2 to $5 a square foot, poured concrete $6 to $15, concrete pavers $10 to $25 "
             "and natural stone $15 to $35, so a 12 by 12 foot paver patio usually runs $1,500 to $3,500. Laying "
             "pavers yourself roughly halves that.",
     "how": "Mark the area, dig out 15 to 20 cm (6 to 8 inches) and slope it slightly away from the house. Compact "
            "about 10 cm (4 inches) of gravel base and 2.5 cm (1 inch) of sand, lay the pavers in your pattern, cut "
            "the edges with a masonry saw, and add edge restraints. Sweep polymeric sand into the joints and mist it "
            "to set."},

    {"id": "switch_outlet",
     "names": [r"(install|installing|replace|replacing|swap|swapping|change|changing|add|adding|put in|putting in|upgrade"
               r"|upgrading|wire|wiring) ~(dimmer|dimmers|dimmer switch\w*|light switch\w*|switch|switches|outlet|outlets"
               r"|gfci|gfci outlets?|usb outlets?|smart switch\w*|wall plates?)"],
     "not": [r"(nintendo|game|router|network|ethernet|careers?|jobs?|sides|teams)", r"(not|stopped) working", r"dead",
             r"sparks?", r"tripp?\w*"],
     "words": "switch switches dimmer outlet outlets wire wires wiring electrical breaker",
     "diy": "Swapping a switch or outlet for a new one is one of the easier electrical jobs: switch off the breaker, "
            "confirm with a non-contact tester, and move each wire to the matching screw on the new one. Dimmers need "
            "dimmable bulbs, and many smart switches need a neutral wire. Call an electrician for aluminum wiring, a "
            "box with no ground, or anything that needs a new circuit.",
     "how": "Switch off the breaker and check with a non-contact voltage tester that the power is off. Unscrew the "
            "cover plate and the old switch or outlet, note or photograph which wire goes where, and move each wire "
            "to the same terminal on the new one, with the bare or green ground wire on the green screw. Fold the "
            "wires back into the box, screw it in, fit the plate and switch the power back on.",
     "tools": "A non-contact voltage tester, a screwdriver or 4-in-1, wire strippers, needle-nose pliers, wire "
              "connectors, and the new switch, dimmer or outlet with its cover plate. A plug-in outlet tester checks "
              "the wiring when you're done."},

    {"id": "replace_toilet",
     "names": [r"(replace|replacing|install|installing|put in|putting in|change|changing|swap|swapping|upgrade|upgrading)"
               r" ~(toilet|toilets)", r"new toilet", r"(toilet|toilets)" + DONE],
     "not": [r"seats?", r"flappers?", r"handles?", r"chains?", r"fill valves?", r"running", r"clog\w*", r"leak\w*",
             r"tank parts", r"potty", r"training"],
     "words": "toilet toilets bathroom wax ring flange",
     "diy": "Replacing a toilet is a moderate DIY job most people can do in two to three hours: shut off the water, "
            "drain and unbolt the old one, scrape off the old wax ring, set the new toilet on a new ring, bolt it "
            "down evenly and reconnect the supply line. It's heavy, so get a helper, and call a plumber if the flange "
            "is cracked or the floor around it feels soft.",
     "how": "Shut off the water, flush and sponge out what's left, and disconnect the supply line. Unbolt the toilet, "
            "rock it loose, lift it out and scrape off the old wax ring. Set the new toilet straight down onto a new "
            "wax or foam ring over the flange bolts, tighten the nuts evenly by hand so it doesn't crack, reconnect "
            "the water, check for leaks, and caulk around the base, leaving a gap at the back.",
     "time": "About two to three hours for a straight swap, including removing the old toilet and cleaning up the "
             "flange, and longer if the flange needs repair or the old bolts are rusted solid.",
     "cost": "A new toilet costs about $100 to $500 for most two-piece models, more for comfort-height, one-piece or "
             "smart toilets. A plumber usually charges $150 to $400 to install it, plus parts if the flange needs "
             "repair."},

    {"id": "ceiling_fan",
     "names": [r"(install|installing|put in|putting in|put up|putting up|hang|hanging|replace|replacing|add|adding|mount"
               r"|mounting) ~(ceiling fan|ceiling fans)", r"ceiling fan (installation|install)",
               r"(ceiling fan|ceiling fans)" + DONE],
     "not": [r"direction", r"wobbl\w*", r"nois\w*", r"click\w*", r"clean\w*", r"dust\w*"],
     "words": "fan fans ceiling light fixture wiring box",
     "how": "",  # home.appliance.ceiling_fan_install
     "diy": "",
     "time": "Replacing a light fixture with a fan on a fan-rated box usually takes one to two hours, plus another hour "
             "or two if you need to fit a fan brace and a new box first. Assembling the motor, blades and light kit "
             "is often the slowest part.",
     "cost": "A good ceiling fan costs about $100 to $400, and an electrician usually charges $150 to $350 to install "
             "it where a light fixture already is. Running new wiring and a switch to a room without a ceiling box "
             "often costs $300 to $800 more.",
     "tools": "A non-contact voltage tester, a sturdy ladder, a screwdriver or nut driver, wire strippers and "
              "connectors, and a fan-rated electrical box or brace if the existing box isn't marked for fans. A "
              "helper to hold the motor while you connect the wires makes it much easier."},

    {"id": "paint_paneling",
     "names": [r"(re)?paint(s|ed|ing)? ~(wood paneling|wood panelling|paneling|panelling|wood panels|wall panels|knotty"
               r" pine)", r"painted (wood )?panel(l)?ing"],
     "words": "paneling panelling wood panels walls wall paint painting primer",
     "worth": "Usually, yes: painting dated wood paneling is one of the cheapest ways to brighten a room. Skip it only "
              "if it's valuable solid hardwood you might want to show off later. Clean it, sand lightly, prime with a "
              "shellac or oil-based primer so knots and wood tone don't bleed through, then apply two coats of satin "
              "or eggshell.",
     "how": "Wash the paneling with a degreaser, fill nail holes, and scuff-sand it so the primer grips. Prime with a "
            "shellac or oil-based stain-blocking primer, which stops knots and tannins bleeding through, and fill the "
            "grooves with joint compound only if you want a flat wall. Then roll on two coats of satin or eggshell, "
            "brushing paint into the grooves as you go."},

    {"id": "soundproof_music",
     "names": [r"sound ?proof\w* (\w+ ){0,9}(drums?|drum kit|drum set|band|music|instruments?|piano|guitar|amp|home theater"
               r"|recording|studio|podcast\w*|music room)", r"(drums?|drum kit|band practice|home theater|recording|music room)"
               r" (\w+ ){0,4}sound ?proof\w*"],
     "words": "soundproof room drums drum kit music band noise neighbors walls son daughter kids kid child teen play "
              "playing practice practicing loud",
     "how": "Blocking loud music takes mass, sealing and decoupling, not foam: seal every gap, fit a solid-core door "
            "with seals, add a second layer of drywall with a damping compound such as Green Glue, and use resilient "
            "channels if you're building walls. Put a drum kit on a floating riser of plywood on rubber pucks, and use "
            "mesh heads or practice pads to cut the volume. Acoustic panels only tame echo."},

    {"id": "home_addition",
     "names": [r"(add|adding|build|building|put on|putting on) (a |an |another |one more |a new |an extra )?(room|bedroom"
               r"|bathroom|addition|extension|second story|second storey|second floor|sunroom|family room|master suite"
               r"|primary suite)( (to|onto|on to) (my |our |the )?(house|home))?", r"(home|house) (addition|extension)s?"],
     "not": [r"basement", r"attic", r"garage"],
     "words": "room addition extension house home bedroom bathroom story",
     "plan": "Check zoning first, since setbacks, height limits and lot coverage decide whether you can build out or up, "
             "and talk to an architect or design-build firm about matching the roof line and the rest of the house. "
             "You'll need permits and engineered plans, and possibly more heating, electrical or septic capacity. "
             "Building up costs more than building out but keeps the yard.",
     "cost": "Additions usually cost about $100 to $300 a square foot, so a 200 square foot room typically runs $25,000 "
             "to $60,000, and more for a bathroom or kitchen, a second story or high-end finishes. Design, permits and "
             "engineering add another 10 to 15%.",
     "time": "Most additions take three to six months of construction, plus one to three months beforehand for design, "
             "engineering and permits."},

    {"id": "home_renovation",
     "names": [r"home (improvement|improvements|renovation|renovations|remodel|remodeling|reno|renos|upgrades|updates"
               r"|makeover)", r"(renovat\w*|remodel\w*|redo|redoing|gut|gutting|improve|improving|update|updating|upgrade"
               r"|upgrading|fix up|fixing up|modernize|modernizing) ~(house|home|place|condo|older home|old house|fixer upper)",
               r"(whole|entire) (house|home) (renovation|remodel|reno|makeover)", r"fixer uppers?",
               r"improvements (to|for|on) (my |our |the )?(house|home)"],
     "not": [r"energy", r"efficien\w*", r"insulat\w*", r"solar", r"heating", r"cooling", r"security", r"safe(ty|r)?",
             r"smell\w*", r"clean\w*", r"organi[sz]\w*", r"declutter\w*", r"loan", r"loans", r"mortgage", r"insurance",
             r"tax\w*", r"tv show", r"shows?", r"stores?", r"shops?", r"centers?", r"warehouse"],
     "words": "home house renovation renovations remodel improvement improvements project projects place upgrades",
     "diy": "",  # compare's home.diy_professional
     "how": "Start with a list of what bothers you most and a budget with 10 to 20% set aside for surprises. Fix anything "
            "structural or safety-related first, such as the roof, wiring, plumbing, damp and windows, then tackle one "
            "room at a time, starting with the one you use most, usually the kitchen or a bathroom. Get three quotes for "
            "big jobs and check what needs a permit.",
     "value": "The projects that pay back the most when you sell are usually the cheaper ones: fresh neutral paint, a new "
              "front door or garage door, curb appeal like landscaping and outdoor lighting, and a minor kitchen refresh "
              "with paint, hardware and new counters. Full kitchen and bathroom remodels make a home nicer to live in "
              "but typically recoup only about half to two thirds of their cost.",
     "budget": "Put the money where it shows: paint, new cabinet hardware and light fixtures, updated faucets, a "
               "refreshed front door and entry, and better lighting. Do the demolition, painting and finishing "
               "yourself, shop open-box and secondhand, and keep the plumbing and walls where they are, since moving "
               "them is what makes renovations expensive.",
     "mistakes": "The common ones are starting without a detailed plan and a 10 to 20% contingency, hiring the cheapest "
                 "contractor without checking license, insurance and references, skipping permits, changing your mind "
                 "halfway, which adds cost and time, and doing the pretty upgrades before fixing the roof, wiring, "
                 "plumbing or damp.",
     "time": "It depends on the scope: a cosmetic refresh of paint, flooring and fixtures takes a few weeks, a kitchen or "
             "bathroom remodel six to twelve weeks of work, and a whole-house renovation usually four to twelve months, "
             "plus time beforehand for design, permits and ordering materials.",
     "ideas": "Easy upgrades with a big payoff are fresh paint, new cabinet hardware, modern light fixtures and switch "
              "plates, a new faucet or shower head, recaulking the tub, a peel-and-stick backsplash, and new house "
              "numbers, a mailbox and a doormat out front. Each takes an afternoon to a weekend.",
     "living": "Work in phases so one bathroom and a basic kitchen always work, seal off the work zone with plastic "
               "sheeting and a zip door, and set up a temporary kitchen with a microwave, kettle and fridge in another "
               "room. Agree working hours and daily cleanup with the contractor, protect the floors along the path, and "
               "plan to be away for the dustiest jobs, like sanding floors."},
]
