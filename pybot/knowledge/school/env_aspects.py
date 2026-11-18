"""Pollution and recycling asks (task #12): each kind of pollution x what it does, how to cut it
and whether it's getting better; "Can I recycle X?" for everyday items; and the recycling asks
around them (why bother, what happens to it, is it worth it, the numbers on plastic, rinsing,
how long trash lasts, where to start with less waste, easy ways to help the environment).

Definitions ("what is smog", "what is noise pollution") are glossary terms. The causes of air,
water, soil and light pollution are the fallback primers in topics/school.py, which already lead
with them; light pollution's effects, batteries, plastic bags vs paper and using less plastic are
in everyday_earth.py; indoor air is home/eco_living.py."""

# ---- pollution: kind x aspect ----

_CAUSES = ["cause", "causes", "caused", "causing", "come from", "comes from", "source", "sources", "reason",
           "reasons", "why is there", "what makes", "responsible", "where does it come from"]
_EFFECTS = ["effect", "effects", "affect", "affects", "affecting", "impact", "impacts", "harm", "harms", "harmful",
            "harming", "damage", "damages", "bad for", "so bad", "why is it bad", "how bad", "is it bad",
            "dangerous", "danger", "dangers", "hurt", "hurts", "consequence*", "what does it do", "what happens",
            "problem with", "problems", "kill", "kills", "threat", "threaten*", "safe", "health", "sick", "disease*"]
_PREVENT = ["prevent", "prevented", "preventing", "prevention", "reduce", "reducing", "cut", "cutting", "lower",
            "stop", "stopping", "fix", "fixing", "solve", "solving", "solution*", "what can i do", "what can we do",
            "how can i help", "how can we help", "what can be done", "can be done", "fight", "combat", "tackle",
            "control", "less", "avoid", "clean up", "do about it", "do my part", "make a difference", "help",
            "decrease", "minimize", "minimise", "protect"]
_TREND = ["getting better", "getting worse", "better or worse", "worse or better", "improving", "improved",
          "worsening", "increasing", "decreasing", "going up", "going down", "trend", "any better", "progress",
          "than before", "than it used to", "used to be", "over the years", "still a problem", "is it better",
          "is it worse", "gotten better", "gotten worse", "improve over"]
_HEALTH = ["health", "healthy", "our health", "my health", "our bodies", "body", "lungs", "breathing", "sick",
           "illness", "disease", "diseases", "asthma", "cancer", "humans", "people", "us", "kids", "children",
           "me", "die", "deaths"]
# Live readings and indoor air belong to the live and home modules.
_POLLUTION_NOT = ["today", "right now", "tonight", "tomorrow", "this week", "currently", "current", "forecast",
                  "near me", "in my area", "indoor*", "in my home", "in my house", "at home", "inside", "apartment",
                  "bedroom", "office", "air purifier*"]

_AIR = ["air pollution", "air quality", "smog", "polluted air", "dirty air", "air pollutants", "air is polluted",
        "pollution in the air", "pollution in our air", "air is dirty"]
_WATER = ["water pollution", "polluted water", "river pollution", "polluted river", "polluted rivers",
          "polluted lake*", "lake pollution", "water contamination", "contaminated water", "water is polluted",
          "pollution in rivers", "pollution in our rivers", "pollution in the river", "pollution in the rivers",
          "rivers are polluted", "lakes are polluted", "pollution in lakes", "pollution in our lakes",
          "pollution in our water", "pollution in the water"]
_OCEAN = ["ocean pollution", "marine pollution", "sea pollution", "polluted ocean*", "polluted sea*",
          "plastic in the ocean", "plastic in the sea", "plastic in our oceans", "ocean plastic", "trash in the ocean",
          "garbage in the ocean", "pollution in the ocean", "pollution in the sea", "oceans are polluted"]
_PLASTIC = ["plastic pollution", "plastic waste", "plastic litter", "plastic trash", "plastic garbage",
            "plastic problem", "too much plastic"]
_SOIL = ["soil pollution", "soil contamination", "land pollution", "contaminated soil", "polluted soil"]
_NOISE = ["noise pollution", "noise levels", "traffic noise", "street noise", "city noise", "noisy city",
          "noisy neighborhood", "noisy neighbourhood", "noisy street", "noise from traffic", "constant noise"]
_LIGHT = ["light pollution"]
_ANY_POLLUTION = ["pollution", "pollutions", "polluted", "pollute", "polluting", "pollutants"]
# The general cells give way to a named kind.
_KINDS = ["air", "water", "ocean*", "sea", "seas", "river*", "lake*", "plastic*", "soil", "land", "noise", "light",
          "smog", "microplastic*", "thermal", "radioactive", "nuclear"]


# Noise and light at home are still those kinds of pollution; only live readings are someone else's.
_LIVE_NOT = ["today", "right now", "tonight", "tomorrow", "this week", "forecast"]
_NOISE_NOT = _LIVE_NOT + ["baby", "babies", "white noise", "sound machine*", "headphones", "earbuds", "dog", "dogs",
                          "my car", "engine", "fridge", "washing machine", "ears ringing", "tinnitus"]


def _cell(kind, aspect, names, also, text, weight=0.06, not_=(), base_not=_POLLUTION_NOT):
    return {"id": "school.pollution.%s_%s" % (kind, aspect), "any": names, "also": also,
            "not": base_not + list(not_), "answers": [text], "ask": "", "weight": weight}


