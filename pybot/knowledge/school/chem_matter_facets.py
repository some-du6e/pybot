"""Chemistry and matter asks the definitions miss (task #591), often relayed ("My kid asked me..."):
the atomic number, how the periodic table is laid out, who made it, element symbols, why equations
balance, lab spills, chemicals in the eye, why each lab rule exists, why iron rusts and stainless
steel doesn't, baking soda and vinegar, "is X a physical or chemical change?", separating a mixture,
oil and water, floating in the sea, dry ice fog, a sweating cold glass; then atoms (size, seeing one,
what's inside, who found them, what holds them), mercury, noble gases, why elements react, exo- and
endothermic, where dissolved sugar goes, density (computed from a mass and volume), helium balloons,
water expanding as it freezes, boiling bubbles, metal pots with plastic handles, ice melting on metal.

Every entry is a fact, so "ask": "" keeps the context's follow-up ("Do you prefer sweet or
tangy?" after juice) off the reply. The glossary defines atom, element, molecule, mixture and
solution; topics/school.py primers are the fallback."""

import re


def _has(turn, *words):
    return any(w in turn.wordset for w in words)


# ---- atomic number of a named element ----

_ELEMENTS = ("hydrogen helium lithium beryllium boron carbon nitrogen oxygen fluorine neon sodium magnesium "
             "aluminum silicon phosphorus sulfur chlorine argon potassium calcium scandium titanium vanadium "
             "chromium manganese iron cobalt nickel copper zinc").split()
_NUMBERS = dict((name, i + 1) for i, name in enumerate(_ELEMENTS))
_NUMBERS.update({"aluminium": 13, "sulphur": 16, "bromine": 35, "krypton": 36, "silver": 47, "tin": 50,
                 "iodine": 53, "xenon": 54, "platinum": 78, "gold": 79, "mercury": 80, "lead": 82, "radon": 86,
                 "radium": 88, "uranium": 92, "plutonium": 94})
_AMBIGUOUS = ("iron", "lead", "tin", "mercury")
_ATOMIC = ("The atomic number is the count of protons inside the nucleus of each atom, and it's what makes an element "
           "that element: every atom with 6 protons is carbon, every one with 8 is oxygen. The periodic table lists "
           "the elements in order of it, starting with hydrogen at 1 and going up by one in each box.")


def _atomic_number(turn, ctx):
    named = [w for w in _NUMBERS if w in turn.wordset and (w not in _AMBIGUOUS or
                                                          re.search(r"\b(of|for) %s\b|\b%s s? ?atomic" % (w, w), turn.text))]
    if len(named) != 1:
        return _ATOMIC
    name, n = named[0], _NUMBERS[named[0]]
    return ("%s's atomic number is %d, so every %s atom has %d proton%s in its nucleus. The atomic number is what "
            "makes an element that element, and the periodic table lists them in order of it, from hydrogen at 1 "
            "upward." % (name.capitalize(), n, name, n, "" if n == 1 else "s"))


# ---- balancing equations: why first when the ask says why, how first otherwise ----

_BALANCE_WHY = ("Because atoms are never created or destroyed in a chemical reaction, only rearranged, so every "
                "kind of atom has to appear the same number of times on both sides. Hydrogen burning is written "
                "2H2 + O2 -> 2H2O: four hydrogen atoms and two oxygen atoms go in, and the same four and two come "
                "out as two molecules of water.")
_BALANCE_HOW = ("Count the atoms of each element on both sides, then change only the big numbers in front of the "
                "formulas, never the small ones inside them, until every count matches. H2 + O2 -> H2O has two "
                "oxygens on the left and one on the right, so write 2H2O, then 2H2 to even up the hydrogens. It "
                "has to balance because a reaction only rearranges atoms, it never makes or destroys them.")


def _balance(turn, ctx):
    if _has(turn, "why", "point", "reason", "purpose") or "need to balance" in turn.text:
        return _BALANCE_WHY
    return _BALANCE_HOW


# ---- why each lab rule exists ----

_LAB_RULES = [
    (re.compile(r"\b(eat|eating|drink|drinking|food|snack\w*|gum)\b"),
     "Food and drinks can pick up invisible traces of chemicals from the benches, your hands or the air, and "
     "then you'd swallow them. The rule also keeps anyone from mixing up a cup with a beaker of something that "
     "looks just like water."),
    (re.compile(r"\b(hair|ponytail)\b"),
     "Long, loose hair can swing into a Bunsen burner flame and catch fire in a second, or dip into chemicals "
     "and drag them toward your face, so tying it back keeps it well out of the way."),
    (re.compile(r"\b(shoes?|sandals?|flip flops?|toes?|feet)\b"),
     "Closed shoes protect your feet from spilled chemicals and dropped glass, which would land right on bare "
     "skin in sandals or open shoes."),
    (re.compile(r"\b(waft\w*|sniff\w*|smell\w*)\b"),
     "You waft instead of sniffing because some chemicals give off fumes strong enough to burn your nose, "
     "throat and lungs. Waving a little of the vapor toward you lets you notice the smell without breathing in "
     "a big dose."),
    (re.compile(r"\b(lab coats?|aprons?)\b"),
     "A lab coat is a barrier between chemicals and your skin and clothes: if something splashes, the coat "
     "takes it, and you can pull it off quickly."),
    (re.compile(r"\bgloves?\b"),
     "Gloves keep acids, dyes and other chemicals off your hands, since some burn, some irritate and some soak "
     "in through the skin."),
]
_GOGGLES = ("Goggles are there because your eyes are the easiest part of you to injure for good: one splash of "
            "acid, a spatter of hot liquid or a chip of broken glass can scar an eye in a split second, faster "
            "than you can blink. Ordinary glasses leave gaps at the sides, so labs use wraparound goggles that "
            "seal around the eyes.")


