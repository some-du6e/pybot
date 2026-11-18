"""Grade-school heat, electricity and magnets: why and how questions with one clear fact.

"What is conduction/voltage/a magnet?" belong to the glossary (pybot/glossary/physical_science.py);
these entries answer the causes, temperatures and everyday puzzles around them."""

import re


# No "van" (Van de Graaff) or "pickup" (guitar pickups): "truck" covers pickup trucks.
_CARS = {"car", "cars", "truck", "trucks", "suv", "suvs", "minivan", "minivans", "jeep", "vehicle", "vehicles"}
_STOP_ASK = re.compile(r"\b(?:stop|stops|prevent|avoid|get rid of|keep (?:it |my car |the car )?from|"
                       r"how (?:do|can|should) (?:i|you|we)|any way|tips?)\b")


def _car_static(turn, ctx):
    """Getting out of a car: the seat charges you and the metal door discharges you. A how-to-stop
    ask gets the fix first, a why ask gets the cause first."""
    if _STOP_ASK.search(turn.text):
        return ("Grab the metal door frame as you swing your legs out and keep holding it until your feet are on the "
                "ground, so the charge drains away as it builds instead of sparking. Touching the car with your key "
                "first works too. The charge comes from your clothes rubbing across the seat, and dry winter air "
                "makes it worse.")
    return ("That's static electricity. Sliding across the seat as you get out rubs extra electrons onto you, and "
            "rubber-soled shoes and dry air keep them from draining away, so they jump to the metal door as a spark. "
            "Hold the metal frame while you climb out, or touch the car with your key first, and the charge drains "
            "off without a zap.")


def _static(turn, ctx):
    """Lead with the shock the ask names: a balloon on hair, a car door, or a doorknob in winter."""
    w = turn.wordset
    if w & {"balloon", "balloons", "hair"} and not w & {"doorknob", "doorknobs", "door"}:
        return _STATIC_BALLOON
    if w & _CARS:
        return _car_static(turn, ctx)
    return ("Walking across carpet or wearing wool rubs extra electrons onto your body, and they build up because "
            "your shoes and the dry air keep them from leaking away. When your hand nears a metal doorknob, the charge "
            "jumps the gap all at once as a tiny spark. Winter makes it worse because cold air holds little moisture, "
            "and damp air would carry the charge off before it built up.")


_STATIC_BALLOON = ("Rubbing a balloon on your hair moves tiny negative charges called electrons from your hair onto the "
                   "balloon, and because opposite charges attract, the charged balloon then clings to the wall or "
                   "pulls your hair up. The same static charge builds up when you shuffle across carpet, and it jumps "
                   "off as a little shock when you touch metal.")

_STICKS = ("Magnets attract only a few metals: iron, nickel and cobalt, and alloys like steel that contain them. "
           "That's why a magnet sticks to a steel fridge door, but not to aluminum foil, copper, gold, silver, or to "
           "wood, plastic and glass.")


_SODA_CAN = re.compile(r"\b(?:soda|pop|coke|beer|drink|drinks|aluminum|aluminium|empty|fizzy drink) cans?\b"
                       r"|\bcans? of (?:soda|pop|coke|beer)\b")
# The rule first, then the thing the magnet failed on: the general rule led on dev for "why not all metals?".
_ONLY_IRON = "Magnets only pull strongly on iron, nickel and cobalt and alloys made from them, like the steel in a fridge door."
_WHY_IRON = (" In those metals the atoms' tiny magnetic pulls line up together, while in aluminum, copper and most "
             "other metals they point every which way and cancel out.")