_POLLUTION = [
    # general
    _cell("general", "causes", _ANY_POLLUTION, [_CAUSES],
          "Most pollution comes from burning coal, oil and gas in cars, power plants and factories, which dirties "
          "the air; from farms, sewage and industry, which wash fertilizer, waste and chemicals into rivers and "
          "seas; and from trash, especially plastic, that gets littered or dumped. Mining, building work and "
          "wildfires add more.", 0.0, _KINDS),
    _cell("general", "health", _ANY_POLLUTION, [_EFFECTS, _HEALTH],
          "Dirty air is the biggest health threat from pollution: tiny particles from traffic, factories and smoke "
          "get deep into the lungs and blood, raising the risk of asthma, heart attacks, strokes and lung cancer, "
          "and the WHO links air pollution to about 7 million early deaths a year. Dirty water spreads diarrhea "
          "and cholera, and lead harms children's brains.", 0.02, _KINDS),
    _cell("general", "effects", _ANY_POLLUTION, [_EFFECTS],
          "Pollution harms nature in many ways: plastic tangles and chokes sea turtles, seabirds and whales, oil "
          "spills coat feathers and fur, fertilizer runoff feeds algae blooms that suffocate fish, acid rain "
          "damages forests and lakes, and pesticides kill bees and the birds that eat insects. Greenhouse gas "
          "pollution is also warming the climate.", -0.02, _KINDS + _HEALTH),
    _cell("general", "prevent", _ANY_POLLUTION, [_PREVENT],
          "The biggest cuts come from burning less fuel and throwing away less: walk, bike or take transit instead "
          "of driving, save energy at home, buy less single-use plastic, recycle properly, and never pour oil, "
          "paint or chemicals down the drain. Planting trees and joining a local cleanup help too, and cleaner "
          "rules for cars and factories matter most of all.", -0.02, _KINDS + ["kids", "children", "students"]),
    _cell("general", "trend", _ANY_POLLUTION, [_TREND],
          "It's mixed. Air in Europe, North America and Japan is far cleaner than in the 1970s thanks to cleaner "
          "cars and power plants, China has cut its smog sharply since 2013, and the ozone layer is healing. But "
          "air in much of South Asia and Africa is still very dirty, and plastic waste keeps growing every year.",
          0.08, _KINDS),
    # air
    _cell("air", "effects", _AIR, [_EFFECTS],
          "Breathing polluted air inflames the lungs and blood vessels: it triggers asthma attacks and raises the "
          "risk of heart disease, strokes and lung cancer, and the tiniest particles, called PM2.5, even reach the "
          "bloodstream. Children, older people and anyone with heart or lung problems are hit hardest. It also "
          "causes smog, haze and acid rain, which harm crops and forests.",
          not_=["outside", "outdoors", "run", "running", "exercise", "walk"]),
    _cell("air", "prevent", _AIR, [_PREVENT],
          "The biggest cuts come from burning less fuel: walk, bike or take transit instead of driving, switch to "
          "an electric car or heat pump when you can, use clean electricity, and don't burn trash or garden waste. "
          "Cities help with low-emission zones, more trees and better public transport; on bad-air days, stay "
          "indoors and run an air purifier."),
    _cell("air", "trend", _AIR, [_TREND],
          "In most rich countries it's much better than it was: US emissions of the main air pollutants have "
          "dropped about 78% since 1970 even as the economy grew, and Europe and China have cut city smog sharply "
          "in the last 20 years. But air in much of South Asia and Africa is still very dirty, and wildfire smoke "
          "is making some summers worse.", 0.1),
    {"id": "school.pollution.air_exercise", "any": _AIR + ["wildfire smoke", "aqi"],
     "also": [["run", "running", "jog", "jogging", "exercise", "exercising", "work out", "workout", "workouts",
               "bike", "biking", "cycle", "cycling", "train", "training", "walk", "walking", "hike", "hiking"],
              ["outside", "outdoors", "safe", "okay", "ok", "should i", "healthy", "bad idea", "still"]],
     "not": ["indoor*", "inside", "treadmill", "gym"],
     "answers": ["Usually yes: for most people the benefits of exercise outweigh the harm from everyday city air. "
                 "Check the air quality index first: above 100, people with asthma or heart or lung problems should "
                 "go easier or train indoors, and above 150 everyone should. Run early in the morning, away from "
                 "busy roads and in parks, where pollution is lowest."],
     "ask": "", "weight": 0.16},
    {"id": "school.pollution.most_polluted", "any": ["most polluted", "worst air", "dirtiest air", "worst pollution",
                                                    "highest pollution", "most smog"],
     "also": [["country", "countries", "city", "cities", "place", "places", "capital", "capitals", "world",
               "on earth", "nation", "nations"]],
     "not": ["river", "rivers", "ocean", "oceans", "sea", "beach*", "lake*", "my city", "in my area", "near me",
             "today", "right now"],
     "answers": ["It shifts a little each year, but in recent air-quality rankings the dirtiest air is in South Asia "
                 "and parts of Africa: Bangladesh, Pakistan, India and Chad top the country lists, most of the world's "
                 "most polluted cities are in northern India and Pakistan, and New Delhi is usually ranked among the "
                 "worst capitals."],
     "ask": "", "weight": 0.06},
    # water
    _cell("water", "effects", _WATER, [_EFFECTS],
          "Polluted water spreads diseases like cholera and diarrhea when people drink it, and toxic metals like "
          "lead and mercury build up in fish and in us. In rivers and lakes, fertilizer runoff feeds algae blooms "
          "that use up the oxygen and suffocate fish, and oil and plastic coat or choke birds, turtles and other "
          "wildlife.", not_=["drink", "drinking", "tap water", "filter*", "boil"]),
    _cell("water", "prevent", _WATER, [_PREVENT],
          "At home, keep chemicals out of drains: never pour oil, grease, paint, medicines or cleaning products "
          "down the sink or storm drains, pick up dog poop and litter, and use less fertilizer and pesticide on "
          "lawns. On a bigger scale, good sewage treatment, strips of plants along farm streams and limits on "
          "factory waste make the biggest difference."),
    _cell("water", "trend", _WATER, [_TREND],
          "Many rivers in rich countries are much cleaner than 50 years ago: the Thames and the Rhine, once nearly "
          "lifeless, have fish again, and US rivers no longer catch fire the way Ohio's Cuyahoga did in 1969. But "
          "farm runoff, plastic and sewage overflows are still big problems, and in many poorer countries water "
          "pollution is getting worse as cities grow.", 0.1),
    # ocean
    _cell("ocean", "causes", _OCEAN, [_CAUSES],
          "About 80% of ocean pollution starts on land: plastic and other litter washed down rivers and blown off "
          "beaches, farm fertilizer and sewage runoff, and chemicals from factories and cities. The rest comes "
          "from ships, oil spills and lost fishing gear, which makes up a large share of the floating plastic in "
          "the Great Pacific Garbage Patch."),
    _cell("ocean", "effects", _OCEAN + ["plastic", "plastics", "trash", "garbage", "litter", "pollution", "oil spill*"],
          [_EFFECTS, ["sea animals", "sea life", "marine life", "marine animals", "ocean animals", "sea creatures",
                      "fish", "turtles", "sea turtles", "whales", "dolphins", "seabirds", "seals", "coral*",
                      "the ocean", "oceans", "the sea"]],
          "Sea animals get tangled in nets, rings and bags, or swallow plastic they mistake for food, which fills "
          "their stomachs so they starve; sea turtles, seabirds, seals and whales are all hit. Oil spills coat "
          "feathers and fur, fertilizer runoff creates low-oxygen dead zones where fish can't live, and toxins "
          "like mercury build up in big fish like tuna.", 0.08, ["eat fish", "eating fish", "safe to eat"]),
    _cell("ocean", "prevent", _OCEAN, [_PREVENT],
          "Most ocean plastic comes from land, so the biggest help is using less single-use plastic (bottles, "
          "bags, straws, takeout boxes), putting trash in a bin even far from the coast, and joining beach or "
          "river cleanups. Choose sustainably caught seafood, pick up after your dog, and keep oil, paint and "
          "chemicals out of storm drains, which often flow straight to the sea."),
    # plastic
    _cell("plastic", "causes", _PLASTIC, [_CAUSES],
          "Most plastic pollution comes from single-use packaging, bottles, bags and food wrappers that get "
          "littered, blow out of open dumps or wash down rivers to the sea. Fishing nets, tire dust and the tiny "
          "fibers shed by synthetic clothes in the wash add microplastics. Only about 9% of all plastic ever made "
          "has been recycled."),
    _cell("plastic", "effects", _PLASTIC, [_EFFECTS],
          "Plastic hurts wildlife in two ways: animals get tangled in nets, rings and bags, and they swallow it, "
          "mistaking bags for jellyfish or bits for food, which fills their stomachs so they starve. As it breaks "
          "into microplastics it spreads through the food chain, and it has now been found in tap water, sea "
          "salt, fish and even human blood."),
    _cell("plastic", "prevent", _PLASTIC, [_PREVENT],
          "Use less of it first: carry a reusable bottle, cup and shopping bag, skip straws and plastic cutlery, "
          "and buy loose fruit and refills. Make sure what you do use is binned or recycled, never littered. The "
          "bigger fixes are bans on single-use items, bottle deposit schemes, which get back over 90% of bottles, "
          "and making companies pay for their packaging."),
    _cell("plastic", "trend", _PLASTIC, [_TREND],
          "Getting worse so far: the world makes about 400 million tonnes of plastic a year, roughly double what "
          "it made in 2000, and that's expected to keep rising. But more and more countries are banning plastic "
          "bags and single-use items, and nations are negotiating a global plastics treaty.", 0.1),
    {"id": "school.pollution.microplastics", "any": ["microplastic", "microplastics", "micro plastics",
                                                     "nanoplastic*"],
     "also": [_EFFECTS + ["bad", "worry", "worried", "concerned", "should i be"]],
     "not": ["what are microplastics", "what is a microplastic", "where do", "come from"],
     "answers": ["Scientists are still working that out. Microplastics are now found in our blood, lungs, food and "
                 "water, and lab studies link them to inflammation and cell damage, but it isn't yet clear how much "
                 "harm everyday levels do to people. Cutting single-use plastic, not microwaving food in plastic "
                 "and filtering tap water all reduce how much you take in."],
     "ask": "", "weight": 0.08},
    # soil
    _cell("soil", "effects", _SOIL, [_EFFECTS],
          "Polluted soil harms everything that grows in it: crops take up toxic metals and chemicals that end up "
          "in our food, earthworms and soil microbes die off so the soil grows less, and rain washes the pollution "
          "into the groundwater and rivers we drink from."),
    _cell("soil", "prevent", _SOIL, [_PREVENT],
          "Use fewer chemicals: compost instead of piling on synthetic fertilizer, try natural pest control, and "
          "take batteries, paint, oil and electronics to proper drop-off points instead of the trash. Cutting "
          "litter and plastic waste, recycling, and cleaning up old factory and mine sites, sometimes with plants "
          "that soak up metals, all help."),
    # noise
    _cell("noise", "causes", _NOISE, [_CAUSES],
          "Most noise pollution comes from traffic, especially trucks, motorbikes and horns, plus airplanes, trains, "
          "construction and factories. Bars, concerts, sirens and leaf blowers add to it, and in neighborhoods "
          "it's often neighbors, barking dogs and air-conditioners. Cities are the noisiest because all these "
          "sources pile up.", base_not=_NOISE_NOT),
    _cell("noise", "effects", _NOISE, [_EFFECTS],
          "Constant noise does more than annoy: it disturbs sleep, raises stress hormones and blood pressure, and "
          "over years increases the risk of heart disease, while long exposure to anything above about 85 dB, "
          "like heavy traffic, can damage hearing. It also drives birds and whales off course because they can't "
          "hear each other's calls.", base_not=_NOISE_NOT),
    _cell("noise", "prevent", _NOISE, [_PREVENT + ["block", "deal with", "cope", "sleep"]],
          "At home, block it: heavy curtains, rugs, door sweeps and sealing gaps around windows cut a lot of "
          "street noise, double glazing cuts more, and earplugs or a white-noise machine help you sleep. Towns "
          "reduce noise with quieter road surfaces, sound barriers, lower speed limits and quiet hours, and you "
          "can do your part by keeping music and engines down at night.", base_not=_NOISE_NOT),
    # light
    _cell("light", "prevent", _LIGHT, [_PREVENT],
          "Point lights down and only where needed: use shielded outdoor fixtures that don't shine up or sideways, "
          "pick warm-colored bulbs (3000K or lower), put outdoor lights on timers or motion sensors, and close "
          "curtains at night. Many towns are switching to dark-sky-friendly streetlights, which save energy too.",
          base_not=_LIVE_NOT),
]

