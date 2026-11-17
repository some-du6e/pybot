"""Men's versions of the item rows in fashion.py: "I'm looking for new shoes for my husband. What's popular
right now?" gets loafers and retro sneakers, not ballet flats and kitten heels. Rank 3, so a row here beats
the item's rank-2 row whenever the message is about men. Asks about both men and women, and still-in asks
("are skinny jeans still in for guys?"), stay with fashion.py and its verdicts."""

_MEN = ["men", "mens", "man", "guy", "guys", "male", "gentleman", "gentlemen", "husband", "boyfriend", "dad",
        "father", "brother", "menswear", "groom", "groomsmen"]
_NOT = ["women", "womens", "woman", "ladies", "lady", "girls", "girl", "female", "wife", "girlfriend", "unisex",
        "still", "anymore", "any more", "out of style", "out of fashion", "outdated", "dated", "comeback",
        "coming back", "back in style", "in or out", "passe", "man made",
        # "boyfriend jeans", "a boyfriend blazer": relaxed women's cuts named after him
        "boyfriend jean*", "boyfriend fit*", "boyfriend style*", "boyfriend cut*", "boyfriend blazer*",
        "boyfriend shirt*", "boyfriend cardigan*", "boyfriend sweater*", "boyfriend tee*", "boyfriend t shirt*"]