def _lab_rule(turn, ctx):
    if re.search(r"\b(goggles|safety glasses|eye protection)\b", turn.text):
        return _GOGGLES
    for rx, text in _LAB_RULES:
        if rx.search(turn.text):
            return text
    return _GOGGLES


# ---- rust ----

def _rust(turn, ctx):
    text = ("Iron rusts when oxygen and water react with it, turning the surface into iron oxide, the flaky "
            "red-brown rust that crumbles off and exposes fresh iron underneath.")
    if _has(turn, "stainless"):
        text += (" Stainless steel has chromium mixed in, and the chromium reacts with the air first to form a "
                 "thin, invisible oxide film that seals the metal and grows back if it's scratched.")
    if "cast iron" in turn.text:
        return text + " Cast iron has no such shield, so dry it on the stove right after washing and wipe on a little oil."
    if _has(turn, "car", "cars", "bike", "bikes", "bicycle", "truck"):
        return text + " Salt speeds it up, which is why cars rust fastest where the roads are salted in winter."
    if _has(turn, "aluminum", "aluminium"):
        return text + " Aluminum doesn't rust because it also grows a protective oxide coat."
    if not _has(turn, "stainless"):
        text += " Paint, oil or a zinc coating keeps air and water off, which is how iron things are protected."
    return text


# ---- physical or chemical change ----

# (pattern, chemical?, why). Earlier rows win, so "boiling an egg" is cooking, not boiling.
_CHANGES = [
    (r"baking soda and vinegar|vinegar and baking soda|baking soda with vinegar|vinegar with baking soda", True,
     "the acid and the base react to make a new substance, carbon dioxide gas, which is the fizz"),
    (r"candles?", None,
     "the wax melting is a physical change, but the wick and wax vapor burning is a chemical change that makes "
     "new substances, carbon dioxide and water vapor, plus heat and light"),
    (r"(cook|fry|fried|boil|scrambl|poach|hard boil)\w* (an |a |the |some )?eggs?|eggs? (cooking|frying|boiling)",
     True, "heat permanently changes the egg's proteins, which is why the clear white turns solid and white and "
     "can never go back"),
    (r"bak(e|es|ed|ing)(?! soda| powder)|cakes?|cookies|muffins|bread rising|dough rising|rising dough", True,
     "the heat and the baking powder or yeast make new substances, gas bubbles and browned crust, and you can't "
     "turn a cake back into batter"),
    (r"toast\w*|grill\w*|roast\w*|caramel\w*|sear\w*|fry\w*|fried|cook\w*", True,
     "heat turns the food's sugars and proteins into new compounds, which is why it browns and smells "
     "different and can't be uncooked"),
    (r"burn\w*|fire|flames?|lighting a match|matches|match", True,
     "burning combines the fuel with oxygen to make new substances, carbon dioxide, water vapor, smoke and ash, "
     "while giving off heat and light"),
    (r"rust\w*|tarnish\w*|corro\w*", True,
     "the metal combines with oxygen (and water or sulfur) in the air to form a new substance, like the iron "
     "oxide in rust"),
    (r"rot\w*|decay\w*|decompos\w*|spoil\w*|sour\w*|curdl\w*|mold\w*|ripen\w*|turn\w* brown|going brown"
     r"|browning", True,
     "microbes or the food's own enzymes break it down into new substances, which is why it smells, tastes or "
     "looks different and can't be undone"),
    (r"digest\w*", True,
     "enzymes and stomach acid break food into new, smaller molecules your body can absorb, though the chewing "
     "part is physical"),
    (r"ferment\w*|yeast", True, "yeast or bacteria turn sugar into new substances, carbon dioxide and alcohol or acids"),
    (r"fireworks?|explo\w*|glow sticks?|photosynthesis|leaves changing|leaves change", True,
     "substances react to make new ones, giving off energy as light, heat or sound, or storing it as sugar in "
     "the case of photosynthesis"),
    (r"dissolv\w*|stir\w* (sugar|salt)|(sugar|salt) in (water|tea|coffee)", False,
     "the {solute} hasn't turned into anything new: it's split into pieces too small to see and mixed through "
     "the liquid, and boiling the water off brings the crystals back"),
    (r"melt\w*", False, "the solid only turns liquid, it's still the same substance, and it hardens again as it cools"),
    (r"freez\w*|froze\w*|ice cubes?", False,
     "the water only turns solid, it's still H2O, and it melts back into the same water"),
    (r"boil\w*|evaporat\w*|steam|condens\w*", False,
     "the water only changes state between liquid and vapor, it's still H2O, and it turns back as it cools"),
    (r"sublim\w*|dry ice", False, "the solid turns straight into gas but stays the same substance, carbon dioxide"),
    (r"cut\w*|chop\w*|tear\w*|tore|torn|rip\w*|shred\w*|crush\w*|break\w*|broke\w*|shatter\w*|fold\w*|bend\w*"
     r"|bent|stretch\w*|grind\w*|sharpen\w*|crumpl\w*|slic\w*|smash\w*|dent\w*|crack\w*", False,
     "only its shape or size changes, and every piece is still the same material"),
    (r"mix\w*|blend\w*|stir\w*|whip\w*|inflat\w*|magnet\w*", False,
     "nothing new is made, the parts keep being what they were"),
]
_CHANGES = [(re.compile(r"\b(?:%s)\b" % rx), chem, why) for rx, chem, why in _CHANGES]
_CHANGE_GENERAL = ("A chemical change makes a new substance, with clues like gas bubbles, heat, light, a new smell "
                   "or a color change, and it's hard to undo, as in burning, rusting or baking. A physical change "
                   "only alters shape, size or state, like melting, freezing, cutting or dissolving, and the stuff "
                   "is still the same substance.")