# ---- "Can I recycle X?" ----

_RECYCLE = ["recycl*", "recycling bin", "recycle bin", "blue bin", "recycling box", "recyclable", "recyclables"]
_DISPOSE = ["throw away", "throw out", "dispose*", "get rid of", "what do i do with old", "what do i do with my old",
            "what should i do with old", "what should i do with my old", "what to do with old",
            "what can i do with old", "what can i do with my old", "which bin", "what bin", "in the trash",
            "in the garbage", "in the bin", "in the recycling", "trash or recycling", "landfill"]
# "Are recycled clothes good?" is about buying recycled things, and "get rid of" is also for smells, stains
# and pests; "how often should I throw away my toothbrush" is about replacing it.
_ITEM_NOT = ["made from recycled", "made of recycled", "recycled plastic", "recycled material*", "buy recycled",
             "recycled content", "out of recycled", "upcycl*", "craft*", "diy", "smell*", "stink*", "odor*",
             "odour*", "stain*", "wrinkle*", "pills", "pilling", "mold", "mould", "mildew", "lint", "fleas", "bugs",
             "moths", "germs", "bacteria", "mites", "dust", "streak*", "how often", "when should", "when to",
             "replace", "replacing"]

_ITEMS = [
    ("pizza_boxes", ["pizza box", "pizza boxes"],
     "Usually yes, if it's clean: the cardboard is recyclable, but grease and cheese spoil paper recycling. Tear "
     "off the clean lid for the recycling and put the greasy bottom in the trash or compost; some cities now take "
     "the whole box, so check your local rules.", []),
    ("plastic_bags", ["plastic bag", "plastic bags", "grocery bags", "shopping bags", "carrier bags", "bread bags",
                      "ziploc*", "zip lock bags", "plastic film", "bubble wrap", "plastic mailers"],
     "Not in most curbside bins: plastic bags and film wrap around the sorting machines and jam them. Take clean, "
     "dry bags, bread bags, bubble wrap and mailers to the drop-off bins at many supermarkets, or reuse them and "
     "switch to cloth bags.", ["paper or plastic", "better", "reusable bags"]),
    ("coffee_cups", ["coffee cup", "coffee cups", "paper cup", "paper cups", "takeaway cup*", "to go cup*",
                     "disposable cup*", "coffee cup lids"],
     "Usually not: disposable coffee cups have a thin plastic lining that most recycling plants can't separate "
     "from the paper, so they go in the trash, though some cafes and cities have special cup bins. The plastic lid "
     "is often recyclable if your area takes that type, and a reusable cup is the real fix.", []),
    ("glass", ["glass", "glass bottles", "glass jars", "glass bottle", "glass jar", "jars", "wine bottles",
               "beer bottles"],
     "Yes, glass bottles and jars can be recycled again and again without losing quality. Rinse them and take off "
     "the lids, which usually go in separately. Drinking glasses, window glass, mirrors, Pyrex and light bulbs melt "
     "differently, so they go in the trash or a special drop-off, not the bottle bin.",
     ["drinking glass*", "broken glass", "window glass", "mirror*", "pyrex", "fiberglass", "glasses"]),
    ("foil", ["aluminum foil", "aluminium foil", "tin foil", "foil trays", "foil tray", "foil"],
     "Yes, if it's clean: scrunch used foil into a ball at least the size of a fist so the machines can catch it, "
     "and foil trays can go in as they are. Foil covered in food goes in the trash, and foil-lined wrappers like "
     "chip bags usually can't be recycled.", []),
    ("styrofoam", ["styrofoam", "polystyrene", "foam cups", "foam containers", "foam takeout", "packing peanuts",
                   "foam packaging", "foam boxes", "foam trays", "styrofoam cups"],
     "Usually not curbside: foam cups, takeout boxes and packing peanuts are mostly air and contaminate other "
     "recycling, so most programs refuse them. Some towns and shipping stores take clean foam blocks or peanuts; "
     "otherwise it goes in the trash, so reuse packing peanuts and avoid foam where you can.", []),
    ("paper_towels", ["paper towel", "paper towels", "napkins", "napkin", "tissues", "used tissues", "kleenex"],
     "No: used paper towels, napkins and tissues are made of fibers too short to recycle again and are usually "
     "dirty. If they only have food or water on them they can go in a compost bin; otherwise, put them in the "
     "trash.", ["paper towel roll*", "tissue paper"]),
    ("tubes", ["toilet paper roll", "toilet paper rolls", "toilet roll", "toilet rolls", "paper towel roll",
               "paper towel rolls", "cardboard tube", "cardboard tubes", "toilet paper tube", "toilet paper tubes"],
     "Yes, cardboard toilet paper and paper towel rolls go in with your paper and cardboard recycling, or in the "
     "compost. They also make handy seed-starting pots.", []),
    ("receipts", ["receipt", "receipts", "thermal paper"],
     "Usually not: most shop receipts are shiny thermal paper coated with chemicals like BPA or BPS that "
     "contaminate recycled paper, so put them in the trash, and say no to a printed receipt when you can.",
     ["tax*", "keep", "expense*"]),
    ("clothes", ["old clothes", "clothes", "clothing", "textiles", "fabric", "fabric scraps", "old t shirts",
                 "t shirts", "old shoes", "shoes", "sneakers", "towels", "bedding", "old sheets"],
     "Not in the curbside bin, but nearly all textiles can be reused: donate wearable clothes and shoes to "
     "charity shops, and take worn-out ones, even torn or stained, to textile recycling bins or store take-back "
     "programs, where they become rags, insulation or new fibers.",
     ["donate", "donating", "donation*", "charity", "sell", "selling", "consign*", "washing machine", "dryer"]),
    ("light_bulbs", ["light bulb", "light bulbs", "lightbulb", "lightbulbs", "bulbs", "led bulbs", "cfl", "cfls",
                     "fluorescent tube*", "fluorescent bulb*"],
     "Not in the regular recycling. Old incandescent and halogen bulbs go in the trash, wrapped if broken, but "
     "CFLs and fluorescent tubes contain a little mercury and LEDs contain electronics, so take those to a "
     "hardware store collection bin or a household hazardous waste drop-off.", ["flower bulbs", "tulip*", "plant*"]),
    ("cartons", ["carton", "cartons", "milk carton*", "juice carton*", "juice box*", "tetra pak*", "tetrapak*",
                 "soup cartons", "drink boxes"],
     "Often yes: milk, juice and soup cartons are accepted in many curbside programs, which separate the paper "
     "from the plastic and foil layers. Empty and rinse them, put the caps back on, and check your local list, "
     "since not every area takes them.", ["egg carton*", "egg box*", "cigarette*"]),
    ("egg_cartons", ["egg carton", "egg cartons", "egg box", "egg boxes"],
     "Cardboard egg cartons are recyclable with paper, or compostable, as long as they're clean, and clear plastic "
     "ones marked 1 often are too. Foam egg cartons usually aren't accepted, so they go in the trash.", []),
    ("caps", ["bottle cap", "bottle caps", "bottle tops", "bottle lids", "plastic caps", "plastic lids", "caps",
              "lids"],
     "Usually yes now: screw plastic caps back onto empty bottles so they don't fall through the sorting machines, "
     "unless your area says to remove them. Metal caps from glass bottles are recyclable too; collect them in a "
     "steel can and pinch it shut so they don't get lost.", ["coffee cup*", "baseball cap*", "hats"]),
    ("wrapping_paper", ["wrapping paper", "gift wrap", "gift wrapping", "christmas paper", "greeting card*",
                        "christmas cards", "birthday cards", "holiday cards", "tissue paper"],
     "Plain paper wrapping and cards can go in paper recycling, but not if they're shiny, metallic, glittery or "
     "covered in tape and bows. Try the scrunch test: if the paper stays balled up it's recyclable; if it springs "
     "back, it goes in the trash.", []),
    ("shredded_paper", ["shredded paper", "shredded documents"],
     "Often not loose in the curbside bin, because the tiny strips fall through the sorting machines; some areas "
     "accept it sealed in a paper bag, so check locally. Otherwise compost it or use it as packing material or pet "
     "bedding.", []),
    ("cooking_oil", ["cooking oil", "frying oil", "fryer oil", "used cooking oil", "bacon grease", "vegetable oil",
                     "olive oil"],
     "Never pour it down the drain, where it clogs pipes. Let it cool, then reuse it, or seal it in a container and "
     "take it to a used cooking oil drop-off, since many recycling centers turn it into biodiesel. Small amounts "
     "can go in the trash soaked up in paper towels.", ["motor oil", "engine oil", "elbow grease"]),
    ("plastic_wrap", ["plastic wrap", "cling film", "cling wrap", "saran wrap", "shrink wrap"],
     "Usually not: cling film and plastic wrap aren't accepted in curbside bins, so they go in the trash, though "
     "some store drop-off bins take clean stretchy plastic film. Beeswax wraps or containers with lids avoid it "
     "altogether.", []),
    ("takeout", ["takeout container*", "takeaway container*", "take out container*", "to go container*",
                 "takeout boxes", "plastic containers", "food containers", "yogurt tubs", "yogurt containers",
                 "plastic tubs", "clamshell*"],
     "Rinsed plastic tubs and takeout containers marked 1, 2 or 5 are usually recyclable, and so are clean "
     "aluminum trays. Foam boxes, greasy paper boxes and black plastic usually aren't, since sorting machines can't "
     "detect black plastic, so check the number on the bottom against your local list.",
     ["styrofoam", "polystyrene", "foam"]),
    ("black_plastic", ["black plastic"],
     "Usually not: recycling plants sort plastics with light sensors that can't see black plastic, so black trays, "
     "pots and takeout boxes end up in the trash even when they're marked recyclable. Choose clear or colored "
     "packaging when you have the choice.", []),
    ("toothpaste", ["toothpaste tube*", "toothbrush", "toothbrushes"],
     "Most toothpaste tubes and toothbrushes can't go in curbside recycling, since they mix several plastics and "
     "sometimes aluminum. Newer tubes labeled recyclable can go in the bin once empty, and some brands run mail-back "
     "programs for the rest; otherwise they go in the trash.", []),
    ("cans", ["cans", "tin cans", "soda cans", "aluminum cans", "aluminium cans", "drink cans", "beer cans",
              "steel cans", "food cans", "metal cans", "empty cans", "tins"],
     "Yes, aluminum drink cans and steel food cans are some of the most valuable things in your bin, and they can "
     "be recycled endlessly. Empty and rinse them; there's no need to remove labels, and recycling aluminum uses "
     "about 95% less energy than making it new.", ["aerosol*", "spray can*", "paint can*", "trash cans",
                                                   "garbage cans"]),
    ("paper", ["paper", "cardboard", "cardboard boxes", "boxes", "newspaper", "newspapers", "magazines",
               "junk mail", "envelopes", "office paper", "printer paper", "notebooks", "shipping boxes",
               "paper plate", "paper plates"],
     "Yes, clean paper and cardboard are recyclable almost everywhere: flatten boxes, keep them dry, and pull off "
     "plastic tape and windows if they come away easily. Paper that's wet, greasy, waxed or plastic-coated, like "
     "paper plates and cups, usually can't be recycled.", ["toilet paper", "paper cut*", "paper towel*"]),
    ("plastic_bottles", ["plastic bottle", "plastic bottles", "water bottles", "soda bottles", "drink bottles",
                         "shampoo bottles", "detergent bottles", "milk jugs", "milk jug", "plastic jugs"],
     "Yes, plastic drink bottles (marked 1) and milk and detergent jugs (marked 2) are recycled almost everywhere. "
     "Empty and rinse them, and screw the cap back on unless your area says otherwise.", ["reusable"]),
    ("wrappers", ["chip bag*", "chips bag*", "crisp packet*", "crisps packet*", "snack bag*", "candy wrapper*",
                  "sweet wrapper*", "wrappers", "food wrappers", "coffee bags", "pouches", "food pouches"],
     "No, chip bags, candy wrappers and squeezy pouches are thin layers of plastic and foil glued together that "
     "can't be separated, so they go in the trash, unless a store or mail-in program near you collects them.", []),
    ("mattress", ["mattress", "mattresses", "box spring", "box springs"],
     "Not curbside, but most of a mattress can be recycled: mattress recycling centers and many retailers take old "
     "ones back and recover the steel springs, foam and fabric. Some US states run free drop-off programs, and many "
     "cities offer bulky-item pickup.", []),
    ("tires", ["tire", "tires", "tyre", "tyres", "old tires"],
     "Don't put tires in the trash or recycling bin. Tire shops usually take your old ones when you buy new, for a "
     "small fee, and recycling centers grind them into rubber for playgrounds, running tracks and roads.",
     ["tired", "tiring"]),
    ("paint", ["paint", "leftover paint", "old paint", "paint cans", "paint can"],
     "Not in the regular bins. Leftover latex (water-based) paint can be dried out with cat litter and put in the "
     "trash in many areas, but oil-based paint is hazardous waste, so take it to a paint take-back point or a "
     "household hazardous waste drop-off, or give usable paint away.",
     ["paint brush*", "nail polish", "paint my", "paint off", "paint on", "paint from", "spray paint"]),
    ("motor_oil", ["motor oil", "engine oil", "used oil", "oil filter", "oil filters", "car oil"],
     "Used motor oil is very recyclable: pour it into a sealed container and take it to an auto parts store or "
     "service station, most of which accept it free, along with old oil filters. Never pour it down a drain or "
     "onto the ground.", ["cooking", "frying"]),
    ("medicine", ["old medicine*", "expired medicine*", "unused medicine*", "leftover medicine*",
                  "old medication*", "expired medication*", "unused medication*", "leftover medication*",
                  "old prescriptions", "old meds", "expired meds", "unused meds", "medicine disposal",
                  "medication disposal", "dispose of medicine*", "dispose of medication*"],
     "Not in the recycling or down the toilet: drop unused medicines at a pharmacy take-back kiosk or on a drug "
     "take-back day. If none is near, mix them with coffee grounds or cat litter in a sealed bag and put them in "
     "the trash, and recycle the empty bottle if your area takes it.", ["taste", "take my", "taking"]),
    ("ink", ["ink cartridge*", "printer cartridge*", "toner", "toner cartridge*", "printer ink"],
     "Yes, but not curbside: office supply stores and most printer brands take empty ink and toner cartridges back, "
     "often free and sometimes for store credit, and many can be refilled.", []),
    ("books", ["old books", "used books", "unwanted books", "old textbooks", "recycle books", "recycling books",
               "recycle old books", "recycle my books", "recycle textbooks", "books be recycled", "books recyclable"],
     "Donate books in good shape to libraries, charity shops, schools or a Little Free Library. Paperbacks can go "
     "in paper recycling, but rip the covers off hardbacks first, since the glue and binding can't be recycled.",
     ["books about", "book about", "books on", "read", "reading", "recommend*", "sell"]),
    ("discs", ["cd", "cds", "dvd", "dvds", "blu ray*", "video tapes", "vhs", "cassette*"],
     "Not in curbside bins. Donate discs and tapes that still play, or send them to a specialist e-waste or media "
     "recycler; some electronics stores and libraries collect them too.", []),
    ("aerosols", ["aerosol*", "spray cans", "spray can"],
     "Yes, empty aerosol cans are steel or aluminum and many areas recycle them: make sure they're completely empty, "
     "don't pierce or crush them, and leave the cap off. Cans that still hold paint, pesticide or other chemicals "
     "go to hazardous waste.", []),
    ("ceramics", ["ceramic", "ceramics", "mugs", "mug", "plates", "dishes", "pottery", "porcelain",
                  "drinking glass", "drinking glasses", "pyrex", "mirror", "mirrors", "window glass", "broken glass"],
     "No: ceramics, drinking glasses, mirrors and Pyrex melt at different temperatures than bottle glass and spoil "
     "the batch. Donate usable ones, and wrap broken pieces in newspaper and put them in the trash.",
     ["paper plate*", "license plate*", "dish soap", "dishwasher", "satellite dish*", "fog*"]),
    ("christmas_tree", ["christmas tree", "christmas trees", "xmas tree", "xmas trees"],
     "Yes, real Christmas trees are turned into mulch or compost in most towns: take off every light, ornament and "
     "bit of tinsel, then leave it at the curb or a drop-off on your area's tree pickup days in January. Artificial "
     "trees can't be recycled, so reuse or donate them.", ["needles", "sap", "carpet", "vacuum"]),
    ("christmas_lights", ["christmas lights", "string lights", "fairy lights", "holiday lights"],
     "Not curbside: strings of lights tangle the sorting machines. Many hardware stores collect old sets around "
     "the holidays, and scrap metal and e-waste recyclers take them for the copper wire.", []),
    ("diapers", ["diaper", "diapers", "nappies", "nappy"],
     "No, used diapers can't be recycled or composted at home; they go in the trash, with any poop shaken into the "
     "toilet first. Cloth diapers are the reusable option.", ["rash", "rashes"]),
    ("hangers", ["hanger", "hangers", "coat hanger*", "clothes hanger*", "wire hangers"],
     "Most curbside programs don't take hangers, because they tangle the machines. Return wire hangers to a dry "
     "cleaner, donate plastic ones to a charity shop, or reuse them.", []),
    ("straws", ["straw", "straws", "plastic straws", "plastic cutlery", "plastic forks", "plastic utensils",
                "plastic spoons"],
     "No, straws and plastic cutlery are too small and light for the sorting machines, so they end up in the "
     "trash. Skip them when you can, or carry a reusable set.", []),
    ("electronics", ["electronics", "e waste", "ewaste", "electronic waste", "old tv", "old tvs",
                     "old television*", "cables", "chargers", "old printer*", "keyboards", "computer monitors",
                     "small appliances", "old appliances"],
     "Don't put electronics in the trash or recycling bin. Take old TVs, cables, chargers and gadgets to an e-waste "
     "drop-off, a store take-back program (many electronics stores accept them free) or your town's hazardous "
     "waste day, and wipe your personal data first.", ["messy", "tangle*", "organiz*", "organis*", "hide",
                                                       "hiding", "clutter"]),
    ("plastic_cups", ["plastic cup", "plastic cups", "solo cups", "red cups", "party cups", "clear cups",
                      "smoothie cups", "iced coffee cups", "plastic drink cups"],
     "Clear plastic cups marked 1, like iced-drink and smoothie cups, are accepted in some areas once rinsed, but "
     "many programs don't take cups at all, and colored party cups marked 6 almost never are. Check the number on "
     "the bottom against your local list; a reusable cup avoids the question.", []),
    ("corks", ["cork", "corks", "wine cork", "wine corks"],
     "Natural corks can't go in curbside recycling, but they're compostable if you chop them up, and some wine "
     "shops and cork collection programs take them back. Plastic corks usually go in the trash.", []),
    ("old_glasses", ["old glasses", "eyeglasses", "old eyeglasses", "prescription glasses", "reading glasses",
                     "spectacles", "old sunglasses"],
     "If you mean eyeglasses, donate them: many opticians and charities collect old pairs and pass them on to "
     "people who need them. Drinking glasses can't go in the glass bin, because they melt at a different "
     "temperature than bottles, so donate whole ones and wrap broken ones for the trash.", []),
    ("toys", ["toys", "old toys", "plastic toys"],
     "Most plastic toys can't go in curbside recycling, because they're made of mixed or unlabeled plastics. Donate "
     "toys that still work to charity shops, schools or toy libraries, and take electronic ones to an e-waste "
     "drop-off.", ["donate", "dog toys", "cat toys"]),
]