TRENDS = [
    {"id": "fashion.mens_shoes", "rank": 3,
     "any": ["shoe", "shoes", "footwear", "loafer*", "dress shoe*", "sandal*", "slides"],
     "also": [_MEN],
     "not": _NOT + ["running shoe*", "horse*", "shoe rack*"],
     "answer": "Lately the big men's shoes are retro sneakers like Adidas Sambas and Gazelles, New Balance 550s "
               "and Nike Dunks, penny and chunky-soled loafers, suede Chelsea and desert boots, and clean white "
               "leather sneakers. Brown suede loafers or a white leather sneaker go with jeans, chinos and even a "
               "casual suit.",
     "colors": "Lately the big colors in men's shoes are brown and tan suede, dark brown and black leather, and "
               "white or cream for sneakers, with burgundy and olive as the fashionable picks. Dark brown leather "
               "goes with navy, gray and khaki alike."},

    {"id": "fashion.mens_sneakers", "rank": 3,
     "any": ["sneaker*", "trainers", "tennis shoes", "kicks"],
     "also": [_MEN],
     "not": _NOT,
     "answer": "Lately the big men's sneakers are slim retro styles like Adidas Sambas, Gazelles and Spezials, New "
               "Balance 550s and 990s, Nike Dunks and Air Force 1s, and Onitsuka Tiger Mexico 66s, with clean white "
               "leather pairs as the forever classic. A white leather or suede low-top goes with jeans, chinos and "
               "shorts.",
     "colors": "Lately the big men's sneaker colors are white and off-white, gray, black-and-white retro styles and "
               "brown or tan suede, with green, burgundy and navy as the standout pops. Clean white leather goes "
               "with everything."},

    {"id": "fashion.mens_boots", "rank": 3,
     "any": ["boot", "boots", "chelsea boot*", "chukka*", "desert boot*", "work boot*", "cowboy boot*"],
     "also": [_MEN],
     "not": _NOT + ["boot camp", "boot up", "reboot", "car boot", "booting", "bootcut", "boot cut"],
     "answer": "Lately the big men's boots are suede and leather Chelsea boots, lace-up work boots like Red Wing "
               "and Timberland, chunky lug-sole boots, desert and chukka boots, and Western boots. A dark brown "
               "leather Chelsea or a classic work boot goes with jeans, chinos and even a casual suit.",
     "colors": "Brown in every shade is the big men's boot color lately: dark brown leather and tan or snuff suede, "
               "plus black for sleek Chelsea boots and burgundy or oxblood for something richer. Dark brown goes "
               "with every wash of denim."},

    {"id": "fashion.mens_jeans", "rank": 3,
     "any": ["jean", "jeans", "denim"],
     "also": [_MEN],
     "not": _NOT + ["jean jacket*", "denim jacket*", "denim skirt*", "jean skirt*"],
     "answer": "Lately men's jeans have relaxed: straight-leg and loose or baggy fits have taken over from skinny "
               "jeans, with tapered athletic cuts for bigger thighs and dark raw denim for a dressier look. A "
               "mid-blue straight leg, like Levi's 501s, with a slight break or a small cuff is the safest pick.",
     "colors": "Lately the big men's denim washes are mid and light vintage blues and dark indigo, with black and "
               "ecru as alternatives. Dark indigo dresses up best, while a mid-blue wash is the most casual and "
               "versatile."},

    {"id": "fashion.mens_tops", "rank": 3,
     "any": ["shirt", "shirts", "tee", "tees", "t shirt*", "top", "tops", "polo shirt*", "polos", "button down*",
             "button up*", "overshirt*", "henley*"],
     "also": [_MEN],
     "not": _NOT + ["top 10", "top ten", "top of", "on top", "top rated", "top picks", "laptop*", "tabletop*",
                    "desktop*", "rooftop*", "top up"],
     "answer": "Lately the big men's shirts are relaxed: boxy heavyweight tees, knit and terry polos, camp-collar "
               "shirts in linen or bold prints, overshirts and flannel shackets, and crisp oxford button-downs worn "
               "open over a tee. A heavyweight white tee and a light blue oxford go with everything.",
     "colors": "Lately the big colors in men's shirts are white, cream, light blue and navy for basics, with earthy "
               "brown, olive, sage and rust, plus blue-and-white stripes. White and light blue shirts suit almost "
               "every skin tone."},

    {"id": "fashion.mens_pants", "rank": 3,
     "any": ["pants", "trousers", "slacks", "chinos", "khakis", "cargo pants", "cargos"],
     "also": [_MEN],
     "not": _NOT + ["sweatpant*"],
     "answer": "Lately men's trousers have relaxed: pleated and wide straight-leg trousers, relaxed chinos, cargo "
               "and carpenter pants, and drawstring linen pants for summer, worn full or cropped just above a "
               "loafer. Pleated gray wool trousers or straight khaki chinos are the easiest current buys.",
     "colors": "Lately the big colors in men's trousers are khaki, stone and cream, olive, brown and charcoal, with "
               "navy and gray for tailoring. Khaki and olive chinos go with nearly every shirt and jacket."},

    {"id": "fashion.mens_jewelry", "rank": 3,
     "any": ["jewelry", "jewellery", "necklace*", "chain", "chains", "bracelet*", "rings", "ring", "signet*",
             "earring*", "pendant*"],
     "also": [_MEN],
     "not": _NOT + ["boxing ring*", "phone ring*", "ring light*", "doorbell*", "onion ring*", "ring tone*",
                    "ringtone*", "engagement ring*", "wedding ring*", "wedding band*", "bike chain*",
                    "chain saw*", "chainsaw*", "supply chain*", "food chain*", "chain store*", "chain restaurant*"],
     "answer": "Lately men's jewelry is about a few simple pieces: a thin gold or silver chain, a signet ring, "
               "beaded or leather bracelets, a chunky silver ring and small hoops or studs. One chain and a ring in "
               "the same metal as your watch is the easy everyday combination.",
     "colors": "Silver and gold are both big in men's jewelry lately, and mixing them is fine, with black onyx or "
               "turquoise beads for color. Matching the metal to your watch and belt buckle looks most polished."},

    {"id": "fashion.mens_bags", "rank": 3,
     "any": ["bag", "bags", "tote*", "backpack*", "crossbody", "messenger bag*", "briefcase*", "sling bag*",
             "duffel*", "weekender*"],
     "also": [_MEN],
     "not": _NOT + ["sleeping bag*", "tea bag*", "bean bag*", "punching bag*", "trash bag*", "garbage bag*",
                    "plastic bag*", "diaper bag*", "gym bag*", "golf bag*", "camera bag*", "bag of"],
     "answer": "Lately the big men's bags are leather or canvas totes, minimalist backpacks from brands like "
               "Bellroy, Herschel and Peak Design, crossbody sling bags, and classic leather briefcases or "
               "messenger bags for work. A dark leather or waxed canvas bag works for the office and the weekend.",
     "colors": "Lately the big colors for men's bags are dark brown and tan leather, black, and olive, navy or "
               "khaki canvas. Dark brown leather goes with nearly everything."},

    {"id": "fashion.mens_swimwear", "rank": 3,
     "any": ["swimsuit*", "swimwear", "swim trunks", "swim shorts", "bathing suit*", "board shorts", "trunks"],
     "also": [_MEN],
     "not": _NOT,
     "answer": "Lately the big men's swimwear is short retro swim trunks with a 5- to 7-inch inseam in solid "
               "colors, stripes or small prints, plus longer board shorts for surfing and tailored trunks from "
               "brands like Orlebar Brown and Vilebrequin. Pick trunks that hit mid-thigh and dry quickly.",
     "colors": "Lately the big colors in men's swim trunks are navy, sage, sky blue and terracotta, with retro "
               "stripes and small prints. Navy or a soft green suits most skin tones."},

    {"id": "fashion.mens_activewear", "rank": 3,
     "any": ["athleisure", "activewear", "workout clothes", "gym clothes", "gym wear", "athletic wear",
             "workout outfit*", "gym outfit*", "sportswear", "running clothes"],
     "also": [_MEN],
     "not": _NOT,
     "answer": "Lately men's activewear is clean and relaxed: lined training shorts with a 5- to 7-inch inseam, "
               "tapered joggers, fitted performance tees and quarter-zips, with Vuori, Lululemon, Nike, On and "
               "Gymshark as popular brands. A neutral matching set in black, gray or olive looks put together in "
               "and out of the gym.",
     "colors": "Lately the big colors in men's activewear are black, charcoal and heather gray, with olive, navy "
               "and sand, often in one color head to toe."},

    {"id": "fashion.mens_blazers", "rank": 3,
     "any": ["blazer*", "sport coat*", "sports coat*", "suit jacket*"],
     "also": [_MEN],
     "not": _NOT,
     "answer": "Lately men's blazers are softer and more relaxed: unstructured or lightly padded jackets in navy, "
               "brown, olive or tweed, double-breasted cuts, and knit or linen blazers for summer, worn over a tee, "
               "a knit polo or a shirt. An unstructured navy blazer is the most versatile buy.",
     "colors": "Lately the big blazer colors for men are navy, brown and olive, with gray tweed and cream or tan "
               "linen for summer. A navy blazer goes with gray, khaki and jeans."},
]