def _change_kind(turn, ctx):
    t = turn.text
    for rx, chem, why in _CHANGES:
        if rx.search(t):
            break
    else:
        return _CHANGE_GENERAL
    if "{solute}" in why:
        solute = "salt" if "salt" in turn.wordset and "sugar" not in turn.wordset else "sugar"
        why = why.replace("{solute}", solute)
    if chem is None:
        return "It's both: " + why + "."
    kind = "a chemical change" if chem else "a physical change"
    other = (" A physical change only alters shape, size or state, like melting or cutting." if chem else
             " A chemical change makes a new substance, like burning or rusting.")
    asks_chem = "chemical" in turn.wordset and "physical" not in turn.wordset
    asks_phys = "physical" in turn.wordset and "chemical" not in turn.wordset
    if turn.qtype == "yesno" or re.search(r"\bcounts?\b|\bconsidered\b", t):
        if asks_chem:
            return ("Yes, it's " if chem else "No, it's ") + kind + ": " + why + "." + ("" if chem else other)
        if asks_phys:
            return ("Yes, it's " if not chem else "No, it's ") + kind + ": " + why + "." + ("" if not chem else other)
    return "It's " + kind + ": " + why + "." + other


# ---- separating a mixture ----

_SEPARATE = [
    ({"iron", "filings", "nails", "paper clips", "paperclips", "pins", "steel"},
     "Use a magnet: iron is magnetic and the rest isn't, so drag a magnet wrapped in a plastic bag through the "
     "mix, and the iron jumps onto it and drops off when you pull the bag away."),
    ({"pepper"},
     "Rub a plastic spoon or a balloon on a wool sweater and hold it just above the mix: static lifts the light "
     "pepper flakes first. Or stir it into water, where the salt dissolves and the pepper floats, skim off the "
     "pepper, then dry the water off to get the salt back."),
    ({"ink", "inks", "dye", "dyes", "marker", "markers", "food coloring"},
     "Try paper chromatography: put a dot of ink near the bottom of a strip of coffee filter and stand it in a "
     "little water. As the water creeps up, each dye travels a different distance, so the ink spreads into its "
     "separate colors."),
    ({"alcohol"},
     "By distillation: alcohol boils at about 78 °C (172 °F), below water's 100 °C, so gentle heating turns "
     "mostly alcohol into vapor, which is cooled back into liquid in a separate container."),
    ({"oil"},
     "Let it sit until the oil floats up into its own layer, then spoon or pour the oil off the top, or draw "
     "the water out from underneath with a turkey baster or a separating funnel."),
]
_SAND_SALT = ("Add warm water and stir until all the salt has dissolved, then strain everything through a paper "
              "towel or a fine cloth; the sand stays in it. Warm the salty water in a pan, or leave it on a sunny "
              "windowsill, until it dries out, leaving the salt behind as crystals.")
_SALT_WATER = ("Evaporate the water: heat it or leave it in a wide, shallow dish in the sun, and the salt stays "
               "behind as crystals, which is how sea salt is made. To keep the water too, catch the steam on "
               "something cold so it drips into a clean cup; that's distillation.")
_SAND_WATER = ("Let it stand until the sand settles to the bottom, gently pour the water off the top, then filter "
               "the rest through a paper towel or cloth to catch the last grains.")
_SEPARATE_ANY = ("It depends on what's in the mix: filter out solid bits like sand, evaporate the water to leave "
                 "dissolved salt or sugar behind, pull out iron with a magnet, sieve things of different sizes, and "
                 "let oil float up and pour it off.")


def _separate(turn, ctx):
    w = turn.wordset
    for keys, text in _SEPARATE:
        if keys & w or any(" " in k and k in turn.text for k in keys):
            return text
    solid = w & {"sand", "gravel", "rice", "soil", "dirt", "chalk", "flour", "pebbles", "beans"}
    dissolved = w & {"salt", "sugar"}
    if solid and dissolved:
        yes = turn.qtype == "yesno" or "is there" in turn.text
        text = _SAND_SALT
        if "sugar" in dissolved and "salt" not in dissolved:
            text = text.replace("salt", "sugar")
        if "sand" not in solid:
            text = text.replace("the sand stays", "the %s stays" % sorted(solid)[0])
        return "Yes: " + text[0].lower() + text[1:] if yes else text
    if dissolved or w & {"seawater", "saltwater"} or "sea water" in turn.text or "salt water" in turn.text:
        if "sugar" in dissolved and "salt" not in dissolved:
            return _SALT_WATER.replace("salt stays", "sugar stays").replace(", which is how sea salt is made", "")
        return _SALT_WATER
    if (solid or w & {"mud", "muddy"}) and "water" in w:
        return _SAND_WATER.replace("the sand settles", "the %s settles" % (sorted(solid)[0] if solid else "mud"))
    return _SEPARATE_ANY


# ---- atoms ----

_ATOM_SEE = ("Not with the microscope in a school lab: atoms are thousands of times smaller than the light waves "
             "it uses, so they're simply too small to show up. Special instruments such as scanning tunneling "
             "microscopes get around that by running an ultra-sharp tip over a surface and mapping the bumps, "
             "which is how we have real pictures of atoms.")
_ATOM_WHO = ("The idea is ancient: the Greek thinker Democritus imagined atoms about 2,400 years ago. John Dalton turned "
             "it into science around 1803, J.J. Thomson discovered the electron in 1897, and Ernest Rutherford found "
             "the nucleus in 1911.")
_ATOM_HOLD = ("Electric attraction holds an atom together: the negative electrons are pulled toward the positive protons "
              "in the nucleus. Inside the nucleus, the strong nuclear force, the strongest force in nature, grips the "
              "protons and neutrons tightly, even though the protons' matching charges push them apart.")
_ATOM_INSIDE = ("At the center sits the nucleus, a tight clump of protons, which are positively charged, and "
                "neutrons, which have no charge, while far lighter, negatively charged electrons whizz around it in a "
                "cloud. Nearly all the mass is in that nucleus, yet the atom is mostly empty space: if the nucleus "
                "were a grape, the electron cloud around it would stretch across a small town.")
_ATOM_SIZE = ("Tiny beyond imagining: about ten million of them side by side would stretch just one millimeter. A "
              "single drop of water holds something like 5 sextillion atoms, a 5 with 21 zeros after it, far more "
              "than all the grains of sand on Earth's beaches.")


