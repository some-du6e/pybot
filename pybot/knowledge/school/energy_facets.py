"""Energy, electricity and heat asks the basics miss (task #13): examples of potential and kinetic
energy, where food and Earth get their energy, is a source renewable, why fossil fuels run out, pros
and cons of each source, energy changes in everyday devices, conservation, units, why save energy;
copper wires, plastic coating, switches, lightning, who discovered electricity, broken circuits,
water as a conductor; a spoon in soup, hot air rising, heated particles, how the Sun heats Earth.
heat_electricity_basics.py has heat transfer, conductors, static, bulbs and batteries; the
glossary defines each form of energy, circuits and units."""

# Home and money asks about a source stay with the home and shopping areas.
_HOME_NOT = ["my house", "my home", "my roof", "worth it", "cost", "costs", "price", "prices", "install*", "lease",
             "loan", "company", "companies", "provider", "supplier", "plan", "tariff", "stock*", "invest*", "job",
             "jobs", "career*", "calculator", "garden light*", "charger", "battery bank", "power bank", "family",
             "families", "weapon*", "bomb*", "solar system", "solar eclipse*", "solar flare*"]

_PROS = ["advantage", "advantages", "benefit", "benefits", "pros", "good thing", "good things", "positive",
         "positives", "upside", "upsides", "good about", "why is it good", "plus side", "strengths"]
_CONS = ["disadvantage", "disadvantages", "drawback", "drawbacks", "cons", "downside", "downsides", "problem",
         "problems", "negative", "negatives", "bad thing", "bad things", "bad about", "weakness", "weaknesses",
         "issues"]

# (key, names, pros, cons): each answer leads with its first sentence, which the pros-and-cons answer joins.
_SOURCES = [
    ("solar", ["solar", "solar power", "solar energy", "solar panel", "solar panels"],
     "Solar power is clean and renewable: panels make electricity from sunlight with no fuel, no pollution and no "
     "noise. Sunlight is free, panels last 25 years or more, and they fit on almost any roof.",
     "Solar panels only make power while the sun is up, and less on cloudy days and in winter. That means homes "
     "need batteries or the grid at night, and the panels cost a lot up front, though prices have dropped "
     "sharply."),
    ("wind", ["wind power", "wind energy", "wind turbine", "wind turbines", "wind farm", "wind farms"],
     "Wind power is clean and renewable: turbines make electricity with no fuel and no air pollution. The wind is "
     "free, the land under the turbines can still be farmed, and it's now one of the cheapest ways to make "
     "electricity.",
     "Wind turbines only work when the wind blows, so their output rises and falls. They can be noisy, some people "
     "find them ugly, they can kill birds and bats, and the windiest spots are often far from cities."),
    ("nuclear", ["nuclear power", "nuclear energy", "nuclear plant", "nuclear plants", "nuclear power plant",
                 "nuclear power plants", "nuclear"],
     "Nuclear power makes huge amounts of electricity from a little fuel and releases almost no greenhouse gases. "
     "It runs day and night in any weather, so it's a steady, low-carbon backbone for the grid.",
     "Nuclear plants are very expensive and slow to build, and they leave radioactive waste that stays dangerous "
     "for thousands of years. Accidents are rare but serious, as at Chernobyl in 1986 and Fukushima in 2011."),
    ("hydro", ["hydroelectric", "hydroelectric power", "hydroelectricity", "hydropower", "hydro power", "dams",
               "hydroelectric dam", "hydroelectric dams"],
     "Hydroelectric power is renewable and reliable: flowing water spins turbines with no fuel and no air "
     "pollution. A dam can raise or lower its output in minutes to match demand, and it's the world's biggest "
     "source of renewable electricity.",
     "Big dams flood valleys, forcing people and wildlife to move, and they block fish like salmon from swimming "
     "upstream. They're costly to build, and droughts can cut how much power they make."),
    ("fossil", ["fossil fuel", "fossil fuels", "coal", "oil and gas", "natural gas"],
     "Fossil fuels are reliable and packed with energy: coal, oil and gas make power day and night, and they're "
     "easy to store and ship. The world already has the power plants, pipelines and engines built to use them.",
     "Burning fossil fuels releases carbon dioxide, the main cause of climate change, plus smog and soot that harm "
     "people's lungs. They're also non-renewable, so they'll run out, and mining and drilling damage land and "
     "sea."),
    ("renewable", ["renewable energy", "renewable energy sources", "renewables", "renewable resources",
                   "renewable sources", "green energy", "clean energy", "alternative energy"],
     "Renewable energy won't run out and makes little or no pollution or greenhouse gas while it runs. Its fuel, "
     "like sunlight, wind and flowing water, is free, so it's now among the cheapest power to build.",
     "Solar and wind only work when the sun shines or the wind blows, so they need batteries or backup power. "
     "Solar and wind farms also take up a lot of land, and dams and turbines can harm wildlife."),
]

