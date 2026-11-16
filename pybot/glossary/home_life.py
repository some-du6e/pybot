"""Home and everyday life terms: household objects and tools, home and energy, family
relationships, pets, fashion and shopping."""

TERMS = [
    # everyday objects and tools
    {"term": "toaster",
     "def": "A toaster is a small kitchen appliance that browns slices of bread using hot electric coils. You drop the "
            "bread into the slots, set the browning dial, and it pops up when done, usually in 2 to 4 minutes.",
     "use": "A toaster is used to toast slices of bread, bagels, English muffins and frozen waffles, browning them on "
            "both sides with hot electric coils in 2 to 4 minutes. Never use a metal knife to fish out stuck bread "
            "while it's plugged in."},
    {"term": "toaster oven",
     "def": "A toaster oven is a small countertop oven that can toast, bake, broil and reheat. It heats up faster than "
            "a full oven, so it's handy for small meals, leftovers and toasting bread or bagels.",
     "use": "A toaster oven is used for toasting, baking small batches, broiling and reheating leftovers, like crisping "
            "pizza or roasting a few vegetables, without heating up a big oven."},
    {"term": "hammer",
     "def": "A hammer is a hand tool with a heavy metal head on a handle, used for driving nails, tapping things into "
            "place and breaking things apart. A claw hammer also has a forked back for pulling nails out.",
     "use": "A hammer is used to drive nails into wood and walls, tap pieces into place, shape metal and break things "
            "apart. The forked claw on the back of a claw hammer pulls out bent or unwanted nails."},
    {"term": "screwdriver",
     "def": "A screwdriver is a hand tool for turning screws, with a handle and a metal shaft whose tip fits the screw "
            "head. The most common types are flathead (a single slot) and Phillips (a cross).",
     "use": "A screwdriver is used to tighten and loosen screws, in furniture, electronics, door hinges and battery "
            "covers. Match the tip to the screw head, flathead or Phillips, so it doesn't slip and strip the screw."},
    {"term": "wrench", "aka": ["spanner"],
     "def": "A wrench (called a spanner in British English) is a hand tool for gripping and turning nuts and bolts. An "
            "adjustable wrench fits many sizes, which makes it great for plumbing and bike repairs.",
     "use": "A wrench is used to tighten or loosen nuts and bolts, on bikes, furniture, car parts and plumbing fittings "
            "like the nut under a leaky sink."},
    {"term": "pliers",
     "def": "Pliers are a hand tool with two hinged jaws for gripping, bending and cutting wire or holding small "
            "things firmly. Needle-nose pliers reach tight spots.",
     "use": "Pliers are used to grip, twist, bend and cut wire, pull out nails or staples, and hold small parts steady "
            "in tight spots."},
    {"term": "tape measure", "aka": ["measuring tape"],
     "def": "A tape measure is a flexible ruler on a spool, usually metal and marked in inches and centimeters, that "
            "pulls out and snaps back. It measures rooms, furniture, fabric and anything too long for a ruler.",
     "use": "A tape measure is used to measure lengths too long for a ruler, like rooms, windows, furniture and "
            "fabric, before you buy, cut or hang anything."},
    {"term": "level", "aka": ["spirit level", "bubble level"],
     "sense": ["shelf", "picture", "hang", "hanging", "straight", "tool", "tools", "bubble", "spirit", "diy",
               "frame", "carpenter"],
     "def": "A level, or spirit level, is a tool with a small bubble in a liquid-filled tube. When the bubble sits "
            "between the lines, the surface is perfectly flat or upright, which is how you hang shelves and pictures "
            "straight."},
    {"term": "drill", "aka": ["power drill", "cordless drill"],
     "sense": ["holes", "hole", "tool", "tools", "wall", "screws", "bit", "bits", "diy", "cordless", "power",
               "wood", "buy"],
     "def": "A drill is a power tool with a spinning bit for boring holes and driving screws. A cordless drill-driver "
            "with a couple of batteries handles most jobs around the house, like hanging shelves or assembling "
            "furniture."},
    {"term": "carton",
     "def": "A carton is a box or container made of cardboard or coated paperboard, used to package and protect food "
            "and drinks such as milk, juice and eggs, as well as other goods.",
     "use": "A carton is used to package and protect things, especially food and drinks: milk and juice cartons are "
            "lined to stay leak-proof, and egg cartons cradle eggs so they don't crack."},
    {"term": "thermos", "aka": ["vacuum flask", "insulated bottle"],
     "def": "A thermos is an insulated bottle with a vacuum between two walls, which keeps drinks hot or cold for "
            "hours. A good one keeps coffee hot for about 12 hours and water cold for a day."},
    {"term": "blender",
     "def": "A blender is a kitchen appliance with spinning blades in a jar that purees and mixes food and drinks, "
            "for smoothies, soups, sauces and crushed ice.",
     "use": "A blender is used to make smoothies, milkshakes, soups, sauces, dips and crushed ice by whizzing food "
            "with fast spinning blades. Add the liquid first so the blades catch."},
    {"term": "food processor",
     "def": "A food processor is a kitchen appliance with interchangeable blades and discs that chops, slices, shreds, "
            "grates and purees food quickly. It's great for pesto, hummus, pie dough and grating cheese."},
    {"term": "microwave", "aka": ["microwave oven"],
     "def": "A microwave oven heats food with microwaves, which make the water molecules in food vibrate and heat up. "
            "It's quick for reheating leftovers, steaming vegetables and making popcorn; never put metal inside."},
    {"term": "slow cooker", "aka": ["crock pot", "crockpot"],
     "def": "A slow cooker, or Crock-Pot, is an electric pot that cooks food at a low temperature for hours, usually "
            "4 to 10. You add ingredients in the morning and come home to tender stews, chili or pulled pork."},
    {"term": "pressure cooker", "aka": ["instant pot", "instapot", "electric pressure cooker"],
     "def": "A pressure cooker is a sealed pot that traps steam, raising the pressure and temperature inside so food "
            "cooks up to three times faster. An Instant Pot is an electric version that also slow-cooks, sautés and "
            "makes rice and yogurt."},
    {"term": "air fryer",
     "def": "An air fryer is a countertop convection oven that blows very hot air around food in a basket, making it "
            "crispy like deep-fried food with a spoonful of oil or less. It's great for fries, wings, roasted "
            "vegetables and reheating."},
    {"term": "dishwasher",
     "def": "A dishwasher is a kitchen appliance that washes dishes with sprays of hot water and detergent, then "
            "rinses and dries them. Full loads and the eco setting save water compared with washing by hand."},
    {"term": "vacuum cleaner", "aka": ["hoover", "vacuum cleaners"],
     "def": "A vacuum cleaner sucks up dust and dirt from floors, carpets and furniture using an electric fan. Robot "
            "vacuums like the Roomba clean on their own on a schedule."},
    {"term": "robot vacuum", "aka": ["roomba", "robotic vacuum"],
     "def": "A robot vacuum is a small, round, self-driving vacuum cleaner that roams your floors on a schedule and "
            "returns to its dock to recharge. Many map your home and can be controlled from a phone app."},
    {"term": "thermostat",
     "def": "A thermostat is a device that controls your heating and cooling by switching them on and off to keep the "
            "temperature you set. Smart thermostats like Nest learn your schedule and can be adjusted from your phone."},
    {"term": "smart thermostat",
     "def": "A smart thermostat is a Wi-Fi thermostat, like Google Nest or Ecobee, that you control from your phone and "
            "that can learn your schedule, sense when you're away and cut heating and cooling bills by around 10%."},
    {"term": "smoke detector", "aka": ["smoke alarm"],
     "def": "A smoke detector is a device that senses smoke and sounds a loud alarm to warn of fire. Put one on every "
            "level of your home and outside bedrooms, test them monthly and replace them every 10 years."},
    {"term": "carbon monoxide detector", "aka": ["co detector", "carbon monoxide alarm"],
     "def": "A carbon monoxide detector sounds an alarm when it senses carbon monoxide, a poisonous gas with no color "
            "or smell that can leak from furnaces, boilers, gas stoves and cars. Every home with fuel-burning "
            "appliances should have one near the bedrooms."},
    {"term": "fire extinguisher",
     "def": "A fire extinguisher is a handheld canister that sprays a substance to put out small fires. Remember PASS: "
            "Pull the pin, Aim at the base of the fire, Squeeze the handle and Sweep side to side."},
    {"term": "humidifier",
     "def": "A humidifier is a device that adds moisture to the air, which helps with dry skin, sore throats and "
            "stuffy noses, especially in winter. Aim for 30 to 50% humidity and clean it often to prevent mold."},
    {"term": "dehumidifier",
     "def": "A dehumidifier pulls moisture out of the air, which helps prevent mold, mildew and musty smells in damp "
            "rooms like basements. Empty and clean its water tank regularly."},
    {"term": "air purifier",
     "def": "An air purifier is a device that filters dust, pollen, pet dander and smoke out of the air, usually with a "
            "HEPA filter. It helps people with allergies and asthma; pick one sized for your room."},
    {"term": "hepa filter", "aka": ["hepa"],
     "def": "A HEPA (high-efficiency particulate air) filter traps at least 99.97% of tiny particles like dust, pollen, "
            "pet dander and smoke. They're used in air purifiers and good vacuum cleaners."},
    {"term": "heat pump",
     "def": "A heat pump is an electric system that heats and cools a home by moving heat rather than making it: in "
            "winter it pulls warmth from the outside air or ground, and in summer it works like an air conditioner. "
            "It uses far less energy than electric heaters."},
    {"term": "insulation",
     "sense": ["home", "house", "attic", "walls", "energy", "heat", "heating", "bills", "warm", "cold", "loft"],
     "def": "Home insulation is material, like fiberglass, foam or cellulose, put in walls, attics and floors to slow "
            "heat escaping in winter and coming in during summer. It's one of the best ways to cut energy bills."},
    {"term": "energy efficiency",
     "def": "Energy efficiency means using less energy to do the same job, like LED bulbs that use about 75% less "
            "electricity than old bulbs, or a well-insulated house that needs less heating. It saves money and cuts "
            "pollution."},
    {"term": "led bulb", "aka": ["led bulbs", "led light", "led lights", "led"], "no_plural": True,
     "def": "An LED bulb makes light with light-emitting diodes. It uses about 75% less energy than an old incandescent "
            "bulb and lasts around 15 to 25 times longer, so it saves money quickly."},
    {"term": "feng shui",
     "def": "Feng shui is an ancient Chinese practice of arranging your home to create balance and good energy (chi). "
            "Common tips: keep entryways clear, place your bed where you can see the door, and let in natural light."},
    {"term": "minimalism", "aka": ["minimalist", "minimalist lifestyle"],
     "def": "Minimalism is living with fewer, more meaningful possessions and cutting out clutter, so you can focus on "
            "what matters. Many start by clearing one drawer or room at a time."},
    {"term": "konmari method", "aka": ["konmari", "marie kondo method"],
     "def": "The KonMari Method is Marie Kondo's decluttering system: tidy by category (clothes, books, papers, misc, "
            "sentimental), not room by room, and keep only things that \"spark joy.\""},
    {"term": "decluttering", "aka": ["declutter"],
     "def": "Decluttering is clearing out things you don't need or use, to make your home calmer and easier to clean. "
            "A simple rule: if you haven't used it in a year, donate, sell or recycle it."},
    {"term": "tiny house", "aka": ["tiny home", "tiny houses"],
     "def": "A tiny house is a very small home, usually under about 40 square meters (400 square feet), often on "
            "wheels, designed to use space cleverly with lofts and built-in storage."},
    # family
    {"term": "stepbrother", "aka": ["step brother", "stepbrothers"],
     "def": "A stepbrother is the son of your stepparent, the person your mom or dad married, from their earlier "
            "relationship. You're related by marriage rather than by blood; a half-brother, by contrast, shares one "
            "parent with you."},
    {"term": "stepsister", "aka": ["step sister"],
     "def": "A stepsister is the daughter of your stepparent from their earlier relationship. You're family through "
            "your parent's marriage, not by blood; a half-sister shares one biological parent with you."},
    {"term": "half brother", "aka": ["half-brother", "half brothers"],
     "def": "A half-brother is a brother who shares one parent with you, the same mother or the same father, but not "
            "both."},
    {"term": "half sister", "aka": ["half-sister", "half sisters"],
     "def": "A half-sister is a sister who shares one parent with you, the same mother or the same father, but not "
            "both."},
    {"term": "stepparent", "aka": ["step parent", "stepmother", "stepfather", "stepmom", "stepdad", "step mom",
                                   "step dad"],
     "def": "A stepparent is the person your mom or dad marries who isn't your biological parent: a stepmother or "
            "stepfather. Building that relationship slowly and with patience works best."},
    {"term": "blended family", "aka": ["stepfamily", "step family"],
     "def": "A blended family, or stepfamily, is one where parents bring children from previous relationships "
            "together, sometimes adding children of their own. Patience, family routines and one-on-one time help "
            "everyone adjust."},
    {"term": "nuclear family",
     "def": "A nuclear family is a household of two parents and their children living together, as opposed to an "
            "extended family that also includes grandparents, aunts, uncles or cousins."},
    {"term": "extended family",
     "def": "Extended family means relatives beyond parents and children: grandparents, aunts, uncles, cousins, nieces "
            "and nephews. In many cultures they live together or nearby and share childcare."},
    {"term": "cousin",
     "def": "A cousin is the child of your aunt or uncle. A second cousin is the child of your parent's cousin, and a "
            "first cousin once removed is your cousin's child (or your parent's cousin)."},
    {"term": "second cousin",
     "def": "A second cousin is someone who shares a set of great-grandparents with you: they're the child of your "
            "parent's first cousin."},
    {"term": "in laws", "aka": ["in-laws", "in law", "inlaws"], "no_plural": True,
     "def": "In-laws are the relatives of your spouse, like your mother-in-law (your spouse's mother), "
            "father-in-law, or brother- and sister-in-law."},
    {"term": "godparent", "aka": ["godparents", "godmother", "godfather"],
     "def": "A godparent is someone chosen by a child's parents, traditionally at a christening or baptism, to take a "
            "special interest in the child's upbringing and support them through life."},
    {"term": "sibling",
     "def": "A sibling is a brother or sister. Full siblings share both parents, half-siblings share one, and "
            "step-siblings are related through a parent's marriage."},
    {"term": "sibling rivalry",
     "def": "Sibling rivalry is the competition, jealousy and fighting between brothers and sisters, often over "
            "attention, toys or fairness. One-on-one time with each child and not comparing them help reduce it."},
    {"term": "only child",
     "def": "An only child is a child with no brothers or sisters. Only children often get more one-on-one time with "
            "parents and tend to be just as social as kids with siblings."},
    {"term": "foster care", "aka": ["foster parent", "foster family", "fostering"],
     "sense": ["child", "children", "kids", "family", "families", "adopt", "adoption", "parent", "parents", "care"],
     "def": "Foster care is when children who can't safely live with their own parents are cared for temporarily by "
            "approved foster families, while social services work toward returning them home or finding a permanent "
            "family."},
    {"term": "adoption", "sense": ["child", "children", "kids", "family", "families", "parent", "parents", "adopt",
                                   "baby", "legal"],
     "def": "Adoption is legally and permanently becoming the parent of a child who isn't your biological child, with "
            "all the same rights and responsibilities as birth parents."},
    {"term": "family tree", "aka": ["genealogy"],
     "def": "A family tree is a chart showing your relatives across generations: parents, grandparents, "
            "great-grandparents and how cousins connect. Sites like Ancestry and FamilySearch help trace it."},
    {"term": "heirloom", "aka": ["family heirloom", "family heirlooms", "heirlooms"],
     "def": "An heirloom is a valued object passed down through generations of a family, like a grandmother's ring, an "
            "old watch, a quilt, recipes or furniture."},
    {"term": "potluck", "aka": ["pot luck", "potluck dinner"],
     "def": "A potluck is a meal where every guest brings a dish to share. Coordinate who brings mains, sides, salads "
            "and desserts so you don't end up with five bowls of pasta salad."},
    {"term": "baby shower",
     "def": "A baby shower is a party held before a baby is born to celebrate the parents-to-be and give gifts for the "
            "baby, often with games, food and a registry."},
    {"term": "gender reveal", "aka": ["gender reveal party"],
     "def": "A gender reveal is a party where expecting parents share whether their baby is a boy or girl, often by "
            "cutting a cake with pink or blue inside or popping a balloon of colored confetti."},
    {"term": "quinceañera", "aka": ["quinceanera", "quinceaneras"],
     "def": "A quinceañera is a celebration of a girl's 15th birthday in Latin American cultures, marking her "
            "passage into womanhood, often with a church blessing, a formal dress, a waltz and a big party."},
    {"term": "bar mitzvah", "aka": ["bat mitzvah", "bar mitzvahs"],
     "def": "A bar mitzvah (for boys, at 13) or bat mitzvah (for girls, at 12 or 13) is the Jewish coming-of-age "
            "ceremony, where the young person reads from the Torah and becomes responsible for following Jewish law, "
            "usually followed by a celebration."},
    {"term": "anniversary", "aka": ["wedding anniversary"],
     "def": "An anniversary marks the date of a past event each year, most often a wedding. Traditional gifts go with "
            "the year: paper for the 1st, silver for the 25th, pearl for the 30th and gold for the 50th."},
    {"term": "family reunion",
     "def": "A family reunion is a gathering of relatives, often from far away, to reconnect, usually with a shared "
            "meal, games and old photos. Picking a date a year ahead helps more people come."},
    {"term": "empty nest", "aka": ["empty nest syndrome", "empty nester", "empty nesters"],
     "def": "Empty nest syndrome is the sadness or loneliness some parents feel when their children grow up and leave "
            "home. Staying in touch, picking up old hobbies and reconnecting with your partner help."},
    {"term": "co parenting", "aka": ["coparenting", "co-parenting"],
     "def": "Co-parenting is when separated or divorced parents share the job of raising their children, with "
            "consistent rules, a shared schedule and respectful communication."},
    {"term": "helicopter parenting", "aka": ["helicopter parent", "helicopter parents"],
     "def": "Helicopter parenting means hovering over a child and controlling or rescuing them too much, like doing "
            "their homework or settling every argument for them. It can make it harder for kids to build "
            "independence."},
    {"term": "gentle parenting",
     "def": "Gentle parenting focuses on empathy, respect and clear boundaries instead of punishment and fear: naming "
            "the child's feelings, explaining rules and staying calm while still saying no."},
    {"term": "screen time",
     "def": "Screen time is the time spent using phones, tablets, computers, TVs and game consoles. Guidelines suggest "
            "avoiding screens (except video chat) under about 18 months and keeping it around an hour a day of "
            "quality content for ages 2 to 5."},
    {"term": "allowance", "aka": ["pocket money"],
     "def": "An allowance is a regular amount of money parents give children, often weekly, to teach them to budget, "
            "save and make spending choices. A common guide is about $1 a week per year of age."},
    # pets
    {"term": "spaying", "aka": ["spay", "spayed", "neutering", "neuter", "neutered"],
     "def": "Spaying (for females) and neutering (for males) are routine surgeries that stop a pet from being able to "
            "have babies. They prevent unwanted litters and some cancers, and they reduce roaming and marking; most "
            "vets do it around 6 months of age."},
    {"term": "microchip", "aka": ["microchipping", "pet microchip"],
     "def": "A pet microchip is a tiny chip, about the size of a grain of rice, injected under the skin between the "
            "shoulder blades. A vet or shelter can scan it to find your contact details if your pet gets lost, so "
            "keep your info up to date."},
    {"term": "kibble",
     "def": "Kibble is dry pet food in small pellets, made for dogs and cats. It's convenient, stores well and helps "
            "clean teeth a little; look for a complete, balanced formula for your pet's age."},
    {"term": "litter box", "aka": ["litter tray", "cat litter"],
     "def": "A litter box is a tray filled with cat litter that indoor cats use as a toilet. Scoop it daily, keep one "
            "box per cat plus one extra, and put them in quiet spots."},
    {"term": "catnip",
     "def": "Catnip is a plant in the mint family whose oil makes many cats roll, rub, purr and play for about 10 "
            "minutes, before they lose interest for a while. It's harmless, and about a third of cats don't react "
            "to it."},
    {"term": "crate training", "aka": ["crate train", "crate"],
     "sense": ["dog", "dogs", "puppy", "puppies", "train", "training", "pet", "potty", "den"],
     "def": "Crate training teaches a dog to see a crate as a safe, cozy den. Introduce it slowly with treats and "
            "meals, never use it as punishment, and keep puppies' stays short, about their age in months plus one "
            "hour at most."},
    {"term": "positive reinforcement",
     "def": "Positive reinforcement means rewarding a behavior you want, with a treat, praise or play, right after it "
            "happens, so it happens more often. It's the most effective way to train dogs and works on kids too."},
    {"term": "clicker training",
     "def": "Clicker training uses a small device that makes a click sound to mark the exact moment a pet does "
            "something right, followed by a treat. The click makes it clear what's being rewarded."},
    {"term": "heartworm", "aka": ["heartworms", "heartworm disease"], "no_plural": True,
     "def": "Heartworm is a serious disease caused by parasitic worms that live in the heart and lungs of dogs (and "
            "sometimes cats), spread by mosquito bites. A monthly preventive medicine from your vet protects them."},
    {"term": "fleas", "aka": ["flea"], "no_plural": True,
     "def": "Fleas are tiny jumping insects that feed on the blood of pets and can cause itching, allergies and "
            "tapeworms. Monthly flea treatment from your vet and washing bedding hot keep them away."},
    {"term": "ticks", "aka": ["tick"], "no_plural": True,
     "sense": ["dog", "dogs", "cat", "cats", "pet", "pets", "bite", "bites", "lyme", "skin", "hiking", "woods",
               "grass", "remove"],
     "def": "Ticks are small, spider-like parasites that latch onto skin to feed on blood and can spread Lyme disease. "
            "Check pets and yourself after walks in tall grass, and pull ticks out with fine tweezers close to the "
            "skin."},
    {"term": "rescue dog", "aka": ["rescue dogs", "rescue animal", "rescue pet", "shelter dog"],
     "def": "A rescue dog is a dog adopted from a shelter or rescue group, often after being abandoned or given up. "
            "Many settle in beautifully within a few weeks to months; patience and routine help."},
    {"term": "service dog", "aka": ["service animal", "assistance dog"],
     "def": "A service dog is specially trained to do tasks for a person with a disability, like guiding someone who "
            "is blind or alerting before a seizure. Don't pet or distract one while it's working."},
    {"term": "emotional support animal", "aka": ["emotional support animals", "emotional support dog"],
     "def": "An emotional support animal is a pet that provides comfort to someone with a mental health condition. "
            "Unlike service dogs, they aren't trained for specific tasks."},
    {"term": "therapy dog", "aka": ["therapy dogs", "therapy animal"],
     "def": "A therapy dog is a calm, friendly dog trained to visit hospitals, schools and nursing homes to comfort "
            "people, often with its owner as a volunteer."},
    {"term": "purebred", "aka": ["pure bred", "pedigree"],
     "def": "A purebred animal has parents of the same breed, with known ancestry, like a Labrador whose parents were "
            "both Labradors. Mixed breeds are often healthier because of greater genetic diversity."},
    {"term": "hypoallergenic", "aka": ["hypoallergenic dog", "hypoallergenic dogs", "hypoallergenic cat"],
     "def": "Hypoallergenic pets are breeds that shed less and may cause fewer allergy symptoms, like poodles, bichons "
            "and Siberian cats. No dog or cat is completely allergen-free, though."},
    {"term": "deshedding", "aka": ["shedding season", "blowing coat"],
     "def": "Shedding is when pets lose old or damaged fur, heaviest in spring and fall for double-coated breeds. "
            "Brushing a few times a week with a deshedding tool keeps it under control."},
    # fashion and clothing
    {"term": "capsule wardrobe",
     "def": "A capsule wardrobe is a small collection of versatile clothes, often 30 to 40 pieces including shoes, "
            "that all mix and match. Neutral basics plus a few accent colors give lots of outfits from fewer items."},
    {"term": "athleisure",
     "def": "Athleisure is athletic-style clothing worn for everyday life, not just workouts: leggings, joggers, "
            "hoodies and sneakers. Brands like Lululemon and Nike made it a wardrobe staple."},
    {"term": "fast fashion",
     "def": "Fast fashion is cheap, trendy clothing produced quickly in huge amounts by brands like Shein, Zara and "
            "H&M. It makes trends affordable but creates lots of waste and pollution, so buying fewer, better pieces "
            "is the alternative."},
    {"term": "slow fashion", "aka": ["sustainable fashion", "ethical fashion"],
     "def": "Slow (sustainable) fashion means buying fewer, better-made clothes and keeping them longer, choosing "
            "secondhand, repairing and supporting brands that treat workers and the planet well."},
    {"term": "streetwear",
     "def": "Streetwear is casual style rooted in skate, surf and hip-hop culture: graphic tees, hoodies, sneakers, "
            "baggy pants and caps. Brands like Supreme, Stüssy and Nike are central to it."},
    {"term": "haute couture", "aka": ["couture"],
     "def": "Haute couture is high-end, custom-made fashion, hand-sewn to fit an individual client by famous Paris "
            "houses like Chanel and Dior. A single gown can take hundreds of hours."},
    {"term": "business casual",
     "def": "Business casual is office wear that's neat but relaxed: chinos or tailored trousers, a skirt, collared "
            "shirts, blouses or sweaters, and loafers or flats. No suit required, but skip ripped jeans and "
            "flip-flops."},
    {"term": "smart casual",
     "def": "Smart casual is a polished but relaxed dress code: dark jeans or chinos, a nice shirt or blouse, maybe a "
            "blazer, and clean shoes like loafers or leather sneakers."},
    {"term": "black tie", "aka": ["black tie dress code"],
     "def": "Black tie is a formal dress code for evening events: a tuxedo with a bow tie for men and a floor-length "
            "gown or very elegant cocktail dress for women."},
    {"term": "cocktail attire", "aka": ["cocktail dress", "cocktail dress code"],
     "def": "Cocktail attire is a semi-formal dress code: a knee-length or midi dress or a dressy jumpsuit, or a suit, "
            "usually with a tie optional."},
    {"term": "vintage clothing", "aka": ["vintage"],
     "sense": ["clothes", "clothing", "fashion", "style", "dress", "shop", "shopping", "thrift", "wear"],
     "def": "Vintage clothing is secondhand clothing from a past era, usually at least 20 years old, like 1970s "
            "jackets or 1990s denim. It's prized for quality and unique style."},
    {"term": "thrifting", "aka": ["thrift store", "thrift shopping", "thrift shop"],
     "def": "Thrifting is shopping for secondhand items at thrift stores, charity shops and garage sales. It's cheap, "
            "sustainable and great for finding unique pieces; go often, since stock changes constantly."},
    {"term": "denim",
     "def": "Denim is a sturdy cotton twill fabric, usually dyed indigo blue, used to make jeans, jackets and skirts. "
            "Raw denim is unwashed and fades to fit you over time."},
    {"term": "linen", "sense": ["fabric", "clothes", "clothing", "shirt", "summer", "material", "wear", "cotton",
                                "dress", "pants"],
     "def": "Linen is a fabric made from flax plant fibers. It's light, breathable and very absorbent, so it keeps you "
            "cool in hot weather, though it wrinkles easily."},
    {"term": "cashmere",
     "def": "Cashmere is a luxuriously soft, warm wool from the fine undercoat of cashmere goats, mostly from Mongolia "
            "and China. It's lighter and warmer than sheep's wool."},
    {"term": "merino wool", "aka": ["merino"],
     "def": "Merino wool comes from merino sheep and is finer and softer than regular wool, so it doesn't itch. It "
            "regulates temperature, wicks moisture and resists odor, which makes it great for base layers and "
            "socks."},
    {"term": "polyester",
     "def": "Polyester is a synthetic fabric made from plastic fibers. It's durable, wrinkle-resistant and dries fast, "
            "but it's less breathable than cotton and sheds microplastics in the wash."},
    {"term": "moisture wicking", "aka": ["moisture-wicking", "wicking", "moisture wicking fabric"],
     "def": "Moisture-wicking fabric pulls sweat away from your skin to the outer surface, where it evaporates quickly, "
            "keeping you dry. Polyester, nylon and merino wool are common in workout clothes for this reason."},
    {"term": "accessories", "aka": ["fashion accessories", "accessory"], "no_plural": True,
     "sense": ["outfit", "outfits", "fashion", "wear", "style", "clothes", "jewelry", "belt", "scarf", "bag"],
     "def": "Accessories are items worn to complement an outfit, like jewelry, belts, scarves, hats, bags, watches and "
            "sunglasses. One statement piece, like a bold necklace or bag, can lift a simple outfit."},
    {"term": "statement piece",
     "def": "A statement piece is a bold item, like a bright coat, chunky necklace or patterned bag, that becomes the "
            "focal point of an outfit, with the rest kept simple."},
    {"term": "color blocking", "aka": ["colour blocking"],
     "def": "Color blocking is a style of pairing bold, solid blocks of contrasting or complementary colors in one "
            "outfit, like a cobalt top with orange trousers."},
    {"term": "tailoring", "aka": ["alterations", "tailor"],
     "sense": ["clothes", "suit", "fit", "pants", "dress", "jacket", "hem", "fashion"],
     "def": "Tailoring is altering clothes to fit your body, like hemming trousers, taking in a waist or shortening "
            "sleeves. A good fit makes even inexpensive clothes look expensive."},
    {"term": "sustainable shopping", "aka": ["conscious consumerism", "ethical shopping"],
     "def": "Sustainable shopping means buying in ways that are kinder to people and the planet: buying less, choosing "
            "durable and secondhand items, avoiding excess packaging and supporting ethical brands."},
    # shopping
    {"term": "black friday",
     "def": "Black Friday is the day after US Thanksgiving, in late November, when stores offer big discounts to kick "
            "off holiday shopping. It's followed by Cyber Monday, with online deals."},
    {"term": "cyber monday",
     "def": "Cyber Monday is the Monday after Thanksgiving, when online stores run big sales, especially on "
            "electronics and gifts."},
    {"term": "loyalty program", "aka": ["rewards program", "loyalty card", "loyalty programs"],
     "def": "A loyalty program rewards repeat customers with points, discounts or freebies, like a coffee shop card "
            "that gives a free drink after ten. Signing up for the ones at stores you already use is free money."},
    {"term": "price matching", "aka": ["price match"],
     "def": "Price matching is when a store agrees to match a lower price for the same item from a competitor. Bring "
            "proof, like the competitor's website on your phone."},
    {"term": "warranty", "aka": ["extended warranty"],
     "def": "A warranty is a manufacturer's or seller's promise to repair or replace a product if it breaks within a "
            "set time, often a year. Extended warranties cost extra and are rarely worth it for cheap items."},
    {"term": "return policy",
     "def": "A return policy is a store's rules for bringing back purchases: how many days you have (often 14 to 30), "
            "whether you need a receipt, and whether you get a refund or store credit."},
    {"term": "impulse buying", "aka": ["impulse purchase", "impulse buy", "impulse shopping"],
     "def": "Impulse buying is purchasing something on the spot without planning to, often triggered by sales, "
            "displays or emotions. Waiting 24 hours before buying anything nonessential helps curb it."},
    {"term": "bulk buying", "aka": ["buying in bulk"],
     "def": "Bulk buying means purchasing larger quantities at a lower price per unit, like at Costco. It saves money "
            "on things you use a lot and that keep well, like rice, toilet paper and detergent."},
    {"term": "unit price",
     "def": "The unit price is the cost per standard amount, like per 100 grams or per ounce, shown on shelf labels. "
            "Comparing unit prices tells you which size or brand is really the better deal."},
    {"term": "coupon", "aka": ["coupons", "promo code", "discount code", "voucher"],
     "def": "A coupon is a voucher or code that gives a discount, like 20% off or buy-one-get-one-free. Browser "
            "extensions like Honey and store apps find codes automatically at checkout."},
    {"term": "subscription box",
     "def": "A subscription box is a package of products delivered regularly, usually monthly, like meal kits, beauty "
            "samples or snacks."},
    {"term": "generic brand", "aka": ["store brand", "own brand", "private label"],
     "def": "A store (generic) brand is a product sold under the retailer's own label, like Kirkland at Costco or Great "
            "Value at Walmart. It's often made in the same factories as name brands and costs 20 to 30% less."},
    {"term": "showrooming",
     "def": "Showrooming is checking out a product in a physical store, then buying it cheaper online."},

    # more fashion
    {"term": "business attire", "aka": ["business formal", "business professional", "professional attire",
                                        "business wear"],
     "def": "Business attire is formal office dress. For men that means a matching dark suit (navy, charcoal or gray), "
            "a collared dress shirt, a tie, a belt and polished leather dress shoes; for women, a suit, a tailored "
            "dress or a blouse with dress trousers or a skirt and closed-toe shoes."},
    {"term": "blazer",
     "def": "A blazer is a tailored jacket, a bit more relaxed than a suit jacket, worn over a shirt or T-shirt. A navy "
            "blazer goes with jeans, chinos or dress pants and instantly smartens up an outfit."},
    {"term": "cardigan",
     "def": "A cardigan is a knitted sweater that opens down the front with buttons or a zip. It layers easily over "
            "shirts, tees and dresses."},
    {"term": "chinos",
     "def": "Chinos are lightweight cotton twill trousers, usually in khaki, navy or olive, a step smarter than jeans. "
            "They work for business casual with a shirt or casually with sneakers."},
    {"term": "jumpsuit", "aka": ["romper", "playsuit"],
     "def": "A jumpsuit is a one-piece outfit with a top and trousers joined together; a romper (playsuit) is the "
            "shorts version. Dress one up with heels or down with sneakers."},
    {"term": "trench coat",
     "def": "A trench coat is a classic double-breasted, belted raincoat, usually in beige cotton gabardine, first "
            "designed for soldiers in World War I. It's a timeless layer for spring and fall."},
    {"term": "peacoat", "aka": ["pea coat"],
     "def": "A peacoat is a short, double-breasted wool coat, usually navy, with wide lapels, originally worn by "
            "sailors. It's warm and smart for winter."},
    {"term": "loafers", "aka": ["loafer"], "no_plural": True,
     "def": "Loafers are slip-on leather shoes without laces, smart enough for the office and comfortable enough for "
            "weekends; penny loafers have a strap across the top."},
    {"term": "chelsea boots", "aka": ["chelsea boot"], "no_plural": True,
     "def": "Chelsea boots are ankle-high, slip-on boots with elastic side panels, in leather or suede. They go with "
            "jeans, chinos and even suits."},
    {"term": "little black dress", "aka": ["lbd"],
     "def": "The little black dress is a simple, elegant black dress, popularized by Coco Chanel in the 1920s, that "
            "can be dressed up or down for almost any occasion."},
    {"term": "maxi dress", "aka": ["maxi dresses", "maxi skirt"], "no_plural": True,
     "def": "A maxi dress is a long dress that reaches the ankles or floor, often flowy and lightweight, popular for "
            "summer."},
    {"term": "wrap dress",
     "def": "A wrap dress closes by wrapping one side over the other and tying at the waist, creating a flattering V "
            "neckline. Diane von Furstenberg made it famous in 1974."},
    {"term": "boho style", "aka": ["boho", "bohemian style", "boho chic"],
     "def": "Boho (bohemian) style is relaxed and free-spirited: flowy dresses, peasant blouses, fringe, earthy colors, "
            "paisley prints, layered jewelry and natural fabrics."},
    {"term": "preppy style", "aka": ["preppy"],
     "def": "Preppy style is a classic, polished look inspired by elite American schools: polo shirts, oxford "
            "button-downs, chinos, cable-knit sweaters, blazers and loafers."},
    {"term": "quiet luxury", "aka": ["old money aesthetic", "old money style", "stealth wealth"],
     "def": "Quiet luxury is a style of understated, high-quality clothing without visible logos: well-cut basics in "
            "neutral colors and fine fabrics like cashmere and silk."},
    {"term": "cottagecore",
     "def": "Cottagecore is a romantic, countryside-inspired aesthetic: floral prairie dresses, puff sleeves, knitwear, "
            "baking bread and picnics in meadows."},
    {"term": "y2k fashion", "aka": ["y2k style", "y2k aesthetic"],
     "def": "Y2K fashion revives styles from around the year 2000: low-rise jeans, baby tees, butterfly clips, "
            "platform sneakers, tinted sunglasses and shiny, colorful accessories."},
    {"term": "layering", "sense": ["clothes", "clothing", "outfit", "outfits", "wear", "fashion", "style", "cold",
                                   "winter", "fall", "jacket", "sweater"],
     "def": "Layering is wearing several pieces on top of each other, like a tee under a shirt under a jacket, to stay "
            "comfortable as temperatures change and to add depth to an outfit."},
    {"term": "dress code",
     "def": "A dress code is a set of rules about what to wear somewhere, like at work, school or an event. Common ones, "
            "from most to least formal: white tie, black tie, cocktail, business formal, business casual, smart casual "
            "and casual."},
    {"term": "semi formal", "aka": ["semi-formal"],
     "def": "Semi-formal is a dress code between casual and formal: a suit (tie optional) for men, and a cocktail "
            "dress, dressy skirt or smart jumpsuit for women."},
    {"term": "color analysis", "aka": ["seasonal color analysis", "colour analysis"],
     "def": "Color analysis finds the clothing and makeup colors that flatter you most based on your skin tone, hair "
            "and eyes, often sorting people into seasons: spring, summer, autumn and winter."},
    {"term": "sneakers", "aka": ["trainers", "sneaker"], "no_plural": True,
     "def": "Sneakers are casual athletic shoes with rubber soles, worn for sports and everyday style. Clean white "
            "leather sneakers go with almost everything."},
    {"term": "hoodie", "aka": ["hoodies", "hooded sweatshirt"],
     "def": "A hoodie is a sweatshirt with a hood, often with a front pouch pocket, a comfy casual staple."},
    # more home and garden
    {"term": "professional organizer", "aka": ["professional organizers", "home organizer", "professional organiser"],
     "def": "A professional organizer helps people declutter and organize their homes or offices: sorting belongings, "
            "deciding what to keep, setting up storage systems and routines, and sometimes managing moves. They "
            "usually charge by the hour."},
    {"term": "mold", "aka": ["mould", "black mold"],
     "sense": ["house", "home", "wall", "walls", "bathroom", "shower", "damp", "basement", "ceiling", "smell",
               "clean", "remove", "health", "food", "bread"],
     "def": "Mold is a fungus that grows in damp places, like bathrooms, basements and around leaks, as fuzzy black, "
            "green or white spots. Fix the moisture source, improve ventilation and clean small patches with soap and "
            "water; large areas need a professional."},
    {"term": "drywall", "aka": ["plasterboard", "sheetrock", "gypsum board"],
     "def": "Drywall is the panels of gypsum plaster pressed between paper that make up most interior walls and "
            "ceilings. Small holes are easy to patch with spackle."},
    {"term": "grout",
     "def": "Grout is the cement-like paste that fills the gaps between tiles, sealing them and holding them in place. "
            "Scrubbing it with a baking soda paste and sealing it yearly keeps it clean."},
    {"term": "caulk", "aka": ["caulking"],
     "def": "Caulk is a flexible sealant squeezed from a tube to fill gaps and cracks, like around bathtubs, sinks and "
            "windows, keeping out water and drafts."},
    {"term": "circuit breaker", "aka": ["breaker box", "fuse box", "electrical panel", "tripped breaker"],
     "def": "A circuit breaker is a switch in your home's electrical panel that cuts power automatically when a circuit "
            "overloads or shorts, preventing fires. If one trips, unplug some devices and flip it back on."},
    {"term": "gfci outlet", "aka": ["gfci", "gfi outlet", "gfi"],
     "def": "A GFCI outlet has test and reset buttons and cuts power in a split second if it detects current leaking, "
            "for example through water or a person, preventing shocks. They're required near sinks, bathrooms and "
            "outdoors."},
    {"term": "water heater", "aka": ["hot water heater", "tankless water heater"],
     "def": "A water heater heats and stores hot water for your taps, shower and appliances, usually in a gas or "
            "electric tank; tankless models heat water on demand. Tanks typically last about 8 to 12 years."},
    {"term": "hvac", "aka": ["hvac system"],
     "def": "HVAC stands for heating, ventilation and air conditioning, the system that controls a building's "
            "temperature and air quality. Changing the filter every one to three months keeps it efficient."},
    {"term": "sump pump",
     "def": "A sump pump sits in a pit in the lowest part of a basement and pumps out water that collects there, "
            "preventing flooding."},
    {"term": "smart lock", "aka": ["smart door lock", "keyless entry"],
     "def": "A smart lock lets you lock and unlock your door with a phone app, code, fingerprint or voice assistant "
            "instead of a key, and can give temporary access to guests."},
    {"term": "video doorbell", "aka": ["smart doorbell", "ring doorbell"],
     "def": "A video doorbell has a camera, microphone and speaker, so you can see and talk to whoever's at the door "
            "from your phone, even when you're away. Ring and Google Nest are popular brands."},
    {"term": "smart plug",
     "def": "A smart plug fits into a normal outlet and lets you switch whatever is plugged into it on and off from "
            "your phone or by voice, or on a schedule, like a lamp at sunset."},
    {"term": "open floor plan", "aka": ["open plan", "open concept"],
     "def": "An open floor plan combines the kitchen, dining and living areas into one large space without walls, "
            "making a home feel bigger and more social."},
    {"term": "accent wall", "aka": ["feature wall"],
     "def": "An accent wall is one wall painted or decorated differently from the others, with a bold color, wallpaper, "
            "wood or tile, to create a focal point."},
    {"term": "backsplash",
     "def": "A backsplash is the protective wall covering behind a sink or stove, usually tile, glass or stone, that "
            "guards against splashes and adds style to a kitchen or bathroom."},
    {"term": "shiplap",
     "def": "Shiplap is wooden boards with grooved edges that fit together horizontally on walls, popular in farmhouse "
            "style for a cozy, rustic look."},
    {"term": "raised garden bed", "aka": ["raised bed", "raised beds", "raised garden beds"], "no_plural": True,
     "def": "A raised garden bed is a bottomless frame, usually wood, filled with soil above ground level. It drains "
            "well, warms up earlier in spring and is easier on your back."},
    {"term": "mulch", "aka": ["mulching"],
     "def": "Mulch is a layer of material, like wood chips, straw or shredded leaves, spread over soil around plants. "
            "A 5 to 8 cm layer keeps moisture in, blocks weeds and protects roots."},
    {"term": "companion planting",
     "def": "Companion planting is growing plants side by side that help each other, like basil with tomatoes, or the "
            "Three Sisters: corn, beans and squash."},
    {"term": "hydroponics", "aka": ["hydroponic", "hydroponic gardening"],
     "def": "Hydroponics is growing plants without soil, with their roots in nutrient-rich water. Indoor systems grow "
            "lettuce and herbs fast all year."},
    {"term": "xeriscaping", "aka": ["xeriscape"],
     "def": "Xeriscaping is landscaping with drought-tolerant plants, mulch and efficient watering to save water, "
            "common in dry climates."},
    {"term": "succulent", "aka": ["succulents"],
     "def": "A succulent is a plant with thick, fleshy leaves or stems that store water, like aloe, jade and echeveria. "
            "They love bright light and need watering only when the soil is completely dry."},
    {"term": "houseplant", "aka": ["houseplants", "indoor plant", "indoor plants"],
     "def": "A houseplant is a plant grown indoors for decoration and cleaner-feeling air. Pothos, snake plants, ZZ "
            "plants and spider plants are nearly impossible to kill."},
    {"term": "home inspection", "aka": ["home inspector"],
     "def": "A home inspection is a professional check of a house's condition before you buy it, covering the roof, "
            "foundation, plumbing, electrics, heating and more, so you know about problems before closing."},
    {"term": "hoa", "aka": ["homeowners association", "homeowners' association"],
     "def": "An HOA (homeowners association) is an organization in a neighborhood or condo building that sets rules, "
            "collects monthly fees and maintains shared areas like pools and landscaping."},
    # more family and shopping
    {"term": "grandparents rights", "aka": ["grandparents' rights", "grandparent rights", "grandparent visitation"],
     "def": "Grandparents' rights are laws in many US states, and in some other countries, that let grandparents ask a "
            "court for visitation or custody of their grandchildren, usually when parents have divorced, a parent "
            "has died, or it's in the child's best interest. The rules vary a lot by state."},
    {"term": "love languages", "aka": ["love language", "five love languages"], "no_plural": True,
     "def": "The five love languages, from Gary Chapman's book, are ways people give and feel love: words of "
            "affirmation, quality time, gifts, acts of service and physical touch."},
    {"term": "family tradition", "aka": ["family traditions"],
     "def": "A family tradition is something a family does together regularly that becomes part of its identity, like "
            "Sunday pancakes, a yearly camping trip, holiday recipes or a game night."},
    {"term": "visual merchandising",
     "def": "Visual merchandising is how stores design their displays, windows, lighting and layouts to draw shoppers "
            "in and encourage them to buy: featuring products at eye level, grouping items into outfits or themes "
            "and changing window displays with the seasons."},
    {"term": "gift card", "aka": ["gift cards", "gift certificate"],
     "def": "A gift card is a prepaid card or code worth a set amount to spend at a store, restaurant or online shop. "
            "In the US, most can't expire within five years of purchase."},
    {"term": "layaway",
     "def": "Layaway is when a store holds an item for you while you pay for it in installments, and you take it home "
            "once it's fully paid, with no interest."},
    {"term": "flash sale",
     "def": "A flash sale is a big discount offered for a very short time, often a few hours, usually online."},
    {"term": "rain check",
     "def": "A rain check is a voucher a store gives when an advertised sale item is sold out, letting you buy it at the "
            "sale price later. Figuratively, it means postponing an invitation."},
    {"term": "dropshipping", "aka": ["drop shipping"],
     "def": "Dropshipping is an online business model where a shop sells products it doesn't stock; when you order, "
            "the supplier ships straight to you, so the store never handles the goods."},
    {"term": "bogo", "aka": ["buy one get one", "buy one get one free"],
     "def": "BOGO means buy one, get one: a deal where buying one item gets you a second free or discounted, like BOGO "
            "50% off."},
    {"term": "outlet store", "aka": ["outlet", "outlet mall", "factory outlet"],
     "sense": ["store", "stores", "shopping", "shop", "mall", "brand", "brands", "discount", "clothes", "buy"],
     "def": "An outlet store sells a brand's goods at lower prices, often past-season stock, overstock or lines made "
            "specially for outlets, frequently grouped in outlet malls."},
    {"term": "warehouse club", "aka": ["costco", "sam's club", "bulk store"],
     "def": "A warehouse club, like Costco or Sam's Club, is a membership store selling groceries and goods in bulk at "
            "low prices. The annual fee pays off if you buy a lot of staples."},
    {"term": "wish list", "aka": ["wishlist", "gift registry", "registry"],
     "def": "A wish list or gift registry is a list of items someone would like, often kept on a store website, so "
            "friends and family can buy gifts for a birthday, wedding or baby."},
]
