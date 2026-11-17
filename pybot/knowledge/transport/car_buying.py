"""Buying, financing and selling a car, and which car fits a need (task #147).

The car row in transport_modes answers whether owning a car is worth it and what owning one costs;
its `not` list skips the asks here (warranties, selling, how much to spend, a first car), so these
entries answer them. Body styles, pickups, minivans and EVs are in knowledge/vehicles/cars.py,
insurance in knowledge/vehicles/insurance.py, lease or buy in the compare module."""

from ._words import CAR

ENTRIES = [
    {"id": "transport.car_buying.negotiate",
     "any": ["negotiat*", "haggl*", "bargain", "bargaining", "best deal", "good deal", "better deal", "better price",
             "lower price", "talk them down", "get a deal"],
     "also": [CAR + ["dealer", "dealers", "car lot", "salesman", "salesperson", "car salesman"]],
     "not": ["salary", "raise", "rent", "job", "offer letter", "house", "home", "mortgage", "flight", "flights", "hotel",
             "rental", "insurance", "selling", "sell"],
     "answers": ["Look up the fair price on Edmunds or Kelley Blue Book first, get a loan pre-approval from your bank or "
                 "credit union, and email several dealers for an out-the-door price that includes every fee. Negotiate "
                 "that total, not the monthly payment, and keep any trade-in separate. Being ready to walk away is your "
                 "best leverage, and the end of the month or year often brings better deals."],
     "ask": "New or used?"},
    {"id": "transport.car_buying.extended_warranty",
     "any": ["extended warranty", "extended warranties", "extended car warranty", "warranty", "warranties",
             "service contract", "service contracts", "vehicle protection plan"],
     "also": [CAR + ["dealer", "used car", "new car", "factory warranty", "powertrain"]],
     "not": ["phone", "laptop", "tv", "appliance", "washer", "dryer", "fridge", "mattress", "battery warranty", "ev",
             "electric"],
     "answers": ["An extended car warranty pays for repairs after the factory warranty ends, but most cost more than the "
                 "repairs they end up covering, and dealers mark them up heavily, so it's usually not worth it. It makes "
                 "more sense on a model known for costly repairs. If you buy one, pick a manufacturer-backed plan, read "
                 "the exclusions and negotiate the price."]},
    {"id": "transport.car_buying.used_mileage",
     "any": ["too many miles", "too much mileage", "high mileage", "how many miles", "mileage is too high",
             "miles is too many", "good mileage for a used", "mileage on a used", "miles on a used", "miles on it"],
     "also": [CAR + ["used", "buy", "buying", "second hand"]],
     "not": ["gas mileage", "mpg", "per gallon", "electric", "ev", "battery", "a day", "per day", "a year", "commute",
             "road trip", "walk", "run", "bike"],
     "answers": ["Judge mileage against age: drivers average about 12,000 to 15,000 miles a year, so a five-year-old car "
                 "with 60,000 to 75,000 miles is normal. A well-maintained modern car can pass 200,000 miles, so the "
                 "service records and a mechanic's inspection matter more than the number. Be wary of high mileage "
                 "with no history, or very low mileage on an old car that sat for years."]},
    {"id": "transport.car_buying.used_car_check",
     "any": ["check before i buy", "check before buying", "look for when buying", "look for when i buy", "inspect",
             "inspection", "inspected", "test drive", "what to check", "what should i check", "what should i look for",
             "things to check", "red flags", "history report", "carfax"],
     "also": [["used car", "used cars", "second hand car", "secondhand car", "pre owned", "first car", "car from a",
               "buying a car", "buy a car", "private seller", "dealer"]],
     "not": ["rental", "rent", "ev", "electric", "car seat", "car seats", "booster seat"],
     "answers": ["Get a vehicle history report (Carfax or AutoCheck, plus the free NICB check for theft and flood "
                 "damage), then pay an independent mechanic about $100 to $200 to inspect it before you pay. On the "
                 "test drive, watch for warning lights, pulling, odd noises and rough shifting, and look for uneven "
                 "tire wear, rust and mismatched paint, signs of a past accident."],
     "ask": "What's your budget?"},
    {"id": "transport.car_buying.sell",
     "any": ["sell my car", "selling my car", "sell my old car", "selling my old car", "sell a car", "selling a car",
             "sell the car", "selling the car", "sell our car", "trade in", "trade it in", "trading in", "private sale",
             "what is my car worth", "how much is my car worth", "value of my car"],
     "also": [CAR + ["kelley blue book", "kbb", "carvana", "carmax"]],
     "not": ["electric", "ev", "insurance", "public transport", "public transportation", "public transit", "transit",
             "car free", "without a car", "relying", "rely on", "give up", "giving up", "instead", "bike", "bus", "train",
             "subway"],
     "answers": ["Selling privately usually gets you 10 to 20% more than a dealer trade-in. Look up the value on Kelley "
                 "Blue Book or Edmunds, clean it inside and out, fix small things like bulbs and wipers, gather the "
                 "service records and the title, and take bright photos for the listing. An instant online offer from "
                 "Carvana or CarMax makes a good floor price."],
     "ask": ""},
    {"id": "transport.car_buying.budget",
     "any": ["how much should i spend", "how much can i afford", "how much should i pay", "how much car can i afford",
             "how much to spend", "how much should we spend", "spend on a car", "spend on my first car", "afford a car",
             "budget for a car", "budget for my first car", "car budget"],
     "also": [CAR + ["first car", "new car", "used car"]],
     "not": ["insurance", "repair", "repairs", "maintenance", "gas", "fuel", "rental", "rent", "uber", "taxi", "wash"],
     "answers": ["A common rule is 20/4/10: put at least 20% down, finance for no more than four years, and keep total "
                 "car costs, including payment, insurance and gas, under 10% of your gross income. For a first car, a "
                 "reliable used model like a Toyota Corolla or Honda Civic for $8,000 to $15,000 is plenty, leaving room "
                 "for insurance, which is pricey for new drivers."],
     "ask": ""},
    {"id": "transport.car_buying.loan",
     "any": ["car loan", "car loans", "auto loan", "auto loans", "car financing", "finance a car", "financing a car",
             "car payment", "car payments", "loan for a car"],
     "not": ["student loan", "mortgage", "insurance"],
     "answers": ["Get pre-approved by a bank or credit union before you shop, so you know your rate and can compare the "
                 "dealer's offer. Focus on the APR and the total cost rather than the monthly payment, keep the term to "
                 "60 months or less, and put down as much as you can: a bigger down payment means less interest and "
                 "less risk of owing more than the car is worth."],
     "ask": ""},
    # "What are the main types of car financing?" is not a car-types list (task #57).
    {"id": "transport.car_buying.financing_options",
     "any": ["financing options", "finance options", "types of financing", "types of car financing", "kinds of financing",
             "ways to finance", "ways to pay for", "how should i pay for", "how to pay for", "pay cash or",
             "cash or finance", "cash or a loan", "options for financing", "options to finance"],
     "also": [["car", "cars", "vehicle", "vehicles", "truck", "suv", "auto", "financing", "finance"]],
     "not": ["student loan", "mortgage", "house", "home", "college", "tuition", "business", "wedding", "boat",
             "insurance"],
     "answers": ["The main ways to pay for a car are a loan from a bank or credit union, dealer financing (sometimes 0% "
                 "deals for strong credit), a lease, or cash. A credit union loan usually has the lowest rate, so get "
                 "pre-approved before you shop, and lease only if you want a new car every few years and drive under "
                 "about 12,000 miles a year."],
     "ask": ""},
    {"id": "transport.car_buying.rent_under_25",
     "any": ["under 25", "under 21", "under twenty five", "young driver fee", "young renter fee", "underage fee",
             "too young to rent", "age to rent", "old do you have to be to rent", "old do i have to be to rent",
             "minimum age to rent", "my age", "because of my age", "due to my age", "i am 18", "i am 19", "i am 20",
             "i am 21", "i am 22", "i am 23", "i am 24", "young driver*", "age limit*", "age requirement*",
             "age restriction*", "age surcharge*"],
     "also": [["car", "cars", "rental car", "car rental", "car rentals", "hire car", "car hire", "hertz", "enterprise",
               "avis", "suv", "van"],
              ["rent", "rents", "renting", "rental*", "hire", "hire car", "car hire", "hertz", "enterprise", "avis",
               "sixt", "budget"]],
     "answers": ["Yes, in most places: the big US companies rent to drivers from 20 or 21 (18 in New York and Michigan, "
                 "by law), but they add a young driver fee of about $20 to $40 a day and may limit you to smaller cars. "
                 "Hertz waives the fee for AAA members and several companies waive it for USAA members, so check your "
                 "memberships before you book."]},
    {"id": "transport.car_buying.suv_pros_cons",
     "any": ["suv", "suvs", "crossover", "crossovers"],
     "also": [["pros and cons", "pros", "cons", "advantages", "disadvantages", "benefits", "downsides", "drawbacks",
               "worth", "good idea", "should i get", "should i buy", "thinking of buying", "thinking of getting",
               "considering"]],
     "not": ["electric", "ev", "hybrid", "rental", "rent", "minivan", "sedan", "hatchback", "truck", "pickup", "vs",
             "versus", "or a"],
     "answers": ["SUVs give you more cargo space, a higher seat with a good view of the road, room for a family, and "
                 "all-wheel drive on many models for snow and rough roads. The trade-offs are a higher price, worse fuel "
                 "economy than a car, a firmer ride and harder parking in tight spots. A compact crossover like the "
                 "Honda CR-V or Toyota RAV4 is a good middle ground."],
     "ask": "What will you mostly use it for?"},
    {"id": "transport.car_buying.family_car",
     "any": ["family car", "family cars", "family vehicle", "car for my family", "car for a family", "car for our family",
             "car for the family", "car with kids", "car for kids", "growing family"],
     "not": ["rental", "rent", "road trip", "game", "games", "seat covers", "clean", "cleaning", "wash"],
     "answers": ["Start with safety, an IIHS Top Safety Pick or a 5-star NHTSA rating, then space: room for car seats "
                 "across the back, easy-to-reach LATCH anchors and a trunk that swallows a stroller. Sliding doors make "
                 "minivans like the Honda Odyssey or Toyota Sienna easiest with small kids, while a three-row SUV like "
                 "the Kia Telluride or Toyota Highlander suits bigger families."],
     "ask": "How many kids do you have?"},
    {"id": "transport.car_buying.reliable",
     "any": ["reliable", "most reliable", "reliability", "dependable", "most dependable", "last the longest",
             "lasts the longest", "long lasting", "longest lasting", "hold up", "holds up"],
     "also": [CAR + ["brand", "brands", "make", "makes", "model", "models", "used car", "used cars"]],
     "not": ["insurance", "insurer", "mechanic", "mechanics", "electric", "ev", "evs", "tires", "battery", "batteries",
             "rental", "taxi", "uber", "shop"],
     "answers": ["Toyota and its luxury brand Lexus top most reliability rankings, with Honda, Mazda and Subaru close behind, "
                 "and Hyundai and Kia have improved a lot. For a used car, models like the Toyota Corolla and Camry, Honda "
                 "Civic and CR-V, and Mazda3 commonly run well past 150,000 miles with basic maintenance."],
     "ask": "What's your budget?"},
]