def _what_sticks(turn, ctx):
    """Name the thing the magnet failed on: a soda can or foil is aluminum, a pan is aluminum or a
    nonmagnetic stainless steel, a stainless fridge is a nonmagnetic steel, coins and jewelry are copper
    alloys or precious metals."""
    w = turn.wordset
    if "stainless" in w:
        return ("Most stainless steel fridges use a nickel-rich kind of stainless steel whose atoms are arranged in a "
                "way that isn't magnetic, so magnets slide off the front. The sides are often plain painted steel, "
                "which holds them, and cheaper stainless grades with less nickel are magnetic too.")
    if _SODA_CAN.search(turn.text):
        return _ONLY_IRON + " Soda cans are aluminum, which a magnet barely affects, so it just drops off the can." + _WHY_IRON
    if w & {"pan", "pans", "pot", "pots", "skillet"}:
        if w & {"aluminum", "aluminium"}:
            return (_ONLY_IRON + " Aluminum is hardly affected at all, so the magnet that holds on the fridge just "
                    "drops off the pan." + _WHY_IRON)
        return (_ONLY_IRON + " Your pan is most likely aluminum or a nickel-rich stainless steel, and neither is "
                "magnetic, though a cast iron pan would hold a magnet.")
    if w & {"aluminum", "aluminium", "foil"}:
        return _ONLY_IRON + " Aluminum is hardly affected, so a magnet won't hold on foil or other aluminum." + _WHY_IRON
    if w & {"copper", "gold", "silver", "brass", "coin", "coins", "jewelry", "penny", "pennies"}:
        return ("Copper, brass, gold and silver aren't magnetic, so a magnet won't hold on them; most coins are "
                "copper or copper-nickel alloys with too little iron to grab. Magnets only pull strongly on iron, "
                "nickel and cobalt and steels made from iron.")
    return _STICKS


