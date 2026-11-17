"""Heating and cooling upkeep: how often to service a furnace, boiler, AC or heat pump, whether
duct cleaning is worth it, which MERV filter to buy, cleaning the outdoor unit, an AC leaking
water inside or icing up, how long systems last and when to replace them, warning signs, closing
vents in unused rooms, heat pump care and smells when the heat comes on. Filter schedules,
thermostat settings, an AC that won't cool, drafts and space heaters are in climate.py (#141).
"AC" normalizes to "ac" and "A/C" to "a c", so both are listed."""

HVAC = ["furnace", "furnaces", "boiler", "boilers", "hvac", "air conditioner*", "air conditioning", "ac", "a c",
        "ac unit*", "ac system*", "heat pump*", "central air", "heating system*", "cooling system*", "mini split*",
        "air handler*"]
AC = ["ac", "a c", "ac unit*", "air conditioner*", "air conditioning", "central air", "window unit*", "mini split*",
      "heat pump*", "air handler*"]
NOT_CAR = ["car", "car's", "cars", "vehicle*", "truck*", "rv", "camper*"]

ENTRIES = [
    {"id": "home.hvac.service_schedule",
     "any": ["serviced", "service", "servicing", "tune up", "tune ups", "tuneup*", "maintenance check*",
             "inspection", "inspected", "check up", "checkup"],
     "also": [HVAC, ["how often", "when", "every year", "once a year", "yearly", "annual*", "need", "should i",
                     "worth it", "how frequently", "what does", "included", "include", "do i need"]],
     "not": NOT_CAR,
     "answers": ["Once a year for each system: the furnace or boiler in early fall before the heating season, and the "
                 "air conditioner in spring; a heat pump, which works all year, does best with a visit in spring and "
                 "fall. A tune-up usually costs about $80 to $150 and covers cleaning burners and coils, checking "
                 "refrigerant, wiring and safety controls, and testing for carbon monoxide. Between visits, change "
                 "the filter every 1 to 3 months."]},

    {"id": "home.hvac.duct_cleaning",
     "any": ["duct cleaning", "clean the ducts", "clean my ducts", "clean our ducts", "clean ducts", "air duct*",
             "ductwork", "ducts cleaned", "ducts", "duct"],
     "also": [["clean*", "worth", "need", "should i", "how often", "dirty", "dust*"]],
     "not": ["dryer", "duct tape"],
     "answers": ["Usually not as routine upkeep: the EPA says there's little evidence it improves health, and it's "
                 "mainly worth the $300 to $500 when there's visible mold inside the ducts, signs of rodents or "
                 "insects, dust puffing out of the vents, or after a renovation. Changing the filter on schedule and "
                 "vacuuming the vent covers does more for your air. If you hire someone, skip cheap 'blow and go' "
                 "specials and chemical sprays."]},

    {"id": "home.hvac.filter_rating",
     "any": ["merv", "merv rating*", "filter rating*", "which filter*", "what filter*", "best filter*",
             "type of filter*", "kind of filter*", "filter type*", "hepa"],
     "also": [["air filter*", "furnace filter*", "hvac filter*", "ac filter*", "furnace", "hvac", "air conditioner*",
               "ac", "a c", "heating system", "central air", "return vent*", "air handler", "merv"]],
     "not": ["vacuum*", "purifier*", "water filter*", "fish", "aquarium", "car", "car's", "cabin filter*", "camera",
             "instagram", "coffee"],
     "weight": 0.1,
     "answers": ["MERV 8 to 11 suits most homes: it traps dust, pollen, pet dander and mold spores without choking "
                 "airflow. Go up to MERV 13 if someone has allergies or asthma or there's wildfire smoke, but check "
                 "your system can take it, since denser filters make older furnaces work harder. True HEPA filters "
                 "are too restrictive for most home systems, so use a portable HEPA purifier for that instead."]},

    {"id": "home.hvac.outdoor_unit",
     "any": ["outside unit", "outdoor unit", "condenser", "condensers", "condensing unit", "compressor unit",
             "unit outside", "outdoor ac", "fins", "coils", "outdoor part"],
     "also": [["clean*", "wash*", "hose", "dirty", "leaves", "debris", "maintain*", "maintenance", "care", "clear"],
              AC + ["outside unit", "outdoor unit", "condenser", "condensing unit"]],
     "not": ["fridge", "refrigerator*", "freezer*", "car", "car's", "dehumidifier"],
     "answers": ["Switch off the power at the outdoor disconnect box and at the thermostat first. Clear leaves and "
                 "debris from around and inside the top, trim plants back to leave about 60 cm (2 feet) of space, "
                 "then rinse the fins gently with a garden hose from the inside out, never with a pressure washer. "
                 "Straighten bent fins with a cheap fin comb, and do this each spring and after big storms."]},

    {"id": "home.hvac.ac_leaking",
     "any": ["leak*", "dripping", "drips", "water coming out", "puddle*", "water on the floor", "water around",
             "water under", "drain line*", "condensate*", "drip pan*"],
     "also": [AC + ["furnace", "hvac", "indoor unit"]],
     "not": NOT_CAR + ["refrigerant leak*", "freon", "gas", "roof", "fridge", "refrigerator", "water heater*",
                       "boiler"],
     "answers": ["Water inside usually means a clogged condensate drain line or a full drip pan, so turn the system off "
                 "and check the pan under the indoor unit. Clear the line by sucking it out with a wet/dry vac at the "
                 "outside end, then pour about a cup of white vinegar into the access port near the unit to stop "
                 "algae. A dirty filter can also freeze the coil, which drips as it thaws, so replace it; if it keeps "
                 "leaking, call a technician."]},

    {"id": "home.hvac.lifespan",
     "any": ["lifespan", "life span", "life expectancy", "last", "lasts", "usually last", "typically last",
             "how many years", "years old", "too old", "replace it", "replace my", "replacing my", "need replacing",
             "time to replace", "when to replace", "when should i replace", "worth repairing", "repair or replace"],
     "also": [HVAC],
     "not": NOT_CAR + ["filter*", "battery", "batteries", "last night", "last week", "last year", "last month",
                       "last winter", "last summer", "the last time", "at last"],
     "answers": ["Typical lifespans are 15 to 20 years for a gas furnace, 20 to 30 for a boiler, 12 to 15 for central "
                 "air conditioning and 10 to 15 for a heat pump, a bit less in hot, humid or coastal places. Yearly "
                 "servicing and regular filter changes stretch those numbers. Once a system is near that age and "
                 "needs a big repair, replacing it with a more efficient model usually makes more sense than fixing "
                 "it."]},

    {"id": "home.hvac.warning_signs",
     "any": ["signs", "warning sign*", "need repair*", "needs repair*", "needs to be repaired", "need to be repaired",
             "needs fixing", "going bad", "going out", "dying", "failing", "about to fail", "on its way out",
             "something wrong", "need a new", "need to replace"],
     "also": [HVAC + ["heater"]],
     "not": NOT_CAR + ["filter*", "water heater*", "space heater*"],
     "answers": ["A system that needs repair usually tells you: strange noises (banging, squealing, grinding), short "
                 "cycling on and off every few minutes, weak airflow or rooms that won't reach temperature, a burning "
                 "or musty smell, water or ice around the unit, and bills that climb for no reason. A furnace flame "
                 "that burns yellow instead of blue also needs a technician, and if a carbon monoxide alarm sounds, "
                 "get everyone outside first."]},

    {"id": "home.hvac.close_vents",
     "any": ["close the vents", "close vents", "closing vents", "closing the vents", "shut the vents", "shut vents",
             "block vents", "block the vents", "blocking vents", "close off vents", "close registers",
             "closing registers", "close the registers", "vents closed", "vent closed", "close a vent",
             "close the vent", "close some vents", "shut off vents"],
     "answers": ["Usually not: central systems are sized for the whole house, so closing more than a vent or two "
                 "raises pressure in the ducts, which can cause leaks, frozen AC coils and a harder-working blower, "
                 "often saving little or nothing. Keep the door closed and the vent partly open instead, and if you "
                 "want to heat or cool rooms separately, a zoning system or a ductless mini-split is the way to do "
                 "it."]},

    {"id": "home.hvac.heat_pump_care",
     "any": ["heat pump", "heat pumps"],
     "also": [["maintain*", "maintenance", "care", "upkeep", "look after", "clean*", "service*", "filter*", "winter",
               "snow", "ice", "iced", "frozen", "freez*", "defrost*", "efficien*"]],
     "not": ["vs", "versus", "or a furnace", "or furnace", "cost", "price", "how does", "how do they", "what is",
             "what are", "rebate*", "worth it", "dryer", "water heater", "pool"],
     "answers": ["Clean or change the indoor filter every 1 to 3 months, keep the outdoor unit clear of leaves, snow "
                 "and plants with about 60 cm (2 feet) of space around it, and hose dirt off the coils each spring. "
                 "Some frost in winter is normal and melts in defrost cycles, but a unit encased in ice needs a "
                 "technician. Book a service once a year, and keep the thermostat steady, since big setbacks can "
                 "switch on the costly backup heat."]},

    {"id": "home.hvac.ac_frozen",
     "any": ["frozen", "freezing up", "froze", "freezes up", "freezes", "ice on", "iced up", "icing up", "frost on",
             "covered in ice", "ice build up", "ice buildup"],
     "also": [["ac", "a c", "ac unit*", "air conditioner*", "air conditioning", "central air", "coil*", "evaporator",
               "line set", "refrigerant line*", "copper line*", "window unit*", "mini split*"]],
     "not": ["pipes", "pipe", "freezer", "fridge", "refrigerator", "car", "car's", "heat pump*", "windshield", "lake",
             "pond"],
     "answers": ["Turn the cooling off but run the fan on its own for a few hours so the ice melts, with towels down "
                 "for the drips. The usual cause is poor airflow over the coil, from a clogged filter or closed or "
                 "blocked vents, so replace the filter and open every register before you switch cooling back on. "
                 "If it ices up again, the refrigerant is probably low from a leak, which needs a technician."]},

    {"id": "home.hvac.heating_smell",
     "any": ["smell*", "smelly", "odor*", "odour*", "stink*", "burning smell", "burning dust", "burnt smell"],
     "also": [["heat", "heater", "heating", "furnace", "boiler", "baseboard heater*", "vents", "ac", "a c",
               "air conditioner*", "heat pump", "hvac", "turn on the heat", "turned on the heat"]],
     "not": ["gas", "rotten egg*", "sulfur", "sulphur", "car", "car's", "hair", "food", "cooking", "oven", "stove", "microwave",
             "dryer", "dishwasher", "space heater*", "water heater*", "sweat*", "armpit*", "feet", "shoes", "pet*",
             "dog*", "cat*", "smoke smell", "cigarette*", "mold", "mould", "musty", "fridge", "trash", "garbage",
             "summer", "hot weather", "heat wave", "heatwave", "humid*", "heat up", "heating up", "reheat*", "fish",
             "garlic", "onion*"],
     "answers": ["A dusty, burning smell for the first hour or so after the heat comes on for the season is normal: "
                 "it's dust burning off the heat exchanger or elements. If it lasts longer, smells like melting "
                 "plastic or hot metal, or comes with smoke, switch the system off and call a technician. A musty "
                 "smell from the vents points to mold or a clogged drain pan, and a rotten-egg smell means gas: get "
                 "out and call the gas company."]},
]