# (key, names, answer) for "Is coal a renewable resource?"
_RENEWABLE_OR_NOT = [
    ("coal", ["coal"], "No, coal is non-renewable. It formed from swamp plants buried and squeezed over hundreds of "
                       "millions of years, so once we burn it, it's gone for good, and it gives off more carbon "
                       "dioxide than any other fuel."),
    ("oil", ["oil", "petroleum", "gasoline", "petrol"],
     "No, oil is non-renewable. It formed from tiny sea creatures buried and squeezed over millions of years, far "
     "more slowly than we use it, so the world's supply will eventually run out."),
    ("gas", ["natural gas"], "No, natural gas is a non-renewable fossil fuel, formed with oil from ancient sea life "
                             "over millions of years. It burns cleaner than coal but still releases carbon dioxide."),
    ("nuclear", ["nuclear", "nuclear energy", "nuclear power", "uranium"],
     "Nuclear power is usually counted as non-renewable, because its uranium fuel is mined and will eventually "
     "run out. It is low-carbon, though: it gives off almost no greenhouse gases while it runs."),
    ("wood", ["wood", "firewood", "trees"], "Yes, wood is renewable as long as new trees are planted to replace the "
                                            "ones cut down, since forests can regrow within decades. Burning it does "
                                            "release carbon dioxide and smoke, though."),
    ("solar", ["solar", "solar energy", "solar power", "sunlight"],
     "Yes, solar energy is renewable: the Sun will keep shining for billions of years, and using its light "
     "doesn't use any of it up."),
    ("wind", ["wind", "wind energy", "wind power"],
     "Yes, wind is renewable. It's made by the Sun heating the air unevenly, so it keeps blowing no matter how "
     "much of it turbines use."),
    ("hydro", ["hydroelectric", "hydropower", "hydroelectric power", "hydro", "hydroelectricity"],
     "Yes, hydroelectric power is renewable, because the water cycle keeps refilling rivers and lakes with rain "
     "and snow. Water can run short in a drought, though, and then dams make less power."),
    ("water", ["water", "fresh water", "freshwater"],
     "Yes, water is a renewable resource, because the water cycle keeps recycling it through evaporation, clouds "
     "and rain. Fresh water can still run short where people use it faster than rain refills rivers and "
     "underground aquifers."),
    ("geothermal", ["geothermal", "geothermal energy"],
     "Yes, geothermal energy is renewable: the heat inside the Earth comes from its hot core and will last for "
     "billions of years."),
]