def _atom(turn, ctx):
    w = turn.wordset
    if w & {"see", "seen", "microscope", "microscopes", "photo", "picture", "pictures"}:
        return _ATOM_SEE
    if w & {"discover", "discovered", "discovery", "invented", "who"}:
        return _ATOM_WHO
    if w & {"hold", "holds", "held", "together"}:
        return _ATOM_HOLD
    if w & {"inside", "made", "parts", "consist", "consists", "contain", "contains", "middle", "center"}:
        return _ATOM_INSIDE
    return _ATOM_SIZE


# ---- dissolving ----

def _dissolve(turn, ctx):
    s = "salt" if "salt" in turn.wordset and "sugar" not in turn.wordset else "sugar"
    return ("The %s is still in there, just broken down past the point of seeing it: water molecules pull the "
            "crystals apart grain by grain until single %s molecules are spread all through the glass. Taste it and "
            "it's %s, weigh it and it's heavier, and leave it out until the water's gone and crystals form again."
            % (s, s, "salty" if s == "salt" else "sweet"))


# ---- density: compute when the ask gives a mass and a volume ----

_MASS = re.compile(r"(\d+(?:\.\d+)?) ?(kg|kilograms?|kilos?|g|grams?)\b")
_VOLUME = re.compile(r"(\d+(?:\.\d+)?) ?(cm3|cm 3|cc|cubic centimeters?|cubic centimetres?|ml|milliliters?|millilitres?"
                     r"|liters?|litres?|l|m3|m 3|cubic meters?|cubic metres?)\b")
_DENSITY_HOW = ("Divide the mass by the volume. Say a stone weighs 300 g and pushes the water in a measuring jug up "
                "by 120 ml: 300 ÷ 120 gives 2.5 grams per cubic centimeter. Water works out to exactly 1, so anything "
                "that comes out above 1 sinks in it and anything below floats.")


