"""Home upkeep, safety and decluttering terms: heating and cooling parts, water heater parts,
door and window security, sensors, and named decluttering rules. Cleaning and household objects
are in home_life.py; what a gadget like a smart lock does is the devices module."""

TERMS = [
    {"term": "furnace", "aka": ["gas furnace", "oil furnace", "electric furnace"],
     "def": "A furnace heats a home by burning natural gas, propane or oil, or with electric elements, to warm air "
            "that a blower pushes through ducts to the vents in each room. Most last 15 to 20 years with a yearly "
            "service and a filter change every 1 to 3 months.",
     "use": "A furnace heats the whole house through ducts and vents, controlled by the thermostat; the same blower "
            "and ducts often carry cool air from a central air conditioner in summer."},
    {"term": "boiler", "aka": ["combi boiler", "gas boiler", "home boiler"],
     "def": "A boiler heats water, usually with gas or oil, and pumps the hot water or steam through pipes to "
            "radiators, baseboard heaters or underfloor loops to warm a home; a combi boiler also heats tap water "
            "on demand. A yearly service keeps it safe and efficient."},
    {"term": "air handler", "aka": ["air handling unit", "air handlers"],
     "def": "An air handler is the indoor part of a central heating and cooling system: a cabinet with a blower, "
            "filter and coil that moves air through the ducts. It pairs with a heat pump or outdoor AC unit and "
            "usually sits in a closet, attic or basement."},
    {"term": "condenser", "aka": ["ac condenser", "condenser unit", "condensing unit"],
     "sense": ["ac", "air conditioner", "air conditioning", "hvac", "heat pump", "outdoor unit", "outside unit",
               "cooling", "home", "house"],
     "def": "In an air conditioner or heat pump, the condenser is the outdoor unit with the big fan and metal fins, "
            "where the heat pulled out of your home is released. Keep about 60 cm (2 feet) of clear space around it "
            "and rinse the fins each spring so it runs efficiently."},
    {"term": "heat exchanger",
     "def": "A heat exchanger passes heat from one fluid to another without letting them mix. In a furnace it's the "
            "metal chamber that warms the house air with the burner's heat while keeping exhaust gases separate, "
            "and a crack in it can leak carbon monoxide, so technicians check it at each service."},
    {"term": "pilot light", "aka": ["pilot flame"],
     "def": "A pilot light is a small, constant gas flame in older furnaces, water heaters, boilers and gas "
            "fireplaces that lights the main burner when heat is needed. It should burn steady and blue; a yellow, "
            "flickering flame or one that keeps going out needs a technician."},
    {"term": "thermocouple",
     "def": "A thermocouple is a temperature sensor made of two different metals joined at one end, which produce a "
            "tiny voltage that changes with heat. In gas furnaces and water heaters, one sits in the pilot flame "
            "and keeps the gas valve open only while the flame is lit."},
    {"term": "anode rod", "aka": ["sacrificial anode", "sacrificial anode rod"],
     "def": "An anode rod is a metal rod, usually magnesium or aluminum, inside a tank water heater that corrodes on "
            "purpose so the steel tank doesn't rust. It typically wears out in 3 to 5 years, and replacing it can "
            "add years to the heater's life."},
    {"term": "pressure relief valve", "aka": ["temperature and pressure relief valve", "t p valve", "tpr valve",
                                              "relief valve", "t and p valve"],
     "def": "A temperature and pressure relief valve is the safety valve on a water heater or boiler that opens to "
            "let water out if the tank gets too hot or the pressure too high, so it can't burst. Test it about once "
            "a year by lifting the lever briefly, and replace it if it drips or won't reseal."},
    {"term": "weatherstripping", "aka": ["weather stripping", "weatherstrip", "weather strip", "weather strips"],
     "def": "Weatherstripping is a strip of foam, rubber, felt or vinyl fitted around doors and opening windows to "
            "seal the gaps when they close, keeping out drafts, rain and bugs. It costs a few dollars per door and "
            "noticeably cuts heating and cooling losses."},
    {"term": "water hammer",
     "def": "Water hammer is the bang or thud in pipes when a tap or appliance valve shuts suddenly and the moving "
            "water slams to a stop. Water hammer arrestors, clipping loose pipes and keeping water pressure under "
            "about 80 psi (5.5 bar) usually cure it."},
    {"term": "surge protector", "aka": ["surge suppressor", "surge protection strip", "surge strip"],
     "def": "A surge protector is a power strip that diverts sudden voltage spikes, from lightning or the grid, away "
            "from plugged-in electronics. Look for a rating of at least 1,000 joules for computers and TVs, and "
            "replace it after a big surge or every few years, since its protection wears out."},
    {"term": "deadbolt", "aka": ["dead bolt", "deadbolt lock", "deadbolts"], "no_plural": True,
     "def": "A deadbolt is a door lock with a solid metal bolt that slides deep into the frame and only moves with a "
            "key or thumb turn, not by pushing on it, so it's far harder to force than a spring latch. Look for an "
            "ANSI Grade 1 or 2 rating and a full 1-inch (2.5 cm) throw."},
    {"term": "strike plate", "aka": ["door strike", "strike plates"], "no_plural": True,
     "def": "A strike plate is the metal plate screwed to the door frame where the latch or deadbolt goes in. "
            "Swapping its short screws for 3-inch (7.5 cm) ones that reach the wall stud is one of the cheapest ways "
            "to make a door much harder to kick in."},
    {"term": "merv rating", "aka": ["merv", "merv ratings", "merv filter", "minimum efficiency reporting value"],
     "no_plural": True,
     "def": "MERV (Minimum Efficiency Reporting Value) rates how well an HVAC air filter traps particles on a scale "
            "of 1 to 16. MERV 8 to 11 catches dust, pollen and pet dander for most homes, and MERV 13 also traps "
            "smoke and many bacteria, if your system can push air through it."},
    {"term": "creosote", "aka": ["chimney creosote"],
     "def": "Creosote is the black, tar-like residue that builds up inside a chimney or wood stove flue as wood smoke "
            "cools. It's highly flammable and the main cause of chimney fires, which is why chimneys should be "
            "inspected once a year and swept when buildup reaches about 3 mm (1/8 inch)."},
    {"term": "motion sensor", "aka": ["motion detector", "pir sensor", "passive infrared sensor", "occupancy sensor",
                                      "motion detectors", "motion sensors"], "no_plural": True,
     "def": "A motion sensor detects movement, usually by sensing the body heat of someone walking past (passive "
            "infrared, or PIR). At home it switches on lights, triggers an alarm or starts a camera recording, and "
            "pet-immune models ignore animals under about 18 kg (40 lb)."},
    {"term": "glass break sensor", "aka": ["glass break detector", "glassbreak sensor", "glass break sensors",
                                           "glass break detectors"], "no_plural": True,
     "def": "A glass-break sensor listens for the particular sound of breaking glass and sets off your alarm, so one "
            "sensor on a wall or ceiling can cover several windows in a room, up to about 6 meters (20 feet) "
            "away."},
    {"term": "one in one out rule", "aka": ["one in one out", "one in one out method", "one in one out policy"],
     "no_plural": True,
     "def": "The one in, one out rule is a decluttering habit: every time something new comes into your home, like a "
            "shirt, a mug or a toy, one similar thing leaves, donated, sold or tossed. It keeps belongings from "
            "piling back up after a big clear-out."},
    {"term": "20 20 rule", "aka": ["twenty twenty rule", "20 20 decluttering rule"], "no_plural": True,
     "sense": ["declutter", "decluttering", "clutter", "organizing", "organising", "organize", "get rid",
               "minimalism", "minimalist", "stuff", "things", "keep", "just in case"],
     "def": "The 20/20 rule says you can let go of a 'just in case' item if you could replace it for less than $20 "
            "in under 20 minutes from home. It's a decluttering rule of thumb from The Minimalists that makes it "
            "easier to part with spare cables, extra kitchen tools and duplicates."},
    {"term": "four box method", "aka": ["4 box method", "four box technique", "four box decluttering method",
                                        "four box system"], "no_plural": True,
     "def": "The four-box method is a decluttering technique: label four boxes or bags keep, donate or sell, trash, "
            "and relocate, and sort every item in one space into them before moving on. Nothing goes back on the "
            "shelf until it's been sorted, so each area gets fully cleared."},
    {"term": "minimalism game", "aka": ["30 day minimalism game", "minimalism challenge"], "no_plural": True,
     "def": "The Minimalism Game is a 30-day decluttering challenge from The Minimalists: on day 1 you let go of one "
            "thing, on day 2 two things, and so on, about 465 items by day 30. It's most fun with a friend, where "
            "whoever keeps going longer wins."},
]
