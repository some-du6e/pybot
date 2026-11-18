"""More commute and city-transit asks (task #564): when to leave for a meeting across town, train
or car at rush hour, booking parking ahead, how speed limits differ between states, whether a
monthly pass pays, how late the subway runs, which side of the street to catch a bus on, and
where a late bus is.

commute_aspects.py answers rush-hour timing and carpool money; transit_more.py answers how often
trains come and live bus maps."""

_SUBWAY = ["subway", "subways", "metro", "underground", "tube", "light rail", "u bahn", "trains"]
_BUS = ["bus", "buses", "my bus", "the bus"]

_PASS = ["monthly pass", "monthly passes", "month pass", "monthly bus pass", "monthly transit pass", "weekly pass",
         "weekly passes", "unlimited pass", "unlimited card", "unlimited metrocard", "monthly card", "monthly ticket",
         "season ticket", "commuter pass", "30 day pass", "bus pass", "transit pass", "metro pass", "travelcard",
         "metrocard", "weekly metrocard", "weekly card", "week pass", "7 day pass", "7 day card", "weekly ticket",
         "travel pass", "subway pass", "pay per ride", "pay as you go", "fare cap", "fare capping"]
_WORTH = ["worth", "worth it", "save", "saves", "saving", "cheaper", "pay off", "pays off", "better deal", "good deal",
          "should i get", "should i buy"]
_QUICK = ["quicker", "faster", "fastest", "quickest", "less time", "save time"]
_RAILS = ["train", "trains", "subway", "metro", "transit", "commuter rail", "commuter train", "light rail"]
_CAR = ["drive", "driving", "car", "cars"]
_LIMIT = ["speed limit", "speed limits", "how fast can i drive", "maximum speed"]
_STATES = ["state", "states", "another state", "other states", "state line", "state lines", "across states",
           "each state", "different states", "between states", "interstate", "interstates"]

