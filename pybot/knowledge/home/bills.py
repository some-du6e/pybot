"""Household bills: electricity, heating and water bills, standby power, household expenses, what
utilities usually cost, maintenance budgets and dishwasher-or-hand washing. US figures, with metric
where it matters."""

_BILL_NOT = ["phone bill*", "cell phone", "mobile", "internet bill*", "cable bill*", "credit card", "medical bill*",
             "hospital", "school", "renewable", "kinetic", "potential energy", "body", "tired", "fatigue", "drink*",
             "dollar bill*", "bird", "duck", "law", "congress", "senate"]

ENTRIES = [
    {"id": "home.bills.electricity",
     "any": ["electricity bill*", "electric bill*", "power bill*", "energy bill*", "hydro bill*", "electricity costs",
             "electricity cost", "energy costs", "energy usage", "electricity usage", "energy use", "electricity use",
             "use less electricity", "use less energy", "use less power", "save electricity", "save on electricity",
             "saving electricity", "save energy at home", "save energy in my", "save power", "reduce electricity",
             "reduce my electricity", "reduce energy use", "reduce our energy", "reduce my energy",
             "lower my energy", "lower our energy", "cut energy", "cut my energy", "cut our energy",
             "lower my electric", "lower the electric", "lower our electric", "high electric", "electric bill is high",
             "electricity bill is high", "power bill is high"],
     "not": _BILL_NOT + ["water bill*", "heating bill*", "gas bill*", "car", "ev", "electric car*", "phone battery",
                         "laptop", "space heater*", "unplug*", "standby", "solar"],
     "answers": ["Heating and cooling are the biggest part of most bills, so start with the thermostat: a couple of "
                 "degrees lower in winter and higher in summer, set back at night and while you're out. Switch to LED "
                 "bulbs, wash clothes in cold water and air-dry when you can, seal drafts around doors and windows, "
                 "and turn off power strips for the TV and computer at night. Many utilities offer a free energy "
                 "audit too."]},
    {"id": "home.bills.heating",
     "any": ["heating bill*", "heating cost*", "gas bill*", "heat bill*", "cost of heating", "keep warm for less",
             "keep the house warm", "keep my house warm", "keep my home warm", "keep the home warm",
             "keep our house warm", "keep our home warm", "keep the apartment warm", "keep my apartment warm",
             "keep my flat warm", "keeping the house warm", "keeping my house warm", "warm without",
             "cheaper to heat", "save on heating", "heat my home", "heat my house", "heat the house",
             "heating my home", "heating my house", "heat my apartment", "heating my apartment", "heat a house",
             "heat a home", "heat our home", "heat our house", "warmer for less", "keep warm at home",
             "stay warm at home", "stay warm inside", "house warm in winter", "house warmer"],
     "not": _BILL_NOT + ["car", "pool", "dog", "cat", "pet", "chicken*", "baby", "tent", "camping", "outdoor*", "food",
                         "plates", "jacket", "coat", "greenhouse", "water heater", "hot water", "aquarium",
                         "space heater*"],
     "answers": ["Set the thermostat to about 68 F (20 C) and turn it back 7 to 10 degrees F at night or when you're out, "
                 "which saves up to 10% a year. Seal drafts around windows and doors, add attic insulation, open "
                 "curtains on sunny days and close them at night, and have the furnace serviced and its filter "
                 "changed. Layers, a heated throw and warm bedding beat heating empty rooms."]},
    {"id": "home.bills.water",
     "any": ["water bill*", "water usage", "water use", "water meter", "water costs", "save water",
             "saving water", "use less water", "conserve water", "conserving water", "reduce water", "waste less water",
             "water consumption"],
     "also": [["high", "higher", "spike*", "jumped", "doubled", "expensive", "too much", "huge", "increase*",
               "went up", "gone up", "lower", "lowering", "reduce", "reducing", "cut", "save", "saving", "why",
               "what could", "cause", "causing", "home", "house", "apartment", "at home", "around the house",
               "household", "tips", "ways"]],
     "not": ["drink*", "hydrat*", "body", "pool", "car wash", "farm*", "crops", "school", "drought in", "california",
             "plants", "garden", "lawn"],
     "answers": ["A sudden jump usually means a leak, and a running toilet alone can waste hundreds of gallons a day. "
                 "Turn off every tap and check whether the water meter still moves over an hour, and put a few drops "
                 "of food coloring in the toilet tank: color in the bowl within 15 minutes means a leaky flapper. "
                 "Then fix drips, take shorter showers with a low-flow showerhead and run the dishwasher and washer "
                 "only when full."]},
    {"id": "home.bills.standby_power",
     "any": ["unplug", "unplugging", "unplugged", "phantom load", "phantom power", "phantom energy", "standby power",
             "vampire power", "vampire energy", "energy vampire*", "left plugged in", "leave plugged in",
             "leaving things plugged in", "leave things plugged in", "on standby", "standby mode",
             "plugged in when not in use", "chargers plugged in"],
     "also": [["save", "saving", "electricity", "energy", "power", "bill", "bills", "money", "worth", "cost", "use",
               "waste", "wasting", "really"]],
     "not": ["phone battery", "laptop battery", "battery health", "overcharg*", "router", "modem", "wifi", "wi fi",
             "fridge", "freezer", "fire", "safe", "safety", "storm", "lightning", "vacation", "unplug from",
             "screen time", "social media", "digital detox"],
     "answers": ["A little. Devices on standby, like TVs, game consoles, cable boxes, computers and coffee makers, make "
                 "up about 5 to 10% of a typical home's electricity use. Unplugging things one by one isn't worth the "
                 "hassle, but putting the TV and computer setup on a power strip or smart plug you switch off at night "
                 "cuts most of that waste. A charger with nothing attached uses almost nothing."]},
    {"id": "home.bills.household_costs",
     "any": ["household expenses", "household costs", "household bills", "monthly bills", "monthly expenses",
             "save money at home", "save money around the house", "cut costs at home", "cut down on bills",
             "cut our bills", "cut my bills", "lower my bills", "lower our bills", "reduce my bills", "reduce our bills",
             "reduce bills", "lower bills", "save on bills", "save on my bills", "save on our bills",
             "household budget", "home expenses", "utility costs", "spend less at home", "cheaper bills",
             "cost of running a home", "cost of running a house", "bills are too high", "bills are so high",
             "cut back on bills", "cut back on expenses", "cut household"],
     "not": ["phone bill*", "medical bill*", "credit card*", "debt", "salary", "job", "wedding", "vacation", "car",
             "college", "tuition"],
     "answers": ["List every bill and subscription for one month; most people find something to cut. Call your internet, "
                 "phone and insurance providers to ask for a better rate or switch, cancel subscriptions you don't "
                 "use, and plan meals around a weekly shop to cut food waste. Around the house, LED bulbs, a "
                 "programmable thermostat, cold-water laundry and fixing leaks bring the energy and water bills "
                 "down."]},
    {"id": "home.bills.typical_utilities",
     "any": ["average utility", "average utilities", "normal utility", "typical utility", "typical utilities",
             "utilities cost", "utilities usually cost", "how much are utilities", "how much do utilities",
             "cost of utilities", "average electric bill", "average electricity bill", "normal electric bill",
             "typical electric bill", "budget for utilities", "utilities per month", "utilities a month",
             "utility bill for", "utility bills for", "utilities for an apartment", "utilities for a house",
             "utilities run", "utility costs for"],
     "not": ["lower", "reduce", "save", "cut", "too high", "high"],
     "answers": ["In the US, utilities for an apartment typically run about $150 to $250 a month, more for a house: "
                 "roughly $80 to $150 for electricity, $30 to $80 for gas heat in winter, $40 to $70 for water, sewer "
                 "and trash if you pay them, and about $60 to $80 for internet. Size, climate and season swing it a "
                 "lot, so ask the landlord or seller for the last 12 months of bills."]},
    {"id": "home.bills.maintenance_budget",
     "any": ["budget for home maintenance", "budget for maintenance", "home maintenance budget", "maintenance budget",
             "budget for repairs", "budget for home repairs", "set aside for repairs", "set aside for maintenance",
             "save for repairs", "save for home repairs", "home repair fund", "maintenance fund", "repair fund",
             "1 percent rule", "one percent rule", "spend on maintenance", "spend on home maintenance",
             "spend on repairs", "maintenance cost*", "upkeep cost*", "cost of upkeep", "cost to maintain a house",
             "cost to maintain a home", "maintain a house cost"],
     "also": [["home", "house", "maintenance", "repairs", "repair", "homeowner", "homeowners", "property", "condo"]],
     "not": ["car", "vehicle", "boat", "pool", "rental property", "business"],
     "answers": ["A common rule of thumb is to set aside 1 to 2% of your home's value each year for maintenance and "
                 "repairs: $3,000 to $6,000 on a $300,000 house, or roughly $1 per square foot. Aim higher for an older "
                 "home or one with an aging roof, furnace or water heater, and keep it in a separate savings account "
                 "so a big surprise doesn't land on a credit card."]},
    {"id": "home.bills.dishwasher_vs_hand",
     "any": ["dishwasher", "dish washer", "dishwashers"],
     "also": [["by hand", "hand wash*", "handwash*", "wash dishes by hand", "washing dishes by hand", "in the sink",
               "washing up by hand", "hand washing dishes", "handwashing dishes"]],
     "not": ["safe", "dishwasher safe", "knife", "knives", "cast iron", "wood", "wooden", "nonstick", "non stick",
             "crystal", "china", "gold"],
     "answers": ["Usually the dishwasher. A modern Energy Star model uses about 3 to 4 gallons (11 to 15 liters) a load, "
                 "while washing the same dishes by hand with the tap running can take 20 gallons or more. Run it only "
                 "when it's full, scrape plates instead of pre-rinsing them, and use the eco setting and air-dry option "
                 "to save the most."]},
    {"id": "home.green.eco_friendly",
     "any": ["eco friendly", "environmentally friendly", "greener", "more sustainable", "sustainable home",
             "green home", "carbon footprint", "go green",
             "going green", "eco conscious", "environmentally conscious", "better for the environment",
             "kinder to the planet", "sustainably", "live sustainably", "more sustainably", "zero waste"],
     "also": [["home", "house", "household", "apartment", "flat", "at home", "kitchen", "bathroom", "family",
               "everyday", "daily"]],
     "not": ["car", "travel", "flight*", "fashion", "clothes", "wardrobe", "wedding", "party", "business", "company",
             "office", "school", "classroom", "diet", "vegan", "baby", "diapers", "cleaning products", "detergent",
             "garden", "lawn", "yard", "funeral", "pet*", "dog", "cat", "recycl*", "compost*", "items", "products",
             "plastic*", "bin", "bins", "trash", "garbage", "rubbish", "brands", "glass", "paper", "cardboard",
             "batteries", "electronics", "which ones", "which go", "can i put", "can we put", "can i throw",
             "can we throw", "what can go", "what can be", "can i use", "safe to"],
     "answers": ["Start with the big three, energy, water and waste: switch to LED bulbs, set the thermostat a couple of "
                 "degrees lower and wash clothes in cold water, fix drips and fit a low-flow showerhead, then cut waste "
                 "with reusable bags, bottles and containers, a compost bin for food scraps and buying in bulk. Replace "
                 "things with greener versions as they wear out rather than all at once."]},
]
