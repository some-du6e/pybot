"""Live transport asks: departures, delays, fares, traffic, routes, flights, ride prices,
parking, fuel prices, bike lanes, commuter programs and transit projects."""

_VEHICLE = r"(?:bus|buses|train|trains|tram|trams|subway|metro|ferry|ferries|shuttle|light rail|streetcar)"

NEEDS = [
    {"id": "transit.next",
     "any": [r"next " + _VEHICLE, r"last " + _VEHICLE, _VEHICLE + r" (?:schedule|schedules|timetable|times)",
             r"when (?:is|does) the next " + _VEHICLE, r"what time (?:is|does) the (?:next |last )?" + _VEHICLE,
             r"how often (?:does|do) the " + _VEHICLE, _VEHICLE + r" (?:running|come|comes|arrive|arrives|leave|leaves)"],
     "not": [r"fly", r"flight", r"plane"],
     "answers": [
         "I can't see live departures, but your transit agency's app, Google Maps or the Transit app shows real-time "
         "arrivals for your stop. Many stops also post a stop number you can text or look up, and the apps can "
         "alert you when it's time to leave.",
     ]},
    {"id": "transit.delays",
     "any": [_VEHICLE + r" (?:running late|running on time|delayed|late(?! at night| night)|on time|cancel\w*)",
             r"delays?", r"delayed",
             _VEHICLE + r" (?:is|are) (?:still )?(?:running late|running on time|running behind|delayed|late|on time|cancel\w*)",
             r"service (?:changes|alerts|disruptions?)", r"(?:is|are) (?:the |my |our )?(?:line|lines) (?:running|closed|down)"],
     "not": [r"flight", r"flights", r"plane", r"airline", r"construction", r"package", r"parcel", r"order"],
     "answers": [
         "I can't see live service updates, but your transit agency's app, website or social media posts delays and "
         "closures as they happen. If your line is disrupted, Google Maps or Citymapper will suggest another route "
         "with current times.",
     ]},
    {"id": "transit.flight_status",
     "any": [r"(?:flight|plane)s? (?:delayed|late|on time|cancel\w*|status)", r"flight status", r"my flight"],
     "answers": [
         "I can't see live flight data, but your airline's app or FlightAware shows your flight's status, gate and "
         "any delay. Turn on the airline's notifications so changes reach you before the departure board updates.",
     ]},
    {"id": "transit.fare",
     "any": [r"fares?", r"bus fare", r"train fare", _VEHICLE + r" (?:tickets?|pass|passes)",
             r"tickets? (?:still )?(?:available|left) (?:for|on) (?:the |my |a )?" + _VEHICLE,
             r"how much (?:is|does|do|are) (?:a |an |the )?" + _VEHICLE + r"(?: ride| ticket| fare| pass)?",
             r"(?:ride|riding|take|taking) the " + _VEHICLE + r" cost"],
     "not": [r"taxi", r"uber", r"lyft", r"cab", r"flight", r"plane", r"air fares?", r"airfares?"],
     "answers": [
         "Fares vary by city, so your transit agency's website or app has the current price, and many systems now "
         "let you tap a contactless card or phone instead of buying a ticket. If you ride most days, a weekly or "
         "monthly pass usually works out cheaper than single fares.",
     ]},
    {"id": "transit.traffic",
     "any": [r"traffic", r"traffic congestion", r"current traffic", r"traffic situation", r"roads? (?:blocked|busy)",
             r"accidents? on"],
     "not": [r"traffic laws?", r"traffic rules", r"traffic lights?", r"traffic tickets?", r"website traffic"],
     "answers": [
         "I can't see live traffic, but Google Maps, Waze or Apple Maps show current jams, crashes and roadwork, and "
         "give an arrival time that accounts for them. Check right before you leave and add a 15-minute buffer at "
         "rush hour.",
     ]},
    {"id": "transit.roads",
     "any": [r"road closures?", r"road conditions?",
             r"(?:roads?|highways?|streets?) (?:be |going to be )?(?:icy|slippery|clear|closed|flooded|open|bad|safe|snowy)",
             r"how (?:are|is) the (?:roads?|highways?|freeways?|streets?|driving conditions?)(?: looking)?",
             r"driving conditions?", r"icy roads?", r"icy", r"black ice", r"snowplow\w*", r"closed roads?", r"detours?",
             r"construction on (?:the |my )?(?:highway|road|roads|freeway|interstate|bridge|route|way)", r"road ?works?",
             r"(?:bridges?|tunnels?) (?:be |going to be )?(?:open|closed|icy|clear|flooded)"],
     "answers": [
         "I can't see the roads where you are, but your state's 511 site or transportation department map shows "
         "closures, ice and plowing in real time, and Waze flags hazards other drivers report. If ice is likely, slow "
         "down, leave extra space and brake gently.",
     ]},
    {"id": "transit.route",
     # Point to point only: "the best way to get around Paris" or "to get to Europe" is another ask.
     "any": [r"(?:fastest|quickest|best|easiest|cheapest) way to (?:get|go) (?:there|downtown|into town|to (?:the )?(?:city|town) cent(?:er|re)|to downtown)",
             r"how (?:do|can|should) i get (?:there|downtown|to (?:the )?(?:city|town) cent(?:er|re))", r"directions to",
             r"(?:get|getting) to (?:the )?(?:city cent(?:er|re)|town cent(?:er|re)|downtown)"],
     "not": [r"options", r"airport", r"around", r"abroad", r"flights?", r"fly", r"plane"],
     "answers": [
         "I can't see where you're starting from, but if you enter both addresses, Google Maps or your transit app "
         "compares driving, transit, cycling and walking times for right now. At rush hour, a train or metro is "
         "usually quicker into a city center than driving, since you skip traffic and parking.",
     ]},
    {"id": "transit.flights",
     "any": [r"airlines?", r"flights?", r"airfares?", r"plane tickets?", r"fly (?:from|to|out of)", r"direct flights?",
             r"cheap flights?", r"flight prices?"],
     "not": [r"flight status", r"delayed", r"cancel\w*", r"on time", r"my flight"],
     "answers": [
         "Google Flights, Skyscanner or Kayak show every airline flying that route from your nearest airport, with "
         "prices by date. Fares change daily, so set a price alert and compare nearby airports and midweek dates, "
         "which are often cheaper.",
     ]},
    {"id": "transit.ride_price",
     "any": [r"taxi", r"taxis", r"uber", r"lyft", r"cab", r"cabs", r"rideshare", r"ride share"],
     # "Is the train into downtown faster than a taxi?" compares modes; it is not a price lookup.
     "not": [r"faster", r"quicker", r"slower"],
     "answers": [
         "Uber and Lyft show the exact fare in the app once you enter your pickup and destination, and many airports "
         "post typical taxi fares on their website. Prices surge at busy times, so compare both apps with a regular "
         "taxi before you book.",
     ]},
    {"id": "transit.parking",
     "any": [r"parking", r"park (?:my car|the car|downtown|near)", r"car park", r"parking lots?", r"parking garages?",
             r"where (?:can|should|do) i park"],
     # "a dog park near me" is a park, not parking; a parking ticket or a tow is not a hunt for a spot.
     "not": [r"(?:dog|skate|theme|national|state|water|amusement|trampoline|ball|bark) ?parks?", r"(?:a|any) parks? near",
             r"parking (?:tickets?|fines?|citations?|violations?)", r"ticketed", r"towed"],
     "answers": [
         "Apps like SpotHero or ParkWhiz, or your city's parking app, show garages and lots near where you're going "
         "with current prices, and booking ahead is often cheaper than driving up. Lots closest to the entrance "
         "fill first on busy days, so arrive early or park a little farther out.",
     ]},
    {"id": "transit.gas",
     "any": [r"gas prices?", r"price of gas", r"petrol prices?", r"fuel prices?", r"cheapest gas", r"gas stations?",
             r"petrol stations?", r"ev charg\w*", r"charging stations?"],
     "answers": [
         "I can't see live prices, but GasBuddy or Google Maps shows current fuel prices at stations near you, and "
         "PlugShare does the same for EV chargers. Warehouse clubs and supermarket stations are often among the "
         "cheapest, while stations right by highway exits usually charge more.",
     ]},
    {"id": "transit.bike",
     "any": [r"bike lanes?", r"bike paths?", r"bike routes?", r"cycle lanes?", r"cycle paths?", r"cycling routes?",
             r"bike share", r"bike sharing", r"bikeshare"],
     "answers": [
         "Many cities publish a bike map on their transportation department's website, and Google Maps has a "
         "bicycling layer that shows bike lanes, trails and bike-friendly streets. Try your commute route on a "
         "weekend first so you know the tricky spots before rush hour.",
     ]},
    {"id": "transit.carpool",
     "any": [r"carpool\w*", r"car pool\w*", r"vanpool\w*", r"commuter (?:benefits?|programs?|incentives?)",
             r"ride matching", r"hov lanes?"],
     "answers": [
         "Most cities and many employers have them: HOV or express-lane access, lower tolls, preferred or discounted "
         "parking, and free ride-matching through your regional rideshare or 511 program. Your city's transportation "
         "website lists the local ones, and HR can tell you about commuter benefits at work.",
     ]},
    {"id": "transit.projects",
     "any": [r"new (?:subway |metro |train |rail |bus )?lines?", r"being built", r"expansion (?:projects?|plans?)",
             r"under construction", r"(?:road|transit|subway|metro|rail) (?:projects?|construction)"],
     "answers": [
         "Your city or transit agency's website usually has a projects page with planned and under-construction "
         "lines, maps and timelines, and local news covers the milestones. Public meetings on these projects are "
         "open to anyone if you want a say on stations and routes.",
     ]},
]
