"""Fuel: saving gas, premium or regular, AC or windows, the most efficient speed (task #147).

General fuel-saving tips are also the fallback topic transport.fuel (pybot/topics/leisure.py);
these entries answer the narrower asks it got wrong. Charging and range for electric cars are
cells of the ev row in transport_modes, so electric words are excluded."""

EV = ["electric", "ev", "evs", "tesla", "charging", "charge"]

ENTRIES = [
    {"id": "transport.fuel.save_gas",
     "any": ["save on gas", "save gas", "save fuel", "save on fuel", "save money on gas", "save money on fuel",
             "spend less on gas", "spending too much on gas", "spend too much on gas", "use less gas", "use less fuel",
             "better gas mileage", "improve my gas mileage", "improve gas mileage", "improve fuel economy",
             "better fuel economy", "gas prices", "cheaper gas", "cost of gas", "how can i save"],
     "also": [["gas", "fuel", "petrol", "gas mileage", "mpg", "fill up", "tank"]],
     "not": EV + ["gas bill", "gas stove", "natural gas", "heating", "house", "home", "utility", "grill"],
     "answers": ["Drive smoothly, since hard acceleration and braking waste the most fuel, and ease off on the highway: "
                 "mileage drops fast above about 50 mph. Keep the tires at the pressure on the door frame, take off empty "
                 "roof racks and extra weight, combine errands into one trip, and use an app like GasBuddy to find the "
                 "cheapest station nearby."],
     "ask": "Is most of your driving in town or on highways?"},
    {"id": "transport.fuel.ac_vs_windows",
     "any": ["ac", "air conditioning", "air conditioner", "windows down", "windows open", "open windows",
             "opening the windows", "open the windows", "roll the windows down", "rolling the windows down"],
     "also": [["gas", "fuel", "petrol", "mileage", "mpg", "fuel economy", "efficient", "highway", "freeway", "car",
               "driving", "drive"]],
     "not": EV + ["house", "home", "bedroom", "apartment", "room", "bill", "electricity", "electric bill", "window unit",
                  "broken", "not working", "not cold", "smell", "smells", "recharge", "fix", "blowing", "warm air",
                  "hot air", "leak", "leaking"],
     "answers": ["Around town, open windows use less fuel than the AC, which can cut fuel economy by 10% or more on a hot "
                 "day. Above about 45 to 50 mph (70 to 80 km/h), though, the drag from open windows costs more, so close "
                 "them and use the AC on the highway, set to recirculate once the car has cooled down."]},
    {"id": "transport.fuel.premium",
     "any": ["premium gas", "premium fuel", "premium gasoline", "premium unleaded", "high octane", "higher octane",
             "octane", "regular gas", "regular unleaded", "91 octane", "93 octane", "87 octane", "super unleaded"],
     "not": EV,
     "answers": ["Only if your owner's manual or the fuel door says premium is required. If it just says 'recommended,' "
                 "regular works fine with slightly less power, and in a car designed for regular, premium adds nothing "
                 "but cost. Higher octane isn't more energy, just more resistance to engine knock, which matters for "
                 "high-compression and turbocharged engines."]},
    {"id": "transport.fuel.efficient_speed",
     "any": ["most fuel efficient speed", "fuel efficient speed", "most efficient speed", "best speed for gas",
             "best speed for fuel", "best speed for mileage", "speed for the best mileage", "speed to save gas",
             "speed to save fuel", "driving faster", "drive faster", "speed affect"],
     "also": [["gas", "fuel", "petrol", "mileage", "mpg", "fuel economy", "efficient", "efficiency"]],
     "not": EV,
     "answers": ["Most cars are most efficient at about 45 to 60 mph (70 to 95 km/h) in top gear. Above that, drag rises "
                 "fast: each 5 mph over 50 costs roughly 7% in fuel, so cruising at 65 instead of 75 saves around 10 to "
                 "15%. Steady speeds help too, so use cruise control on flat highways."]},
    # weight: the ev row's charging cell (0.68 to 0.72) explains charger levels, not where to find one
    {"id": "transport.fuel.find_chargers",
     "any": ["charging station", "charging stations", "charger", "chargers", "places to charge", "where to charge",
             "where can i charge", "find a charger", "public charging", "fast charger", "fast chargers", "supercharger",
             "superchargers"],
     "also": [["find", "where", "locate", "near me", "nearby", "app", "apps", "map", "maps", "on the road", "road trip",
               "available"]],
     "not": ["phone", "phones", "laptop", "battery pack", "power bank", "scooter", "bike", "e bike", "wireless", "usb",
             "watch", "install", "installing", "at home", "home charger", "cost", "costs", "how much"],
     "weight": 0.1,
     "answers": ["Apps like PlugShare, ChargePoint and Google Maps show nearby chargers with their plug types, prices and "
                 "live availability, and most EVs' built-in navigation plans fast-charging stops on long trips. Most "
                 "charging happens at home overnight, though, and many workplaces, grocery stores, malls and hotels have "
                 "Level 2 chargers too."]},
]