ENTRIES = [
    {"id": "transport.commute.leave_for_meeting",
     "any": ["how early", "what time should i leave", "when should i leave", "when do i leave", "what time do i leave",
             "how much time", "how much extra time", "how long before", "leave by", "buffer", "account for traffic",
             "allow for traffic", "plan for traffic"],
     "also": [["meeting", "meetings", "interview", "appointment", "appointments", "class", "event",
               "concert", "game", "presentation", "downtown", "city center", "across town", "the city"],
              ["traffic", "rush hour", "drive", "driving", "commute", "get there", "be there", "arrive",
               "on time", "late"]],
     "not": ["airport", "flight", "security", "check in", "boarding", "train", "subway", "bus", "bed", "sleep",
             "wake up", "alarm"],
     "answers": ["Set Google Maps or Waze to 'arrive by' your start time the night before, since that uses typical "
                 "traffic for that hour, then add 15 to 20 minutes of buffer, plus time to park and walk in. For a 9 "
                 "a.m. meeting with a usual 30-minute drive, leaving around 8 is safe, and check the live map again "
                 "before you go."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.commute.train_or_drive",
     "any": _QUICK + _RAILS + _CAR,
     "also": [_QUICK, _RAILS, _CAR,
              ["rush hour", "traffic", "downtown", "city center", "the city", "commute", "work", "peak"]],
     "not": ["cheaper", "cost", "costs", "money", "airport", "road trip", "cross country", "kids", "dog"],
     "answers": ["At rush hour the train usually wins for getting downtown: it runs on its own tracks, so it doesn't "
                 "slow down when the roads jam, and you skip hunting for parking. Driving is only quicker when the "
                 "station is far from your start or finish or the trip needs a transfer; compare both in Google Maps "
                 "with your real departure time set."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.parking.book_ahead",
     "any": ["book parking", "booking parking", "reserve parking", "reserving parking", "prebook", "pre book",
             "parking ahead", "parking in advance", "book a spot", "reserve a spot", "book a parking", "reserve a parking",
             "spothero", "parkwhiz", "justpark", "parking app", "parking apps"],
     "also": [["cheaper", "cheap", "cheapest", "save", "saves", "worth", "worth it", "deal", "deals", "price",
               "prices", "cost", "how", "should i", "better", "good idea"]],
     "not": ["airport shuttle", "hotel", "campsite", "camping", "restaurant", "table"],
     "answers": ["Usually yes: apps like SpotHero and ParkWhiz sell garage and lot spaces ahead of time, often well "
                 "below the drive-up rate, and they guarantee you a space on busy nights like concerts and games. "
                 "Check the garage's entry and exit hours and its height limit, and book a spot a short walk away "
                 "rather than right next to the venue, where prices and exit traffic are worst."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.road.state_speed_limits",
     "any": _LIMIT + _STATES,
     "also": [_LIMIT, _STATES],
     "not": ["school zone", "work zone", "ticket", "tickets", "germany", "autobahn", "europe", "uk", "canada",
             "speeding ticket", "insurance"],
     "answers": ["Limits vary a lot by state: most rural interstates are 65 to 70 mph in the East, while much of the "
                 "West posts 75 or 80, "
                 "and Texas has one toll road at 85. Limits drop to 55 or 65 around big cities and lower in work zones, "
                 "where fines often double, and a new limit sign usually appears soon after the state line; Waze and "
                 "Google Maps show the current one."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.transit.monthly_pass_worth",
     "any": _PASS + _WORTH,
     "also": [_PASS, _WORTH],
     "not": ["gym", "museum", "ski", "park pass", "disney", "netflix", "spotify"],
     "answers": ["Divide the pass price by a single fare: if you'll ride more often than that in a month, it pays "
                 "off. Commuting there and back five days a week is about 40 trips, so a monthly pass nearly always "
                 "wins for daily riders, and it covers your weekend trips too. Ask your employer about pre-tax "
                 "commuter benefits, and check whether your system already caps fares when you tap a card."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.subway.hours",
     "any": ["how late", "what time does", "what time do", "run until", "runs until", "open until", "last train",
             "stop running", "stops running", "close", "closes", "closing time", "shut down", "all night",
             "24 hours", "24 7", "overnight", "first train", "start running"],
     "also": [_SUBWAY, ["how late", "what time", "until", "last train", "stop running", "stops running", "close",
                        "closes", "closing", "shut down", "all night", "24 hours", "24 7", "overnight", "first train",
                        "start running", "night", "nights", "weeknight", "weeknights"]],
     "not": ["bus", "buses", "station close to", "close to", "closest", "close by", "doors close", "safe", "safety",
             "dangerous", "sleep on", "sleeper", "amtrak", "train ticket", "cars close"],
     "answers": ["Most metros run from about 5 or 6 a.m. until midnight or 1 a.m., a little later on Friday and "
                 "Saturday nights. New York's subway runs 24/7, and London's Night Tube and some other cities run "
                 "certain lines all night on weekends; your transit app shows your line's last train, and night "
                 "buses usually take over after it."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.which_side",
     "any": ["which side", "what side", "right side", "wrong side", "side of the street", "side of the road",
             "which direction", "right direction", "wrong direction", "right stop", "which stop"],
     "also": [_BUS + ["bus stop", "stop"], ["wait", "waiting", "stand", "catch", "get on", "board", "take"]],
     "not": ["train", "subway", "metro", "platform", "sit", "seat", "drive", "driving"],
     "answers": ["Wait on the side where traffic is heading the way you want to go: in the US and most of Europe "
                 "buses drive on the right, so you board at the stop on your right as you face your direction of "
                 "travel (it's the left in the UK, Japan and Australia). The sign at the stop, or the transit app, "
                 "shows each route's direction or last stop, so check it names the end you're heading toward."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.bus.where_is_it",
     "any": ["where it is", "where my bus is", "where the bus is", "check where", "find out where", "not here",
             "still not here", "has not come", "has not shown up", "did not come", "never came", "never showed",
             "still waiting", "supposed to come", "supposed to be here", "running late", "is late", "late again",
             "minutes late", "mins late", "min late", "always late", "late every", "keeps being late"],
     "also": [_BUS],
     "not": ["school bus", "uber", "lyft", "package", "delivery", "flight", "train", "subway"],
     "answers": ["Open Google Maps, the Transit app or your agency's own app and tap your stop: routes with live "
                 "tracking show where the bus is right now, and a scheduled-only time means it isn't reporting. "
                 "Many stops also have a stop number to text for live arrivals, and the agency's alerts page lists "
                 "detours and cancellations."],
     "ask": "",
     "weight": 0.1},
]
