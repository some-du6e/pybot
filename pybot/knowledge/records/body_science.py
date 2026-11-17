"""Records of the human body, chemistry and physics, space, numbers and the calendar.

Format: pybot/knowledge/records/__init__.py. Left to other files: the largest organ, the biggest,
smallest, hottest, coldest, farthest and closest planets, the closest star and the most moons
(school knowledge), the smallest prime and the biggest number (maths), the hottest temperature
and the hottest day ever (weather), the longest and shortest days (modules/daylight.py)."""

NOUNS = {
    "bone": ("bones",),
    "muscle": ("muscles",),
    "internal organ": ("internal organs", "organ inside the body", "organ inside your body",
                       "organ inside the human body", "inner organ", "inner organs", "solid organ"),
    "cell": ("cells", "human cell", "human cells"),
    "artery": ("arteries", "blood vessel", "blood vessels"),
    "vein": ("veins",),
    "nerve": ("nerves",),
    "joint": ("joints",),
    "body part": ("body parts", "part of the body", "part of your body", "part of the human body",
                  "thing in the body", "thing in your body", "thing in the human body",
                  "substance in the body", "substance in your body", "substance in the human body",
                  "tissue", "tissues", "tissue in the body"),
    "substance": ("substances", "material", "materials", "mineral", "minerals", "natural substance",
                  "natural material", "naturally occurring substance", "naturally occurring mineral",
                  "natural mineral", "gem", "gemstone"),
    "blood type": ("blood types", "blood group", "blood groups"),
    "element": ("elements", "chemical element", "chemical elements"),
    "metal": ("metals",),
    "gas": ("gases", "gasses"),
    "thing": ("things", "object", "objects", "anything"),
    "temperature": ("temperatures", "temperature possible", "possible temperature"),
    "planet": ("planets",),
    "star": ("stars",),
    "moon": ("moons", "natural satellite"),
    "galaxy": ("galaxies",),
    "asteroid": ("asteroids",),
    "prime number": ("prime numbers", "prime", "primes"),
    "night": ("nights", "night of the year", "night in the year"),
    "month": ("months", "month of the year", "month in the year", "months of the year"),
    "shape": ("shapes", "geometric shape"),
    "force": ("forces", "fundamental force", "fundamental forces", "force in nature", "force of nature",
              "forces of nature", "force in the universe", "basic force"),
    "flame": ("flames", "fire", "fires", "color of fire", "colour of fire", "color flame", "colour flame",
              "flame color", "flame colour", "color of flame", "colour of flame", "part of a flame",
              "part of the flame", "part of a fire", "part of the fire"),
}

_FEMUR = ("The femur, or thigh bone, is the longest and strongest bone in the human body, about a quarter "
          "of your height, around 48 cm (19 inches) in an adult man. It's strong enough to support about "
          "30 times your body weight.")
_ENAMEL = ("Tooth enamel is the hardest substance in the human body, harder than bone, because it's about "
           "96% minerals. It can't grow back once it wears away, so brushing and cutting down on sugary "
           "drinks protect it.")
_HYDROGEN = ("Hydrogen is the most common element in the universe, making up about three-quarters of all "
             "ordinary matter, with helium second; together they fuel the stars. In Earth's crust the most "
             "common element is oxygen, and in the air it's nitrogen.")
_NITROGEN = ("Nitrogen is the most common gas in the air, about 78%, followed by oxygen at about 21% and "
             "argon at about 1%; carbon dioxide makes up only about 0.04%.")
_OSMIUM = ("Osmium is the densest element, and so the heaviest metal for its size: about 22.6 grams per "
           "cubic centimeter, twice as dense as lead. A brick-sized block would weigh about 50 kg (110 "
           "pounds).")