def _num(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def _density(turn, ctx):
    m, v = _MASS.search(turn.text), _VOLUME.search(turn.text)
    if not (m and v) or float(v.group(1)) == 0:
        return _DENSITY_HOW
    mass, vol = float(m.group(1)), float(v.group(1))
    mu, vu = m.group(2), v.group(2)
    kg = mu.startswith("k")
    if vu.startswith("m3") or vu.startswith("m 3") or vu.startswith("cubic met"):
        mass, unit = (mass if kg else mass / 1000.0), "kg/m³"
    elif vu in ("l", "liter", "liters", "litre", "litres"):
        mass, unit = (mass if kg else mass / 1000.0), "kg/L"
    else:
        mass, unit = (mass * 1000.0 if kg else mass), "g/cm³"
    d = mass / vol
    water = {"kg/m³": 1000.0, "kg/L": 1.0, "g/cm³": 1.0}[unit]
    verdict = "sinks in water" if d > water else ("floats in water" if d < water else "is as dense as water")
    return ("Density is mass divided by volume, so %s %s ÷ %s %s = %s %s. Water is %s %s, so this object %s."
            % (m.group(1), mu, v.group(1), vu, _num(d), unit, _num(water), unit, verdict))


# ---- exothermic and endothermic ----

def _exo_endo(turn, ctx):
    exo, endo = "exothermic" in turn.wordset, "endothermic" in turn.wordset
    if endo and not exo:
        return ("Endothermic means the reaction pulls heat in from its surroundings, so things around it get colder. "
                "Squeezing an instant cold pack, mixing baking soda with vinegar (the cup cools a little) and "
                "photosynthesis, which takes in sunlight's energy, are examples. The opposite kind, exothermic, "
                "releases heat, like a campfire.")
    if exo and not endo:
        return ("Exothermic means the reaction releases heat, so whatever's around it gets warmer. A campfire, a gas "
                "stove flame and the iron powder in a hand warmer slowly reacting with air are all examples. The "
                "opposite kind, endothermic, pulls heat in, which is how an instant cold pack turns icy when you "
                "squeeze it.")
    return ("Exothermic reactions release heat and warm up whatever's around them, like a campfire or the iron powder "
            "in a hand warmer. Endothermic ones pull heat in and leave their surroundings colder, like an instant cold "
            "pack or baking soda with vinegar; photosynthesis is endothermic too, storing sunlight's energy.")


_KITCHEN_NOT = ["egg", "eggs", "yolk*", "laundry", "clothes", "darks", "parents", "divorce*", "kids rooms", "twins",
                "siblings", "fight*", "business", "personal", "church", "files", "folder*", "account*", "gravy",
                "fat", "milk", "cream", "mayo*", "sauce", "curd*", "dough", "dressing", "vinaigrette", "butter",
                "honey", "room", "rooms", "bedroom*", "bed", "beds", "work", "life", "friend*", "partner",
                "anxiety", "puppies", "dogs", "cats", "litter", "aquarium", "fish tank", "pool", "cooking oil",
                "fryer", "engine", "car", "dog", "cat", "bowl*"]


ENTRIES = [
    # ---- elements and the periodic table ----
    {"id": "school.chem.atomic_number",
     "any": ["atomic number", "atomic numbers", "proton number", "number of protons", "numbers at the top",
             "number at the top", "numbers on the periodic table", "number on the periodic table",
             "numbers in the periodic table", "numbers in each box", "number in each box", "numbers in the boxes"],
     "also": [["periodic table", "element", "elements", "atom", "atoms", "atomic number", "atomic numbers", "protons",
               "chemistry"]],
     "not": ["mass number", "atomic mass", "atomic weight"],
     "ask": "",
     "answers": [_atomic_number]},
    {"id": "school.chem.periodic_table_layout",
     "any": ["periodic table"],
     "also": [["row", "rows", "column", "columns", "arranged", "arrange*", "organized", "organised", "organize*",
               "organise*", "in order", "ordered", "groups", "periods", "laid out", "layout", "set up", "sorted",
               "shape", "structure", "how do you read", "how to read", "how do i read", "where things go", "colors",
               "colours"]],
     "not": ["who", "invent*", "came up with", "come up with", "created", "mendeleev", "symbol*", "letters"],
     "ask": "",
     "answers": ["The periodic table puts the elements in order of atomic number, left to right, and starts a new row "
                 "each time the pattern of behavior repeats. Each row, a period, adds a new shell of electrons, and "
                 "each column, a group, holds elements with the same number of outer electrons, so they act alike: "
                 "the far-left column has soft metals like sodium that react with water, and the far-right one has "
                 "noble gases like helium and neon that barely react."]},
    {"id": "school.chem.periodic_table_inventor",
     "any": ["periodic table"],
     "also": [["who", "invent*", "came up with", "come up with", "created", "discover*", "mendeleev", "made the",
               "make the", "history of", "when was"]],
     "ask": "",
     "answers": ["The Russian chemist Dmitri Mendeleev published the first periodic table in 1869. He sorted the 63 "
                 "elements known then by atomic weight, grouped the ones that behaved alike, and left gaps for "
                 "elements nobody had found yet, predicting what they'd be like; gallium and germanium, discovered "
                 "years later, fit his predictions."]},
    {"id": "school.chem.element_symbols",
     "any": ["symbol", "symbols", "letters", "letter", "abbreviation", "abbreviations", "abbreviated",
             "why is gold au", "why is iron fe", "why is sodium na", "why is lead pb", "why is silver ag",
             "why is potassium k"],
     "also": [["periodic table", "element", "elements", "chemical symbol*", "gold", "iron", "sodium", "lead",
               "silver", "potassium"]],
     "not": ["design", "art", "logo*", "laundry", "washing", "care label*", "map", "dashboard", "car", "emoji*",
             "keyboard", "font", "alphabet", "phone", "text", "math", "story", "novel", "poem", "spelling", "letter to",
             "write*", "writing", "essay*", "resume", "email*", "letter of", "business letter", "formal letter",
             "cover letter", "flag*", "jewelry", "ring", "necklace", "price"],
     "ask": "",
     "answers": ["Each box shows the element's symbol, a one- or two-letter short form of its name: H for hydrogen, O "
                 "for oxygen, Ca for calcium. Some come from old Latin names, which is why gold is Au (aurum), iron "
                 "is Fe (ferrum), sodium is Na (natrium) and lead is Pb (plumbum)."]},

    # ---- reactions ----
    {"id": "school.chem.balancing_equations",
     "any": ["balance chemical equation*", "balancing chemical equation*", "balanced chemical equation*",
             "balance equation*", "balancing equation*", "balanced equation*", "balance the equation*",
             "balance an equation", "balance a chemical equation", "balance them", "balance it",
             "balance chemistry equation*", "equations balanced", "equation balanced", "equations balance",
             "equation balance*"],
     "also": [["chemical", "chemistry", "reaction", "reactions", "atom", "atoms", "molecule*", "chem"]],
     "not": ["algebra", "maths", "math", "budget*", "work life", "diet"],
     "ask": "",
     "answers": [_balance]},
    {"id": "school.chem.baking_soda_vinegar",
     "any": ["baking soda and vinegar", "vinegar and baking soda", "baking soda with vinegar", "vinegar with baking soda",
             "baking soda to vinegar", "vinegar to baking soda", "baking soda volcano", "vinegar volcano",
             "baking soda vinegar"],
     "also": [["why", "how", "what happens", "fizz*", "bubble*", "foam*", "react*", "reaction", "explode*", "erupt*",
               "chemical", "volcano", "science"]],
     "not": ["clean*", "drain*", "unclog*", "clog*", "toilet", "oven", "stain*", "smell*", "odor*", "mattress",
             "carpet", "laundry", "washing machine", "baking powder", "recipe", "cake", "cookies", "substitute*",
             "physical change", "chemical change", "physical or chemical"],
     "ask": "",
     "answers": ["Baking soda is a base and vinegar is an acid, and when they touch they react: the acid breaks the "
                 "baking soda apart and releases carbon dioxide gas. The fizz is millions of those bubbles escaping, "
                 "and what's left is mostly water with a little dissolved salt, which is why a homemade volcano "
                 "foams up and then stops once one ingredient runs out."]},
    # Plain "why does iron rust?" is school.chemistry.rust (time_measure_basics.py), which skips these objects.
    {"id": "school.chem.rust_why",
     "any": ["rust", "rusts", "rusty", "rusting", "rusted"],
     "also": [["why", "how come", "what makes", "what causes", "cause", "causes", "stainless", "how does", "how do",
               "science"],
              ["stainless", "cast iron", "pan", "pans", "skillet", "pot", "pots", "car", "cars", "bike", "bikes",
               "bicycle", "truck", "tools", "grill", "knife", "knives", "nail", "nails", "fence", "gate", "screw*",
               "aluminum", "aluminium", "steel"]],
     "not": ["programming", "programmer*", "language*", "code", "coding", "cargo", "crate*", "compiler", "developer*",
             "software", "popular", "syntax", "borrow checker", "c++", "python", "javascript", "game", "server",
             "rust color*", "rust colour*", "rust colored", "stain*", "toilet", "sink", "bathtub", "tub", "clothes",
             "laundry", "plant", "plants", "leaf", "leaves", "lawn", "grass", "remove", "removing", "get rid",
             "clean*", "scrub*", "fix", "restore", "season*", "how do i", "how can i", "how should i", "how to", "stop",
             "prevent*", "protect*", "avoid*", "keep", "physical change", "chemical change",
             "physical or chemical"],
     "ask": "",
     "weight": 0.1,
     "answers": [_rust]},
    {"id": "school.matter.change_kind",
     "any": ["chemical change", "chemical changes", "physical change", "physical changes", "chemical reaction",
             "physical or chemical", "chemical or physical", "kind of change", "type of change"],
     "also": [["bak*", "cook*", "fry*", "fried", "toast*", "burn*", "fire", "match", "rust*", "rot*", "decay*",
               "decompos*", "spoil*", "sour*", "curdl*", "mold*", "ripen*", "brown*", "digest*", "ferment*", "yeast",
               "firework*", "explo*", "glow stick*", "candle*", "tarnish*", "grill*", "roast*", "caramel*",
               "photosynthesis", "leaves changing", "leaves change", "melt*", "freez*", "froze*", "ice cube*",
               "boil*", "evaporat*", "steam", "condens*", "dissolv*", "sublim*", "dry ice", "cut*", "chop*", "tear*",
               "tore", "torn", "rip*", "shred*", "crush*", "break*", "broke*", "shatter*", "fold*", "bend*", "bent",
               "stretch*", "grind*", "sharpen*", "crumpl*", "slic*", "smash*", "mix*", "blend*", "stir*", "whip*",
               "inflat*", "egg", "eggs", "cake", "bread"]],
     "not": ["balanc*", "equation*"],
     "ask": "",
     "weight": 0.1,
     "answers": [_change_kind]},

    # ---- lab safety ----
    {"id": "school.chem.lab_spill",
     "any": ["spill*", "spilt", "splash*", "knocked over", "knock over", "dropped a beaker", "broke a beaker"],
     "also": [["acid", "acids", "chemical", "chemicals", "base", "hydrochloric", "sulfuric", "sulphuric", "beaker",
               "test tube*", "solution", "something", "anything"],
              ["lab", "labs", "laboratory", "bench", "benches", "chemistry", "experiment*", "beaker*", "test tube*",
               "fume hood", "science class", "lab partner", "class", "teacher"]],
     "not": ["eye", "eyes", "battery", "car", "carpet", "couch", "clothes", "laptop", "phone", "pool", "coffee",
             "wine", "milk", "juice"],
     "ask": "",
     "answers": ["Warn the people around you to step back and tell your teacher or lab supervisor straight away, even "
                 "for a small spill. Acid gets neutralized with the spill kit, or baking soda, before anyone wipes it "
                 "up wearing gloves, and broken glass goes in the glass bin, not the trash. If acid lands on skin, "
                 "flush it with plenty of cool water for a good 15 minutes and take off anything it soaked into."]},
    {"id": "school.chem.chemical_in_eye",
     "any": ["in my eye", "in my eyes", "in his eye", "in her eye", "in his eyes", "in her eyes", "in your eye",
             "in your eyes", "in the eye", "in the eyes", "in their eyes", "in their eye", "into my eye",
             "into his eye", "into her eye", "into your eye", "into the eye", "into my eyes", "eye splash*",
             "splashed my eye", "splashed in my face"],
     "also": [["chemical", "chemicals", "acid", "bleach", "cleaner", "cleaning product*", "lab", "drain cleaner",
               "ammonia", "lye", "oven cleaner", "detergent"]],
     "not": ["pepper", "shampoo", "soap", "sunscreen", "lemon", "onion*", "chili", "hot sauce", "sand", "eyelash*",
             "makeup", "mascara", "contact lens solution", "swim*", "pool"],
     "ask": "",
     "answers": ["Rinse the eye with clean, lukewarm water straight away and keep going for at least 15 minutes, "
                 "holding the lids open and rolling the eye around; take out a contact lens if it comes out easily. "
                 "In a lab, use the eyewash station and have someone tell the teacher. Then get it checked by a "
                 "doctor or poison control even if it feels better, since alkalis like bleach and drain cleaner can "
                 "keep harming the eye."]},
    {"id": "school.chem.lab_rule_why",
     "any": ["goggles", "safety glasses", "eye protection", "lab coat*", "tie back", "tie my hair", "hair tied",
             "tie our hair", "tie your hair", "eat in the lab", "eat or drink", "drink in the lab", "food in the lab",
             "eating in the lab", "closed toe shoes", "closed toed shoes", "open toed shoes", "sandals", "waft*",
             "smell chemicals", "sniff*", "gloves"],
     "also": [["lab", "labs", "laboratory", "chemistry", "science class", "experiment*"],
              ["why", "how come", "what is the point", "reason", "purpose", "do we have to", "do i have to",
               "do we need", "do i need", "must", "important"]],
     "not": ["swim*", "pool", "ski*", "snowboard*", "welding", "woodwork*", "garden*", "kitchen", "covid", "virus",
             "dog", "cat"],
     "ask": "",
     "answers": [_lab_rule]},

    # ---- matter ----
    {"id": "school.matter.separate_mixture",
     "any": ["separate", "separating", "separated", "separation", "salt out of", "sand out of", "sugar out of",
             "iron out of", "salt from water", "salt from seawater", "salt from sea water", "fresh water from",
             "drinking water from", "unmix", "un mix"],
     "also": [["sand", "salt", "sugar", "iron", "iron filings", "filings", "pepper", "oil", "water", "mixture",
               "mixtures", "seawater", "sea water", "salt water", "saltwater", "gravel", "rice", "flour", "ink", "dye",
               "dyes", "alcohol", "paper clips", "pins", "soil", "dirt", "mud", "marker*", "food coloring"]],
     "not": _KITCHEN_NOT + ["why do", "why does", "why do not", "why does not"],
     "ask": "",
     "answers": [_separate]},
    {"id": "school.matter.oil_water",
     "any": ["oil and water", "water and oil", "oil with water", "oil in water", "oil mix", "oil float*",
             "oil does not mix", "oil and vinegar", "oil sit on top", "oil sits on top", "oil on top"],
     "also": [["why", "how come", "mix", "mixing", "mixed", "separate*", "float*", "dissolve*", "blend"]],
     "not": ["salad dressing recipe", "recipe", "engine", "car", "skin", "face", "hair", "painting", "paint*",
             "fry*", "cooking oil", "pan"],
     "ask": "",
     "answers": ["Water molecules are slightly charged at each end, so they cling tightly to each other, while oil "
                 "molecules have no charge for water to grab. The water keeps pulling itself together and squeezes "
                 "the oil out, and because oil is less dense, it floats on top in its own layer. Soap or egg yolk "
                 "can bridge the two, which is how dish soap lifts grease and mayonnaise holds together."]},
    {"id": "school.matter.float_salt_water",
     "any": ["ocean", "the sea", "in the sea", "salt water", "saltwater", "seawater", "sea water", "dead sea",
             "salty water"],
     "also": [["float", "floats", "floating", "buoyant", "buoyancy", "bob", "easier to float", "float better",
               "float more"],
              ["why", "how come", "what makes", "easier", "better", "more", "higher"]],
     "not": ["pool float*", "float trip", "tube", "raft*", "boat*", "ship*", "plastic", "trash", "garbage",
             "jellyfish", "egg", "eggs", "oil", "ice", "iceberg*", "kayak*", "surf*"],
     "ask": "",
     "answers": ["Salt water is denser than fresh water: the dissolved salt adds weight without taking up much more "
                 "room, so it pushes up harder on you than pool water does. Seawater is about 3.5% salt, enough to "
                 "float you a little higher, and the Dead Sea is nearly ten times saltier, so people bob on top of "
                 "it like corks."]},
    {"id": "school.matter.dry_ice",
     "any": ["dry ice"],
     "also": [["smoke", "smokes", "smoking", "fog", "foggy", "mist", "steam", "steaming", "vapor", "vapour",
               "bubble*", "why", "how does", "what is", "what makes", "made of", "melt*", "disappear*"]],
     "not": ["buy", "where can", "store", "cooler", "shipping", "ship", "drink*", "cocktail*", "safe", "touch",
             "handle", "burn*", "how long", "physical change", "chemical change", "physical or chemical"],
     "ask": "",
     "answers": ["Dry ice is frozen carbon dioxide, about -78 °C (-109 °F), and it never melts: it turns straight "
                 "from solid to gas, which is called sublimation. The white 'smoke' is really fog, because the icy gas "
                 "chills the nearby air until its water vapor condenses into tiny droplets, and since cold carbon "
                 "dioxide is heavier than air, the fog spills down and creeps along the floor."]},
    {"id": "school.matter.cold_glass_sweats",
     "any": ["wet on the outside", "water on the outside", "drops on the outside", "droplets on the outside",
             "beads of water", "water droplets", "sweat", "sweats", "sweating", "get wet", "gets wet",
             "condensation", "wet outside", "outside get wet", "outside gets wet", "water forms"],
     "also": [["glass", "cup", "can", "bottle", "drink", "soda", "water bottle", "iced", "cold", "mug", "pitcher",
               "jar", "beer", "tumbler", "lemonade"],
              ["why", "how come", "where does", "what makes", "what causes", "cause*", "come from", "comes from"]],
     "not": ["armpit*", "i sweat", "sweat a lot", "night sweats", "sweating at night", "workout", "exercise",
             "hot flash*", "nervous", "anxiety", "hands", "palms", "feet", "face", "dog", "cat", "window*",
             "windshield", "mirror", "bathroom", "walls", "basement", "pipes", "toilet", "air conditioner",
             "baby", "fever", "sleep*", "eyeglasses", "my glasses"],
     "ask": "",
     "weight": 0.1,
     "answers": ["That water comes from the air, not from inside the drink. Air always carries invisible water vapor, "
                 "and when it touches the cold glass it cools down and turns back into liquid droplets; that's "
                 "condensation, the same thing that puts dew on the grass on a cool morning. It's heavier on humid "
                 "days, and a glass of room-temperature water stays dry."]},
    # ---- atoms, elements, reactions (second aspects) ----
    {"id": "school.chem.atom_facets",
     "any": ["atom", "atoms"],
     "also": [["small", "tiny", "size", "how big", "big is", "big are", "see", "seen", "microscope*", "inside",
               "made of", "made up of", "parts", "consist*", "middle", "center", "who discovered", "discover*",
               "hold together", "holds", "held together", "together"]],
     "not": ["atomic bomb*", "bomb*", "nuclear power", "molecule*", "brand", "app", "editor", "game", "habits", "book",
             "atom smasher", "element", "elements", "physical change", "chemical change"],
     "ask": "",
     "answers": [_atom]},
    {"id": "school.chem.mercury_metal",
     "any": ["mercury"],
     "also": [["metal", "metals", "liquid", "element", "thermometer*", "solid"]],
     "not": ["planet", "freddie", "queen", "retrograde", "astrolog*", "tuna", "fish", "sushi", "ford", "zodiac", "orbit",
             "sun", "space", "fillings", "vaccine*", "poison*"],
     "ask": "",
     "answers": ["It is: mercury counts as a metal even though it's runny, being the one metal that stays liquid on a "
                 "normal day, since it only freezes at -39 °C (-38 °F). It shines and carries electricity like any "
                 "metal, and it once filled thermometers, until people stopped using it because its vapor is "
                 "poisonous."]},
    {"id": "school.chem.noble_gases",
     "any": ["noble gas", "noble gases", "inert gas", "inert gases"],
     "ask": "",
     "answers": ["They're the elements in the last column on the right of the periodic table: helium, neon, argon, "
                 "krypton, xenon and radon. Each already has a complete set of outer electrons, so it has no reason to "
                 "grab, give away or share any and almost never forms compounds. That makes them handy where nothing "
                 "should react: helium in balloons, argon inside light bulbs, neon in glowing signs."]},
    {"id": "school.chem.why_react",
     "any": ["react", "reacts", "reactive", "reactivity"],
     "also": [["element", "elements", "metals", "atoms", "sodium", "noble gas*", "gold", "potassium", "chlorine"],
              ["why", "how come", "what makes", "more than others", "others do not", "some"]],
     "not": ["allerg*", "skin", "food", "dog", "cat", "people", "person", "partner", "kid", "kids", "child*",
             "medication*", "drug*", "vaccine*", "body", "javascript", "framework", "web"],
     "ask": "",
     "answers": ["Reactions are atoms trading or sharing their outermost electrons, and an atom is most settled with a "
                 "full outer shell. Sodium has one spare electron it sheds easily and chlorine is one short, so both "
                 "react eagerly, while helium, neon and the other noble gases already have full shells and barely "
                 "react with anything."]},
    {"id": "school.chem.exo_endo",
     "any": ["exothermic", "endothermic"],
     "ask": "",
     "answers": [_exo_endo]},

    # ---- matter and heat (second aspects) ----
    {"id": "school.matter.dissolving_why",
     "any": ["dissolve", "dissolves", "dissolving", "disappear*", "vanish*", "goes away", "go away",
             "where does the sugar go", "where does the salt go"],
     "also": [["sugar", "salt", "drink mix", "sugar cube*"], ["why", "how", "how come", "where", "what happens"]],
     "not": ["hot", "cold", "faster", "quicker", "quickly", "slower", "speed", "temperature", "diet", "craving*",
             "blood sugar", "diabet*", "weight", "teeth", "kidney stone*", "skin", "mouth", "tongue", "physical change",
             "chemical change", "physical or chemical", "separate*"],
     "ask": "",
     "answers": [_dissolve]},
    {"id": "school.matter.density_calculate",
     "any": ["calculate density", "find density", "work out density", "find the density", "calculate the density",
             "work out the density", "density formula", "formula for density", "density equation", "measure density",
             "measure the density", "what is the density of", "what is its density", "density of an object"],
     "ask": "",
     "answers": [_density]},
    {"id": "school.matter.helium_balloon",
     "any": ["helium"],
     "also": [["float", "floats", "floating", "rise", "rises", "go up", "goes up", "fly", "flies", "lighter"],
              ["why", "how", "how come", "what makes"]],
     "not": ["voice", "squeaky", "inhale*", "breath*", "safe", "how long", "last", "deflat*", "buy", "store", "tank",
             "price*", "cost", "refill*", "danger*"],
     "ask": "",
     "answers": ["Helium weighs about a seventh as much as the same volume of air, so a helium balloon is lighter than "
                 "the air it shoves aside. The surrounding air pushes up on it harder than gravity pulls down on the "
                 "gas and rubber, and up it goes, the same way a beach ball held underwater shoots to the surface."]},
    {"id": "school.matter.water_expands_freezing",
     "any": ["expand*", "gets bigger", "get bigger", "takes up more space", "take up more space", "take up more room",
             "takes up more room", "burst*", "crack*", "split*"],
     "also": [["freez*", "frozen", "froze"], ["water", "bottle*", "pipe*", "can", "cans", "soda", "ice", "glass"],
              ["why", "how come", "what makes", "explain"]],
     "not": ["how do i", "how can i", "how to", "prevent*", "stop", "keep", "fix", "thaw*", "what should", "plumber",
             "insurance", "lips", "skin", "teeth"],
     "ask": "",
     "answers": ["Freezing water molecules lock into a six-sided lattice, linked by hydrogen bonds that hold them "
                 "farther apart than in the liquid, so the same water needs about 9% more space as ice. That extra "
                 "push is strong enough to split a full glass bottle or soda can in the freezer and burst water pipes, "
                 "and the lighter ice floats."]},
    {"id": "school.matter.boiling_bubbles",
     "any": ["bubble", "bubbles", "bubbling"],
     "also": [["boil*", "boiling water", "pot of water", "kettle"],
              ["why", "what are", "what is in", "how come", "what causes", "what makes", "made of", "where do"]],
     "not": ["pasta", "boil over", "boils over", "foam", "starch", "milk", "soup", "rice", "oil", "fry*", "beer", "soda",
             "champagne", "fish tank", "aquarium", "kidney", "skin", "blister*", "urine", "pee", "jam", "sugar"],
     "ask": "",
     "answers": ["The big bubbles that roll up when water boils are steam: water at the hot bottom of the pot turns "
                 "into gas, and those pockets of water vapor rise and pop at the surface. The little bubbles that "
                 "cling to the pot before it boils are something else, air that had been dissolved in the cold water "
                 "and comes out as it heats."]},
    {"id": "school.heat.pot_handles",
     "any": ["handle", "handles", "made of metal", "made from metal", "metal pots", "metal pans"],
     "also": [["pot", "pots", "pan", "pans", "saucepan*", "kettle*", "frying pan*", "skillet*", "cookware"],
              ["why", "how come", "plastic", "wooden", "wood", "rubber"]],
     "not": ["loose", "fix", "repair", "tighten", "broken", "broke", "melted", "melt", "replace", "clean*", "oven safe",
             "in the oven", "dishwasher", "buy", "best", "recommend*", "nonstick", "non stick", "cast iron"],
     "ask": "",
     "answers": ["Pots are metal because metal lets the burner's heat flow through it fast and evenly into the food. "
                 "Handles are plastic or wood because those let heat crawl through only very slowly, so they stay cool "
                 "enough to grab while the pan is sizzling."]},
    {"id": "school.heat.ice_melts_metal",
     "any": ["melt*"],
     "also": [["metal", "aluminum", "steel", "copper", "tray", "pan", "plate", "spoon"], ["ice", "ice cube*"],
              ["faster", "quicker", "sooner", "slower", "quickly", "why", "how come"]],
     "not": ["chocolate", "butter", "cheese", "snow", "cook*", "candle", "wax", "crayon*", "plastic"],
     "ask": "",
     "answers": ["Metal moves heat far faster than plastic or wood, so a metal tray keeps pouring the room's warmth "
                 "into the ice and it melts quickly, even though both trays started out equally warm. A plastic tray "
                 "passes heat along slowly, so ice sitting on it lasts longer."]},
]
