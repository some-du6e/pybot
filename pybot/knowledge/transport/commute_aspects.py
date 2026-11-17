"""Commute aspects the mode rows leave out (task #564): when rush hour peaks and when to leave,
the least crowded train car, the money side of a carpool (splitting gas, asking riders to chip in,
whether an employer's gas card or transit pass is taxed) and raising a driver's unsafe habit.

The carpool row in modes_hired.py answers what a carpool is, its cost, worth, rules and etiquette;
these answer the asks people make once they are already in one."""

_EVENING = ("evening", "evenings", "afternoon", "afternoons", "tonight")
_EVENING_PHRASES = (" leave work", " drive home", " way home", " get home", " commute home", " home from work",
                    " ride home", " after work", " p m ", " pm ")
_MORNING = ("morning", "mornings", "breakfast")
_MORNING_PHRASES = (" leave home", " leave the house", " to work", " to the office", " a m ", " am ")


def _either(turn, words, phrases):
    return not turn.wordset.isdisjoint(words) or any(p + " " in turn.padded for p in phrases)


def _rush_hour(turn, ctx):
    evening = _either(turn, _EVENING, _EVENING_PHRASES)
    morning = _either(turn, _MORNING, _MORNING_PHRASES)
    if evening and not morning:
        return ("Evening rush usually peaks from about 4:30 to 6:30 p.m., so leaving work before 4 or after 7 misses "
                "most of it, and Fridays tend to build earlier. Google Maps or Waze can show how long your drive "
                "usually takes at each departure time.")
    if morning and not evening:
        return ("Morning rush usually peaks from about 7 to 9 a.m., so leaving before 6:30 or after 9:30 misses the "
                "worst of it, and even 15 minutes ahead of the crowd helps. Google Maps or Waze can show how long "
                "your route usually takes at each departure time.")
    return ("Rush hour usually peaks from about 7 to 9 a.m. and 4:30 to 6:30 p.m. on weekdays, so traveling before 6:30 "
            "or after 9:30 in the morning, and before 4 or after 7 in the evening, misses most of it. Google Maps or "
            "Waze shows your route's typical traffic at each departure time.")


_CASH_PERK = ("gas", "fuel", "cash", "allowance", "stipend", "mileage", "reimbursement", "reimbursed")


def _benefit_tax(turn, ctx):
    if turn.wordset.isdisjoint(_CASH_PERK):
        return ("Usually not, up to a limit: in the US, transit passes, vanpool fares and parking at work count as "
                "qualified commuter benefits, which can be tax-free (or paid from pre-tax salary) up to a monthly cap "
                "of a few hundred dollars. Anything above the cap shows up as taxable pay on your pay stub.")
    return ("Usually, yes: in the US, gas cards or cash for commuting from an employer count as taxable wages, unlike "
            "transit passes and vanpool fares, which can be tax-free up to a monthly limit. Check your pay stub, since "
            "many employers already add the card's value to your taxable pay.")


_RIDES = ["carpool*", "car pool*", "vanpool*", "coworker", "coworkers", "co worker", "co workers", "colleague",
          "colleagues", "neighbor", "neighbors", "neighbour", "neighbours", "ride", "rides", "riding", "driving",
          "drive", "drives", "passenger", "passengers", "riders", "road trip", "road trips"]