RECORDS = [
    # ---- the human body ----
    {"id": "body.bone_longest", "dims": ("long", "big", "strong", "heavy"), "noun": "bone",
     "where": ("", "body"), "holder": ("femur", "thigh bone", "thighbone"), "text": _FEMUR},
    {"id": "body.bone_smallest", "dims": ("small", "light"), "noun": "bone", "where": ("", "body"),
     "holder": ("stapes", "stirrup"),
     "text": "The stapes, or stirrup, in the middle ear is the smallest bone in the human body, about 3 mm "
             "long, the size of a grain of rice. It passes sound vibrations from the eardrum to the inner "
             "ear."},
    {"id": "body.muscle_biggest", "dims": ("big", "heavy"), "noun": "muscle", "where": ("", "body"),
     "holder": ("gluteus maximus", "glutes"),
     "text": "The gluteus maximus, in your buttocks, is the largest muscle in the human body; it keeps you "
             "upright and powers climbing, running and standing up. For its size, the jaw's masseter is "
             "often called the strongest."},
    {"id": "body.muscle_strongest", "dims": ("strong",), "noun": "muscle", "where": ("", "body"),
     "holder": ("masseter", "jaw"),
     "text": "By the force it can apply, the masseter, your main chewing muscle, is usually called the "
             "strongest muscle, letting your back teeth bite with about 90 kg (200 pounds) of force. The "
             "gluteus maximus is the biggest, and the heart is the hardest-working."},
    {"id": "body.muscle_smallest", "dims": ("small",), "noun": "muscle", "where": ("", "body"),
     "holder": ("stapedius",),
     "text": "The stapedius, in the middle ear, is the smallest muscle in the human body, about 1 mm long. "
             "It steadies the tiny stapes bone and helps protect your ear from loud noises."},
    {"id": "body.muscle_longest", "dims": ("long",), "noun": "muscle", "where": ("", "body"),
     "holder": ("sartorius",),
     "text": "The sartorius is the longest muscle in the human body, a thin strap that runs from the outside "
             "of your hip down across the thigh to the inside of the knee, helping you cross your legs."},
    {"id": "body.internal_organ_biggest", "dims": ("big", "heavy"), "noun": "internal organ",
     "where": ("", "body"), "holder": ("liver",),
     "text": "The liver is the largest internal organ, weighing about 1.5 kg (3.3 pounds) in an adult, and "
             "it does hundreds of jobs, from cleaning the blood to storing energy. The skin is the largest "
             "organ overall."},
    {"id": "body.cell_biggest", "dims": ("big",), "noun": "cell", "where": ("", "body"),
     "holder": ("egg cell", "ovum"),
     "text": "The egg cell, or ovum, is the largest cell in the human body, about 0.1 mm across, just big "
             "enough to see without a microscope. The longest cells are nerve cells, some about 1 meter "
             "(3 feet) long, from your spine to your toes."},
    {"id": "body.artery_biggest", "dims": ("big", "long"), "noun": "artery", "where": ("", "body"),
     "holder": ("aorta",),
     "text": "The aorta is the largest artery in the body, about 2.5 cm (1 inch) wide, carrying oxygen-rich "
             "blood from the heart's left side up over the heart and down to the rest of the body."},
    {"id": "body.vein_biggest", "dims": ("big", "long"), "noun": "vein", "where": ("", "body"),
     "holder": ("vena cava",),
     "text": "The inferior vena cava is the largest vein in the body, carrying blood from the legs and belly "
             "back up to the heart; the superior vena cava does the same for the head and arms."},
    {"id": "body.nerve_longest", "dims": ("long", "big"), "noun": "nerve", "where": ("", "body"),
     "holder": ("sciatic",),
     "text": "The sciatic nerve is the longest and thickest nerve in the body, running from your lower back "
             "down the back of each leg to your foot, and at its widest it's about as thick as your thumb."},
    {"id": "body.joint_biggest", "dims": ("big",), "noun": "joint", "where": ("", "body"),
     "holder": ("knee",),
     "text": "The knee is the largest joint in the human body, where the thigh bone meets the shinbone, "
             "cushioned by cartilage and held together by strong ligaments like the ACL."},
    {"id": "body.hardest", "dims": ("hard", "strong"), "noun": "body part", "where": ("", "body"),
     "holder": ("enamel", "tooth enamel"), "text": _ENAMEL},
    {"id": "body.hardest_substance", "dims": ("hard",), "noun": "substance", "where": ("body",),
     "holder": ("enamel", "tooth enamel"), "text": _ENAMEL},
    {"id": "body.blood_type_common", "dims": ("common", "popular"), "noun": "blood type",
     "holder": ("o positive", "o+"),
     "text": "O positive is the most common blood type, found in about 38% of people in the US and even "
             "more in much of Latin America and Asia. A positive is second."},
    {"id": "body.blood_type_rare", "dims": ("rare",), "noun": "blood type",
     "holder": ("ab negative", "rh null"),
     "text": "AB negative is the rarest of the eight main blood types, found in less than 1% of people. "
             "Rarer still is Rh-null, sometimes called golden blood, which only about 50 people in the "
             "world are known to have."},

    # ---- chemistry and physics ----
    {"id": "sci.hardest_substance", "dims": ("hard",), "noun": "substance", "holder": ("diamond",),
     "text": "Diamond is the hardest natural substance, scoring 10 on the Mohs scale: it's pure carbon with "
             "every atom locked tightly to four others, so only another diamond can scratch it."},
    {"id": "sci.element_common", "dims": ("common",), "noun": ("element", "gas"), "where": ("", "space"),
     "holder": ("hydrogen",), "text": _HYDROGEN},
    {"id": "sci.element_common_earth", "dims": ("common",), "noun": "element", "where": ("earth", "crust"),
     "holder": ("oxygen",),
     "text": "Oxygen is the most common element in Earth's crust, about 46% by weight, mostly locked in "
             "rocks as silicates, with silicon second at about 28%. For the planet as a whole, iron is the "
             "most common, because the core is mostly iron."},
    {"id": "sci.element_common_air", "dims": ("common",), "noun": ("element", "gas"), "where": ("air",),
     "holder": ("nitrogen",), "text": _NITROGEN},
    {"id": "sci.gas_common", "dims": ("common",), "noun": "gas", "where": ("", "earth", "air"),
     "holder": ("nitrogen",), "text": _NITROGEN},
    {"id": "sci.element_common_body", "dims": ("common",), "noun": "element", "where": ("body",),
     "holder": ("oxygen",),
     "text": "Oxygen is the most common element in the human body, about 65% of your weight, mostly as part "
             "of water. Carbon is next at about 18%, then hydrogen and nitrogen."},
    {"id": "sci.element_lightest", "dims": ("light",), "noun": ("element", "gas"), "holder": ("hydrogen",),
     "text": "Hydrogen is the lightest element, with just one proton and one electron, and the lightest gas; "
             "it's also the most common element in the universe. Helium, the second lightest, is what "
             "makes party balloons float."},
    {"id": "sci.element_heaviest", "dims": ("heavy",), "noun": "element", "holder": ("oganesson", "uranium"),
     "text": "The heaviest element ever made is oganesson, number 118 on the periodic table, which lasts "
             "less than a thousandth of a second. The heaviest found in nature in any amount is uranium, "
             "number 92."},
    {"id": "sci.densest", "dims": ("dense", "heavy"), "noun": "metal", "holder": ("osmium",), "text": _OSMIUM},
    {"id": "sci.densest_element", "dims": ("dense",), "noun": ("element", "substance"), "holder": ("osmium",),
     "text": _OSMIUM},
    {"id": "sci.metal_lightest", "dims": ("light",), "noun": "metal", "holder": ("lithium",),
     "text": "Lithium is the lightest metal, so light it would float on water, which is one reason it's "
             "used in the rechargeable batteries of phones and electric cars."},
    {"id": "sci.metal_common", "dims": ("common",), "noun": "metal", "holder": ("aluminum", "aluminium"),
     "text": "Aluminum is the most common metal in Earth's crust, about 8% of it by weight, though it's "
             "always found locked in minerals like bauxite. Iron is second."},
    {"id": "sci.metal_strongest", "dims": ("strong", "hard"), "noun": "metal", "holder": ("tungsten",),
     "text": "Tungsten is usually called the strongest metal, with the highest tensile strength and the "
             "highest melting point (3,422 °C, 6,192 °F) of any pure metal, while chromium is the hardest "
             "pure metal."},
    {"id": "sci.fastest_thing", "dims": ("fast",), "noun": "thing", "where": ("", "earth", "space"),
     "holder": ("light",),
     "text": "Light is the fastest thing in the universe, traveling about 300,000 km (186,000 miles) per "
             "second in empty space, fast enough to circle Earth about seven and a half times in one second. "
             "Nothing with mass can reach that speed."},
    {"id": "sci.smallest_thing", "dims": ("small", "light"), "noun": "thing", "where": ("", "earth", "space"),
     "holder": ("quark", "quarks", "electron", "electrons"),
     "text": "The smallest things we know of are elementary particles like electrons and quarks, which seem "
             "to have no size at all. An atom, by comparison, is about a tenth of a nanometer across, so a "
             "million of them would fit across the width of a hair."},
    {"id": "sci.strongest_force", "dims": ("strong",), "noun": "force", "where": ("", "earth", "space"),
     "holder": ("strong nuclear force", "strong force"),
     "text": "The strong nuclear force is the strongest of nature's four fundamental forces, holding the "
             "protons and neutrons of every atom's nucleus together. It's about 100 times stronger than "
             "electromagnetism, but it only reaches across the width of a nucleus."},
    {"id": "sci.weakest_force", "dims": ("weak",), "noun": "force", "where": ("", "earth", "space"),
     "holder": ("gravity",),
     "text": "Gravity is by far the weakest of nature's four fundamental forces: a small fridge magnet can "
             "hold up a paper clip against the pull of the whole Earth. It still shapes the universe because "
             "it reaches across any distance and only ever pulls."},
    {"id": "sci.hottest_flame", "dims": ("hot",), "noun": "flame", "holder": ("blue",),
     "text": "Blue flames are the hottest: a gas stove's blue flame burns at about 1,900 °C (3,500 °F), "
             "while a candle's yellow-orange flame is around 1,000 °C (1,800 °F). In any flame, the hottest "
             "spot is near the tip of the inner blue cone."},
    {"id": "sci.coldest_temperature", "dims": ("cold", "low"), "noun": "temperature",
     "holder": ("absolute zero",),
     "text": "The coldest possible temperature is absolute zero, -273.15 °C (-459.67 °F), or 0 kelvin, where "
             "particles have the least energy they can have. Scientists have cooled atoms to within a "
             "billionth of a degree of it."},
    {"id": "math.shape_strongest", "dims": ("strong",), "noun": "shape", "holder": ("triangle",),
     "text": "The triangle is the strongest shape: push on a corner and the force spreads along its sides, "
             "so it can't fold out of shape the way a square can. That's why bridges, roofs and cranes are "
             "full of triangles."},
    {"id": "math.prime_biggest", "dims": ("big",), "noun": "prime number",
     "text": "There's no biggest prime number: Euclid proved more than 2,000 years ago that primes go on "
             "forever. The largest one found so far, in 2024, is 2 to the power 136,279,841, minus 1, a "
             "number with more than 41 million digits."},

    # ---- space ----
    {"id": "space.planet_fastest", "dims": ("fast",), "noun": "planet", "where": ("", "space"),
     "holder": ("mercury",),
     "text": "Mercury is the fastest planet, racing around the Sun at about 47 km (29 miles) per second and "
             "finishing an orbit in just 88 days, because it's the closest planet to the Sun."},
    {"id": "space.planet_heaviest", "dims": ("heavy",), "noun": "planet", "where": ("", "space"),
     "holder": ("jupiter",),
     "text": "Jupiter is the heaviest planet, about 318 times Earth's mass and more than twice as massive as "
             "all the other planets put together. It's also the biggest, a gas giant of hydrogen and "
             "helium."},
    {"id": "space.planet_brightest", "dims": ("bright",), "noun": "planet", "where": ("", "space"),
     "holder": ("venus",),
     "text": "Venus is the brightest planet in our sky, and after the Moon the brightest thing at night, "
             "because its thick white clouds reflect most of the sunlight that hits them. It's often called "
             "the Morning Star or Evening Star."},
    {"id": "space.star_biggest", "dims": ("big", "heavy"), "noun": "star", "where": ("", "space"),
     "holder": ("stephenson 2 18", "uy scuti"),
     "text": "The largest known stars are red supergiants like Stephenson 2-18 and UY Scuti, roughly 1,000 "
             "to 2,000 times wider than the Sun. If Stephenson 2-18 sat where the Sun is, its surface would "
             "reach past the orbit of Jupiter."},
    {"id": "space.star_brightest", "dims": ("bright",), "noun": "star", "where": ("", "space"),
     "holder": ("sirius",),
     "text": "Sirius, the Dog Star in the constellation Canis Major, is the brightest star in the night sky. "
             "It's about 8.6 light-years away and about 25 times as bright as our Sun."},
    {"id": "space.moon_biggest", "dims": ("big", "heavy"), "noun": "moon", "where": ("", "space"),
     "holder": ("ganymede",),
     "text": "Ganymede, one of Jupiter's moons, is the largest moon in the solar system, about 5,270 km "
             "(3,270 miles) across, bigger than the planet Mercury. It's also the only moon known to have "
             "its own magnetic field."},
    {"id": "space.galaxy_closest", "dims": ("close",), "noun": "galaxy", "where": ("", "earth", "space"),
     "holder": ("andromeda",),
     "text": "The Andromeda Galaxy is the nearest large galaxy to our Milky Way, about 2.5 million "
             "light-years away, and you can see it with the naked eye on a dark night. Small dwarf galaxies "
             "like the Large Magellanic Cloud are closer."},
    {"id": "space.asteroid_biggest", "dims": ("big", "heavy"), "noun": "asteroid", "where": ("", "space"),
     "holder": ("ceres", "vesta"),
     "text": "Ceres, about 940 km (580 miles) across, is the largest object in the asteroid belt between "
             "Mars and Jupiter, and it's now counted as a dwarf planet. Vesta, about 525 km wide, is the "
             "largest true asteroid."},
    {"id": "space.thing_biggest", "dims": ("big",), "noun": "thing", "where": ("space",),
     "holder": ("sun",),
     "text": "In our solar system, the Sun is by far the biggest thing, holding about 99.8% of all its mass. "
             "Across the universe, the largest known structures are vast walls of galaxies billions of "
             "light-years long."},
    {"id": "space.coldest_place", "dims": ("cold",), "noun": "place", "where": ("space",),
     "holder": ("boomerang nebula",),
     "text": "The coldest known place in the universe is the Boomerang Nebula, a cloud of gas about 5,000 "
             "light-years away, at about -272 °C (-458 °F), just 1 degree above absolute zero."},

    # ---- the calendar ----
    {"id": "time.longest_night", "dims": ("long",), "noun": "night",
     "text": "The longest night of the year comes at the December solstice, around December 21 or 22 in the "
             "Northern Hemisphere, when London has about 16 hours of darkness. In the Southern Hemisphere, "
             "the longest night is around June 21."},
    {"id": "time.shortest_night", "dims": ("short",), "noun": "night",
     "text": "The shortest night of the year comes at the June solstice, around June 20 or 21 in the "
             "Northern Hemisphere, when London has only about 7.5 hours of darkness. In the Southern "
             "Hemisphere, the shortest night is around December 21."},
    {"id": "time.hottest_month", "dims": ("hot",), "noun": "month",
     "text": "July is usually the hottest month in most of the Northern Hemisphere, with August close "
             "behind, because land and sea keep warming for weeks after the longest day in June. South of "
             "the equator, January and February are the hottest."},
    {"id": "time.coldest_month", "dims": ("cold",), "noun": "month",
     "text": "January is usually the coldest month in most of the Northern Hemisphere, a few weeks after the "
             "shortest day in December, since land and sea keep losing heat. South of the equator, July "
             "is usually the coldest."},
    {"id": "time.shortest_month", "dims": ("short", "small"), "noun": "month", "holder": ("february",),
     "text": "February is the shortest month, with 28 days, or 29 in a leap year, a quirk that goes back to "
             "the ancient Roman calendar."},
]