def _item(key, names, text, not_):
    return {"id": "school.recycle.%s" % key, "any": names, "also": [_RECYCLE + _DISPOSE],
            "not": _ITEM_NOT + list(not_), "answers": [text], "ask": "", "weight": 0.1}


_RECYCLING = [_item(*row) for row in _ITEMS] + [
    {"id": "school.recycle.cant",
     "any": ["can not be recycled", "can not recycle", "can not i recycle", "not recyclable", "non recyclable",
             "should not be recycled", "should not go in the recycling", "should not recycle", "not go in recycling",
             "not go in the recycling", "not allowed in recycling", "not allowed in the recycling",
             "can not go in the recycling", "can not go in recycling", "can not put in the recycling",
             "should not put in the recycling", "things to avoid recycling", "never recycle"],
     "answers": ["Things most bins can't take: plastic bags and film, greasy or food-soaked paper, disposable "
                 "coffee cups, styrofoam, chip bags and candy wrappers, paper towels and tissues, ceramics, drinking "
                 "glasses and mirrors, and batteries, electronics or anything hazardous, which need special "
                 "drop-offs. Rules vary by town, so check your local list."],
     "ask": "", "weight": 0.1},
    {"id": "school.recycle.why",
     "any": ["recycling", "recycle", "recycled"],
     "also": [["important", "importance", "matter", "matters", "benefit", "benefits", "help the environment",
               "helps the environment", "good for the environment", "good for the planet", "help the planet",
               "helps the planet", "why should i", "why should we", "why do we", "why is it good", "point of",
               "what does it do", "how does it help", "how does recycling help"]],
     "not": _ITEM_NOT + ["climate", "global warming", "emissions", "carbon", "greenhouse", "worth it", "actually",
                         "really work", "kids", "children", "teach"],
     "answers": ["Recycling turns used materials into new products, so we cut fewer trees, mine less metal and "
                 "drill less oil, and it saves energy: recycled aluminum takes about 95% less energy than new. It "
                 "also keeps waste out of landfills and incinerators, and plastic out of rivers and oceans."],
     "ask": "", "weight": 0.04},
    {"id": "school.recycle.what_happens",
     "any": ["what happens to", "where does", "where do", "how is", "how are", "how does recycling work",
             "how recycling works", "process", "where does it go", "where it goes", "what do they do with"],
     "also": [["recycling", "recycled", "recyclables", "recycle bin", "recycling bin", "get recycled", "recycle it",
               "you recycle", "i recycle", "we recycle", "after recycling"]],
     "not": ["where do i recycle", "where can i recycle", "where do i take", "worth it", "actually", "really",
             "landfill*", "made from recycled", "made of recycled"],
     "answers": ["Your recycling goes to a sorting plant, where machines and workers separate paper, cans, glass "
                 "and the different plastics. Each is sold to a factory: paper is pulped into new paper and "
                 "cardboard, cans and glass are melted down and remade, and plastic is shredded, washed and melted "
                 "into pellets for new bottles, carpet, fleece or park benches."],
     "ask": "", "weight": 0.16},
    {"id": "school.recycle.worth_it",
     "any": ["worth it", "actually work", "really work", "does it work", "is it worth", "pointless",
             "a waste of time", "a scam", "a myth", "really recycled", "actually recycled", "actually get recycled",
             "really get recycled", "end up in landfill*", "end up in the landfill", "end up in a landfill",
             "make a difference", "really matter", "actually matter", "actually help", "really help",
             "does any of it", "even worth"],
     "also": [["recycling", "recycle", "recycled"]],
     "not": ["climate", "global warming", "emissions", "carbon"],
     "answers": ["Yes, for most materials. Aluminum, steel, paper, cardboard and glass recycle well and save lots "
                 "of energy and raw materials, but only about 9% of all plastic ever made has been recycled, because "
                 "many types aren't worth reprocessing. So keep recycling carefully, and cut and reuse plastic, "
                 "which does more good than recycling it."],
     "ask": "", "weight": 0.1},
    {"id": "school.recycle.numbers",
     "any": ["numbers on plastic", "number on plastic", "recycling numbers", "recycling number", "recycling symbol*",
             "recycling codes", "recycling code", "resin code*", "numbers in the triangle", "number in the triangle",
             "numbers on the bottom", "number on the bottom", "plastic number*", "plastic codes", "chasing arrows",
             "triangle symbol", "triangle on", "numbers inside the triangle", "plastic types", "types of plastic",
             "recycling triangle*", "triangle with a number", "triangle with the number", "number in the triangle"],
     "not": ["what is plastic made"],
     "answers": ["The number in the triangle tells you the type of plastic, not that it's recyclable. 1 (PET, drink "
                 "bottles) and 2 (HDPE, milk jugs, detergent bottles) are recycled almost everywhere, 5 (PP, yogurt "
                 "tubs) often is, while 3 (PVC), 4 (LDPE, bags and film), 6 (polystyrene foam) and 7 (other) rarely "
                 "are. Check your local list."],
     "ask": "", "weight": 0.1},
    {"id": "school.recycle.rinse",
     "any": ["rinse", "rinsed", "rinsing", "wash", "washed", "washing", "clean", "cleaned", "labels",
             "remove labels", "take off labels"],
     "also": [["recycling", "recycle", "recyclables", "recycled", "before recycling"],
              ["containers", "container", "jars", "jar", "bottles", "bottle", "cans", "tubs", "packaging", "it",
               "them", "everything", "items"]],
     "not": ["clean the bin", "clean my bin", "clean the recycling bin", "clean my recycling bin", "wash the bin",
             "smell*", "maggots", "dishwasher", "water bottle", "baby bottle*", "reusable", "pizza"],
     "answers": ["Yes, a quick rinse is enough: leftover food in jars, cans and tubs can spoil a whole bale of paper "
                 "and attracts pests. They don't need to be spotless, labels can usually stay on, and shake them dry "
                 "so the paper in the bin stays dry."],
     "ask": "", "weight": 0.1},
    {"id": "school.recycle.decompose",
     "any": ["decompose", "decomposes", "to break down", "take to break down", "takes to break down",
             "biodegrade", "biodegrades", "to degrade", "last in the environment", "last in a landfill",
             "last in landfill", "last in the ocean", "stay in the environment", "disappear"],
     "also": [["plastic", "plastics", "plastic bag", "plastic bags", "plastic bottle", "plastic bottles",
               "styrofoam", "glass", "cans", "aluminum", "trash", "landfill", "garbage", "diaper*", "cigarette butt*",
               "fishing line", "straws", "litter"]],
     "not": ["biodegradable", "compostable", "food chain*", "decomposer*", "compost bin", "my compost"],
     "answers": ["Much longer than a lifetime. A plastic bag lasts around 10 to 20 years, a plastic bottle about "
                 "450 years and fishing line about 600, while aluminum cans take around 200 years and glass bottles "
                 "practically never break down. Plastic never truly disappears either; it just crumbles into "
                 "microplastics."],
     "ask": "", "weight": 0.1},
    {"id": "school.recycle.biodegradable",
     "any": ["biodegradable", "compostable", "bioplastic*", "plant based plastic*"],
     "also": [["plastic", "plastics", "bags", "cups", "cutlery", "packaging", "really", "actually", "break down",
               "better", "recycl*", "compost", "work"]],
     "answers": ["Only under the right conditions: most 'biodegradable' and 'compostable' plastics need the heat of "
                 "an industrial composting plant to break down, and in a home compost, the ocean or a landfill they "
                 "can last for years. They can't go in plastic recycling either, so use a food waste bin only if "
                 "your council accepts them, and otherwise the trash."],
     "ask": "", "weight": 0.1},
    {"id": "school.recycle.less_waste",
     "any": ["zero waste", "less waste", "reduce waste", "reduce my waste", "reduce our waste", "cut down on waste",
             "produce less waste", "create less waste", "waste less", "minimize waste", "minimise waste",
             "throw away less", "throw less away", "less trash", "less garbage", "reduce trash", "reduce garbage",
             "reduce household waste", "reduce the waste", "cut my waste", "cut our waste"],
     "also": [["where do i start", "where to start", "where should i start", "how do i start", "how to start",
               "how can i", "how do i", "tips", "advice", "ideas", "suggestions", "what can i do", "easy ways",
               "simple ways", "ways to", "first steps", "beginner*", "help", "start"]],
     "not": ["compost*", "food waste", "wasting food", "time", "money", "business", "office", "work"],
     "answers": ["Start with the swaps you'll stick with: carry a reusable bottle, coffee cup and shopping bags, say "
                 "no to straws and plastic cutlery, buy loose produce and bigger packs, and plan meals so less food "
                 "gets thrown out. Then compost food scraps, look in your trash to see what you throw away most, and "
                 "tackle that next."],
     "ask": "", "weight": -0.06},
    {"id": "school.env.help_environment",
     "any": ["help the environment", "helping the environment", "protect the environment", "protecting the environment",
             "save the planet", "saving the planet", "help the planet", "helping the planet", "protect the planet",
             "be more eco friendly", "be eco friendly", "more eco friendly", "go green", "going green", "be greener",
             "live greener", "good for the environment", "better for the environment", "environmentally friendly",
             "eco conscious", "help the earth", "take care of the earth", "care for the environment"],
     "also": [["ways", "tips", "how can i", "how can we", "what can i do", "what can we do", "ideas", "simple",
               "easy", "start", "habits", "things i can do", "things we can do", "advice", "suggestions",
               "how do i", "small", "everyday", "daily"]],
     "not": ["kids", "children", "child", "students", "student", "school", "class", "teach*", "climate",
             "global warming", "carbon", "car", "cars", "electric", "travel", "flight*", "fly", "flying",
             "diet", "eating"],
     "answers": ["The easiest wins are everyday habits: walk, bike or take transit for short trips, turn the heating "
                 "down a degree and switch to LED bulbs, waste less food and eat a bit less meat, carry a reusable "
                 "bottle and bag, and recycle properly. Bigger steps, like switching to clean electricity and flying "
                 "less, cut the most carbon."],
     "ask": "", "weight": -0.04},
]

ENTRIES = _POLLUTION + _RECYCLING