ENTRIES = [
    # ---- heat ----
    {"id": "school.heat.metal_feels_cold",
     "any": ["feel cold", "feels cold", "feel colder", "feels colder", "feel cooler", "feels cooler", "cold to the touch",
             "colder to the touch", "feel so cold", "feels so cold", "feel warmer", "feels warmer"],
     "also": [["metal", "metals", "tile", "tiles", "steel", "iron", "wood", "wooden", "spoon", "marble", "stone",
               "carpet", "railing"]],
     "answers": ["Metal feels colder than wood at the same temperature because it's a good conductor of heat: it "
                 "draws heat out of your hand quickly, and your skin senses that heat loss as cold. Wood is an "
                 "insulator, so it takes heat from your hand slowly and feels warmer."]},
    {"id": "school.heat.transfer",
     "any": ["heat move*", "heat travel*", "heat transfer*", "heat spread*", "transfer of heat", "transfer heat",
             "ways heat", "heat is transferred", "heat get from", "heat gets from", "heat go from", "heat goes from",
             "heat flow*", "thermal energy move*", "thermal energy transfer*", "ways of transferring heat",
             "types of heat transfer"],
     "not": ["vinyl", "htv", "iron on", "shirt*", "press", "sublimation"],
     "answers": ["Heat always moves from hotter things to cooler ones, in three ways: conduction through direct "
                 "contact (a metal spoon warming up in hot soup), convection as warm liquid or air rises and cooler "
                 "air sinks (a heater warming a room), and radiation, invisible infrared rays like the Sun's warmth "
                 "on your face."]},
    {"id": "school.heat.water_boils",
     "any": ["water boil*", "boiling point", "boil water", "water to boil", "boils at", "boiling temperature",
             "temperature of boiling", "water boils at", "boiling water", "to boil", "does water boil"],
     "also": [["temperature", "degrees", "point", "how hot", "celsius", "fahrenheit", "at what"]],
     "not": ["kettle", "pasta", "egg", "eggs", "rice", "potato*", "safe to drink", "purify", "tea", "coffee"],
     "answers": ["Water boils at 100 C (212 F) at sea level. Higher up the air pressure is lower, so it boils at a "
                 "lower temperature: about 95 C (203 F) in Denver and only about 70 C (158 F) on top of Mount "
                 "Everest, which is why cooking takes longer at high altitude."]},
    {"id": "school.heat.water_freezes",
     "any": ["freezing point", "melting point", "water freeze*", "water freezing", "freezes at", "ice melt*",
             "turn into ice", "turns into ice", "turn to ice", "turns to ice", "water to freeze", "water turn into ice",
             "water become ice", "water becomes ice", "melting point of ice"],
     "also": [["temperature", "degrees", "point", "how cold", "celsius", "fahrenheit", "at what"]],
     "not": ["pipe*", "car", "engine", "freezer", "food", "meat", "bread"],
     "answers": ["Pure water freezes at 0 C (32 F), and ice melts at that same temperature. Dissolved salt lowers "
                 "the freezing point, which is why seawater freezes at about -2 C (28 F) and why salt is spread on "
                 "icy roads in winter."]},
    {"id": "school.heat.ice_floats",
     "any": ["ice float*", "ice cube float*", "ice cubes float*", "iceberg float*", "icebergs float*", "ice is lighter",
             "ice lighter", "ice less dense", "ice is less dense", "ice floats", "ice sink", "ice does not sink",
             "ice not sink", "lakes freeze from the top", "lake freeze from the top", "frozen water float*"],
     "ask": "",
     "answers": ["Ice floats because it's about 9% less dense than liquid water. When water freezes, its molecules "
                 "lock into an open, six-sided pattern that takes up more space, so a block of ice weighs less than "
                 "the same volume of water. That's also why lakes freeze from the top down, letting fish survive "
                 "underneath."]},
    {"id": "school.heat.expansion",
     "any": ["expand when", "expands when", "expand in heat", "expand in the heat", "expand when heated",
             "thermal expansion", "expand as they", "expand on hot", "get bigger when", "gets bigger when",
             "expand when they get hot", "expand when warm", "expand in summer", "contract when", "contracts when",
             "contract in the cold", "shrink when cold", "shrink in the cold", "gaps in bridges", "gaps in railway",
             "gaps in train tracks", "gaps between", "power lines sag", "have gaps", "has gaps", "expansion joint*"],
     "also": [["heat", "heated", "heating", "hot", "hotter", "warm", "warmer", "warmed", "temperature", "thermal",
               "cold", "colder", "summer", "bridge*", "track*", "railway*", "sag"]],
     "not": ["business", "garden", "vocabulary", "network", "knowledge", "universe", "foam", "dough", "bread"],
     "answers": ["Heating gives a material's particles more energy, so they move or vibrate faster and push a little "
                 "farther apart, making the whole thing expand; cooling makes it shrink again. That's why bridges "
                 "and railway tracks have small gaps, power lines sag on hot days, and a tight jar lid loosens "
                 "under hot water."]},
    {"id": "school.heat.thermos",
     "any": ["thermos*", "vacuum flask*", "insulated bottle*", "insulated water bottle*", "insulated mug*",
             "insulated cup*", "travel mug*", "hydro flask*", "insulated flask*"],
     "also": [["how", "why"], ["work", "works", "keep", "keeps", "stay", "stays", "hot", "cold", "warm"]],
     "not": ["best", "buy", "brand*", "recommend*", "clean*", "wash*", "smell*", "leak*"],
     "answers": ["A thermos has two walls with a vacuum between them. Heat can't cross a vacuum by conduction or "
                 "convection, and the shiny inner lining reflects heat radiation back, so hot drinks stay hot and "
                 "cold drinks stay cold for hours; the stopper keeps heat from escaping out the top."]},

    # ---- electricity ----
    {"id": "school.electricity.to_homes",
     "any": ["electricity get*", "electricity come*", "electricity made", "electricity is made", "electricity is generated",
             "electricity generated", "make electricity", "makes electricity", "generate electricity",
             "generates electricity", "power plant*", "power station*", "power get*", "power gets", "power come*",
             "electricity produced", "electricity is produced", "produce electricity", "produces electricity",
             "electricity travel*", "electricity reach*", "electricity into our homes", "electricity to our homes",
             "electricity to homes", "electricity to our house*", "electricity to my house"],
     "also": [["how", "where", "what", "explain"]],
     "not": ["bill", "bills", "save", "saving", "cost", "costs", "cheap*", "outage*", "provider*", "supplier*",
             "solar panel*", "generator for", "backup", "power bank*", "near a"],
     "answers": ["Most electricity is made in power plants, where burning coal or gas, nuclear fuel, wind, falling "
                 "water or steam spins a turbine connected to a generator. High-voltage power lines carry it across "
                 "the country, substations and transformers lower the voltage, and local lines bring it into your "
                 "home's breaker panel and outlets."]},
    {"id": "school.electricity.birds_on_wires",
     "any": ["power line", "power lines", "electric wire*", "electrical wire*", "power cable*", "electric line*",
             "electric cable*", "wire", "wires", "high voltage line*"],
     "also": [["bird", "birds", "squirrel*", "pigeon*", "crow*"],
              ["shock*", "electrocut*", "sit", "sits", "sitting", "stand", "standing", "perch*", "safe", "hurt",
               "zap*", "die"]],
     "answers": ["Birds are safe on a power line because electricity only flows through something that connects two "
                 "different voltages, like a wire and the ground. A bird touching one wire is at the same voltage "
                 "as the wire, so no current flows through its body; touching two wires, or a wire and a pole, at "
                 "once would shock it."]},
    {"id": "school.electricity.conductors",
     "any": ["conduct electricity", "conducts electricity", "conductors of electricity", "conductor of electricity",
             "conducting electricity", "electrical conductor*", "good conductor*", "conduct electric*",
             "conductors and insulators", "conductor and insulator", "conductors or insulators",
             "electrical insulator*", "insulators of electricity", "let electricity through", "lets electricity through",
             "electricity pass through", "electricity flow through"],
     "answers": ["Metals are the best conductors of electricity, especially silver, copper (used in most wires), gold "
                 "and aluminum, because they have free electrons that move easily. Salty or tap water conducts too, "
                 "which is why water and electricity are a dangerous mix, while rubber, plastic, glass, dry wood and "
                 "air are insulators that block the flow."]},
    {"id": "school.electricity.light_bulb",
     "any": ["light bulb", "light bulbs", "lightbulb*", "incandescent", "filament*"],
     "also": [["how", "why", "what makes"], ["work", "works", "glow*", "light up", "lights up", "make light", "makes light",
                                             "produce* light", "shine*", "made", "hot"]],
     "not": ["moment", "replace", "change", "changing", "best", "buy", "brand*", "cost*", "watt*", "socket",
             "flicker*", "burn out", "burned out", "burnt out", "dispose", "recycl*"],
     "answers": ["In a classic incandescent light bulb, electricity flows through a very thin tungsten wire called a "
                 "filament, which gets so hot, about 2,500 C, that it glows white. LED bulbs instead pass current "
                 "through a tiny semiconductor chip that gives off light directly, using about 80% less energy and "
                 "staying cool."]},
    {"id": "school.electricity.static_shocks",
     "any": ["balloon", "balloons", "static shock*", "static electricity", "shocked when i touch", "shock when i touch",
             "shocks when i touch", "get shocked", "getting shocked", "keep getting shocked", "static cling",
             "hair stand up", "hair stands up", "zapped by", "zap me", "get a shock", "got a shock", "shock from",
             "shocks from", "shocks me", "shock me", "shocked me", "zaps me"],
     "also": [["hair", "rub", "rubbing", "rubbed", "stick", "sticks", "wall", "static", "shock", "shocks", "shocked",
               "door", "doorknob*", "door handle*", "touch", "car door", "carpet", "sweater", "blanket"],
              ["why", "how", "what makes", "what causes", "cause*", "how come"]],
     "not": ["birthday", "party", "decor*", "helium", "arch", "garland", "animal*", "hot air balloon*", "balloon ride*",
             "water balloon*"],
     "ask": "",
     "answers": [_static]},
    # Car shocks have their own causes (the seat, not carpet) and fix (hold the frame). "Shocks" alone
    # is usually suspension, so the shock group takes it only as "shocks me" or "static shocks".
    {"id": "school.electricity.car_static",
     "any": sorted(_CARS) + ["car door", "car doors"],
     "also": [["shock", "shocked", "shocking", "shocks me", "shocks you", "shocks us", "get shocks", "getting shocks",
               "little shocks", "static", "zap", "zaps", "zapped", "zapping", "spark", "sparks", "jolt", "jolts",
               "jolted"],
              ["door", "doors", "handle", "handles", "touch", "touching", "touched", "get out", "getting out",
               "got out", "gets out", "climb out", "climbing out", "step out", "stepping out", "hop out",
               "hopping out", "exit", "exiting", "seat", "seats", "metal", "frame", "close", "closing", "shut",
               "shutting", "every time", "everytime", "keep", "keeps", "always", "winter"]],
     "not": ["absorber*", "suspension", "strut", "struts", "bounc*", "bump", "bumps", "bumpy", "pothole*", "clunk*",
             "squeak*", "rattl*", "leak*", "stiff", "mechanic", "mechanics", "replace*", "replacing", "worn",
             "repair*", "cost", "costs", "price*", "bill", "insurance", "ticket", "battery", "batteries",
             "jump start*", "jumpstart*", "jumper*", "electric car*", "electric vehicle*", "ev", "evs", "charging",
             "charger*", "plug", "plugs", "outlet*", "wiring", "wire", "wires", "fuse*", "radio", "stereo",
             "speaker*", "bluetooth", "lightning", "thunder*", "storm", "storms", "accident", "crash*", "culture",
             "news", "dog", "dogs", "puppy", "cat", "cats", "collar", "fence", "nerve*", "numb*", "tingl*",
             "spark plug*", "sticker shock"],
     "ask": "",
     "weight": 0.05,
     "answers": [_car_static]},
    {"id": "school.electricity.battery_dies",
     "any": ["battery die*", "batteries die", "battery run out", "batteries run out", "battery runs out",
             "batteries go dead", "battery go dead", "battery goes dead", "batteries go flat", "battery go flat"],
     "also": [["why", "how", "what makes", "what happens"]],
     "not": ["phone", "laptop", "car", "iphone", "android", "tablet", "watch", "fast", "quickly", "so quick*"],
     "answers": ["A battery makes electricity from a chemical reaction between the materials at its two ends. As it "
                 "works, those chemicals get used up and turn into other substances, so eventually the reaction "
                 "can't push electrons around the circuit anymore and the battery is dead; rechargeable batteries "
                 "run the reaction backward when you charge them."]},

    # ---- magnets ----
    {"id": "school.magnets.compass_north",
     "any": ["compass", "compasses", "compass needle*"],
     "also": [["north", "point", "points", "pointing", "needle", "needles", "work", "works", "working"]],
     "not": ["compass rose", "moral compass", "app", "phone"],
     "ask": "",
     "weight": 0.2,
     "answers": ["A compass needle is a small magnet, and Earth acts like a giant magnet because of the molten iron "
                 "swirling in its outer core. The needle's north end is pulled toward Earth's magnetic north pole, "
                 "which lies near the geographic North Pole, so it always swings round to point north."]},
    {"id": "school.magnets.what_sticks",
     "any": ["stick to", "sticks to", "attracted to", "attract", "attracts", "pick up", "picks up", "work on", "stick",
             "materials are magnetic", "metals are magnetic", "is magnetic", "are magnetic", "magnetic materials",
             "magnetic metals"],
     "also": [["magnet", "magnets", "magnetic"]],
     "not": ["poles", "pole", "push", "repel*", "each other", "two magnets", "people", "partner", "personality",
             "mri", "therapy", "bracelet*", "jewelry", "eyelash*", "phone"],
     "ask": "",
     "weight": 0.05,
     "answers": [_what_sticks]},
    {"id": "school.magnets.poles_repel",
     "any": ["repel", "repels", "repelling", "push each other", "push away", "pushes away", "push apart",
             "attract each other", "pull each other", "two magnets", "north poles", "south poles", "like poles",
             "opposite poles", "same poles", "north and south pole*"],
     "also": [["magnet", "magnets", "magnetic", "pole", "poles"]],
     "not": ["earth", "planet", "travel", "arctic", "antarctic*", "penguin*", "polar bear*", "cold"],
     "answers": ["Every magnet has a north pole and a south pole. Opposite poles (north and south) attract each other, "
                 "while like poles (north and north, or south and south) repel, so if you flip one magnet around, "
                 "the push turns into a pull. The force gets stronger the closer the magnets are."]},
]
