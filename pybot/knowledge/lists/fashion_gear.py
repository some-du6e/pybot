"""Fashion: bags, boots and clothes named after a sport or a use that the general rows answered with
another thing ("a new camera bag" got camera models, "a gym bag" a workout plan, "a golf shirt" oxford
button-downs, "a football jersey" nothing). Each row's name is two words, so it outranks the
one-word row (shirts, jackets, boots, bags) by specificity."""

LISTS = [
    {"id": "fashion.jerseys",
     "any": ["jersey", "jerseys", "football shirt*", "soccer shirt*", "throwback jersey*", "retro jersey*"],
     "not": ["new jersey", "jersey city", "jersey shore", "jersey cow*", "jersey fabric", "cotton jersey",
             "jersey knit", "jersey sheet*", "worth", "value", "signed", "autograph*", "memorabilia", "frame*"],
     "answers": ["Popular jerseys are official team jerseys from Nike (NFL and NBA), Adidas and Puma (soccer clubs) and "
                 "Fanatics, plus retro and throwback designs from Mitchell & Ness. Authentic or elite versions cost "
                 "the most; replica or fan versions are cheaper, lighter and fit more loosely."]},
    {"id": "fashion.board_shorts",
     "any": ["board shorts", "boardshorts", "surf shorts"],
     "answers": ["Popular board shorts come from Quiksilver, Billabong, Patagonia (the Wavefarer) and Vissla, in quick-"
                 "dry stretch fabric with a secure lace-up fly; 17- to 20-inch outseams are the surf classic, and "
                 "shorter hybrid styles double as everyday shorts."]},
    {"id": "fashion.camera_bags",
     "any": ["camera bag*", "camera backpack*", "camera sling*", "camera case*"],
     "answers": ["Popular camera bags are padded slings like the Peak Design Everyday Sling, camera backpacks from Peak "
                 "Design, Lowepro and Think Tank, messenger-style shoulder bags, and padded inserts that turn any tote "
                 "into a camera bag. Pick one with adjustable dividers and quick side access."]},
    {"id": "fashion.diaper_bags",
     "any": ["diaper bag*", "nappy bag*", "changing bag*", "baby bag*"],
     "answers": ["Popular diaper bags are backpack styles like the Skip Hop Forma and Freshly Picked, roomy totes from "
                 "Petunia Pickle Bottom and JuJuBe, and convertible bags from Itzy Ritzy. Look for a wipeable lining, "
                 "insulated bottle pockets, a changing pad and stroller straps; a backpack keeps your hands free."]},
    {"id": "fashion.gym_bags",
     "any": ["gym bag*", "gym duffel*", "gym duffle*", "workout bag*", "sports bag*", "duffel bag for the gym"],
     "answers": ["Popular gym bags are duffels like the Nike Brasilia, Adidas Defender and Under Armour Undeniable, plus "
                 "backpacks like Lululemon's City Adventurer. Look for a separate shoe compartment, a wet pocket for "
                 "sweaty clothes and a bottle sleeve; a 30- to 40-liter duffel fits most gym days."]},
    {"id": "fashion.golf_shirts",
     "any": ["golf shirt*", "golf polo*", "golf top*", "golf apparel", "golf clothes", "golf clothing"],
     "answers": ["Popular golf shirts are moisture-wicking polos from Nike, Adidas, Peter Millar, Travis Mathew and "
                 "Lululemon, plus knit polos and quarter-zips for cooler rounds. Look for stretchy, breathable fabric "
                 "with UPF sun protection and a collar, which most courses still require."]},
    {"id": "fashion.ski_jackets",
     "any": ["ski jacket*", "ski coat*", "snowboard jacket*", "ski pants", "ski bib*", "snow pants", "ski wear",
             "skiwear", "ski clothes"],
     "answers": ["Popular ski jackets come from Arc'teryx, Patagonia, The North Face, Helly Hansen and Columbia, with "
                 "Decathlon's Wedze line for a tight budget. Look for a waterproof rating of 10,000 mm or more, taped "
                 "seams, pit zips, a powder skirt and a helmet-friendly hood; a shell over layers is the most "
                 "versatile."]},
    {"id": "fashion.rain_boots",
     "any": ["rain boot*", "rainboot*", "wellies", "wellington boot*", "rubber boot*", "duck boot*"],
     "answers": ["Popular rain boots are Hunter's tall and short wellies, Bogs, Sorel and Kamik for warmth and grip, "
                 "L.L.Bean's duck boots, and rubber Chelsea boots from Blundstone and Joules for city wear. Pick "
                 "natural rubber with a good tread and room for thick socks."]},
    {"id": "fashion.snow_boots",
     "any": ["snow boot*", "winter boot*", "insulated boot*"],
     "answers": ["Popular snow boots are the Sorel Caribou and Joan of Arctic, The North Face Chilkat, Columbia "
                 "Bugaboot, Kamik and Ugg's Adirondack, with Merrell and Keen for winter hikes. Look for a waterproof "
                 "shell, insulation rated for your cold, a grippy lug sole and a gusseted tongue that keeps snow out."]},
]
