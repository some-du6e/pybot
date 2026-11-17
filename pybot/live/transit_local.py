"""Local transport asks the transit.py needs do not cover (task #57): which bus or train goes somewhere
and the nearest stop, departure times by context ("catch the ferry today. What time does it leave?"),
weekend and late-night service, how long a trip takes from here, renting a bike or scooter nearby, and
driving schools. Each is live only when understanding/live.py says so; these say where to look."""

_MODE = r"bus|buses|train|trains|tram|trams|subway|metro|ferry|ferries|shuttle|light rail|streetcar|boat|coach"

NEEDS = [
    # "Best way to get around downtown?" is live for its place cue; "around Paris" (a trip) is not live at all.
    {"id": "transit.around_town",
     "any": [r"get(?:ting)? around (?:downtown|town|the city|here|the area|the neighbou?rhood|my city|my town|locally|the city cent(?:er|re))",
             r"(?:best|easiest|cheapest|fastest|quickest) way to get around", r"getting around"],
     "answers": [
         "Your city's transit app or Google Maps shows bus, train and bike-share options from where you are right "
         "now. Downtown is often easiest on foot, by bike share or by transit, since parking is scarce and pricey, "
         "and a day pass usually pays off if you'll take three or more rides.",
     ]},
    {"id": "transit.which_line",
     "any": [r"which (?:bus|train|tram|subway|metro|line|route|ferry)(?: \w+)? (?:goes|go|should i take|do i take|to take"
             r"|gets? me|stops?)",
             r"what (?:bus|train|tram|line|route|ferry)(?: \w+)? (?:goes|go|should i take|do i take|to take|gets? me)",
             r"is there (?:a|an|any) (?:\w+ )?(?:bus|train|shuttle|tram|subway|ferry|metro|light rail)(?:es|s)? (?:that goes"
             r"|that runs|that stops|that will take|stopping|going|near|to|from)",
             r"(?:is|are) there (?:any )?(?:public transport\w*|public transit|transit)(?: options)? (?:to|from|that goes|near|around)",
             r"(?:have|has) (?:a|an|any) (?:\w+ )?(?:train|bus|shuttle|tram|subway|metro|light rail|ferry)(?:es|s)?"
             r" (?:to|from|that goes|going|stop|station|line)",
             r"(?:closest|nearest) (?:subway|metro|train|bus|tram|light rail|underground|tube) (?:station|stop)s?",
             r"(?:closest|nearest) (?:station|stop|bus stop)s?",
             r"(?:get|go) to (?:the )?\w+(?: \w+)? (?:by|on|using) (?:bus|train|transit|public transport\w*|subway|metro)"],
     "answers": [
         "I can't see where you're starting from, but Google Maps, Citymapper or your transit agency's app shows which "
         "bus or train goes there, the nearest stop and the next departures once you enter the destination. Its "
         "step-by-step mode also tells you when to get off.",
     ],
     # Below a place's own transport cell (travel_destinations, 0.80): "I'm in Rome. Is there a bus that goes
     # to the Vatican?" is answered there.
     "score": 0.78},
    # "Does my city have a train to the airport?", "Is there a shuttle bus from the airport?"
    {"id": "transit.airport_link",
     "any": [r"(?:train|trains|bus|buses|shuttle|shuttles|subway|metro|rail|light rail|tram|express)(?: \w+){0,2} (?:to|from|for)"
             r" (?:the )?airport",
             r"airport (?:shuttles?|trains?|bus|buses|express|link|rail|transfers?)"],
     "not": [r"flights?", r"fly", r"plane", r"luggage", r"security"],
     "answers": [
         "Your airport's website has a ground transportation or 'getting here' page with its train, express bus and "
         "shuttle options, times and fares, and Google Maps shows them from your address too. Where there's a rail link "
         "or airport express bus, it's usually far cheaper than a taxi and quicker at rush hour.",
     ],
     "score": 0.78},
    {"id": "transit.departure_time",
     "any": [r"what time does (?:it|the \w+) (?:leave|depart|go|come|arrive|get in|run)",
             r"when does (?:it|the \w+) (?:leave|depart|come|arrive|get in)",
             r"(?:departure|arrival) times?", r"what time (?:is|are) (?:the |my )?(?:departure|sailing|crossing)s?"],
     "also": [[_MODE]],
     "not": [r"flights?", r"plane", r"airline\w*", r"movie", r"store", r"shop"],
     "answers": [
         "I can't see today's timetable, but the operator's app or website, or Google Maps, lists departures and any "
         "changes, and most can send you alerts. Get there 15 to 30 minutes early, or longer for a ferry with a car "
         "or on a busy holiday.",
     ]},
    {"id": "transit.service_hours",
     "any": [r"(?:weekend|holiday|sunday|saturday|night|late night|overnight) (?:schedule|schedules|service|hours|timetable)",
             r"(?:is|are) (?:it|they|the (?:" + _MODE + r"|line|lines)) (?:still )?running(?! late| on time| behind| slow)",
             r"(?:" + _MODE + r") (?:is|are) (?:still )?(?:running|operating)(?! late| on time| behind| slow)",
             r"(?:run|runs|running|operate|operates) (?:all night|late|on (?:weekends|sundays|holidays))",
             r"(?:what time|when) does (?:the )?(?:last )?(?:" + _MODE + r")(?: \w+){0,2} (?:stop|start|finish|end)(?: running)?",
             r"how late (?:does|do) (?:the )?(?:" + _MODE + r") run"],
     "not": [r"flights?", r"plane", r"marathon", r"race"],
     "answers": [
         "I can't see your city's timetable, but your transit agency's app or website lists weekend, holiday and "
         "late-night service, which often runs less often or switches to night buses. Check its service alerts too, "
         "since weekend track work often closes parts of a line.",
     ]},
    {"id": "transit.travel_time",
     "any": [r"how long (?:does it|will it|would it|should it) take (?:me |us )?to (?:get|drive|go|walk|bike|ride)",
             r"how long is the (?:drive|ride|trip|commute|walk)", r"how long will (?:the|my) (?:drive|ride|trip|commute) take"],
     "also": [[r"there|airport|downtown|station|work|office|home|from|city cent(?:er|re)|stadium|hospital|campus|school"]],
     "not": [r"shipping", r"deliver\w*", r"package", r"parcel", r"order"],
     "answers": [
         "I can't see your route or today's traffic, but Google Maps or Waze gives a door-to-door time for right now, "
         "or for when you plan to leave if you set a departure time. Add a buffer of 15 to 30 minutes at rush hour, "
         "and more for the airport.",
     ]},
    {"id": "transit.car_rental",
     "any": [r"(?:rent|hire|renting|hiring) (?:a |an )?(?:car|van|truck|suv|minivan|moving truck)", r"car (?:rentals?|hire)",
             r"rental cars?", r"(?:enterprise|hertz|avis|budget|alamo|sixt|zipcar|turo|u haul)"],
     "answers": [
         "Kayak, Expedia or the rental companies' own sites compare prices at branches near you, and neighborhood "
         "branches are often cheaper than airport counters. Book with free cancellation so you can rebook if the "
         "price drops, and check what your credit card already covers.",
     ]},
    # One "also" group, so it beats transit.ride_price ("taxi") for an accessible ride.
    {"id": "transit.accessible_ride",
     "any": [r"taxis?", r"cabs?", r"uber", r"lyft", r"rides?", r"rideshares?", r"vans?", r"transport\w*", r"paratransit"],
     "also": [[r"wheelchairs?", r"accessible", r"accessibility", r"disab\w*", r"mobility", r"paratransit", r"walker"]],
     "answers": [
         "Uber WAV and Lyft Access offer wheelchair-accessible rides in many cities, and local taxi companies often "
         "have accessible vans you can book by phone. Your transit agency's paratransit service also gives "
         "door-to-door rides for riders who qualify, usually booked a day ahead.",
     ]},
    {"id": "transit.park_and_ride",
     "any": [r"park (?:and|n) rides?", r"park ride", r"commuter (?:lots?|parking)"],
     "answers": [
         "Your transit agency's website or app lists its park-and-ride lots, most free or cheap with a transit fare, "
         "and Google Maps shows them too. Lots by express routes fill up early on weekdays, so get there before "
         "about 8 am.",
     ]},
    {"id": "transit.bike_rental",
     "any": [r"rent (?:a |an )?(?:bikes?|bicycles?|e ?bikes?|scooters?|e scooters?)", r"(?:bike|bicycle|e ?bike|scooter) rentals?",
             r"hire (?:a )?bikes?", r"bike hire"],
     "answers": [
         "I can't see what's near you, but Google Maps shows bike rental shops and bike-share docks nearby, and "
         "bike-share or scooter apps like Lime unlock one by the ride. A day pass usually beats paying per ride if "
         "you'll be out for more than an hour or two.",
     ]},
    {"id": "transit.driving_school",
     "any": [r"driving (?:schools?|instructors?|lessons?|classes?)", r"driver(?:s|'s)? ed(?:ucation)?"],
     "answers": [
         "I can't see what's near you, but searching 'driving school' in Google Maps lists nearby schools with "
         "ratings, and your state's DMV website lists licensed ones. Ask whether they offer the car for the road test "
         "and how many lessons most students need.",
     ]},
]
