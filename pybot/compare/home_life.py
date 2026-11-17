"""Home and everyday-life pairs: housing, DIY, materials and appliances, gardening, shopping
and money, family, work and careers, school and college."""

_HOME_JOB = ["home", "house", "improvement", "improvements", "renovation", "renovations", "renovate",
             "repair", "repairs", "project", "projects", "paint", "painting", "plumbing", "electrical",
             "kitchen", "bathroom", "roof", "deck", "floor", "floors", "flooring", "tile", "tiling",
             "install", "installing", "remodel", "remodeling", "fence", "drywall", "cabinets", "wall",
             "walls", "wiring", "faucet", "toilet", "shed", "patio", "furniture"]

PAIRS = [
    {"id": "home.diy_professional",
     "sides": [["diy", "do it myself", "do it yourself", "myself", "yourself", "ourselves", "do it ourselves",
                "doing it myself", "doing it yourself"],
               ["hire a professional", "professional", "professionals", "pro", "pros", "contractor",
                "contractors", "hire", "hiring", "handyman", "plumber", "electrician", "hire someone"]],
     "also": [_HOME_JOB],
     "answer": "It depends on the job and your skills. Painting, small repairs, assembling furniture "
               "or swapping light fixtures are great DIY projects that save a lot of money. "
               "Electrical, plumbing, gas, roofing and structural work are worth a licensed "
               "professional, since mistakes can be dangerous, may need permits and often cost more "
               "to fix later. For big jobs, get at least three quotes."},
    {"id": "home.rent_buy",
     "sides": [["rent", "renting", "rental", "renter"], ["buy", "buying", "own", "owning", "purchase", "mortgage",
                                                         "homeowner", "homeownership"]],
     "also": [["home", "house", "apartment", "flat", "place", "condo", "property", "homeowner", "mortgage"]],
     "answer": "Buying builds equity and gives you stability and control over your home, but it ties "
               "up savings in a down payment plus closing costs, repairs, taxes and insurance, so it "
               "usually pays off only if you'll stay five years or more. Renting is more flexible, "
               "with no maintenance bills or big upfront costs, which suits people who may move, are "
               "still saving or live where prices are high."},
    {"id": "home.condo_townhouse_apartment",
     "sides": [["condo", "condos", "condominium", "condominiums"], ["townhouse", "townhouses", "townhome", "townhomes"],
               ["apartment", "apartments"], ["single family home", "detached house", "single family"]],
     "answer": "With a condo you own your unit and share ownership of common areas like hallways, "
               "gyms and grounds, paying HOA fees for upkeep. With a townhouse you usually own the "
               "unit and the land under it, maybe with a small yard, while sharing walls with "
               "neighbors. An apartment is usually rented from a landlord who owns the whole "
               "building, and a detached house gives the most space and privacy."},
    {"id": "home.house_apartment",
     "sides": [["house", "houses", "home"], ["apartment", "apartments", "flat", "flats"]],
     "not": ["music", "techno", "dj", "condo", "townhouse"],
     "answer": "A house gives you more space, privacy, often a yard, and freedom to renovate, but "
               "comes with more upkeep, higher bills and usually a longer commute. An apartment is "
               "cheaper to heat and maintain, often closer to transit, shops and nightlife, and "
               "repairs are someone else's job, but you share walls and have less room for pets, "
               "kids or hobbies."},
    {"id": "home.led_incandescent_cfl",
     "sides": [["led", "leds", "led bulb", "led bulbs", "led lights", "led light"],
               ["incandescent", "incandescents", "regular bulb", "regular bulbs", "halogen", "traditional bulb",
                "old bulbs"],
               ["cfl", "cfls", "fluorescent", "compact fluorescent"]],
     "also": [["bulb", "bulbs", "light", "lights", "lighting", "lamp", "lamps"]],
     "not": ["tv", "tvs", "screen", "screens", "television", "monitor", "oled", "lcd", "qled"],
     "answer": "LED bulbs use about 75 to 85% less electricity than incandescent bulbs and last 15 to "
               "25 times longer, while staying cool to the touch. Incandescents are cheap to buy but "
               "waste most of their energy as heat. CFLs sit in between and contain a little "
               "mercury. A 9 to 10 watt LED gives the same light as a 60 watt incandescent."},
    {"id": "home.latex_oil_paint",
     "sides": [["latex", "water based", "latex paint", "emulsion", "water based paint"],
               ["oil based", "oil based paint", "alkyd", "oil based paints"]],
     "answer": "Latex (water-based) paint dries in an hour or two, has little smell, cleans up with "
               "soap and water, stays flexible and resists yellowing, so it's the go-to for walls "
               "and ceilings. Oil-based paint dries slowly, smells strong and needs mineral spirits "
               "to clean up, but it levels to a harder, glossier finish, good for trim, doors and "
               "cabinets that take a beating."},
    {"id": "home.paint_finishes",
     "sides": [["matte", "flat", "matt"], ["eggshell"], ["satin"], ["semi gloss", "gloss", "glossy", "high gloss"]],
     "also": [["paint", "paints", "finish", "finishes", "walls", "wall", "sheen"]],
     "answer": "Sheen runs from flat to shiny, and shinier means tougher and easier to wipe. Flat or "
               "matte hides wall flaws best but scuffs easily, good for ceilings and quiet rooms. "
               "Eggshell has a soft glow for living rooms and bedrooms. Satin cleans well for "
               "kitchens, kids' rooms and hallways. Semi-gloss and gloss are the most durable, for "
               "trim, doors and bathrooms."},
    {"id": "home.flooring",
     "sides": [["hardwood", "solid wood", "engineered wood", "engineered hardwood", "wood floors", "wood flooring"],
               ["laminate", "laminates"], ["vinyl", "lvp", "luxury vinyl", "vinyl plank"], ["tile", "tiles", "porcelain"]],
     "also": [["floor", "floors", "flooring", "hardwood", "laminate", "lvp"]],
     "answer": "Hardwood is real wood: beautiful, adds resale value and can be sanded and refinished "
               "for decades, but it's the priciest and dislikes water. Laminate is a photo of wood on "
               "a fiberboard core, cheap and scratch-resistant but harmed by standing water. Luxury "
               "vinyl plank is waterproof, softer underfoot and pet-proof, great for kitchens and "
               "basements, and tile is the toughest for bathrooms."},
    {"id": "home.carpet_hard_floor",
     "sides": [["carpet", "carpets", "carpeting", "carpeted"],
               ["hardwood", "wood floor", "wood floors", "hardwood floors", "laminate", "vinyl", "hard floors",
                "tile", "tiles"]],
     "answer": "Carpet is soft, warm and quiet underfoot and cheaper upfront, so it's cozy for "
               "bedrooms and kinder to kids' falls, but it traps dust and allergens and stains "
               "easily. Hard floors like hardwood or vinyl are easy to clean, better for allergies "
               "and pets, and last much longer, but they're colder and noisier, so many people add "
               "rugs."},
    {"id": "home.granite_quartz",
     "sides": [["granite"], ["quartz"], ["marble"], ["butcher block", "laminate countertops"]],
     "also": [["countertop", "countertops", "counter", "counters", "kitchen", "worktop", "worktops"]],
     "answer": "Granite is natural stone, so every slab is unique and it handles heat well, but it "
               "needs sealing about once a year to resist stains. Quartz is engineered from crushed "
               "quartz and resin, so it never needs sealing, resists stains and comes in consistent "
               "colors, but hot pans can damage the resin. Marble is the most elegant but stains and "
               "scratches most easily."},
    {"id": "home.heat_pump_furnace",
     "sides": [["heat pump", "heat pumps"], ["furnace", "furnaces", "boiler", "boilers", "gas furnace", "gas boiler"]],
     "answer": "A furnace or boiler makes heat by burning gas or oil, or with electric resistance, so "
               "it gives strong, fast heat even in deep cold. A heat pump moves heat instead of "
               "making it, pulling warmth from the outside air or ground, so it's often two to four "
               "times more efficient, cools in summer as well, and cuts emissions. Modern "
               "cold-climate heat pumps work well below freezing."},
    {"id": "home.central_air_window_unit",
     "sides": [["central air", "central ac", "central air conditioning"],
               ["window unit", "window units", "window ac", "portable ac", "portable air conditioner", "mini split",
                "ductless"]],
     "answer": "Central air cools the whole house quietly through ducts from one outdoor unit, so "
               "it's even and invisible but expensive to install if you don't have ducts. Window and "
               "portable units cool one room at a time, are cheap and easy to install, but are "
               "noisier and block light. Ductless mini-splits are a quiet, efficient middle ground "
               "for homes without ducts."},
    {"id": "home.tankless_tank",
     "sides": [["tankless", "on demand", "instant water heater"], ["tank", "storage tank", "traditional",
                                                                    "conventional", "tank water heater"]],
     "also": [["water heater", "water heaters", "heater", "hot water", "boiler"]],
     "answer": "A tank water heater keeps 30 to 80 gallons hot around the clock, so it's cheaper to "
               "buy and install but wastes energy and can run out during back-to-back showers. A "
               "tankless unit heats water only as it flows, so you never run out and it's roughly "
               "20 to 30% more efficient, but it costs more upfront and may struggle with several "
               "taps at once."},
    {"id": "home.humidifier_dehumidifier_purifier",
     "sides": [["humidifier", "humidifiers"], ["dehumidifier", "dehumidifiers"], ["air purifier", "air purifiers",
                                                                                  "purifier", "purifiers"]],
     "answer": "A humidifier adds moisture to dry air, helping with dry skin, sore throats and static "
               "in winter. A dehumidifier pulls moisture out of damp air, preventing mold, musty "
               "smells and dust mites in basements and humid climates. Aim for 30 to 50% indoor "
               "humidity. An air purifier does neither; it filters out dust, pollen, smoke and pet "
               "dander."},
    {"id": "home.mold_mildew",
     "sides": [["mold", "mould", "molds"], ["mildew"]],
     "answer": "Mildew is a surface fungus that stays flat and powdery, white, gray or yellow, and "
               "wipes off easily with a cleaner. Mold grows into materials, looks fuzzy or slimy in "
               "black or green, can damage drywall and wood, and triggers allergies. Fix the "
               "moisture source either way; patches of mold bigger than about 1 square meter (10 sq "
               "ft) call for a professional."},
    {"id": "tools.drill_impact_driver",
     "sides": [["drill", "drills", "drill driver"], ["impact driver", "impact drivers", "impact"]],
     "answer": "A drill is the all-rounder: it bores holes in wood, metal and walls and drives "
               "screws, with a clutch to stop you over-tightening. An impact driver adds rapid "
               "hammering bursts of twisting force, so it drives long screws and lag bolts much "
               "faster with less wrist strain, but it isn't made for precise holes. Start with a "
               "drill; add an impact driver for big projects."},
    {"id": "tools.screws_nails",
     "sides": [["screw", "screws"], ["nail", "nails"]],
     "not": ["polish", "salon", "manicure", "file", "art", "biting", "gel"],
     "answer": "Nails are quicker to drive and bend rather than snap, so they're better for framing "
               "and joints that must flex under load. Screws grip far more tightly against pulling "
               "apart, can be removed cleanly, and suit cabinets, decking, drywall and furniture. "
               "Use nails for shear strength and screws for holding power."},
    {"id": "tools.caulk_grout",
     "sides": [["caulk", "caulking", "silicone sealant", "sealant"], ["grout", "grouting"]],
     "answer": "Grout is a cement-based filler for the gaps between tiles; it sets rigid, holds tiles "
               "in place and fills joints on floors and walls. Caulk is a flexible, waterproof "
               "sealant, usually silicone or acrylic, used where two surfaces meet or move, like "
               "where a tub meets the tile or around sinks and windows. Rule of thumb: grout "
               "between tiles, caulk at corners and edges."},
    {"id": "appliance.front_top_load",
     "sides": [["front load", "front loader", "front loading", "front loaders"],
               ["top load", "top loader", "top loading", "top loaders"]],
     "answer": "Front-loaders tumble clothes through a little water, so they use about a third less "
               "water and energy, clean better, are gentler on fabrics and spin more water out so "
               "drying is quicker, but they cost more and need the door left open to stop mold. "
               "Top-loaders are cheaper, easier on your back and let you toss in a sock mid-cycle."},
    {"id": "appliance.bagged_bagless",
     "sides": [["bagged", "bag"], ["bagless"]],
     "also": [["vacuum", "vacuums", "hoover", "vacuum cleaner", "vacuum cleaners"]],
     "answer": "Bagless vacuums save the cost of bags and let you see when to empty them, but "
               "emptying the bin puffs dust back out and the filters need regular cleaning. Bagged "
               "vacuums seal dirt inside the bag, so they're cleaner to empty and better for allergy "
               "sufferers, and need emptying less often, but you keep buying bags."},
    {"id": "appliance.robot_regular_vacuum",
     "sides": [["robot vacuum", "robot vacuums", "roomba", "robot", "robovac", "roombas"],
               ["regular vacuum", "upright", "stick vacuum", "regular", "normal vacuum", "cordless vacuum",
                "upright vacuum", "stick"]],
     "also": [["vacuum", "vacuums", "roomba", "vacuuming", "robovac"]],
     "answer": "A robot vacuum runs itself on a schedule, so floors stay tidy every day with no "
               "effort, which is great for pet hair and busy homes, but it's weaker, misses corners "
               "and can't do stairs, sofas or deep carpet cleaning. A regular upright or stick "
               "vacuum has more suction and reach for a proper clean. Many people use a robot daily "
               "and a regular vacuum weekly."},
    {"id": "garden.compost_fertilizer_mulch",
     "sides": [["compost", "composting"], ["fertilizer", "fertilizers", "fertiliser", "fertilisers", "plant food"],
               ["mulch", "mulching"], ["manure"]],
     "answer": "Compost is decomposed organic matter that improves the soil itself, feeding soil "
               "life, helping sandy soil hold water and loosening clay, while releasing nutrients "
               "slowly. Fertilizer delivers a concentrated dose of nitrogen, phosphorus and "
               "potassium straight to plants for quick growth. Mulch is a top layer of wood chips or "
               "straw that holds moisture and smothers weeds."},
    {"id": "garden.organic_synthetic_fertilizer",
     "sides": [["organic"], ["synthetic", "chemical", "inorganic", "miracle gro"]],
     "also": [["fertilizer", "fertilizers", "fertiliser", "fertilisers", "plant food"]],
     "answer": "Organic fertilizers, like compost, manure, bone meal or fish emulsion, release "
               "nutrients slowly as soil life breaks them down, building healthier soil over time "
               "with little risk of burning plants. Synthetic fertilizers are concentrated mineral "
               "salts that act fast and precisely, but they don't improve the soil and can burn "
               "roots or wash into waterways if overused."},
    {"id": "garden.raised_bed_in_ground",
     "sides": [["raised bed", "raised beds", "raised garden", "raised garden beds", "raised garden bed"],
               ["in ground", "in the ground", "ground", "inground"]],
     "answer": "Raised beds warm up earlier in spring, drain well, keep paths and weeds under "
               "control, and are easier on your back, and you fill them with good soil from the "
               "start, but they cost money to build and dry out faster. Planting in the ground is "
               "free and holds moisture better, but depends on your native soil, which may need "
               "lots of compost first."},
    {"id": "shopping.online_in_store",
     "sides": [["online", "online shopping", "shopping online", "buying online", "the internet"],
               ["in store", "in person", "store", "stores", "shop", "shops", "brick and mortar", "physical store",
                "in stores", "shopping in person"]],
     "also": [["shop", "shopping", "buy", "buying", "store", "stores", "purchase", "purchases", "retail"]],
     # Black Friday and groceries have their own pairs (compare/shopping_more.py)
     "not": ["class", "classes", "course", "courses", "school", "degree", "learning", "dating", "work", "job",
             "black friday", "cyber monday", "doorbuster", "doorbusters", "groceries", "grocery", "instacart"],
     "answer": "Online shopping wins on convenience, choice and price comparison, and lets you read "
               "reviews first, but you wait for delivery and returns can be a hassle. Shopping in a "
               "store lets you see, touch and try things on, take them home right away, and ask "
               "staff for help. Many people research online and buy in person, or ask the store to "
               "price-match."},
    {"id": "money.credit_debit",
     "sides": [["credit card", "credit cards", "credit"], ["debit card", "debit cards", "debit"]],
     "answer": "A debit card spends money straight from your bank account, so you can't spend more "
               "than you have and there's no interest. A credit card borrows from the bank and you "
               "repay later: pay the full balance every month and you avoid interest, build your "
               "credit score and get stronger fraud protection, but carrying a balance gets "
               "expensive fast, often over 20% a year."},
    {"id": "money.saving_investing",
     "sides": [["saving", "savings", "save", "savings account"], ["investing", "invest", "investment",
                                                                    "investments", "stocks"]],
     "also": [["money", "savings", "invest", "investing", "investment", "investments", "account", "retirement",
               "stocks", "finance", "finances"]],
     "answer": "Saving means keeping money somewhere safe and easy to reach, like a high-yield savings "
               "account, for emergencies and short-term goals, with low but steady interest. "
               "Investing means buying assets like stock funds that can grow much more over many "
               "years but can also drop in value. Build an emergency fund of three to six months' "
               "expenses first, then invest for the long term."},
    {"id": "money.stocks_bonds",
     "sides": [["stock", "stocks", "shares", "equities"], ["bond", "bonds"]],
     "not": ["chemical", "bonding", "james"],
     "answer": "A stock is a small share of ownership in a company, so its value rises and falls with "
               "the business, with higher long-term returns but more risk. A bond is a loan you make "
               "to a company or government, which pays fixed interest and returns your money on a "
               "set date, so it's steadier but grows less. Most portfolios mix both, shifting toward "
               "bonds as retirement nears."},
    {"id": "money.needs_wants",
     "sides": [["need", "needs"], ["want", "wants"]],
     "tight": True,
     "also": [["budget", "budgeting", "money", "spending", "spend", "save", "saving", "kids", "child", "children",
               "finances", "financial"]],
     "answer": "Needs are things you must have to live and work: housing, food, utilities, transport, "
               "insurance and minimum debt payments. Wants make life nicer but you could skip them: "
               "eating out, streaming subscriptions, new gadgets, vacations. The popular 50/30/20 "
               "budget puts about half your take-home pay toward needs, 30% toward wants and 20% "
               "into savings."},
    {"id": "money.401k_ira",
     "sides": [["401k", "401 k", "401", "403b"], ["ira", "iras", "roth ira", "traditional ira"]],
     "answer": "A 401(k) is a retirement account through your employer, with higher contribution "
               "limits and often matching money, which is free money worth grabbing first. An IRA "
               "is one you open yourself at any brokerage, with lower limits but more investment "
               "choices. Many people contribute to the 401(k) up to the match, then fund an IRA."},
    {"id": "money.roth_traditional",
     "sides": [["roth", "roth ira", "roth 401k", "roth 401 k"], ["traditional", "traditional ira", "traditional 401k",
                                                                  "traditional 401 k"]],
     "also": [["ira", "iras", "401k", "401", "retirement", "account", "roth"]],
     "answer": "With a traditional IRA or 401(k), you put in pre-tax money and get a tax break now, "
               "then pay income tax when you withdraw in retirement. With a Roth, you put in money "
               "you've already paid tax on, and withdrawals in retirement are tax-free. A Roth "
               "usually wins if you expect a higher tax bracket later, as many young workers do."},
    {"id": "money.gross_net",
     "sides": [["gross", "gross pay", "gross income", "gross salary"], ["net", "net pay", "net income", "take home",
                                                                        "take home pay", "net salary"]],
     "answer": "Gross pay is what you earn before anything is taken out, the salary or hourly total "
               "in your offer. Net pay, or take-home pay, is what actually lands in your account "
               "after income tax, social security or national insurance, retirement contributions "
               "and health insurance are deducted. Budget with your net pay."},
    {"id": "shopping.amazon_ebay",
     "sides": [["amazon"], ["ebay"]],
     "not": ["sell my", "selling", "to sell", "seller fees", "side hustle", "start a business"],
     "answer": "Amazon mostly sells new items at fixed prices, from Amazon itself and third-party sellers, "
               "with fast Prime shipping and easy returns. eBay is a marketplace where people and businesses "
               "sell new and used items, often by auction, so it's better for bargains, used gear and rare "
               "finds, but shipping and returns depend on the seller; its Money Back Guarantee covers items "
               "that don't arrive or aren't as described."},
    {"id": "shopping.refurbished_used_new",
     "sides": [["refurbished", "renewed", "certified refurbished", "refurb"],
               ["used", "second hand", "secondhand", "pre owned"], ["new", "brand new"]],
     "also": [["phone", "phones", "laptop", "laptops", "iphone", "ipad", "tablet", "computer", "camera",
               "electronics", "device", "devices", "console", "macbook", "refurbished", "renewed", "refurb"]],
     "answer": "A refurbished item has been returned or used, then inspected, repaired if needed, "
               "cleaned and tested by the maker or a seller, and usually comes with a warranty, "
               "often at 15 to 40% off. 'Used' is sold as-is by a previous owner, so it's cheapest "
               "but riskiest. New costs the most but has the full warranty. For electronics, "
               "manufacturer-refurbished is often the sweet spot."},
    {"id": "shopping.refund_exchange_credit",
     "sides": [["refund", "refunds"], ["exchange", "exchanges"], ["store credit"]],
     "answer": "A refund gives your money back to the original payment method. An exchange swaps the "
               "item for another, often a different size or color, with no money changing hands. "
               "Store credit gives you the value as a gift card or voucher to spend only at that "
               "shop, which some stores offer instead of a refund, especially without a receipt."},
    {"id": "shopping.black_friday_cyber_monday",
     "sides": [["black friday"], ["cyber monday"]],
     "answer": "Black Friday, the day after US Thanksgiving, started as the big in-store sale with "
               "doorbuster deals, though most of it is online now too. Cyber Monday, the following "
               "Monday, began as the online-only counterpart and tends to be strongest for "
               "electronics, fashion and smaller retailers. Today the sales overlap so much that "
               "prices are often similar on both."},
    {"id": "shopping.warranty_guarantee",
     "sides": [["warranty", "warranties", "extended warranty"], ["guarantee", "guarantees", "insurance"]],
     "also": [["warranty", "warranties"]],
     "answer": "A warranty is a written promise from the maker or seller to repair or replace a "
               "product if it fails within a set time, often one year, under stated conditions. A "
               "guarantee is usually a broader, often informal promise of satisfaction, like a "
               "money-back guarantee. Extended warranties cost extra and rarely pay off on cheap "
               "items; credit cards sometimes add coverage for free."},
    {"id": "family.nuclear_extended",
     "sides": [["nuclear", "nuclear family", "nuclear families"], ["extended", "extended family", "extended families"]],
     "also": [["family", "families"]],
     "answer": "A nuclear family is parents and their children living together. An extended family "
               "adds the wider relatives, grandparents, aunts, uncles and cousins, sometimes living "
               "under one roof or close by. Many cultures traditionally live as extended families, "
               "sharing childcare, cooking and support."},
    {"id": "family.adoption_foster",
     "sides": [["adoption", "adopt", "adopting", "adoptive"], ["foster care", "fostering", "foster", "foster parent",
                                                                  "foster parents"]],
     "not": ["dog", "dogs", "puppy", "puppies", "cat", "cats", "kitten", "kittens", "pet", "pets", "shelter",
             "rescue", "animal", "animals"],
     "answer": "Fostering is temporary care for a child whose parents can't look after them right "
               "now, usually with the aim of reuniting the family; the state keeps legal custody and "
               "foster parents get support payments. Adoption is permanent: the adoptive parents "
               "become the child's legal parents for life, with the same rights as birth parents."},
    {"id": "family.half_step_sibling",
     "sides": [["half sibling", "half siblings", "half brother", "half sister", "half brothers", "half sisters"],
               ["step sibling", "step siblings", "stepbrother", "stepsister", "step brother", "step sister",
                "stepbrothers", "stepsisters", "stepsibling", "stepsiblings"]],
     "answer": "Half-siblings share one biological parent, such as the same mother but different "
               "fathers, so they're blood relatives. Step-siblings aren't related by blood at all; "
               "they become siblings when their parents marry each other, each bringing children "
               "from an earlier relationship."},
    {"id": "family.cousins",
     "sides": [["first cousin", "first cousins"], ["second cousin", "second cousins"],
               ["once removed", "removed", "twice removed"]],
     "answer": "First cousins share grandparents: they're the children of your parents' siblings. "
               "Second cousins share great-grandparents, because their parents are first cousins. "
               "'Removed' means a generation apart, so your first cousin's child is your first "
               "cousin once removed, and so is your parent's first cousin."},
    {"id": "family.parenting_styles",
     "sides": [["authoritative"], ["authoritarian", "strict"], ["permissive"], ["gentle parenting"]],
     "also": [["parent", "parents", "parenting", "mom", "dad", "style", "styles"]],
     "answer": "Authoritarian parents set strict rules and expect obedience without explanation "
               "('because I said so'). Authoritative parents also set clear limits but explain why, "
               "listen and stay warm, and research links this style to the best outcomes for "
               "confidence and behavior. Permissive parents are warm but set few rules. Gentle "
               "parenting is close to authoritative, with extra focus on empathy."},
    {"id": "family.daycare_nanny",
     "sides": [["daycare", "day care", "nursery", "childcare center", "child care center", "daycares"],
               ["nanny", "nannies", "babysitter", "au pair", "babysitters"]],
     "answer": "Daycare costs less, has licensed staff and gives kids lots of social time and "
               "routine, but has fixed hours, more germs, and can't take your child on sick days. "
               "A nanny cares for your child at home on your schedule with one-on-one attention, "
               "but costs much more and makes you an employer, handling taxes and backup cover."},
    {"id": "family.preschool_kindergarten",
     "sides": [["preschool", "pre school", "pre k", "prek", "preschools"], ["kindergarten", "kindergartens"],
               ["daycare", "day care"]],
     "answer": "Preschool (usually ages 3 to 4) is optional, play-based early learning that builds "
               "social skills, routines and pre-reading basics, often for a few hours a day. "
               "Kindergarten (around age 5) is the first year of formal school in the US, with more "
               "structured reading, writing and math. Daycare is mainly full-day childcare for "
               "working parents, from infancy on."},
    {"id": "baby.breast_formula",
     "sides": [["breastfeeding", "breast feeding", "breast milk", "breastmilk", "nursing", "breastfeed"],
               ["formula", "bottle feeding", "formula feeding", "bottle", "bottles"]],
     "also": [["baby", "babies", "newborn", "infant", "feeding", "feed", "milk", "breastfeeding", "formula"]],
     "answer": "Breast milk adapts to your baby's needs and passes on antibodies that lower infection "
               "risk, and it's free, but it can be hard to get going and relies on the mother. "
               "Formula is a safe, complete alternative that lets anyone do feeds and shows exactly "
               "how much the baby drinks. A fed baby and a supported parent matter most; many "
               "families combine both."},
    {"id": "baby.cloth_disposable",
     "sides": [["cloth", "reusable", "cloth diapers"], ["disposable", "disposables", "disposable diapers"]],
     "also": [["diaper", "diapers", "nappy", "nappies"]],
     "answer": "Disposable diapers are the most convenient and absorbent, great for nights and "
               "travel, but they're an ongoing cost and create lots of landfill waste. Cloth diapers "
               "cost more upfront but save hundreds over time, especially with a second child, and "
               "cut waste, at the price of more laundry. Many families use cloth at home and "
               "disposables when out."},
    {"id": "work.resume_cover_letter",
     "sides": [["resume", "resumes", "cv", "résumé"], ["cover letter", "cover letters"]],
     "answer": "Your resume is a structured list of your experience, skills and education. A cover "
               "letter is a short personal letter, three or four paragraphs, explaining why you want "
               "this particular job and how your background fits it, telling the story behind one "
               "or two highlights. Recruiters skim resumes; a good cover letter gives them a reason "
               "to call."},
    {"id": "work.employee_contractor",
     "sides": [["employee", "employees", "w2", "w 2", "staff", "employed"],
               ["contractor", "contractors", "independent contractor", "freelancer", "freelancers",
                "freelance", "1099", "self employed", "freelancing"]],
     "not": _HOME_JOB,
     "answer": "An employee works under the company's direction, gets a regular paycheck with taxes "
               "withheld, and usually gets benefits like paid leave and health insurance. An "
               "independent contractor or freelancer runs their own business: they set their own "
               "hours and methods, often serve several clients, pay their own taxes and get no "
               "benefits, but can charge higher rates."},
    {"id": "work.salary_hourly",
     "sides": [["salary", "salaried", "salaries"], ["hourly", "hourly wage", "wage", "wages", "hourly pay",
                                                    "hourly rate"]],
     "answer": "A salary is a fixed yearly amount paid in equal installments whatever hours you work, "
               "giving predictable income and often benefits, though long weeks don't earn more. "
               "Hourly pay means you're paid for each hour worked, and in the US you usually get "
               "time-and-a-half for overtime past 40 hours, but income drops if shifts are cut."},
    {"id": "work.job_career",
     "sides": [["job", "jobs"], ["career", "careers"]],
     "answer": "A job is a position you do to earn money, often for a shorter stretch. A career is the "
               "longer path you build over years in a field, where each role adds skills, "
               "experience and progress toward bigger goals. A summer job at a café is a job; "
               "working your way from junior designer to creative director is a career."},
    {"id": "work.manager_leader",
     "sides": [["manager", "managers", "management", "boss"], ["leader", "leaders", "leadership"]],
     "answer": "A manager is a formal role responsible for planning, organizing and making sure work "
               "gets done on time and on budget. A leader inspires and influences people toward a "
               "vision, and can be anyone on the team, with or without a title. The best managers "
               "are leaders too: they handle the process and motivate the people."},
    {"id": "work.hard_soft_skills",
     "sides": [["hard skills", "hard skill", "hard", "technical skills"], ["soft skills", "soft skill", "soft",
                                                                           "people skills"]],
     "also": [["skill", "skills"]],
     "answer": "Hard skills are teachable, measurable abilities for a specific job, like coding, "
               "accounting, a foreign language or running machinery, and they're easy to prove on a "
               "resume. Soft skills are how you work with people and handle situations, like "
               "communication, teamwork, problem-solving and adaptability. Employers want both but "
               "often say soft skills are harder to find."},
    {"id": "work.remote_hybrid_office",
     "sides": [["remote", "remote work", "work from home", "wfh", "working from home", "remotely", "fully remote"],
               ["hybrid", "hybrid work"], ["in office", "office", "in person", "on site", "onsite", "the office"]],
     "also": [["work", "job", "jobs", "working", "role", "position", "company", "employer", "office", "wfh"]],
     "not": ["class", "classes", "school", "course", "courses", "learning", "college", "degree"],
     "answer": "Remote work means working entirely from home or anywhere, with no commute and more "
               "flexibility, but it can feel isolating and blurs work and home life. In-office work "
               "makes collaboration, mentoring and switching off at the end of the day easier. "
               "Hybrid splits the week, often two or three office days, to get some of each."},
    {"id": "work.internship_apprenticeship",
     "sides": [["internship", "internships", "intern"], ["apprenticeship", "apprenticeships", "apprentice"]],
     "answer": "An internship is a short placement, often a summer or a semester, for students or "
               "graduates to gain experience in an office or field; it may be paid or unpaid. An "
               "apprenticeship is a longer, paid program, often one to four years, combining "
               "on-the-job training with classroom learning, leading to a qualification in a skilled "
               "trade like electrician, plumber or chef."},
    {"id": "work.mentor_coach",
     "sides": [["mentor", "mentors", "mentorship", "mentoring"], ["coach", "coaches", "coaching", "career coach"]],
     "not": ["sports", "team", "soccer", "football", "basketball", "bus"],
     "answer": "A mentor is usually someone more experienced in your field who shares advice, "
               "contacts and career wisdom over a long relationship, often unpaid. A coach is "
               "typically a trained professional, often paid, who works with you for a set period on "
               "specific goals like leadership or public speaking, mainly by asking questions that "
               "help you find your own answers."},
    {"id": "work.laid_off_fired",
     "sides": [["laid off", "layoff", "layoffs", "lay off", "redundancy", "made redundant", "lay offs"],
               ["fired", "terminated", "termination", "dismissed", "sacked", "getting fired"]],
     "answer": "Being laid off means the company cut your job for business reasons, like budget cuts "
               "or restructuring, not your performance, so you can say so openly in interviews and "
               "usually qualify for unemployment benefits. Being fired means you were dismissed for "
               "performance or conduct, which can affect benefits and is harder to explain later."},
    {"id": "work.startup_corporation",
     "sides": [["startup", "startups", "start up", "small company", "small business", "start ups"],
               ["corporation", "corporate", "big company", "large company", "corporations", "big companies",
                "large companies", "big corporation"]],
     "answer": "At a startup you'll wear many hats, learn fast, see your impact directly and may get "
               "equity, but pay can be lower, hours long and job security shaky. A large company "
               "offers stability, structured training, clear career paths, better benefits and a "
               "known name, but roles are narrower and decisions slower. Startups suit risk-takers; "
               "corporations suit steady climbers."},
    {"id": "school.public_private_charter",
     "sides": [["public school", "public schools", "public", "state school", "state schools"],
               ["private school", "private schools", "private", "independent school"],
               ["charter school", "charter schools", "charter"]],
     "also": [["school", "schools", "education", "schooling"]],
     "answer": "Public schools are free, funded by taxes and open to every child in the area, "
               "following state standards. Private schools charge tuition and set their own "
               "curriculum and admissions, often with smaller classes and a religious or special "
               "focus. Charter schools are publicly funded and free but run independently, with more "
               "freedom in teaching methods, and often admit by lottery."},
    {"id": "school.homeschool_traditional",
     "sides": [["homeschool", "homeschooling", "home school", "home schooling", "home education", "homeschooled"],
               ["traditional school", "regular school", "public school", "school", "traditional schooling",
                "private school", "normal school"]],
     "answer": "Homeschooling gives one-on-one attention, flexible pacing and schedules, and full "
               "control over what and how your child learns, but it takes a lot of a parent's time "
               "and needs a plan for friendships, through co-ops, clubs and sports. Traditional "
               "school offers trained teachers, daily time with peers, and activities, but less "
               "individual attention."},
    {"id": "school.montessori_traditional",
     "sides": [["montessori"], ["traditional", "regular", "conventional", "public school", "regular school"]],
     "answer": "Montessori classrooms are child-led: kids of mixed ages choose from hands-on materials "
               "and work at their own pace, with teachers guiding rather than lecturing and little "
               "focus on grades. Traditional schools are teacher-led, with same-age classes, set "
               "lessons, homework and tests on a shared schedule. Montessori suits independent, "
               "curious kids; traditional suits those who like structure."},
    {"id": "college.college_university",
     "sides": [["college", "colleges"], ["university", "universities"]],
     "answer": "In the US the words are mostly interchangeable, but a university is usually bigger "
               "and offers graduate degrees and research, while a college typically focuses on "
               "undergraduate degrees, and community colleges offer two-year associate degrees. In "
               "the UK, 'college' often means a school for 16 to 18-year-olds or part of a "
               "university."},
    {"id": "college.community_college_university",
     "sides": [["community college", "community colleges", "junior college", "cc"],
               ["university", "universities", "four year college", "4 year college", "state school",
                "four year university"]],
     "answer": "Community colleges offer two-year associate degrees and certificates for a fraction "
               "of the cost, with smaller classes, open admission and flexible schedules. "
               "Universities offer four-year bachelor's and graduate degrees, more majors, research "
               "and campus life, at a higher price. Many students save money by doing two years at "
               "a community college, then transferring."},
    {"id": "college.degree_levels",
     "sides": [["associate", "associates", "associate's", "associate degree"],
               ["bachelor", "bachelors", "bachelor's", "bachelor's degree", "undergraduate degree"],
               ["master", "masters", "master's", "master's degree"], ["phd", "doctorate", "ph d", "doctoral"]],
     "also": [["degree", "degrees", "phd", "doctorate", "school", "college", "university"]],
     "answer": "An associate degree takes about two years, often at a community college. A "
               "bachelor's takes about four years and is the standard requirement for many "
               "professional jobs. A master's adds one to two years of advanced study in a "
               "specialty, and a PhD (doctorate) takes several more years of original research, "
               "leading to academic and research careers."},
    {"id": "college.ba_bs",
     "sides": [["ba", "b a", "bachelor of arts"], ["bs", "b s", "bsc", "bachelor of science", "b sc"]],
     "answer": "A Bachelor of Arts (BA) includes more courses in humanities, languages and social "
               "sciences, for a broader liberal arts education. A Bachelor of Science (BS or BSc) "
               "focuses more on math, science and technical courses within the major. Many subjects, "
               "like psychology or economics, offer both, and employers rarely mind which, beyond "
               "the skills you gained."},
    {"id": "college.major_minor",
     "sides": [["major", "majors"], ["minor", "minors"]],
     "also": [["college", "university", "degree", "study", "studying", "school", "course", "courses", "class",
               "classes", "student", "students", "majoring", "minoring", "declare"]],
     "answer": "Your major is your main field of study in college, a large share of your courses, "
               "often a third to half, and it appears on your degree. A minor is a smaller second "
               "focus, usually five or six courses, adding a complementary skill or interest. Many "
               "students pair a practical major with a passion minor, or the other way round."},
    {"id": "college.sat_act",
     "sides": [["sat", "sats"], ["act", "acts"]],
     "also": [["test", "tests", "college", "colleges", "score", "scores", "exam", "exams", "prep", "take",
               "taking", "admissions"]],
     "answer": "Every US college accepts both, so pick the one that suits you. The SAT covers reading, "
               "writing and math, now on a shorter digital test with more time per question. The ACT "
               "covers English, math and reading, plus a science section, and moves faster, so it "
               "rewards quick working. Take a free practice test of each and see where you score "
               "better."},
    {"id": "college.weighted_unweighted",
     "sides": [["weighted", "weighted gpa"], ["unweighted", "unweighted gpa"]],
     "also": [["gpa", "grade point average", "grades"]],
     "answer": "An unweighted GPA uses a 4.0 scale where an A counts as 4.0 however hard the class. A "
               "weighted GPA gives extra points for harder classes like honors, AP or IB, often up to "
               "5.0 for an A, so it can go above 4.0. Colleges usually look at both, plus how "
               "challenging your courses were."},
    {"id": "school.online_in_person",
     "sides": [["online", "online classes", "online learning", "virtual", "remote", "online school", "distance learning"],
               ["in person", "face to face", "classroom", "on campus", "traditional", "in person classes"]],
     "also": [["class", "classes", "course", "courses", "learning", "school", "college", "degree", "lessons",
               "study", "studying", "tutoring", "university"]],
     "answer": "Online classes let you study anytime and anywhere at your own pace, often for less "
               "money, but they demand strong self-discipline and offer fewer chances to connect "
               "with classmates. In-person classes give structure, live discussion, hands-on labs "
               "and easy access to teachers, but you must be there on a fixed schedule. Choose based "
               "on how you stay motivated."},
    {"id": "school.ap_ib_dual",
     "sides": [["ap", "advanced placement", "ap classes"], ["ib", "international baccalaureate"],
               ["dual enrollment", "dual credit"], ["honors", "honors classes"]],
     "answer": "AP (Advanced Placement) lets you take single college-level courses in subjects you "
               "choose, with a May exam that can earn college credit. IB (International "
               "Baccalaureate) is a demanding two-year program of six subjects plus an extended "
               "essay, theory of knowledge and service. Dual enrollment means taking real college "
               "classes for credit. Honors classes are tougher high school classes with no college "
               "credit."},
    {"id": "college.scholarship_grant_loan",
     "sides": [["scholarship", "scholarships"], ["grant", "grants", "pell grant"], ["loan", "loans", "student loan",
                                                                                   "student loans"]],
     "answer": "Scholarships and grants are both free money you don't repay. Scholarships are usually "
               "awarded for merit, like grades, sports, art or service, while grants are usually "
               "based on financial need, like the US Pell Grant. Loans must be paid back with "
               "interest, so use up scholarships and grants first."},
    {"id": "college.undergraduate_graduate",
     "sides": [["undergraduate", "undergrad", "undergraduates", "undergrads"],
               ["graduate", "graduate school", "grad school", "postgraduate", "postgrad", "graduate degree"]],
     "answer": "Undergraduate study is your first degree after high school, usually a four-year "
               "bachelor's (three in the UK), with broad general courses plus a major. Graduate "
               "study comes after, for a master's, PhD or professional degree like law or medicine, "
               "and is narrower, more specialized and research-heavy, with smaller classes."},
    {"id": "school.formative_summative",
     "sides": [["formative"], ["summative"]],
     "answer": "Formative assessment happens during learning, like quick quizzes, exit tickets or "
               "drafts, to check understanding and adjust teaching, and it's usually low-stakes. "
               "Summative assessment comes at the end of a unit or course, like a final exam, "
               "project or standardized test, to measure what was learned, and it usually counts "
               "toward the grade. Formative is a checkup; summative is the verdict."},
    {"id": "school.stem_steam",
     "sides": [["stem"], ["steam"]],
     "also": [["education", "school", "learning", "subjects", "science", "arts", "art", "math", "stem", "kids",
               "program", "programs", "classes"]],
     "answer": "STEM stands for science, technology, engineering and math. STEAM adds the arts, "
               "including design, music and creative thinking, on the idea that creativity drives "
               "innovation, so a STEAM project might have students design, build and creatively "
               "present a model rather than just test it."},
    {"id": "clean.clean_sanitize_disinfect",
     "sides": [["cleaning", "clean", "cleaner"], ["sanitizing", "sanitize", "sanitising", "sanitise", "sanitizer"],
               ["disinfecting", "disinfect", "disinfectant", "disinfectants"], ["sterilizing", "sterilize", "sterilise"]],
     "also": [["sanitize", "sanitizing", "sanitise", "disinfect", "disinfecting", "disinfectant", "sterilize",
               "sterilizing", "germs", "bacteria"]],
     "not": ["hand sanitizer", "hands"],
     "answer": "Cleaning removes dirt, grime and many germs with soap or detergent and water. "
               "Sanitizing lowers germs to a safe level, which is enough for kitchen counters and "
               "cutting boards. Disinfecting kills nearly all germs on a surface, using products like "
               "diluted bleach left wet for the time on the label, and is for bathrooms or when "
               "someone is sick. Clean first: disinfectants work poorly on dirty surfaces."},
    {"id": "clean.vinegar_bleach",
     "sides": [["vinegar", "white vinegar"], ["bleach", "chlorine bleach"], ["baking soda"]],
     "also": [["clean", "cleaning", "cleaner", "mold", "mould", "stain", "stains", "disinfect", "bathroom", "kitchen",
               "laundry", "grout", "toilet"]],
     "answer": "Vinegar is a mild acid that dissolves limescale, soap scum and hard-water spots and "
               "deodorizes, but it isn't a registered disinfectant. Bleach really disinfects and "
               "whitens, killing most germs and mold on hard surfaces, but it's harsh on fabrics, "
               "skin and lungs. Baking soda is a gentle abrasive for scrubbing. Never mix bleach "
               "with vinegar or ammonia: it releases toxic gas."},
    {"id": "money.snowball_avalanche",
     "sides": [["snowball", "debt snowball", "snowball method"], ["avalanche", "debt avalanche", "avalanche method"]],
     "answer": "Both pay minimums on every debt and throw extra money at one. The avalanche method "
               "targets the highest interest rate first, which saves the most money. The snowball "
               "method pays off the smallest balance first, which gives quick wins that keep many "
               "people motivated. Choose avalanche if you're disciplined, snowball if you need early "
               "momentum."},
    {"id": "money.emergency_fund_savings",
     "sides": [["emergency fund", "emergency funds", "rainy day fund"], ["savings", "savings account", "sinking fund",
                                                                          "investments", "regular savings"]],
     "answer": "An emergency fund is money set aside only for surprises, like job loss, car repairs or "
               "medical bills, ideally three to six months of essential expenses in an easy-access "
               "savings account. Other savings are for planned goals, like a vacation, a house or "
               "retirement. Keeping them separate stops you raiding the safety net for a holiday."},
    {"id": "work.certification_degree",
     "sides": [["certification", "certifications", "certificate", "certificates"], ["degree", "degrees",
                                                                                   "college degree"]],
     "answer": "A degree is a broad education from a college or university, taking two to four years "
               "or more, and is required for many professional careers. A certification is a "
               "shorter, focused credential showing a specific skill, like project management, IT or "
               "first aid, often earned in weeks or months by passing an exam. Certifications are a "
               "fast way to change fields or boost a resume you already have."},
    {"id": "food.best_before_use_by",
     "sides": [["best before", "best by", "best if used by"], ["use by", "expiration date", "expiry date",
                                                               "expiration", "expiry"], ["sell by"]],
     "answer": "'Best before' or 'best by' is about quality: food is usually still safe after that "
               "date but may be less fresh or tasty, especially dry, canned and frozen goods. 'Use "
               "by' or an expiration date is about safety for perishables like meat, fish and "
               "dairy, so don't eat them after it. 'Sell by' is just for the store's stock "
               "rotation."},
    {"id": "env.upcycling_recycling",
     "sides": [["upcycling", "upcycle", "upcycled"], ["recycling", "recycle", "recycled"], ["downcycling", "downcycle"]],
     "answer": "Recycling breaks a material down, by shredding, melting or pulping, to make new "
               "products, which takes energy. Upcycling reuses an item creatively as it is, turning "
               "it into something of equal or higher value without breaking it down, like making "
               "jars into lamps or old jeans into a bag. Downcycling turns material into something "
               "of lower quality, like paper into cardboard."},
    {"id": "home.bed_sizes",
     "sides": [["twin", "twin bed", "single", "single bed", "twin xl"], ["full", "full bed", "double", "double bed"],
               ["queen", "queen bed", "queen size"], ["king", "king bed", "king size", "california king"]],
     "also": [["bed", "beds", "mattress", "mattresses", "sheets", "size", "sizes"]],
     "answer": "In the US, a twin is 38 × 75 inches, fine for one child or adult (twin XL adds 5 "
               "inches of length, common in dorms). A full or double is 54 × 75, cozy for one "
               "adult. A queen is 60 × 80, the most popular choice for couples, and a king is 76 × "
               "80, the width of two twin XLs. A California king is narrower but longer."},
    {"id": "home.gas_electric_dryer",
     "sides": [["gas dryer", "gas", "gas dryers"], ["electric dryer", "electric", "electric dryers"],
               ["heat pump dryer", "heat pump"]],
     "also": [["dryer", "dryers", "drying", "laundry"]],
     "answer": "Gas dryers cost more to buy and need a gas line, but they heat faster and are usually "
               "cheaper to run. Electric dryers are cheaper upfront and just need a 240-volt outlet, "
               "but use more energy per load. Heat pump dryers are the most efficient and gentlest "
               "on clothes, need no vent, but take longer per load."},
    {"id": "home.window_insulation_types",
     "sides": [["double pane", "double glazed", "double glazing", "double paned"], ["single pane", "single glazed",
                                                                                    "single glazing"],
               ["triple pane", "triple glazed", "triple glazing"]],
     "also": [["window", "windows", "glass", "glazing", "pane"]],
     "answer": "Single-pane windows are one sheet of glass, so they leak heat, feel drafty and let "
               "in more noise. Double-pane windows have two sheets with an insulating gas gap, "
               "cutting heat loss roughly in half and quieting traffic. Triple-pane adds a third "
               "layer for very cold climates or noisy streets, but costs and weighs more."},
]