# (key, devices, answer) for "What energy changes happen in a flashlight?"
_DEVICES = [
    ("flashlight", ["flashlight", "flashlights", "torch", "torches"],
     "A flashlight turns the chemical energy stored in its batteries into electrical energy, and the bulb turns "
     "that into light energy, plus a little heat."),
    ("toaster", ["toaster", "toasters"], "A toaster turns electrical energy into heat: current flows through thin "
                                         "wires that get red hot and brown the bread, with a little light too."),
    ("fan", ["electric fan", "fan", "fans"], "An electric fan turns electrical energy into kinetic energy, the motion "
                                             "of its spinning blades, plus a little sound and heat."),
    ("car", ["car engine", "car", "cars", "engine", "engines"],
     "A car engine turns the chemical energy in gasoline into heat and then kinetic energy, the motion of the "
     "car, and most of the energy is actually lost as heat. Electric cars turn electrical energy from their "
     "battery into motion instead."),
    ("solar_panel", ["solar panel", "solar panels", "solar cell", "solar cells"],
     "A solar panel turns light energy from the Sun straight into electrical energy, with no moving parts."),
    ("wind_turbine", ["wind turbine", "wind turbines", "windmill", "windmills"],
     "A wind turbine turns the kinetic energy of moving air into electrical energy: the wind spins the blades, "
     "which turn a generator."),
    ("bulb", ["light bulb", "light bulbs", "lamp", "lamps"],
     "A light bulb turns electrical energy into light energy and heat. Old filament bulbs turn about 90% of it "
     "into heat, while LEDs make far more light for the same energy."),
    ("battery", ["battery", "batteries"], "A battery stores chemical energy and turns it into electrical energy when "
                                          "it's connected in a circuit; recharging it does the reverse."),
    ("speaker", ["speaker", "speakers", "radio", "radios", "headphones"],
     "A speaker turns electrical energy into sound energy: the signal makes a cone vibrate, which shakes the "
     "air."),
    ("body", ["human body", "our body", "our bodies", "your body", "muscles"],
     "Your body turns the chemical energy in food into kinetic energy when your muscles move, and into heat, "
     "which keeps you at about 37 C."),
    ("fire", ["campfire", "campfires", "fire", "candle", "candles", "fireplace"],
     "A fire or candle turns the chemical energy stored in wood or wax into heat and light energy."),
    ("plant", ["leaf", "leaves", "photosynthesis"],
     "Plants turn light energy from the Sun into chemical energy, stored as sugar, during photosynthesis."),
    ("tv", ["tv", "television", "televisions", "computer", "laptop", "phone"],
     "A TV or computer turns electrical energy into light from the screen, sound from the speakers and some "
     "heat."),
    ("hair_dryer", ["hair dryer", "hairdryer", "blow dryer"], "A hair dryer turns electrical energy into heat from "
                                                              "its hot coil and kinetic energy from its fan, plus "
                                                              "sound."),
    ("microwave", ["microwave", "microwave oven"], "A microwave oven turns electrical energy into microwaves, which "
                                                   "make the water in food vibrate and heat up."),
    # "plants" after nuclear or coal is blanked for school ids (senses.py), so the bare fuel word triggers too.
    ("nuclear_plant", ["nuclear", "nuclear reactor", "nuclear reactors", "nuclear power station"],
     "A nuclear power plant uses nuclear energy stored in uranium atoms: splitting them releases heat, which "
     "boils water into steam to spin turbines, and generators turn that motion into electrical energy."),
    ("coal_plant", ["coal", "coal power station"],
     "Coal stores chemical energy from ancient plants. A coal power plant burns it, turning that chemical energy "
     "into heat that boils water into steam; the steam spins a turbine, and a generator turns the motion into "
     "electrical energy."),
    ("generator", ["generator", "generators", "power plant", "power plants", "power station"],
     "A generator turns kinetic energy, from a spinning turbine, into electrical energy. In a power plant the "
     "turbine is pushed by steam, wind or falling water."),
]

_CHANGE_ASK = ["energy change", "energy changes", "energy transformation", "energy transformations",
               "energy conversion", "energy conversions", "energy transfer", "energy transfers", "kind of energy",
               "kinds of energy", "type of energy", "types of energy", "form of energy", "forms of energy",
               "convert energy", "converts energy", "transform energy", "transforms energy", "change energy",
               "changes energy", "energy does", "energy into", "energy is changed", "energy is converted",
               "energy is transformed"]
_CHANGE_NOT = ["bill", "bills", "cost", "save", "saving", "efficient", "efficiency", "use less", "how much energy",
               "how much electricity", "kwh", "watts", "drink*", "tired", "best", "buy"]


def _spoon(turn, ctx):
    """Lead with the comparison when the ask sets metal against wood or plastic."""
    words = set(turn.text.split())
    if not words.isdisjoint(("wood", "wooden", "plastic", "silicone", "bamboo")):
        return ("Metal is a good conductor of heat, so it carries the soup's heat up the handle to your hand fast. "
                "Wood and plastic are insulators: their particles pass heat along slowly, so a wooden spoon's "
                "handle stays cool even when it's been sitting in the pot.")
    return ("A metal spoon gets hot in soup because of conduction: the hot soup makes the metal particles at the "
            "bottom vibrate faster, and they bump into their neighbors, passing the heat up the handle. Metals are "
            "good conductors of heat, which is why wooden or plastic spoons stay cool.")


def _conservation(turn, ctx):
    """'No.' only answers a yes/no ask ("Can energy be created?"), not "Where does the energy go?"."""
    lead = "No. " if turn.text.split(" ", 1)[0] in ("can", "is", "does", "do", "are", "could", "will") else ""
    return (lead + "Energy can't be created or destroyed, only changed from one form to another; that's the law "
            "of conservation of energy. When a car brakes, its motion energy doesn't vanish: it turns into heat "
            "in the brakes and a little sound.")


