"""Physical science pairs: heat, motion, matter, chemistry, energy, light, sound, magnets,
forces, simple machines and measurement units."""

PAIRS = [
    {"id": "science.heat_temperature",
     "sides": [["heat", "heat energy"], ["temperature", "temperatures"]],
     "not": ["oven", "cook", "cooking", "bake", "baking", "steak", "chicken", "meat"],
     "answer": "Temperature measures how hot or cold something is, which reflects the average energy "
               "of its moving particles, and it's read in degrees Celsius or Fahrenheit. Heat is "
               "energy flowing from a hotter object to a cooler one, measured in joules or calories, "
               "until both reach the same temperature. A bathtub of warm water holds more thermal "
               "energy than a cup of boiling water, even though the cup is hotter."},
    {"id": "science.mass_weight",
     "sides": [["mass"], ["weight"]],
     "not": ["muscle", "lose", "losing", "lost", "gain", "gaining", "fat", "body", "diet"],
     "answer": "Mass is the amount of matter in an object, and it stays the same wherever you go. "
               "Weight is the pull of gravity on that mass, so it changes with location: an "
               "astronaut with a mass of 70 kg still has 70 kg on the Moon but weighs only about "
               "a sixth as much there. Mass is measured in kilograms, weight (a force) in newtons."},
    {"id": "science.speed_velocity",
     "sides": [["speed"], ["velocity"]],
     "answer": "Speed is just how fast something moves, while velocity is speed in a particular "
               "direction. A car going round a track at a steady 50 km/h keeps the same speed, "
               "but its velocity keeps changing because its direction does. In physics terms, "
               "speed is a scalar and velocity is a vector."},
    {"id": "science.velocity_acceleration",
     "sides": [["velocity", "speed"], ["acceleration", "accelerating", "accelerate"]],
     "answer": "Velocity is how fast something moves and in which direction; acceleration is how "
               "quickly that velocity changes. A car cruising at a steady 100 km/h on a straight "
               "road has plenty of velocity but zero acceleration. Speeding up, braking and even "
               "turning a corner all count as accelerating."},
    {"id": "science.distance_displacement",
     "sides": [["distance"], ["displacement"]],
     "answer": "Distance is the total length of the path you travel, while displacement is the "
               "straight-line change in position from start to finish, including its direction. "
               "Run one lap of a 400 m track and you cover 400 m of distance, but your "
               "displacement is zero because you end up exactly where you started."},
    {"id": "science.conductor_insulator",
     "sides": [["conductor", "conductors", "conductive"], ["insulator", "insulators", "insulating"]],
     "answer": "Conductors let electricity or heat pass through them easily, while insulators "
               "resist that flow. Metals such as copper and aluminum are good conductors, which "
               "is why wires are made from them, and rubber, plastic, glass and wood are "
               "insulators, which is why those wires come wrapped in plastic."},
    {"id": "science.renewable_nonrenewable",
     "sides": [["renewable", "renewables", "renewable energy", "renewable resources"],
               ["non renewable", "nonrenewable", "non renewables", "fossil fuels", "fossil fuel"]],
     "answer": "Renewable resources refill naturally on a human timescale: sunlight, wind, flowing "
               "water, geothermal heat and well-managed forests. Non-renewable ones exist in "
               "limited amounts and take millions of years to form, like coal, oil, natural gas "
               "and uranium. Renewables cause little pollution once built, while burning fossil "
               "fuels releases carbon dioxide."},
    {"id": "science.potential_kinetic",
     "sides": [["potential", "potential energy"], ["kinetic", "kinetic energy"]],
     "answer": "Potential energy is stored energy, due to an object's position or shape, while "
               "kinetic energy is the energy of motion. A ball held up high has potential energy; "
               "as it falls, that turns into kinetic energy, and the faster it goes, the more "
               "kinetic energy it has. A stretched rubber band stores potential energy too."},
    {"id": "science.series_parallel",
     "sides": [["series", "series circuit"], ["parallel", "parallel circuit"]],
     "also": [["circuit", "circuits", "wiring", "wired", "bulb", "bulbs", "lights", "battery",
               "batteries", "resistor", "resistors"]],
     "answer": "In a series circuit everything sits on a single loop, so the current passes "
               "through each part in turn and one dead bulb switches them all off. In a parallel "
               "circuit each part gets its own branch, so the rest keep working if one fails, "
               "which is why homes are wired in parallel."},
    {"id": "science.ac_dc",
     "sides": [["ac", "alternating current"], ["dc", "direct current"]],
     "answer": "Direct current (DC) flows steadily one way, as from a battery, while alternating "
               "current (AC) reverses direction many times a second, 50 or 60 times in household "
               "sockets. The grid uses AC because its voltage is easy to step up for long-distance "
               "lines; phones, laptops and most electronics run on DC, so their chargers convert it."},
    {"id": "science.atom_molecule",
     "sides": [["atom", "atoms"], ["molecule", "molecules"]],
     "answer": "An atom is the tiniest piece of a chemical element that still counts as that "
               "element, like a single oxygen atom. A "
               "molecule is two or more atoms bonded together: two oxygen atoms make an O2 "
               "molecule, and two hydrogen atoms joined to one oxygen atom make a molecule of "
               "water, H2O."},
    {"id": "science.element_compound",
     "sides": [["element", "elements"], ["compound", "compounds"]],
     "not": ["exercise", "exercises", "lift", "lifts", "workout", "interest", "word", "words"],
     "answer": "An element is a pure substance made of just one kind of atom, like gold, oxygen or "
               "carbon. A compound is two or more elements chemically bonded in a fixed ratio, like "
               "water (H2O) or table salt (NaCl). Splitting a compound back into its elements takes "
               "a chemical reaction, and it often behaves nothing like them: salt is made from a "
               "toxic gas and a reactive metal."},
    {"id": "science.compound_mixture",
     "sides": [["compound", "compounds"], ["mixture", "mixtures"]],
     "answer": "In a compound the ingredients are chemically bonded in a fixed ratio and form a "
               "new substance, like water from hydrogen and oxygen. In a mixture they are just "
               "mingled and keep their own properties, so you can separate them physically, such "
               "as pulling iron filings out of sand with a magnet or getting salt from seawater "
               "by evaporation."},
    {"id": "science.mixture_solution",
     "sides": [["mixture", "mixtures"], ["solution", "solutions"]],
     "answer": "A solution is a special kind of mixture in which one substance dissolves "
               "completely into another, so it looks the same all the way through and never "
               "settles, like sugar stirred into tea. In other mixtures you can still see or "
               "separate the parts, like a salad, trail mix, or sand shaken up in water."},
    {"id": "science.solution_suspension_colloid",
     "sides": [["solution", "solutions"], ["suspension", "suspensions"], ["colloid", "colloids"]],
     "answer": "In a solution the particles are dissolved and too small to see, so it stays clear "
               "and never settles, like salt water. A suspension has bigger particles that float "
               "for a while and then sink, like muddy water. A colloid sits in between: its "
               "particles stay spread out but make it look cloudy, like milk, fog or mayonnaise."},
    {"id": "science.acid_base",
     "sides": [["acid", "acids", "acidic"], ["base", "bases", "alkali", "alkalis", "alkaline"]],
     "answer": "Acids have a pH below 7, taste sour and release hydrogen ions in water, like lemon "
               "juice, vinegar and stomach acid. Bases (alkalis) have a pH above 7, taste bitter, "
               "feel slippery and take up hydrogen ions, like baking soda, soap and bleach. Mix "
               "the two and they neutralize each other, making water and a salt."},
    {"id": "science.physical_chemical_change",
     "sides": [["physical"], ["chemical"]],
     "also": [["change", "changes", "reaction", "reactions"]],
     "not": ["property", "properties", "sunscreen", "sunscreens", "weathering", "exfoliant",
             "exfoliation", "peel", "peels"],
     "answer": "A physical change alters how a substance looks or its state without making anything "
               "new, like melting ice, tearing paper or dissolving sugar, and it can often be undone. "
               "A chemical change produces a new substance with new properties, like burning wood, "
               "rusting iron or baking a cake; telltale signs are gas bubbles, light, heat, a smell "
               "or a color change."},
    {"id": "science.physical_chemical_property",
     "sides": [["physical"], ["chemical"]],
     "also": [["property", "properties"]],
     "answer": "Physical properties can be observed or measured without changing what the substance "
               "is: color, density, hardness, melting point. Chemical properties only show up when "
               "it reacts and becomes something new: whether it burns, rusts, or fizzes with acid. "
               "Iron being gray is physical; iron rusting in damp air is chemical."},
    {"id": "science.evaporation_boiling",
     "sides": [["evaporation", "evaporating", "evaporate", "evaporates"],
               ["boiling", "boil", "boils"]],
     "answer": "Evaporation happens only at the surface of a liquid and at any temperature, which "
               "is why puddles dry on a cool day. Boiling happens throughout the liquid, with "
               "bubbles of vapor forming inside it, and only once it reaches its boiling point: "
               "100°C (212°F) for water at sea level, lower up a mountain."},
    {"id": "science.evaporation_condensation",
     "sides": [["evaporation", "evaporating", "evaporate", "evaporates"],
               ["condensation", "condensing", "condense", "condenses"]],
     "answer": "Evaporation is a liquid turning into a gas as it warms up, like a puddle drying in "
               "the sun. Condensation is the reverse, a gas cooling back into liquid, like droplets "
               "forming on a cold glass or clouds forming as moist air rises and cools. Both are "
               "key steps of the water cycle."},
    {"id": "science.melting_dissolving",
     "sides": [["melting", "melt", "melts"], ["dissolving", "dissolve", "dissolves"]],
     "answer": "Melting is a single substance turning from solid to liquid because it is heated, "
               "like ice becoming water or butter softening in a pan. Dissolving is a solid "
               "breaking up and spreading through a liquid, like sugar in tea; it needs a second "
               "substance but no particular temperature, and the sugar is still there, just "
               "spread out."},
    {"id": "science.states_of_matter",
     "sides": [["solid", "solids"], ["liquid", "liquids"], ["gas", "gases"]],
     "not": ["soap", "foundation", "makeup", "fuel", "stove", "stoves", "car", "cars",
             "deodorant", "shampoo", "fertilizer", "state drive", "ssd"],
     "answer": "In a solid the particles are packed tightly and only vibrate, so it keeps its own "
               "shape, like ice or a rock. In a liquid they are close but can slide past each "
               "other, so it flows and takes the shape of its container, like water. In a gas they "
               "are far apart and move freely, so it spreads out to fill any space, like steam."},
    {"id": "science.metal_nonmetal",
     "sides": [["metal", "metals", "metallic"], ["non metal", "nonmetal", "non metals", "nonmetals"],
               ["metalloid", "metalloids", "semimetal"]],
     "answer": "Metals are usually shiny, can be hammered into sheets or drawn into wire, and conduct "
               "heat and electricity well, like iron, copper and aluminum; nearly all are solid at "
               "room temperature. Nonmetals are usually dull, brittle as solids and poor conductors, "
               "and many are gases, like oxygen, nitrogen and chlorine, with carbon and sulfur as "
               "solids. Metalloids such as silicon sit in between."},
    {"id": "science.reflection_refraction",
     "sides": [["reflection", "reflect", "reflects", "reflected"],
               ["refraction", "refract", "refracts", "refracted"]],
     "answer": "Reflection is light bouncing off a surface, which is how mirrors work and why you "
               "see the sky in a still lake. Refraction is light bending as it passes from one "
               "material into another, which makes a straw look broken in a glass of water and "
               "lets lenses and eyeglasses focus light."},
    {"id": "science.transparent_opaque",
     "sides": [["transparent"], ["opaque"]],
     "answer": "Transparent materials let light pass straight through, so you can see clearly through "
               "them, like clear glass, water or air. Opaque materials block light completely, so you "
               "can't see through them and they cast dark shadows, like wood, metal, stone or "
               "cardboard. In between are translucent materials, like frosted glass or wax paper, "
               "which let some light through but blur what's behind them."},
    {"id": "science.transparent_translucent_opaque",
     "sides": [["transparent"], ["translucent"], ["opaque"]],
     "answer": "Transparent materials let light pass straight through, so you can see clearly "
               "through them, like clear glass or water. Translucent ones let some light through "
               "but scatter it, so things look blurry, like frosted glass or wax paper. Opaque "
               "materials block light completely, like wood, metal or cardboard, so they cast "
               "solid shadows."},
    {"id": "science.concave_convex",
     "sides": [["concave"], ["convex"]],
     "answer": "A concave surface curves inward like the inside of a spoon, while a convex surface "
               "bulges outward like the back of one. Convex lenses bring light together and "
               "magnify, as in a magnifying glass; concave lenses spread light out and correct "
               "nearsightedness. Car side mirrors are convex to show a wider view."},
    {"id": "science.pitch_volume",
     "sides": [["pitch"], ["volume", "loudness", "loud"]],
     "not": ["baseball", "pitcher", "soccer", "football", "field", "tent", "cricket"],
     "answer": "Pitch is how high or low a sound is, set by its frequency: how fast the sound wave "
               "vibrates. Volume is how loud or soft it is, set by the wave's amplitude: how strong "
               "the vibrations are. A whistle has a high pitch and a tuba a low one, and either can "
               "be played loudly or softly."},
    {"id": "science.frequency_amplitude",
     "sides": [["frequency", "frequencies"], ["amplitude", "amplitudes"]],
     "answer": "Frequency is how many waves pass a point each second, measured in hertz; for sound "
               "it sets the pitch. Amplitude is how tall the waves are, how much energy they carry; "
               "for sound it sets the loudness. A quiet high note has a high frequency but a small "
               "amplitude."},
    {"id": "science.sound_light",
     "sides": [["sound", "sound waves", "sound wave"], ["light", "light waves", "light wave"]],
     "also": [["wave", "waves", "travel", "travels", "speed", "faster", "slower", "move", "moves",
               "space", "vacuum"]],
     "answer": "Sound is a vibration that needs a material such as air, water or rock to travel "
               "through, so it can't cross the vacuum of space; light is an electromagnetic wave "
               "that crosses empty space easily. Light is also vastly faster, about 300,000 km per "
               "second against roughly 343 m per second for sound in air, which is why you see "
               "lightning before you hear the thunder."},
    {"id": "science.transverse_longitudinal",
     "sides": [["transverse"], ["longitudinal", "compression"]],
     "also": [["wave", "waves"]],
     "answer": "In a transverse wave the particles move at right angles to the direction the wave "
               "travels, like a rope flicked up and down, or light. In a longitudinal wave they "
               "move back and forth along the direction of travel, bunching up and spreading out, "
               "like sound or a Slinky pushed from one end."},
    {"id": "science.magnet_electromagnet",
     "sides": [["permanent magnet", "magnet", "magnets", "bar magnet", "fridge magnet",
                "regular magnet", "normal magnet"],
               ["electromagnet", "electromagnets"]],
     "answer": "A permanent magnet, like a fridge magnet, is magnetic all the time. An "
               "electromagnet is a coil of wire, usually around an iron core, that is only "
               "magnetic while electric current flows through it, so it can be switched on and "
               "off and made stronger with more current. That's why scrapyard cranes, speakers, "
               "doorbells and motors use them."},
    {"id": "science.balanced_unbalanced",
     "sides": [["balanced"], ["unbalanced"]],
     "also": [["force", "forces"]],
     "answer": "Balanced forces are equal in size and opposite in direction, so they cancel out and "
               "the object's motion doesn't change: it stays still or keeps moving steadily, like "
               "a book resting on a table. Unbalanced forces don't cancel, so the object speeds "
               "up, slows down or changes direction, like a soccer ball when you kick it."},
    {"id": "science.gravity_friction",
     "sides": [["gravity", "gravitational"], ["friction"]],
     "answer": "Gravity is the pull every object with mass has on every other, which keeps you on "
               "the ground and the Moon in orbit. Friction is a force that resists motion when two "
               "surfaces rub or slide against each other. Gravity pulls a sled down a snowy hill; "
               "friction between the runners and the snow is what slows it down."},
    {"id": "science.gravity_magnetism",
     "sides": [["gravity", "gravitational"], ["magnetism", "magnetic", "magnetic force"]],
     "answer": "Gravity pulls any two objects with mass toward each other and only ever attracts. "
               "Magnetism acts mainly on certain metals like iron, nickel and cobalt and can "
               "either attract or repel, depending on which poles face each other. Gravity keeps "
               "the planets in orbit; magnetism makes a compass needle point north."},
    {"id": "science.lever_pulley",
     "sides": [["lever", "levers"], ["pulley", "pulleys"]],
     "answer": "A lever is a rigid bar that pivots on a fixed point, the fulcrum, so a small push "
               "on one end can lift a heavy load on the other, like a seesaw, crowbar or bottle "
               "opener. A pulley is a wheel with a rope over it that changes the direction of a "
               "pull; combine several and you cut the effort needed, as in cranes and flagpoles."},
    {"id": "science.inclined_plane_wedge",
     "sides": [["inclined plane", "inclined planes", "ramp", "ramps"], ["wedge", "wedges"]],
     "not": ["golf", "shoe", "shoes", "heels", "sandals"],
     "answer": "An inclined plane is a slope that stays still while you move a load up it, like a "
               "ramp, so you push with less force over a longer distance. A wedge is two inclined "
               "planes back to back that moves into an object to split it or hold it, like an axe, "
               "a knife or a doorstop."},
    {"id": "science.lever_classes",
     "sides": [["first class", "class 1", "1st class"], ["second class", "class 2", "2nd class"],
               ["third class", "class 3", "3rd class"]],
     "also": [["lever", "levers"]],
     "answer": "It depends on what sits in the middle. In a first-class lever it's the fulcrum, like "
               "a seesaw or scissors. In a second-class lever it's the load, like a wheelbarrow or "
               "nutcracker, which multiplies your force. In a third-class lever it's the effort, "
               "like tweezers, a broom or your forearm, which trades force for speed and reach."},
    {"id": "science.mass_volume",
     "sides": [["mass"], ["volume"]],
     "answer": "Mass is how much matter an object contains, measured in grams or kilograms, while "
               "volume is how much space it takes up, measured in liters or cubic centimeters. A "
               "bowling ball and a beach ball can be about the same size, so similar volume, but "
               "the bowling ball has far more mass because its material is denser."},
    {"id": "science.density_weight",
     "sides": [["density", "dense", "denser"], ["weight", "heavy", "heavier", "mass"]],
     "not": ["bone", "bones", "muscle", "lose", "losing", "fat", "body"],
     "answer": "Weight is how heavy an object is overall, while density is how much mass is packed "
               "into each bit of its volume. A huge log can weigh more than a small stone yet float "
               "while the stone sinks, because wood is less dense than water and stone is denser. "
               "Density is mass divided by volume."},
    {"id": "measurement.accuracy_precision",
     "sides": [["accuracy", "accurate"], ["precision", "precise"]],
     "answer": "Accuracy means how near a measurement lands to the real value; precision means how "
               "tightly repeated measurements cluster together. If a scale reads 2.0 kg three times "
               "for a 2.5 kg bag, it is precise but not accurate, while readings of 2.4, 2.6 and "
               "2.5 are accurate but less precise. Good measurements need both."},
    {"id": "measurement.meter_yard",
     "sides": [["meter", "meters", "metre", "metres"], ["yard", "yards", "yd"]],
     "not": ["garden", "backyard", "sale", "parking", "gas"],
     "answer": "A meter is the metric unit of length and a yard is the imperial one, and the meter "
               "is a little longer: 1 meter is about 1.09 yards (39.4 inches), while a yard is "
               "exactly 36 inches, or 0.9144 meters. So a 100 m sprint is about 109 yards, a bit "
               "more than the 100 yards between the goal lines on an American football field."},
    {"id": "measurement.kilometer_mile",
     "sides": [["kilometer", "kilometers", "kilometre", "kilometres", "km", "kms"],
               ["mile", "miles"]],
     "answer": "A mile is longer: 1 mile is about 1.61 kilometers, and 1 kilometer is about 0.62 "
               "miles. To convert roughly, multiply kilometers by 0.6 to get miles, so a 5K race "
               "is about 3.1 miles and a 10K about 6.2. Most countries use kilometers; the US and "
               "UK use miles on road signs."},
    {"id": "measurement.inch_centimeter",
     "sides": [["inch", "inches"], ["centimeter", "centimeters", "centimetre", "centimetres", "cm"]],
     "answer": "An inch is about two and a half times longer than a centimeter: 1 inch is exactly "
               "2.54 cm, and 1 cm is about 0.39 inches. A 30 cm ruler is roughly 12 inches, or one "
               "foot. Centimeters are metric and used in most of the world; inches are mostly used "
               "in the US."},
    {"id": "measurement.foot_meter",
     "sides": [["foot", "feet", "ft"], ["meter", "meters", "metre", "metres"]],
     "answer": "A meter is a little over three times longer than a foot: 1 meter is about 3.28 "
               "feet, and 1 foot is exactly 30.48 cm. So someone 6 feet tall is about 1.83 m, and "
               "a 10 m diving board is about 33 feet high. Feet are imperial, used mostly in the "
               "US and UK; meters are metric."},
    {"id": "measurement.pound_kilogram",
     "sides": [["pound", "pounds", "lb", "lbs"], ["kilogram", "kilograms", "kilo", "kilos", "kg", "kgs"]],
     "answer": "A kilogram is heavier: 1 kilogram is about 2.2 pounds, and 1 pound is about 0.45 "
               "kilograms. To convert roughly, halve the pounds and subtract a tenth of that, so "
               "150 lb is about 68 kg. Kilograms are metric and used almost everywhere; pounds are "
               "used mainly in the US and, for body weight, in the UK."},
    {"id": "measurement.celsius_fahrenheit",
     "sides": [["celsius", "centigrade"], ["fahrenheit"]],
     "answer": "They are two scales for temperature. Water freezes at 0°C or 32°F and boils at "
               "100°C or 212°F, so one Celsius degree is bigger than one Fahrenheit degree. To "
               "convert, multiply °C by 1.8 and add 32 (20°C is 68°F), or subtract 32 from °F "
               "and divide by 1.8. Most countries use Celsius; the US uses Fahrenheit."},
    {"id": "measurement.liter_gallon",
     "sides": [["liter", "liters", "litre", "litres"], ["gallon", "gallons", "quart", "quarts"]],
     "answer": "A gallon is much bigger: a US gallon is about 3.79 liters, and a UK (imperial) "
               "gallon about 4.55 liters. One liter is a little more than a US quart, about 1.06 "
               "quarts. Liters are metric; gallons are what the US uses for milk and gas."},
    {"id": "measurement.metric_imperial",
     "sides": [["metric", "metric system", "si"],
               ["imperial", "imperial system", "us customary", "customary", "standard system"]],
     "answer": "The metric system is built on tens: meters, grams and liters with prefixes like "
               "kilo- and centi-, so converting is just moving the decimal point. The imperial "
               "system uses older units like inches, feet, pounds and gallons, with odd ratios such "
               "as 12 inches to a foot and 16 ounces to a pound. Nearly every country uses metric; "
               "the US mainly uses imperial."},
    {"id": "measurement.ounce_fluid_ounce",
     "sides": [["ounce", "ounces", "oz"], ["fluid ounce", "fluid ounces", "fl oz"]],
     "answer": "An ounce measures weight and a fluid ounce measures volume. They only line up for "
               "water and similar liquids, where a fluid ounce weighs about an ounce. A cup of "
               "flour is 8 fluid ounces by volume but weighs only about 4.5 ounces, so a recipe "
               "in ounces means the scale, not the measuring jug."},
    {"id": "science.static_current_electricity",
     "sides": [["static electricity", "static", "static charge"], ["current electricity", "current", "electric current"]],
     "also": [["electricity", "electric", "charge", "charges", "current", "static electricity"]],
     "answer": "Static electricity is electric charge that builds up on a surface and stays put until "
               "it jumps away in a sudden spark, like the zap from a doorknob or a balloon sticking "
               "to your hair after rubbing. Current electricity is a steady flow of charge through a "
               "conductor in a complete circuit, which is what powers lights and appliances."},
    {"id": "science.voltage_current_resistance",
     "sides": [["voltage", "volts", "volt"], ["current", "amps", "amperage", "amp", "amperes"],
               ["resistance", "ohms", "ohm"], ["watts", "watt", "wattage", "power"]],
     "also": [["electricity", "electric", "electrical", "circuit", "circuits", "battery", "volts", "voltage",
               "amps", "watts", "wire", "wires", "charger"]],
     "answer": "Think of water in a pipe. Voltage (volts) is the pressure pushing the charge, current "
               "(amps) is how much charge flows per second, and resistance (ohms) is how hard the "
               "path is to get through. They're linked by Ohm's law, volts = amps × ohms, and power "
               "in watts is volts × amps, so a 120 V device drawing 10 A uses 1,200 W."},
    {"id": "science.contact_noncontact_forces",
     "sides": [["contact", "contact force", "contact forces"], ["non contact", "noncontact", "non contact force",
                                                                 "non contact forces", "field forces", "at a distance"]],
     "also": [["force", "forces"]],
     "answer": "Contact forces need objects to touch, like a push, a pull on a rope, friction, or air "
               "resistance on a falling leaf. Non-contact forces act across a distance without any "
               "touching: gravity pulling a dropped ball, magnetism pulling a paperclip, and the "
               "static force that makes a rubbed balloon attract bits of paper."},
    {"id": "science.static_kinetic_friction",
     "sides": [["static friction", "static"], ["kinetic friction", "kinetic", "sliding friction", "sliding"],
               ["rolling friction", "rolling"]],
     "also": [["friction"]],
     "answer": "Static friction holds a still object in place and has to be overcome to get it moving, "
               "which is why the first shove on a heavy box is the hardest. Kinetic (sliding) "
               "friction acts once it's moving and is usually a bit weaker. Rolling friction, as "
               "with wheels, is far weaker still, which is why carts beat dragging."},
    {"id": "magnets.magnetic_true_north",
     "sides": [["magnetic north", "magnetic north pole"], ["true north", "geographic north", "north pole",
                                                           "geographic north pole"]],
     "answer": "True north is the direction to the geographic North Pole, the top of Earth's spin "
               "axis, which maps are drawn to. Magnetic north is where a compass needle points: the "
               "spot where Earth's magnetic field lines dive into the ground, currently in the "
               "Arctic Ocean north of Canada and drifting toward Siberia. The angle between them is "
               "called declination."},
    {"id": "magnets.magnetic_nonmagnetic",
     "sides": [["magnetic", "magnetic materials", "magnetic metals"], ["non magnetic", "nonmagnetic",
                                                                        "non magnetic materials"]],
     "answer": "Magnetic materials are attracted to magnets: mainly iron, nickel, cobalt and alloys "
               "containing them, like steel. Non-magnetic materials aren't, including most other "
               "metals, such as aluminum, copper, gold and silver, plus wood, plastic, glass and "
               "paper. That's why a magnet sticks to a steel fridge but not an aluminum can."},
    {"id": "energy.conservation_efficiency",
     "sides": [["energy conservation", "conservation", "conserving energy", "saving energy"],
               ["energy efficiency", "efficiency", "efficient"]],
     "also": [["energy", "electricity", "power"]],
     "answer": "Energy conservation means using less energy by changing what you do: switching off "
               "lights, turning the heating down, line-drying clothes. Energy efficiency means "
               "getting the same result with less energy through better technology: LED bulbs, "
               "insulation, an efficient fridge. Both cut bills; efficiency keeps saving without "
               "effort once installed. (In physics, 'conservation of energy' means energy is never "
               "created or destroyed.)"},
    {"id": "color.primary_secondary",
     "sides": [["primary", "primary colors", "primary colours"], ["secondary", "secondary colors", "secondary colours"],
               ["tertiary", "tertiary colors", "tertiary colours"]],
     "also": [["color", "colors", "colour", "colours", "paint", "art", "color wheel"]],
     "answer": "Primary colors can't be made by mixing others: in paint they're red, yellow and blue. "
               "Secondary colors come from mixing two primaries: orange (red + yellow), green "
               "(yellow + blue) and purple (blue + red). Tertiary colors mix a primary with a "
               "neighboring secondary, like red-orange or blue-green. (For light, the primaries are "
               "red, green and blue.)"},
    {"id": "color.warm_cool",
     "sides": [["warm", "warm colors", "warm colours"], ["cool", "cool colors", "cool colours", "cold colors"]],
     "also": [["color", "colors", "colour", "colours", "paint", "palette", "art", "shades", "room", "decor"]],
     "not": ["undertone", "undertones", "skin", "complexion", "front", "fronts", "weather"],
     "answer": "Warm colors, reds, oranges and yellows, remind us of fire and sunshine; they feel "
               "energetic and cozy and seem to come toward you, so they make big rooms feel "
               "intimate. Cool colors, blues, greens and purples, remind us of water and plants; "
               "they feel calm and seem to recede, so they make small rooms feel larger."},
    {"id": "color.rgb_cmyk",
     "sides": [["rgb", "additive", "light colors"], ["cmyk", "subtractive", "paint colors", "ink colors"]],
     "answer": "RGB (red, green, blue) is additive color for screens: light is mixed, and all three at "
               "full strength make white. CMYK (cyan, magenta, yellow and black) is subtractive "
               "color for printing: inks absorb light, and mixing them heads toward black. Design "
               "in RGB for anything on a screen and CMYK for print."},
    {"id": "space.rover_lander_orbiter",
     "sides": [["rover", "rovers"], ["lander", "landers"], ["orbiter", "orbiters", "satellite", "probe", "probes"]],
     "also": [["mars", "moon", "space", "nasa", "mission", "missions", "planet", "rover", "lander", "orbiter"]],
     "answer": "An orbiter circles a planet or moon, photographing and mapping it from above for "
               "years, like the Mars Reconnaissance Orbiter. A lander touches down and stays in one "
               "spot to study the ground and weather, like InSight on Mars. A rover is a robot on "
               "wheels that drives around exploring, like NASA's Curiosity and Perseverance."},
    {"id": "space.astronaut_cosmonaut",
     "sides": [["astronaut", "astronauts"], ["cosmonaut", "cosmonauts"], ["taikonaut", "taikonauts"]],
     "answer": "They do the same job; the name depends on who sends them. Astronaut is used by NASA, "
               "Europe, Canada and Japan, cosmonaut by Russia (and the Soviet Union before it), and "
               "taikonaut informally for China's space travelers. All three come from words for "
               "'sailor': star sailor, universe sailor and space sailor."},
]
