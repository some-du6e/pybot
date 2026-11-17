"""Kitchen, bathroom and basement jobs for pybot/modules/home_projects.py: backsplashes (peel-and-stick
and tile), recaulking, regrouting, faucets, light fixtures, and kitchen, bathroom and basement
remodels. An empty cell ("cost": "") leaves that aspect to the knowledge entry that already answers
it (home.improve.remodel_cost, home.improve.remodel_start, home.repair.caulk). Prices are rough US
figures."""

DONE = " (\\w+ ){0,2}(installed|put in|put up|fitted|replaced|redone|laid|done)"  # "have a ceiling fan installed", "get the floors done"

REDO = (r"(remodel|remodeling|remodelling|remodeled|renovate|renovating|renovated|redo|redoing|gut|gutting|overhaul"
        r"|overhauling|redesign|redesigning|rebuild|rebuilding|refit|refitting)")

PROJECTS = [
    {"id": "peel_backsplash",
     "names": [r"peel and stick (\w+ ){0,2}(backsplash\w*|tiles?|tiling)", r"(stick on|self adhesive|adhesive|smart|vinyl)"
               r" (\w+ )?(backsplash\w*|tiles)", r"(backsplash|tile) stickers", r"(backsplash|tile) decals"],
     "not": [r"floor", r"floors", r"flooring"],
     "words": "backsplash tiles tile kitchen wall walls sheets",
     "how": "Clean the wall with a degreaser and let it dry, since grease is what makes these tiles lift, and take off "
            "the outlet covers. Start at the bottom along the counter, press each sheet on firmly with a squeegee or "
            "small roller, line up or overlap the edges as the brand says, and cut around outlets with a sharp "
            "utility knife. Finish the edges with a thin bead of clear caulk.",
     "worth": "For a renter or a quick, cheap refresh, yes: it costs about $5 to $20 a square foot, goes up in an "
              "afternoon with no grout, and usually comes off without hurting the paint. The trade-offs are that it "
              "looks less real up close, can lift or discolor right behind the stove, and lasts a few years rather "
              "than decades. Thicker gel tiles look the most convincing.",
     "time": "An average kitchen backsplash, around 30 square feet, takes two to four hours, including cleaning the "
             "wall and cutting around outlets and windows.",
     "tools": "A degreaser, a tape measure and level, a pencil, a sharp utility knife with spare blades, a metal ruler "
              "or straightedge, a plastic smoothing tool or small roller, and clear caulk for the edges.",
     "diy": "It's one of the easiest DIY upgrades, with no grout, mortar or special tools: a utility knife, a level "
            "and a smoothing tool are enough, and most kitchens take an afternoon. The fiddly part is cutting neatly "
            "around outlets and windows, so switch off the power and remove the outlet covers first.",
     "cost": "Peel-and-stick backsplash tiles cost about $5 to $20 a square foot, so an average 30 square foot "
             "backsplash is roughly $150 to $600, with no grout, mortar or installer needed. Gel or glass-look tiles "
             "sit at the top of that range."},

    {"id": "tile_backsplash",
     "names": [r"(tile|tiling|retile|re tile|install|installing|put up|putting up|put in|putting in|add|adding|redo"
               r"|redoing|replace|replacing|new|change|changing|update|updating|choose|choosing|pick|picking) ~(kitchen )?"
               r"backsplash\w*", r"backsplash (tile|tiles|tiling|ideas|options|installation)", r"backsplash" + DONE],
     "not": [r"peel and stick", r"stick on", r"self adhesive"],
     "words": "backsplash tile tiles kitchen wall walls counter",
     "how": "Switch off the power and remove the outlet covers, clean the wall and mark a level line just above the "
            "counter. Spread thin-set or tile mastic with a notched trowel, press the tiles in with spacers, and cut "
            "edge pieces with a tile cutter or wet saw. After 24 hours, grout with a rubber float, wipe the haze off "
            "with a damp sponge, and caulk the joint between the tile and the counter.",
     "ideas": "Popular choices are white subway tile, classic and cheap, handmade-look or zellige tile for texture, "
              "large-format porcelain or a slab that matches the counter for a seamless look, and herringbone or "
              "vertical stacked layouts for interest. Glass and mosaic tiles add shine but cost more to install, and "
              "peel-and-stick tiles suit renters.",
     "cost": "A typical kitchen backsplash, about 30 square feet, costs $300 to $800 in materials for ceramic or "
             "subway tile if you do it yourself, while a pro usually charges $1,000 to $2,500, more for natural "
             "stone, glass or intricate patterns.",
     "time": "Doing it yourself usually takes a weekend: a day to prep, set and cut the tile, then 24 hours before "
             "grouting and a few hours to grout, clean up and caulk. A pro typically finishes in one or two days.",
     "diy": "A backsplash is one of the best first tiling projects: it's small, vertical and carries no weight. Hire "
            "a pro for natural stone, tiny mosaics or glass, or a wall with lots of outlet and window cuts.",
     "tools": "A notched trowel, thin-set or premixed tile mastic, spacers, a level, a tile cutter or rented wet saw "
              "plus tile nippers, a grout float, sponges and a bucket, grout, and caulk for the joint along the "
              "counter."},

    {"id": "recaulk",
     "names": [r"re ?caulk\w*", r"caulk\w* (\w+ ){0,6}(tub|bathtub|bath|shower|sink|toilet|counter|countertop|window"
               r"|windows|backsplash)", r"(tub|bathtub|bath|shower|sink) (\w+ ){0,3}caulk\w*", r"(replace|replacing|redo|redoing|remove|removing|fix|fixing|take out|taking out) "
               r"~(caulk|caulking|sealant|silicone)"],
     "not": [r"clean\w* (\w+ ){0,2}caulk\w*"],
     "words": "caulk caulking tub bathtub shower sink silicone sealant joint bead mold mould",
     "how": "",  # home.repair.caulk
     "which": "Use 100% silicone caulk labeled for kitchens and baths, with a mildew-resistant additive, such as GE "
              "Advanced Silicone or DAP 100% Silicone: it stays flexible and waterproof far longer than acrylic latex. "
              "Siliconized acrylic is easier to smooth and can be painted, but it won't last as long in a wet tub "
              "joint. White or clear matches most tubs.",
     "time": "Taking out the old caulk and cleaning the joint takes about an hour, and running the new bead 15 to 30 "
             "minutes. Then let it cure before using the tub: usually 24 hours for silicone, though some quick-cure "
             "formulas are shower-ready in 30 minutes to a few hours, so check the tube.",
     "tools": "A utility knife or caulk-removal tool, caulk remover for stubborn silicone, rubbing alcohol and a rag, "
              "painter's tape, a caulk gun, a tube of kitchen-and-bath silicone, and a wet finger or smoothing tool. "
              "Fill the tub with water before caulking so the joint opens the way it will when you bathe.",
     "mistakes": "Caulking over old caulk or mold, not letting the joint dry completely, running a bead that's too "
                 "thick, and using the tub before it cures. Fill the tub with water while you caulk so it sits at "
                 "its heaviest, and smooth the bead in one steady pass."},

    {"id": "regrout",
     "names": [r"re ?grout\w*", r"(redo|redoing|replace|replacing|fix|fixing|repair|repairing|remove|removing|scrape out"
               r"|scraping out|touch up|touching up) ~(grout|grouting)", r"grout (\w+ ){0,2}(is )?(cracked|cracking"
               r"|crumbling|missing|falling out|coming out|coming loose|broken)", r"(cracked|crumbling|missing|broken) grout"],
     "not": [r"clean\w*", r"bleach\w*", r"stain\w*", r"whiten\w*"],
     "words": "grout grouting tile tiles shower bathroom joints sealer",
     "how": "Scrape out the old grout to at least half its depth, about 3 mm (1/8 inch), with a grout saw or an "
            "oscillating tool, then vacuum and dampen the joints. Press new grout in diagonally with a rubber float, "
            "wait 15 to 30 minutes, wipe the haze with a barely damp sponge and buff off the film the next day. Seal "
            "cement grout once it has cured, usually after 48 to 72 hours.",
     "time": "Regrouting a tub surround or small shower takes a full day or a weekend: scraping out the old grout is "
             "the slow part, often four to eight hours. Grouting itself takes a couple of hours, then keep the shower "
             "dry for 24 to 72 hours, depending on the grout.",
     "tools": "A grout saw or an oscillating multi-tool with a grout-removal blade, a vacuum, a rubber grout float, a "
              "bucket and sponges, new grout (sanded for joints wider than 3 mm, about 1/8 inch, unsanded for "
              "narrower ones), a microfiber cloth for the haze, safety glasses and grout sealer.",
     "diy": "It's a manageable DIY job, more tedious than difficult: the work is scraping out the old grout without "
            "chipping the tiles. Call a pro if tiles are loose or the wall behind them feels soft, because that means "
            "water has got in and the tiles need resetting."},

    {"id": "replace_faucet",
     "names": [r"(replace|replacing|install|installing|change|changing|swap|swapping|put in|putting in|upgrade|upgrading"
               r"|fit|fitting) ~(faucet|faucets|tap|taps|mixer tap|mixer taps)", r"(new )?(faucet|faucets)" + DONE],
     "not": [r"drip\w*", r"leak\w*", r"washers?", r"cartridges?", r"aerators?", r"bathtub", r"tub"],
     "words": "faucet faucets tap taps sink kitchen bathroom water lines",
     "how": "Shut off the hot and cold valves under the sink and open the faucet to drain it. Disconnect the supply "
            "lines with an adjustable wrench, undo the mounting nuts, a basin wrench helps in the tight space, and "
            "lift the old faucet out. Clean the sink deck, set the new faucet on its gasket or plumber's putty, "
            "tighten the nuts, connect new braided supply lines, then turn the water back on slowly and check for "
            "drips.",
     "tools": "An adjustable wrench, a basin wrench for the mounting nuts, a bucket and towels, a flashlight, "
              "plumber's tape, new braided supply lines, plumber's putty or silicone if the faucet has no gasket, and "
              "a putty knife to scrape off the old seal.",
     "time": "About one to two hours for a standard kitchen or bathroom faucet, longer if the old nuts are corroded "
             "and have to be cut off.",
     "diy": "Swapping a faucet is one of the easier plumbing jobs if the shut-off valves under the sink work. Call a "
            "plumber if the valves are seized or leaking, the pipes are corroded, or you need to move or add lines, "
            "for a pot filler for example."},

    {"id": "light_fixture",
     "names": [r"(replace|replacing|replaced|swap|swapping|change|changing|install|installing|installed|put in|putting in"
               r"|put up|putting up|hang|hanging|wire|wiring|upgrade|upgrading|mount|mounting|add|adding) ~(light fixtures?"
               r"|lighting fixtures?|ceiling lights?|ceiling fixtures?|ceiling lamps?|pendant lights?|pendant lamps?"
               r"|pendants|chandeliers?|wall sconces?|sconces?|vanity lights?|vanity lighting|flush mount\w*|semi flush"
               r"\w*|light fittings?)", r"(light fixture|chandelier|pendant light|ceiling light) (installation|replacement"
               r"|swap)", r"(light fixture|light fixtures|chandelier|pendant light|pendant lights|ceiling light)" + DONE],
     "not": [r"bulbs?", r"christmas", r"string lights?", r"fairy lights?"],
     "words": "light lights fixture fixtures ceiling wire wires wiring electrical box breaker",
     "how": "Switch off the breaker, not just the wall switch, and check the wires with a non-contact voltage tester. "
            "Take down the old fixture, noting which wire went where, and fit the new mounting bracket. Join black to "
            "black (hot), white to white (neutral) and bare copper or green to the ground with wire connectors, tuck "
            "the wires into the box and screw the fixture on. Heavy chandeliers need a box rated for the weight.",
     "diy": "Swapping a light fixture on an existing box is a common DIY job if you're careful: switch off the "
            "breaker and confirm with a voltage tester. Hire an electrician if there's no box or wiring where you "
            "want the light, the wires are aluminum or cloth-covered, there's no ground, or the fixture is very "
            "heavy, and check local rules, since some places require one.",
     "tools": "A non-contact voltage tester, a screwdriver or 4-in-1, wire strippers, wire nuts or lever connectors, "
              "electrical tape, a sturdy ladder, and the mounting hardware that comes with the fixture. A helper to "
              "hold the fixture while you connect the wires makes it much easier.",
     "time": "About 30 minutes to an hour for a simple swap on an existing box, and one to two hours for a heavy "
             "chandelier or when you need a new bracket.",
     "cost": "Apart from the fixture, a straightforward swap by an electrician usually costs about $100 to $300. "
             "Running new wiring or adding a box where there wasn't one costs more, often $300 to $800, depending on "
             "access."},

    {"id": "kitchen_remodel",
     "names": [REDO + r" ~(kitchen|kitchens)", r"kitchen (\w+ )?(remodel\w*|renovation\w*|reno|makeover|redo|overhaul"
               r"|redesign|refit)"],
     "words": "kitchen kitchens remodel renovation cabinets counters layout",
     "start": "",
     "cost": "",
     "ideas": "Popular looks right now are warm wood or two-tone cabinets, such as white uppers with wood or green "
              "lowers, quartz counters with a simple slab or handmade-look tile backsplash, open shelves on one wall, "
              "a big island with seating, and brushed brass or matte black hardware. Popular upgrades are a walk-in "
              "pantry, panel-front appliances and under-cabinet lighting.",
     "how": "Start with what doesn't work in your kitchen now and a firm budget with 10 to 20% set aside for surprises. "
            "Keeping the sink, stove and fridge where they are saves thousands, so decide the layout early, then "
            "storage, counter space and lighting. Choose durable materials such as quartz counters, plywood "
            "cabinets and porcelain or vinyl plank floors, and get three quotes from licensed contractors.",
     "plan": "Think about how you cook and what bugs you now, your budget plus 10 to 20% for surprises, and whether "
             "you'll keep the layout, which saves the most. Then plan storage and counter space beside the stove and "
             "sink, plenty of outlets and task lighting, walkways of about 105 to 120 cm (42 to 48 inches), durable "
             "materials, and where you'll cook during the work.",
     "time": "A full kitchen remodel usually takes six to twelve weeks of work, plus a few weeks to months beforehand "
             "for design, permits and ordering cabinets, which can have lead times of four to twelve weeks. A "
             "cosmetic refresh, like paint, hardware, a backsplash and new counters, can be done in one to three "
             "weeks.",
     "mistakes": "Moving plumbing and gas without a real need, too little counter space beside the stove and sink, too "
                 "few outlets and too little task lighting, choosing looks over durability, and a budget with no "
                 "cushion. Order cabinets and appliances early, and check that appliance doors and walkways have room "
                 "to open.",
     "budget": "The biggest savings come from keeping the layout, so the plumbing and gas stay put, and refreshing "
               "instead of replacing: paint the cabinets and swap the hardware, add a laminate or butcher-block "
               "counter, a subway or peel-and-stick backsplash, a new faucet and under-cabinet LED lights. Look at "
               "open-box or scratch-and-dent appliances, and do the demolition and painting yourself.",
     "diy": "Many homeowners do the demolition, painting, backsplash and even flat-pack cabinet assembly themselves "
            "and save thousands. Leave the electrical, plumbing, gas and any wall removal to licensed pros, and "
            "consider having counters templated and installed by the fabricator."},

    {"id": "bathroom_remodel",
     "names": [REDO + r" ~(bathroom|bathrooms|bath|shower|ensuite|en suite|powder room)", r"(bathroom|shower) (\w+ )?"
               r"(remodel\w*|renovation\w*|reno|makeover|redo|overhaul|refit)"],
     "words": "bathroom bathrooms bath shower tub vanity toilet tile",
     "start": "",
     "cost": "",
     "ideas": "Popular bathroom looks right now are walk-in showers with glass panels instead of a tub, large-format or "
              "handmade-look tile, floating vanities in warm wood, brushed brass or matte black fixtures, and soft "
              "greens, warm whites and earthy tones. Heated floors, a lit mirror and a niche in the shower wall are "
              "the most popular upgrades.",
     "how": "Decide early whether the toilet, shower and sink stay where they are, because moving plumbing is the "
            "biggest cost. Set a budget with 15 to 20% extra, then plan ventilation (an exhaust fan vented outside), "
            "waterproofing behind any tile, good lighting at the mirror, storage and non-slip flooring. Order the "
            "vanity, tile and fixtures before demolition starts so the job doesn't stall.",
     "plan": "Think about the layout first, since keeping the toilet, shower and sink in place saves the most, then "
             "your budget plus 15 to 20% for surprises. Plan an exhaust fan vented outside, proper waterproofing "
             "behind tile, light at the mirror, enough storage, non-slip flooring, and whether you want a tub or a "
             "walk-in shower for the long term.",
     "time": "A full bathroom remodel usually takes three to six weeks of work once the materials are on site, while "
             "a cosmetic update with paint, a new vanity, fixtures, mirror and lighting can take a weekend to a week. "
             "Custom tile showers and moved plumbing add the most time.",
     "mistakes": "Skimping on waterproofing and ventilation, a fan that vents into the attic instead of outside, "
                 "slippery floor tile, too little storage, and lighting only from the ceiling, which casts shadows at "
                 "the mirror. Choose fixtures before the walls close up, and keep a matching tile reserve for repairs.",
     "diy": "Demolition, painting, a new vanity and toilet, and simple fixtures are reasonable DIY jobs. Leave "
            "waterproofing a tiled shower, moving plumbing and new electrical circuits to licensed pros, because "
            "mistakes there show up later as leaks and mold."},

    {"id": "basement_finish",
     "names": [r"(finish|finishing|finished|remodel|remodeling|remodelling|renovate|renovating|convert|converting|redo"
               r"|redoing|refinish|refinishing|update|updating|fix up|fixing up) ~(basement|basements|cellar)",
               r"basement (\w+ )?(remodel\w*|renovation\w*|reno|conversion|finishing|makeover|project)",
               r"unfinished basement"],
     "not": [r"(flood\w*|leak\w*|water in|wet|damp|smell\w*|musty|mold|mould)"],
     "words": "basement basements cellar walls floor concrete",
     "how": "Fix moisture first: look for leaks and damp spots, make sure gutters and the ground slope water away, and "
            "run a dehumidifier, because a finished basement over damp walls grows mold. Then check permits, plan "
            "egress windows for any bedroom, insulate the walls with rigid foam, frame with pressure-treated bottom "
            "plates, and use moisture-resistant drywall and waterproof vinyl plank flooring.",
     "plan": "Start with moisture: any dampness has to be solved before you build. Then think about permits, ceiling "
             "height (most codes want about 2.1 m, 7 feet), egress windows for bedrooms, where the furnace and water "
             "heater need access, insulation, lighting, and whether a bathroom is worth the plumbing cost.",
     "cost": "Finishing a basement typically runs about $20,000 to $50,000, roughly $25 to $50 a square foot, "
             "depending on size and finishes, and adding a bathroom often costs $10,000 or more on its own. Doing the "
             "framing, insulation, drywall and painting yourself can save a third or more.",
     "time": "A contractor usually finishes a basement in six to twelve weeks, including permits and inspections. "
             "Doing it yourself on weekends often takes several months.",
     "diy": "Many homeowners do the framing, insulation, drywall, painting and flooring themselves and hire licensed "
            "pros for the electrical, plumbing and HVAC, with permits and inspections along the way.",
     "mistakes": "Skipping the moisture fix, letting wood or regular drywall touch the concrete, forgetting egress "
                 "windows for a bedroom, boxing in the furnace or shut-off valves, too few outlets and lights, and no "
                 "permit, which can cause trouble when you sell."},
]