def _source_entries():
    out = []
    for key, names, pros, cons in _SOURCES:
        both = pros.split(". ")[0] + ". On the downside, " + cons.split(". ")[0][0].lower() + \
            cons.split(". ")[0][1:] + "."
        out.append({"id": "school.energy.%s_pros_cons" % key, "any": names, "also": [_PROS, _CONS],
                    "not": _HOME_NOT, "answers": [both]})
        out.append({"id": "school.energy.%s_pros" % key, "any": names, "also": [_PROS],
                    "not": _HOME_NOT + _CONS, "answers": [pros]})
        out.append({"id": "school.energy.%s_cons" % key, "any": names, "also": [_CONS],
                    "not": _HOME_NOT + _PROS, "answers": [cons]})
    for key, names, answer in _RENEWABLE_OR_NOT:
        any_ = []
        for n in names:
            any_ += ["%s renewable" % n, "%s a renewable" % n, "%s non renewable" % n, "%s nonrenewable" % n,
                     "%s a non renewable" % n, "%s a nonrenewable" % n, "%s considered renewable" % n,
                     "%s considered non renewable" % n, "%s renewable or" % n]
        out.append({"id": "school.energy.renewable_" + key, "any": any_,
                    "also": [["is", "are", "considered", "count", "counted", "classified", "called"]],
                    "not": _HOME_NOT, "weight": 0.1, "answers": [answer]})
    for key, devices, answer in _DEVICES:
        out.append({"id": "school.energy.device_" + key, "any": devices, "also": [_CHANGE_ASK],
                    "not": _CHANGE_NOT, "answers": [answer]})
    return out


