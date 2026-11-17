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
        return ("Homebound traffic is usually worst from about 4:30 to 6:30 p.m. on weekdays, and it starts building "
                "earlier on Fridays. Heading out before 4, or staying until 7 and fitting in dinner or the gym first, "
                "avoids most of it; Waze or Google Maps shows how long your route usually takes at each hour.")
    if morning and not evening:
        return ("The heaviest morning traffic usually runs from about 7 to 9 a.m. on weekdays. Setting off by 6:30, or "
                "holding off until after 9:30, skips most of it, and even a 15-minute head start on the crowd makes a "
                "real difference. Waze or Google Maps can show your route's usual drive time for each departure hour.")
    return ("Weekday traffic usually peaks twice, from roughly 7 to 9 a.m. and 4:30 to 6:30 p.m. Setting off by 6:30 "
            "a.m. or once 9:30 has passed, and in the evening before 4 or after 7, skips most of the jams, and Waze or "
            "Google Maps shows your route's usual drive time at each hour.")


_CASH_PERK = ("gas", "fuel", "cash", "allowance", "stipend", "mileage", "reimbursement", "reimbursed")


def _benefit_tax(turn, ctx):
    if turn.wordset.isdisjoint(_CASH_PERK):
        return ("Usually not, up to a limit: in the US, transit passes, vanpool fares and parking at work count as "
                "qualified commuter benefits, which can be tax-free (or paid from pre-tax salary) up to a monthly cap "
                "of a few hundred dollars. Anything above the cap shows up as taxable pay.")
    return ("In the US it usually is: gas cards, fuel allowances or cash toward your commute count as taxable wages, "
            "while transit passes and vanpool fares can be tax-free up to a monthly limit. Your payslip or HR can tell "
            "you whether the card's value is already being added to your pay.")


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
     "answers": ["Try the first or last car: most riders pile into whichever cars stop closest to the stairs and "
                 "entrances, which are usually mid-platform, so the ends fill up last. Walking to the far end of the "
                 "platform, or riding just before or after the 7:30 to 9 a.m. peak, makes a seat much more likely."],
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
     "answers": ["Base it on what the fuel really costs: add up each driver's gas receipts for the month, or estimate "
                 "it as miles driven divided by the car's mpg times the pump price, then settle the difference so the "
                 "owner of the thirstier car isn't paying more. If one person always drives, riders usually hand over "
                 "a fixed weekly amount for gas plus a bit for wear; Splitwise keeps the tally."],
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
     "answers": ["Raise it sooner rather than later, and put a number on it: 'Gas is running about $40 a week, how "
                 "about $10 each?' is easier to agree to than a vague hint. Treating it as what keeps the carpool "
                 "going, and sending a weekly Venmo or Splitwise request, means nobody has to be chased."],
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
     "answers": ["Make it about your nerves rather than their driving: something like 'Phones at the wheel make me "
                 "jumpy, want me to be navigator and answer your texts?' gives them an easy yes. If it keeps "
                 "happening, it's fair to say you'd rather get there another way; staying safe is worth a little "
                 "awkwardness."],
     "ask": ""},
]