ENTRIES = [
    {"id": "transport.commute.rush_hour_timing",
     "any": ["rush hour", "rush hours", "morning rush", "evening rush", "afternoon rush", "peak hour", "peak hours",
             "peak traffic", "beat the traffic", "beat traffic", "avoid traffic", "avoid the traffic", "dodge traffic",
             "dodge the traffic", "miss the traffic", "worst traffic", "worst of the traffic", "heaviest traffic",
             "traffic is worst", "traffic is the worst", "least traffic", "less traffic"],
     "also": [["what time", "when should i", "when should we", "best time", "when is", "when does", "what hours",
               "how early", "what hour", "time to leave", "time to drive", "time to go", "when to leave",
               "when do i leave"]],
     "not": ["train", "trains", "subway", "metro", "tube", "flight", "flights", "airport", "store", "gym", "grocery",
             "shopping", "disney", "park", "museum"],
     "answers": [_rush_hour],
     "ask": ""},
    {"id": "transport.commute.least_crowded_car",
     "any": ["least crowded", "less crowded", "emptiest", "least busy", "less busy", "quietest car", "least packed",
             "less packed", "find a seat", "get a seat", "which car", "which carriage", "which coach",
             "front of the train", "back of the train", "end of the train", "front car", "last car", "back car"],
     "also": [["train", "trains", "subway", "metro", "tube", "underground", "carriage", "carriages", "commuter rail",
               "platform"]],
     "not": ["plane", "flight", "flights", "airline", "bus", "buses", "dining car", "sleeper", "first class", "car seat",
             "car seats", "toy", "model train*", "safest"],
     "answers": ["The cars at the very front and back of the train are usually the least crowded, since most people "
                 "board near the station entrances and stairs in the middle of the platform. Walking to the end of the "
                 "platform, or riding a little before or after the 7:30 to 9 a.m. peak, gets you a seat more often."],
     "ask": ""},
    {"id": "transport.carpool.split_gas",
     "any": ["split gas", "split the gas", "splitting gas", "splitting the gas", "split fuel", "split the fuel",
             "split costs", "split the cost", "split the costs", "splitting the cost", "splitting the costs",
             "splitting costs", "share the cost", "share the costs", "sharing the cost", "sharing the costs",
             "gas money", "gas costs", "fuel costs", "pay for gas", "pay for the gas", "different mileage",
             "better mileage", "worse mileage", "fair share", "fairly", "fair way", "how much should i charge",
             "how much to charge",
             "how much should they pay", "how much should i pay", "how much should we pay", "pay the driver"],
     "also": [_RIDES],
     "not": ["uber", "lyft", "taxi", "cab", "roommate", "roommates", "rent", "utilities", "dinner", "restaurant",
             "wedding", "vacation rental", "airbnb", "hotel", "divorce", "custody", "ex", "awkward", "bring it up",
             "bring up"],
     "answers": ["Split the actual fuel cost: total everyone's gas receipts for the month, or work it out as miles "
                 "divided by each car's mpg times the gas price, then even it up so whoever drives the thirstier car "
                 "isn't out of pocket. If one person always drives, riders usually chip in a set weekly amount for gas "
                 "plus a little for wear; Splitwise or a shared note keeps it painless."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.carpool.ask_for_gas_money",
     "any": ["bring up", "bring it up", "bringing up", "bringing it up", "raise the topic", "ask for gas money",
             "ask them to pay", "ask them to chip in", "ask for money", "ask for gas", "awkward", "without being rude",
             "without sounding", "politely ask", "how do i ask", "how should i ask", "how can i ask", "mention it"],
     "also": [["gas", "fuel", "gas money", "chip in", "chipping in", "split the cost*", "splitting the cost*",
               "share the cost*", "contribute", "contributing"],
              _RIDES],
     "not": ["rent", "roommate", "roommates", "bill", "bills", "loan", "lent", "borrowed", "owe", "owes", "salary",
             "pay raise", "stove", "gas leak", "gas bill", "stomach", "texts", "texting", "phone"],
     "answers": ["Bring it up early and keep it matter-of-fact: something like 'Gas is adding up, would $10 a week each "
                 "work?' lands better than hinting, and naming a fair figure based on what the fuel actually costs "
                 "makes it easy to say yes. Framing it as keeping the carpool going, plus a weekly Venmo or Splitwise "
                 "request, means you never have to chase anyone."],
     "ask": ""},
    {"id": "transport.carpool.benefit_tax",
     "any": ["taxable", "taxed", "tax free", "pre tax", "income tax", "taxes", "tax", "report it", "report them",
             "report those", "on my taxes"],
     "also": [["gas card", "gas cards", "fuel card", "fuel cards", "gas allowance", "car allowance", "commuter benefit*",
               "commuting benefit*", "commuter perk*", "transit benefit*", "transit pass*", "transit subsid*",
               "parking benefit*", "commuter stipend", "commuting stipend", "vanpool*", "carpool*", "bus pass*",
               "mileage reimbursement", "gas reimbursement", "commute reimbursement"]],
     "not": ["sales tax", "property tax", "road tax", "vehicle tax", "registration", "toll", "tolls", "ev credit",
             "tax credit", "electric car", "electric vehicle"],
     "answers": [_benefit_tax],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.carpool.unsafe_driver",
     "any": ["texts while driving", "texting while driving", "texts and drives", "texting and driving", "on his phone",
             "on her phone", "on their phone", "looks at his phone", "looks at her phone", "drives too fast",
             "drives way too fast", "drives really fast", "goes way over the speed limit", "reckless", "recklessly",
             "unsafe driver", "bad driver", "scary driver", "dangerous driver", "drives aggressively",
             "aggressive driver", "tailgates", "tailgating", "road rage", "distracted driver", "drives distracted",
             "drinks and drives", "drunk driving", "drowsy", "nods off"],
     "also": [["driving", "drives", "drive", "driver", "the wheel", "carpool*", "ride", "rides"],
              ["bring it up", "bring up", "say something", "tell him", "tell her", "tell them", "talk to him",
               "talk to her", "talk to them", "approach", "mention", "awkward", "what should i do", "what do i do",
               "how do i", "how can i", "how should i", "confront"]],
     "not": ["teen", "teenager", "teenage", "son", "daughter", "my kid", "my kids", "my child", "student driver",
             "learner", "uber", "lyft", "taxi", "cab", "bus driver", "ticket", "tickets", "fine", "pulled over",
             "accident", "crash", "report"],
     "answers": ["Say it early and make it about how you feel rather than their driving: 'I get nervous when phones are "
                 "out, mind if I handle the GPS and texts for you?' Offering to be the navigator makes it easy to say "
                 "yes. If it keeps happening, it's fine to say you'd rather ride separately; your safety matters more "
                 "than a moment of awkwardness."],
     "ask": ""},
]