ENTRIES = _source_entries() + [
    # ---- energy ----
    {"id": "school.energy.potential_to_kinetic",
     "any": ["potential energy into kinetic", "potential energy to kinetic", "potential to kinetic",
             "potential energy turns into kinetic", "potential energy turning into kinetic",
             "potential energy changes into kinetic", "potential energy changing into kinetic",
             "potential energy becomes kinetic", "potential energy is converted", "potential energy converted",
             "potential and kinetic energy example", "potential and kinetic energy examples",
             "kinetic and potential energy example", "kinetic and potential energy examples"],
     "answers": ["A roller coaster is the classic example: at the top of the first hill it's full of potential "
                 "energy, and as it plunges down that turns into kinetic energy, the energy of motion. A ball "
                 "dropped from your hand, a child on a swing and water falling over a dam work the same way."]},
    {"id": "school.energy.potential_examples",
     "any": ["examples of potential energy", "example of potential energy", "potential energy examples",
             "potential energy example", "things that have potential energy", "things with potential energy"],
     "not": ["kinetic"],
     "answers": ["A book on a high shelf, water behind a dam, a stretched rubber band, a drawn bow, a coiled spring "
                 "and a roller coaster at the top of a hill all have potential energy: stored energy waiting to be "
                 "released as motion."]},
    {"id": "school.energy.kinetic_examples",
     "any": ["examples of kinetic energy", "example of kinetic energy", "kinetic energy examples",
             "kinetic energy example", "things that have kinetic energy", "things with kinetic energy"],
     "not": ["potential"],
     "answers": ["Anything moving has kinetic energy: a rolling ball, a running dog, a flying plane, flowing water, "
                 "blowing wind and a spinning fan. The faster and heavier something is, the more kinetic energy "
                 "it has."]},
    {"id": "school.energy.transfer_examples",
     "any": ["examples of energy transfer", "example of energy transfer", "examples of energy transfers",
             "examples of energy transformation", "example of energy transformation",
             "examples of energy transformations", "examples of energy conversion", "example of energy conversion",
             "examples of energy changes", "example of energy changing", "energy transformations in everyday life",
             "energy changes in everyday life", "energy transfer in everyday life", "energy changing form",
             "energy changes form", "energy change form", "energy changes from one form",
             "energy change from one form"],
     "answers": ["Energy changes form all the time: a flashlight turns chemical energy in its batteries into light, "
                 "a toaster turns electricity into heat, a wind turbine turns the wind's motion into electricity, "
                 "and your body turns the chemical energy in food into movement and warmth."]},
    {"id": "school.energy.food_from_sun",
     "any": ["energy in food", "energy in our food", "energy in the food", "energy from food", "food get its energy",
             "food gets its energy", "food energy come from", "food energy comes from", "energy in food come from"],
     "also": [["where", "come from", "comes from", "how", "what"]],
     "not": ["drink*", "tired", "boost*", "bar", "bars", "snack*", "breakfast", "best", "foods that give",
             "high energy", "most energy", "label", "calories in"],
     "answers": ["Almost all the energy in food comes from the Sun. Plants capture sunlight by photosynthesis and "
                 "store it as chemical energy in sugars and starches, and when you eat plants, or animals that ate "
                 "plants, your body breaks the food down and releases that energy to move, grow and keep warm."]},
    {"id": "school.energy.fossil_why_nonrenewable",
     "any": ["fossil fuels non renewable", "fossil fuels nonrenewable", "fossil fuels called non renewable",
             "fossil fuels called nonrenewable", "fossil fuels considered non renewable",
             "fossil fuels considered nonrenewable", "fossil fuels are non renewable", "fossil fuels are nonrenewable",
             "fossil fuels run out", "fossil fuels running out", "fossil fuels will run out", "fossil fuel run out",
             "fossil fuels a non renewable", "fossil fuels limited", "fossil fuels not renewable",
             "fossil fuels are not renewable"],
     "also": [["why", "how come", "reason", "will", "when", "what makes"]],
     "answers": ["Fossil fuels are non-renewable because they took millions of years to form, from ancient plants and "
                 "sea creatures buried and squeezed underground, and we burn them far faster than nature can make "
                 "more. Once a coal seam or oil field is used up, it's gone for good."]},
    {"id": "school.energy.conservation",
     "any": ["energy be created", "energy be destroyed", "can you create energy", "can we create energy",
             "can you destroy energy", "can we destroy energy", "energy created or destroyed",
             "energy disappear", "energy disappears", "energy just disappear", "energy get used up", "energy used up",
             "energy go when", "energy goes when", "energy vanish", "energy be made from nothing", "make energy from nothing"],
     "not": ["tired", "my energy", "feel", "feeling", "sleep", "body", "workout", "diet", "food", "drink*", "bill*",
             "more energy", "boost"],
     "answers": [_conservation]},
    {"id": "school.energy.solar_panels_how",
     "any": ["solar panel", "solar panels", "solar cell", "solar cells"],
     "also": [["make electricity", "create energy", "produce energy", "generate electricity", "produce electricity",
               "create electricity", "make energy", "generate energy", "turn sunlight", "turns sunlight",
               "convert sunlight", "converts sunlight", "make power", "produce power", "generate power"],
              ["how", "how do", "how does", "how can"]],
     "not": _HOME_NOT,
     "answers": ["Solar panels are made of cells of silicon. When sunlight hits a cell it knocks electrons loose, and "
                 "the cell's layers push those electrons into a flow of electricity through the wires; an inverter "
                 "then turns it into the kind of current homes use."]},
    {"id": "school.energy.moving_objects",
     "any": ["moving car", "moving ball", "moving object", "moving objects", "moving train", "rolling ball",
             "something moving", "moving things", "object in motion", "objects in motion", "moving bike",
             "moving bicycle", "running person", "flowing water", "speeding car", "moving truck"],
     "also": [["energy"]],
     "not": ["save", "saving", "bill", "drink*"],
     "answers": ["Anything moving has kinetic energy, the energy of motion: a moving car, a rolling ball, a running "
                 "dog or flowing water. The faster and heavier something is, the more kinetic energy it has, which "
                 "is why a fast truck takes so long to stop."]},
    {"id": "school.energy.why_save",
     "any": ["save energy", "saving energy", "conserve energy", "conserving energy", "energy conservation",
             "use less energy", "save electricity", "saving electricity", "conserve electricity", "using less energy"],
     "also": [["why", "important", "importance", "reason", "reasons", "matter", "matters"]],
     "not": ["my body", "tired", "workout", "running", "hiking", "game", "phone battery", "laptop battery", "law of"],
     "answers": ["Saving energy cuts your bills, and since most electricity and heating still comes from burning "
                 "coal, oil and gas, it also means less air pollution and fewer greenhouse gases warming the planet. "
                 "It makes fossil fuels last longer and means fewer new power plants need to be built."]},
    {"id": "school.energy.units",
     "any": ["energy measured", "measure energy", "unit of energy", "units of energy", "unit for energy",
             "units for energy", "energy is measured", "energy unit", "energy units", "measurement of energy",
             "measuring energy", "energy measured in"],
     "not": ["my energy", "tired", "level", "levels"],
     "answers": ["Energy is measured in joules (J), the standard science unit. Food energy is usually given in "
                 "calories (really kilocalories) or kilojoules, and electricity on bills in kilowatt-hours (kWh); "
                 "one food calorie is about 4,184 joules."]},
    {"id": "school.energy.earth_from_sun",
     "any": ["energy on earth", "earth s energy", "earths energy", "earth get its energy", "earth gets its energy",
             "energy for life on earth", "energy for earth", "source of energy for earth", "source of energy on earth",
             "main source of energy", "primary source of energy", "most of our energy", "biggest source of energy",
             "ultimate source of energy", "original source of energy", "energy for all living things",
             "source of energy for living things", "source of all energy", "where does all energy come from",
             "where does energy come from"],
     "also": [["where", "what", "which", "come from", "comes from", "main", "most", "source"]],
     "not": ["food chain", "food web", "ecosystem", "world", "country", "countries", "us", "usa", "america",
             "american", "united states", "uk", "britain", "china", "india", "electricity", "power plant*", "cars",
             "homes", "body", "human body", "our body", "muscles", "cells", "brain", "diet", "breakfast", "food",
             "tired", "drink*", "car", "engine", "phone", "battery", "house", "home"],
     "answers": ["Almost all of Earth's energy comes from the Sun. Sunlight warms the land, oceans and air, drives "
                 "the weather and the water cycle, and feeds plants through photosynthesis, which passes the energy "
                 "on to animals. Even coal, oil and gas are ancient sunlight stored by plants."]},
    # ---- electricity ----
    {"id": "school.electricity.doorknob_shock",
     "any": ["doorknob", "doorknobs", "door knob", "door knobs", "door handle", "door handles",
             "metal door", "shocked touching", "shock touching", "shocked when i touch", "shock when i touch",
             "zapped when i touch", "shocks in winter", "shocked in winter", "shock in winter", "static in winter",
             "winter static", "shocked by everything", "shock myself", "keep getting shocked"],
     "also": [["shock", "shocks", "shocked", "zap", "zapped", "zaps", "zapping", "static", "spark", "sparks"],
              ["why", "what causes", "how come", "what makes", "keep", "always", "every time", "winter", "cause"]],
     "not": ["outlet", "outlets", "plug", "wiring", "electrician", "appliance", "fridge", "washer", "dryer", "oven",
             "pain", "nerve*", "numb*", "tingl*", "dog", "dogs", "cat", "cats", "collar",
             # Car shocks come from sliding off the seat: school.electricity.car_static answers them.
             "car", "cars", "truck", "trucks", "suv", "suvs", "minivan", "minivans", "jeep", "vehicle", "vehicles"],
     "weight": 0.15,
     "answers": ["That's static electricity. As you walk, especially across carpet in dry winter air, your body "
                 "picks up extra electrons, and when your hand nears a metal doorknob they jump the gap with a "
                 "little snap of a spark. Dry air lets the charge build instead of leaking away, so a humidifier, "
                 "or touching the knob with a key first, cuts the shocks."]},
    {"id": "school.energy.fusion_when",
     "any": ["fusion power", "fusion energy", "nuclear fusion", "fusion reactor", "fusion reactors", "fusion plant",
             "fusion plants", "fusion electricity"],
     "also": [["when", "how far", "how long", "how close", "how soon", "around the corner", "realistic",
               "realistically", "years away", "decades away", "ready", "available", "happen", "possible", "close",
               "anytime soon", "ever"]],
     "answers": ["Fusion is still at the experiment stage. In 2022 the US National Ignition Facility got more energy "
                 "out of a fusion reaction than its lasers put in, a first, but no machine yet makes more power "
                 "than it uses overall. Big projects like ITER in France won't run full experiments until the late "
                 "2030s, so fusion electricity in homes is likely decades off."]},
    {"id": "school.electricity.copper_wires",
     "any": ["copper"],
     "also": [["wire", "wires", "wiring", "cable", "cables", "electric", "electricity", "electrical"],
              ["why", "how come", "what makes", "reason", "good", "best", "used"]],
     "not": ["price", "scrap", "sell", "steal*", "theft", "pipe*", "plumbing", "bracelet", "jewelry", "cookware",
             "pot", "pots", "pan", "pans", "iud", "mug", "mugs"],
     "answers": ["Copper is used for most electrical wires because it's one of the best conductors of electricity, "
                 "second only to silver, while costing far less. It's also soft enough to bend, stretches easily "
                 "into thin wire and doesn't rust, so it lasts for decades inside walls."]},
    {"id": "school.electricity.wire_coating",
     "any": ["wires covered", "wire covered", "wires coated", "wire coated", "cables covered", "cords covered",
             "covered in plastic", "covered in rubber", "coated in plastic", "coated in rubber", "plastic coating",
             "rubber coating", "plastic around wires", "rubber around wires", "plastic around the wire",
             "insulation on wires", "wire insulation", "insulated wires", "plastic on wires", "rubber on wires",
             "plastic on the wire", "plastic covering"],
     "also": [["why", "what", "how come", "purpose", "reason"]],
     "not": ["pipe*", "attic", "house insulation", "loft", "garden", "chew*", "cat", "cats", "dog", "dogs", "rabbit*",
             "pet", "pets", "furniture", "sofa", "food", "leftovers", "bowl", "plate"],
     "answers": ["Wires are covered in plastic or rubber because those are insulators: they don't let electricity "
                 "through. The coating keeps the current inside the copper, so you don't get a shock when you touch "
                 "a cord, and it stops bare wires from touching and causing a short circuit or a fire."]},
    {"id": "school.electricity.switch",
     "any": ["light switch", "light switches", "switch in a circuit", "switch in the circuit", "switches in a circuit",
             "switch do in a circuit", "electrical switch", "electric switch", "switch work in a circuit",
             "switch on a circuit", "switch in an electric circuit", "switch in a electric circuit",
             "switch in an electrical circuit", "switches in circuits"],
     "also": [["what", "how", "why"]],
     "not": ["install*", "replace", "replacing", "wire a", "wiring a", "dimmer", "smart", "broken", "not working",
             "spark*", "hot", "buzzing", "nintendo", "game", "cover", "plate", "loose"],
     "answers": ["A switch opens and closes a circuit. Switched on, it closes the gap so electricity can flow all "
                 "the way around and the light comes on; switched off, it makes a gap in the loop, so the current "
                 "stops and the light goes out."]},
    {"id": "school.electricity.lightning",
     "any": ["lightning"],
     "also": [["electricity", "electric", "electrical", "static", "charge", "charges", "electrons", "volts",
               "voltage", "a spark"]],
     "not": ["thunder", "cable", "iphone", "charger", "port", "connector", "mcqueen", "tampa", "safe", "safety",
             "struck", "golf", "pool", "swim*", "shower", "rod", "rods", "house", "power outage", "outage", "tv",
             "computer", "surge"],
     "answers": ["Yes, lightning is a giant spark of static electricity. Inside a storm cloud, ice and water bump "
                 "together and build up huge electric charges, and when the charge gets big enough it jumps to the "
                 "ground or another cloud in a flash hotter than the surface of the Sun."]},
    {"id": "school.electricity.who_discovered",
     "any": ["discovered electricity", "discover electricity", "invented electricity", "invent electricity",
             "found electricity", "discovery of electricity", "found out about electricity", "harnessed electricity",
             "invention of electricity", "first discovered electricity"],
     "answers": ["No one person discovered electricity, since it's part of nature. The ancient Greeks noticed static "
                 "from rubbing amber about 2,600 years ago, Benjamin Franklin showed lightning is electricity with "
                 "his kite in 1752, Alessandro Volta built the first battery in 1800, and Michael Faraday found how "
                 "to generate it in 1831."]},
    {"id": "school.electricity.broken_circuit",
     "any": ["circuit is broken", "circuit breaks", "break in a circuit", "break in the circuit", "broken circuit",
             "circuit is open", "gap in a circuit", "gap in the circuit", "circuit is not complete",
             "incomplete circuit", "circuit is incomplete", "open the circuit", "circuit has a gap",
             "circuit gets broken", "circuit is cut"],
     "also": [["what happens", "why", "what", "how"]],
     "not": ["breaker", "tripped", "fuse box", "my house", "outlet", "outlets"],
     "answers": ["If a circuit is broken, electricity stops flowing all the way around the loop, so the bulb goes out "
                 "or the device stops. Current needs a complete path from the power source and back again, which "
                 "is exactly how a switch turns things off."]},
    {"id": "school.electricity.water_conductor",
     "any": ["water a conductor", "water conduct", "water conducts", "water a good conductor", "water an insulator",
             "water conductive", "water conduct electricity", "water and electricity", "electricity and water",
             "pure water conduct*", "salt water conduct*", "saltwater conduct*", "water a good insulator",
             "water conducting electricity"],
     "not": ["bill", "bills", "heater", "kettle", "company", "utility", "utilities"],
     "answers": ["Pure water is actually a poor conductor, but everyday water, like tap water, rain, seawater and "
                 "sweat, has dissolved salts and minerals that let electricity flow through it easily. That's why "
                 "water and electricity are a dangerous mix: never touch switches or plugs with wet hands."]},
    # ---- heat ----
    {"id": "school.heat.spoon_conduction",
     "any": ["spoon", "spoons", "metal pan", "pan handle", "pot handle", "metal handle", "metal spoon"],
     "also": [["hot", "warm", "heat", "heats", "warms"], ["why", "how come", "what makes", "explain", "how does"]],
     "not": ["measure*", "teaspoon*", "tablespoon*", "baby", "feed*", "silver", "polish*", "clean*", "dishwasher",
             "microwave", "burn", "burned", "burnt"],
     "answers": [_spoon]},
    {"id": "school.heat.hot_air_rises",
     "any": ["hot air rise", "hot air rises", "warm air rise", "warm air rises", "heat rise", "heat rises",
             "hot air go up", "warm air go up", "hot air goes up", "warm air goes up", "heat go up", "heat goes up",
             "hot air float", "hot air floats", "hot air balloons fly", "hot air balloon fly", "hot air balloons work",
             "hot air balloon work", "hot air balloons float", "hot air balloon float", "hot air balloon rise",
             "hot air balloons rise"],
     "also": [["why", "how", "what makes", "how come", "does", "explain"]],
     "not": ["attic", "upstairs", "second floor", "bedroom", "my house", "my home", "ride", "rides", "tour", "trip",
             "festival", "cost", "price", "cappadocia", "book"],
     "answers": ["Hot air rises because it's lighter than the cooler air around it. Heating air makes its molecules "
                 "move faster and spread out, so it becomes less dense, and the denser cool air sinks below it and "
                 "pushes it up. That's how a hot air balloon floats."]},
    {"id": "school.heat.particles",
     "any": ["particles when heated", "particles when you heat", "particles when they are heated",
             "particles when they get hot", "particles heat up", "particles move when heated", "molecules when heated",
             "molecules when you heat", "atoms when heated", "heating particles", "happens to particles",
             "happens to the particles", "happens to molecules", "happens to the molecules", "particles move faster",
             "molecules move faster", "particles when something is heated", "particles when it is heated"],
     "not": ["cool", "cooled", "cooling", "freeze", "freezing", "frozen", "cold", "colder"],
     "answers": ["When you heat something, its particles gain energy and move faster: in a solid they vibrate harder, "
                 "and in liquids and gases they zoom around and spread farther apart. That's why heated things "
                 "expand, and with enough heat a solid melts and a liquid boils."]},
    {"id": "school.heat.sun_heats_earth",
     "any": ["sun heat the earth", "sun heats the earth", "sun warm the earth", "sun warms the earth",
             "heat from the sun", "sun s heat", "suns heat", "heat get to earth", "heat gets to earth",
             "sun heat earth", "sun warm earth", "sun heat get", "sun heat reach", "how does the sun heat",
             "how does the sun warm", "warmth from the sun", "sun heat our planet", "sun warm our planet",
             "sun heat travel", "heat from the sun travel"],
     "not": ["sunscreen", "sunburn", "skin", "pool", "car", "house", "room", "window*", "plants", "dog", "dogs", "cat",
             "cats", "protect", "stroke", "exhaustion", "rash", "panel*"],
     "answers": ["The Sun heats Earth by radiation: its energy crosses 150 million kilometers of empty space as light "
                 "and infrared rays, which need no air to travel through. When the rays hit land, water and air "
                 "they're absorbed and turn into heat, which is why you feel warm standing in sunshine."]},
]
