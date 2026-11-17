"""House parts, furnishings, floors and outdoor things by aspect, for pybot/modules/home_things.py
(task #80).

Cells: care, problems, lifespan, clean. Leave a cell out when a knowledge entry already answers it:
roof lifespans and leaks (rooms.py), gutter cleaning, hardwood and deck care, rug and carpet cleaning,
mattress lifespans (routines.py), sofa cleaning (cleaning.py).
"""

THINGS = [
    {"id": "roof", "names": ["roof", "roofs", "shingle roof", "metal roof", "tile roof"],
     "not": ["roof of my mouth", "roof of your mouth", "roof of the mouth", "roof of his mouth", "roof of her mouth",
             "roof rack", "roof box", "sunroof", "through the roof", "raise the roof", "hit the roof", "one roof",
             "same roof", "roof top tent", "rooftop", "car roof"],
     "problems": "The commonest roof problems are missing, curling or cracked shingles, damaged flashing around the "
                 "chimney, vents and skylights (the usual source of leaks), clogged gutters that push water under the "
                 "edge, and moss or ice dams. Check it from the ground with binoculars after big storms, and call a "
                 "roofer for any leak, since water in the attic spreads fast.",
     "clean": "Brush or blow off leaves and debris, and treat moss or black algae streaks with a roof cleaner or a mix "
              "of water and oxygen bleach, letting the rain rinse it off. Never pressure wash shingles, since it strips "
              "their granules, and hire a pro for steep roofs; zinc or copper strips along the ridge keep moss from "
              "coming back."},
    {"id": "gutters", "names": ["gutter", "gutters", "rain gutters", "guttering"],
     "not": ["gutter ball", "in the gutter", "gutter press", "gutter oil", "bowling"],
     "lifespan": "Aluminum and vinyl gutters usually last about 20 years, galvanized steel 20 to 30 and copper 50 or "
                 "more. Sagging, rust spots, cracks, peeling paint or water spilling over the sides even when they're "
                 "clean are signs it's time to replace them."},
    {"id": "windows", "names": ["window", "windows", "house windows", "double pane windows", "vinyl windows",
                                "wood windows", "sash windows"],
     "not": ["windows 7", "windows 8", "windows 10", "windows 11", "windows xp", "windows vista", "windows update",
             "windows updates", "microsoft", "windows pc", "windows laptop", "windows computer", "windows os",
             "operating system", "windows defender", "windows key", "laptop", "computer", "pc", "car window",
             "car windows", "window seat", "drive through window", "time window", "browser", "pop up", "shop window",
             "store window", "window shopping", "software", "app"],
     "care": "Wash the glass and wipe the frames a couple of times a year, vacuum grit out of the tracks and spray them "
             "with silicone lubricant so sashes slide easily, and check the caulk and weatherstripping each fall, "
             "replacing any that's cracked. Clear the weep holes at the bottom of the frame so water drains, and touch "
             "up paint on wood frames before rot sets in.",
     "problems": "The usual window problems are drafts (worn weatherstripping or cracked caulk, both cheap fixes), "
                 "condensation on the inside (high indoor humidity, so run fans or a dehumidifier), fog between the "
                 "panes (a failed seal, so the glass unit needs replacing) and sashes that stick (dirty tracks or "
                 "paint, so clean and lubricate them). Soft or rotting wood on a frame needs repair before it spreads.",
     "lifespan": "Vinyl windows usually last about 20 to 40 years, wood ones 30 or more with regular painting, and "
                 "aluminum and fiberglass 30 to 50. Drafts you can't seal, fog between the panes, rotting frames or "
                 "sashes that won't stay open are signs it's time to replace them."},
    {"id": "lock", "names": ["door lock", "door locks", "deadbolt", "deadbolts", "front door lock", "lock cylinder"],
     "care": "Lubricate your locks once or twice a year with powdered graphite or a dry PTFE spray in the keyhole, "
             "tighten the screws on the handles and strike plate, and make sure the deadbolt slides fully into its "
             "hole without pushing on the door. Cut new copies from the original key, since copies of copies wear "
             "the pins.",
     "problems": "A sticking lock usually just needs lubricating: puff powdered graphite or spray a dry PTFE lubricant "
                 "into the keyhole, then work the key in and out a few times, and skip oil or WD-40, which collect "
                 "grit. If the deadbolt only binds when the door is shut, it's rubbing the strike plate, so tighten "
                 "the hinge screws or file the strike opening; a worn key is worth recutting from the original."},
    {"id": "mattress", "names": ["mattress", "memory foam mattress", "hybrid mattress", "spring mattress"],
     "not": ["air mattress", "inflatable mattress"],
     "care": "Rotate it head to foot every three to six months, use a washable waterproof protector, and vacuum it "
             "with an upholstery attachment every few months. Make sure the base gives firm, even support (slats no "
             "more than about 3 inches or 7 cm apart for foam), and let it air out with the sheets off now and then.",
     "problems": "Sagging or a body-shaped dip usually means the mattress is worn out or the base isn't supporting it, "
                 "so check the slats or box spring and rotate it. Sleeping hot is common with memory foam, which a "
                 "breathable topper or cooling protector helps, and waking up stiff on a mattress over 7 to 10 years "
                 "old means it's time for a new one.",
     "clean": "Strip the bed and vacuum the mattress with an upholstery attachment, then dab stains with a cloth "
              "dampened in mild soapy water or an enzyme cleaner, without soaking it. Sprinkle baking soda over the "
              "whole surface, leave it a few hours, vacuum it off, and put a washable protector on it.",
     "buy": "Choose by how you sleep: side sleepers usually need soft to medium to cushion the shoulders and "
            "hips, back sleepers medium-firm, and stomach sleepers firmer. Memory foam isolates motion, "
            "innerspring and hybrids sleep cooler and bouncier, and latex lasts longest. Pick one with at least "
            "a 100-night trial and a 10-year warranty, since the real test is sleeping on it for a few weeks."},
    {"id": "sofa", "names": ["sofa", "couch", "sectional", "loveseat", "settee", "sectional sofa", "leather sofa",
                             "leather couch"],
     "not": ["couch potato", "couch to 5k", "couch surfing", "couchsurfing"],
     "care": "Vacuum it weekly with an upholstery brush, flip and rotate the seat cushions every couple of weeks so "
             "they wear evenly, and blot spills right away. Keep it out of direct sun to stop fading, check the "
             "cleaning code on the tag (W, S, W/S or X) before using any cleaner, and condition leather every 6 to "
             "12 months.",
     "problems": "Sagging seats usually come from flattened cushion foam, which you can replace or wrap in new "
                 "batting, or from broken webbing or springs underneath. Pilling fabric comes off with a fabric "
                 "shaver, a squeaky or wobbly frame often just needs the leg and bracket screws tightened, and "
                 "cracking leather needs conditioning before it gets worse.",
     "lifespan": "A good sofa usually lasts about 7 to 15 years: one with a hardwood frame and quality springs can go "
                 "20 or more, while budget foam-and-particleboard sofas often sag within 5. New cushion foam or "
                 "reupholstering can give a solid frame years more."},
    {"id": "rug", "names": ["rug", "area rug", "wool rug", "jute rug", "persian rug", "oriental rug"],
     "not": ["rug burn", "rug rat", "rug rats", "pull the rug", "under the rug"],
     "care": "Vacuum it weekly, and the back now and then, rotate it every few months so it wears and fades evenly, "
             "and put a rug pad underneath so it doesn't slide or wear against the floor. Blot spills right away, and "
             "have a wool or handmade rug professionally cleaned every one to two years.",
     "problems": "Curling corners flatten with a rug pad, rug tape or a few days under heavy books after rolling the "
                 "corner the other way. A new wool rug sheds for a few months, which regular vacuuming takes care of; "
                 "a sliding rug needs a non-slip pad, and fading means it needs rotating or moving out of direct sun.",
     "buy": "Size comes first: in a living room, get one big enough for at least the front legs of every seat "
            "(often 8 by 10 feet), and under a dining table one that reaches about 24 inches past the chairs. "
            "Then choose the material: wool is durable and hides dirt, synthetics are cheap and easy to clean, "
            "and cotton or jute suit quieter rooms. Add a rug pad so it doesn't slip."},
    {"id": "carpet", "names": ["carpet", "carpeting", "wall to wall carpet"],
     "not": ["red carpet", "magic carpet", "carpet bombing", "carpet python", "carpet beetle", "carpet beetles"],
     "care": "Vacuum busy areas twice a week and the rest weekly, blot spills right away instead of rubbing, and use "
             "doormats and a no-shoes rule to keep grit out. Have it deep cleaned every 12 to 18 months, move "
             "furniture now and then so it doesn't crush the same spots, and put coasters under heavy pieces.",
     "problems": "Dents from furniture lift with an ice cube left to melt in the dent, then fluffing the pile with a "
                 "fork. Ripples or buckling mean it needs re-stretching by an installer, snags should be trimmed with "
                 "scissors rather than pulled, and a musty smell after cleaning usually means it stayed wet too long.",
     "lifespan": "Carpet usually lasts about 5 to 15 years: nylon tends to last longest, polyester and cheaper carpet "
                 "shows wear in 5 to 8 years, and stairs and hallways go first. Matting that won't vacuum up, stains "
                 "and smells that keep coming back, or worn-out padding mean it's time to replace it.",
     "buy": "Pick the fiber first: nylon is the most durable and best for busy areas, polyester is soft, "
            "stain-resistant and cheaper but crushes sooner, and wool is natural and long-lasting but costs "
            "more. Look for dense pile (bend a sample back: the less backing you see, the better), stain "
            "protection if you have kids or pets, and a good pad, which makes any carpet feel and wear better."},
    {"id": "hardwood", "names": ["hardwood floor", "hardwood floors", "hardwood flooring", "hardwood", "wood floor",
                                 "wood floors", "wooden floor", "wooden floors", "engineered hardwood"],
     "problems": "Scratches in the finish can be hidden with a wood stain marker or a light buff and recoat, and gaps "
                 "between boards in winter are normal and usually close when the humidity returns (keep it around 35 "
                 "to 55 percent). Cupping or buckling means moisture underneath, so find the leak or damp first; dull, "
                 "worn areas usually need a screen and recoat rather than full sanding.",
     "lifespan": "Solid hardwood floors can last 50 to 100 years because they can be sanded and refinished many "
                 "times, usually every 10 to 20 years, while engineered hardwood lasts about 20 to 30. A screen and "
                 "recoat every few years keeps the finish from wearing through."},
    {"id": "tile", "names": ["tile floor", "tiled floor", "floor tile", "ceramic tile", "porcelain tile",
                             "bathroom tile", "kitchen tile", "tile", "tiles", "grout"],
     "not": ["roof tile", "roof tiles", "scrabble", "mahjong", "game", "puzzle", "tile roof"],
     "care": "Sweep or vacuum often so grit doesn't scratch the glaze, mop with warm water and a pH-neutral cleaner, "
             "and keep vinegar and bleach off natural stone. Seal cement grout every year or two so it resists "
             "stains, and wipe up spills and dry wet floors so the grout doesn't discolor.",
     "problems": "Dirty or stained grout usually comes clean with a baking soda and hydrogen peroxide paste and a stiff "
                 "brush, while crumbling or cracked grout should be scraped out and redone. A hollow sound when you "
                 "tap a tile means it has come loose, and a cracked tile can be chipped out and replaced on its own if "
                 "you have a spare.",
     "clean": "Sweep or vacuum, then mop with warm water and a little dish soap or a pH-neutral tile cleaner, changing "
              "the water when it gets dirty. Scrub the grout lines with a baking soda paste (hydrogen peroxide for "
              "stains) and a stiff brush, rinse, and dry the floor with a microfiber cloth so it doesn't streak.",
     "lifespan": "Ceramic and porcelain tile floors can last 50 years or more, so the grout usually goes first: "
                 "it may need resealing every year or two and regrouting after 10 to 15 years. Cracked tiles "
                 "can be replaced one at a time if you keep a few spares."},
    {"id": "deck", "names": ["deck", "decks", "wood deck", "wooden deck", "composite deck", "decking"],
     "not": ["deck of cards", "card deck", "tarot", "deck builder", "deckbuilding", "slide deck", "pitch deck",
             "presentation", "powerpoint", "on deck", "ship", "cruise", "skateboard", "tape deck", "flight deck",
             "hands on deck", "magic the gathering", "commander deck", "pokemon", "yugioh", "cards"],
     "problems": "Gray, weathered boards just need cleaning and resealing, but soft or spongy spots mean rot, so poke "
                 "them with a screwdriver and replace any board that gives. Swap raised nails for deck screws, sand "
                 "down splinters, and fix a wobbly railing or a loose board where the deck meets the house right "
                 "away, since that's where decks fail.",
     "lifespan": "A pressure-treated wood deck usually lasts about 15 to 20 years, cedar or redwood 15 to 25, and "
                 "composite 25 to 30 or more. Cleaning and resealing wood every two to three years and replacing "
                 "rotten boards early adds years."},
    {"id": "mower", "names": ["lawn mower", "lawnmower", "mower", "riding mower", "push mower", "ride on mower",
                              "robot mower", "robotic mower", "gas mower", "electric mower"],
     "problems": "If a lawn mower won't start, check for old gas first (drain it and refill with fresh fuel), then a "
                 "dirty air filter, a fouled spark plug and, on a push mower, the oil level and the safety handle. If "
                 "it starts and dies, the carburetor is probably clogged from stale fuel, a ragged cut means the "
                 "blade needs sharpening, and lots of smoke usually means too much oil or a mower that was tipped.",
     "lifespan": "A gas push mower usually lasts about 8 to 10 years, a riding mower 10 to 15, and a battery mower "
                 "around 10, with a battery that needs replacing every 3 to 5 years. Fresh fuel, a sharp blade, a "
                 "yearly oil change and a clean air filter keep one going longer."},
    {"id": "fireplace", "names": ["fireplace", "wood burning fireplace", "gas fireplace", "wood stove",
                                  "wood burning stove", "wood burner", "log burner", "pellet stove"],
     "care": "Have the chimney inspected once a year and swept when needed, burn only dry, seasoned hardwood (never "
             "trash or treated wood), and clear out the ash once it builds up past an inch or so under the grate. "
             "Close the damper when it's not in use, use a screen, and have a gas fireplace's burner, pilot and glass "
             "checked each year.",
     "problems": "Smoke coming into the room usually means the damper isn't fully open, the chimney is cold (warm the "
                 "flue with a rolled-up newspaper first) or the flue is blocked or dirty. A fire that smolders usually "
                 "has damp wood, and a gas fireplace that won't light usually has a pilot or thermocouple fault that "
                 "a technician should check.",
     "clean": "Once it's completely cold, at least 12 hours after a fire, shovel the ash into a metal bucket, sweep "
              "the firebox and scrub soot with a paste of baking soda and water or a fireplace cleaner. Wipe glass "
              "doors with damp newspaper dipped in the ash or a fireplace glass cleaner, and leave the chimney to a "
              "professional sweep."},
    {"id": "chimney", "names": ["chimney", "chimneys"],
     "not": ["chimney sweep job", "smokes like a chimney"],
     "care": "Have the chimney inspected once a year and swept when there's about an eighth of an inch (3 mm) of soot "
             "or creosote. Fit a chimney cap to keep out rain and animals, check the crown and bricks for cracks, "
             "and burn only dry, seasoned wood to cut creosote build-up.",
     "clean": "Hire a certified chimney sweep for a full cleaning, ideally once a year before the burning season, "
              "since creosote is flammable and hard to remove safely without the right brushes and vacuum. Between "
              "visits, burn dry hardwood and keep the firebox clear of ash."},
    {"id": "siding", "names": ["siding", "vinyl siding", "wood siding", "house siding", "fiber cement siding"],
     "care": "Wash the siding once a year with a soft brush on an extension pole and water with a little mild soap, "
             "rinsing from the top down. Check for cracks, loose pieces and gaps around windows and doors, recaulk "
             "where needed, keep plants trimmed back from it, and repaint wood siding every 5 to 10 years.",
     "clean": "Wet it with a garden hose, scrub from the bottom up with a soft brush and water with a little dish soap "
              "or a siding cleaner, then rinse from the top down. Add oxygen bleach for mildew; a pressure washer on a "
              "low setting is fine for vinyl if you spray straight on, never up under the laps.",
     "lifespan": "Vinyl siding usually lasts about 20 to 40 years, fiber cement 30 to 50, and wood 20 to 40 "
                 "with repainting every 5 to 10 years. Warping, cracks, soft spots, peeling paint inside the "
                 "house or rising energy bills are signs it needs replacing."},
    {"id": "driveway", "names": ["driveway", "asphalt driveway", "concrete driveway", "gravel driveway"],
     "care": "Sweep it and hose off dirt now and then, clean oil spots quickly, and fill cracks as soon as they appear "
             "so water can't widen them. Seal asphalt every two to three years and concrete every few years with a "
             "penetrating sealer, and use sand rather than rock salt on concrete in winter.",
     "problems": "Small cracks can be filled with a crack filler, and potholes in asphalt with cold patch tamped in "
                 "firmly. Wide cracks, sinking slabs or crumbling edges usually mean water underneath or a weak base, "
                 "and a sunken concrete slab can often be lifted by mudjacking instead of being replaced.",
     "clean": "Sweep it, soak up fresh oil spots with cat litter or baking soda, and scrub old ones with a degreaser or "
              "dish soap and a stiff brush. A pressure washer and degreaser work on concrete, but use a garden hose "
              "and push broom on asphalt, which a strong pressure washer can damage.",
     "lifespan": "An asphalt driveway usually lasts about 15 to 20 years, a concrete one 25 to 40, and pavers "
                 "can go 40 or more if the base is good. Sealing asphalt every few years and filling cracks "
                 "early keeps water from breaking it up."},
    {"id": "patio", "names": ["patio", "paver patio", "concrete patio", "stone patio", "pavers"],
     "not": ["patio door", "patio doors", "patio furniture", "patio heater", "patio umbrella", "patio set"],
     "clean": "Sweep it, then scrub with warm water, a little dish soap and a stiff broom, and rinse well. For moss and "
              "green algae use oxygen bleach or a patio cleaner, or a pressure washer on a wide fan setting for "
              "concrete and pavers; afterwards top up the sand in paver joints and seal them every few years to keep "
              "weeds out."},
    {"id": "fence", "names": ["fence", "wood fence", "wooden fence", "vinyl fence", "chain link fence",
                              "privacy fence", "picket fence"],
     "not": ["on the fence", "fencing class", "fencing lessons", "epee", "sabre"],
     "problems": "A leaning fence usually has a rotted or loose post, which needs resetting in fresh concrete or "
                 "bracing with a steel post repair spike. Loose or cracked boards can be refastened with exterior "
                 "screws or swapped out, a sagging gate needs an anti-sag kit or a diagonal brace, and gray, splintering "
                 "wood needs cleaning and a fresh coat of stain or sealer.",
     "lifespan": "A pressure-treated wood fence usually lasts about 15 to 20 years, cedar 15 to 30, vinyl 20 to "
                 "30 or more, chain link 15 to 20 and aluminum or wrought iron decades. Staining wood every few "
                 "years and keeping soil and sprinklers off the bottom boards adds years."},
    {"id": "grill", "names": ["grill", "gas grill", "charcoal grill", "bbq grill", "barbecue grill", "pellet grill",
                              "propane grill"],
     "not": ["grill me", "grilled cheese", "dental grill", "grillz"],
     "problems": "If a gas grill won't light, check the propane level, then reset the regulator: turn everything off, "
                 "disconnect the tank for a minute, reconnect it and open the valve slowly. Low flames usually mean a "
                 "tripped regulator or clogged burner tubes, uneven heat a dirty burner, and if you smell gas, shut it "
                 "off and brush soapy water on the connections to find the leak.",
     "clean": "Heat the grill on high for 10 to 15 minutes to burn off residue, then scrub the grates with a grill "
              "brush or a ball of foil. Every few months, soak the grates and flavorizer bars in hot soapy water, "
              "scrape out the grease tray and brush the burner holes clear; on a charcoal grill, empty the ash before "
              "each cook."},
]
