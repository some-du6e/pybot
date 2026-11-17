"""Road trips without two named cities (task #57): the cross-country routes and how long the drive takes,
the West Coast, the East Coast, Route 66, and staying awake at the wheel.

routes.py answers "from A to B" for known cities, and lists/travel_transport.py lists famous road trips
("What are some good road trips?"). These entries answer which road to take or how long it is when
the trip is a region or a famous route, so each needs a route or time word as well as the region."""

ROUTE = ["route", "routes", "which road", "what road", "main road", "best road", "roads", "highway", "highways",
         "interstate", "interstates", "freeway", "which way", "best way", "way to go", "way to drive", "path"]
TIME = ["how long", "how many days", "how many hours", "how much time", "how far", "how many miles", "distance"]
DRIVE = ["road trip", "road trips", "drive", "driving", "drove", "car", "rv", "motorcycle"]

ENTRIES = [
    {"id": "transport.road_trip.cross_country_route",
     "any": ["cross country", "across the us", "across the united states", "across america", "across the country",
             "coast to coast", "across the states"],
     "also": [ROUTE, DRIVE],
     "not": ["fly", "flight", "flights", "train", "amtrak", "bus", "greyhound", "movers", "ship my car",
             "canada", "australia", "europe", "skiing", "running", "race", "team"],
     "answers": ["The classic cross-country routes are I-80 from New York to San Francisco (about 2,900 miles, the most "
                 "direct), I-40 from North Carolina to California, which follows much of old Route 66 past the Grand "
                 "Canyon, and I-10 across the southern states from Florida to Los Angeles, the best bet in winter. I-90 "
                 "from Boston to Seattle is the northern option for summer."],
     "ask": "Which coast are you starting from?"},
    {"id": "transport.road_trip.cross_country_time",
     "any": ["cross country", "across the us", "across the united states", "across america", "across the country",
             "coast to coast", "across the states"],
     "also": [TIME, DRIVE],
     "not": ["fly", "flight", "flights", "train", "amtrak", "bus", "greyhound", "movers", "ship my car", "canada",
             "australia", "europe", "skiing", "running", "race"],
     "answers": ["Driving coast to coast in the US is about 2,800 to 3,000 miles, or 40 to 45 hours behind the wheel, so "
                 "most people take 5 to 7 days at 6 to 8 hours a day; two weeks leaves time for stops like the Grand "
                 "Canyon or Yellowstone. Gas for a typical car runs roughly $300 to $500."],
     "ask": ""},
    {"id": "transport.road_trip.west_coast",
     "any": ["west coast", "pacific coast highway", "pch", "highway 1", "pacific coast", "california coast",
             "coast of california", "oregon coast", "highway 101", "us 101", "route 1"],
     "also": [ROUTE + TIME, DRIVE + ["pacific coast highway", "pch", "highway 1", "highway 101", "us 101", "route 1"]],
     "not": ["east coast", "fly", "flight", "flights", "train", "amtrak", "cruise", "beach house", "weather"],
     "answers": ["For the views, take the Pacific Coast Highway: California's Highway 1 and US-101 hug the coast from San "
                 "Diego through Big Sur and the redwoods into Oregon and Washington. I-5 runs inland and is far faster, "
                 "about 1,250 miles from San Diego to Seattle, so many people mix the two. Drive it north to south to "
                 "keep the ocean on your side of the road."],
     "ask": "How many days do you have?"},
    {"id": "transport.road_trip.east_coast",
     "any": ["east coast", "eastern seaboard", "atlantic coast"],
     "also": [ROUTE + TIME, DRIVE],
     "not": ["west coast", "fly", "flight", "flights", "train", "amtrak", "cruise", "hurricane", "weather"],
     "answers": ["I-95 is the main East Coast route, about 1,900 miles from Maine to Miami through Boston, New York, "
                 "Philadelphia, Washington and Savannah, roughly 30 hours of driving. For a slower, prettier trip, mix in "
                 "US-1 along the coast, Virginia's Skyline Drive and the Blue Ridge Parkway, or North Carolina's Outer "
                 "Banks."],
     "ask": "How many days do you have?"},
    {"id": "transport.road_trip.route_66",
     "any": ["route 66", "route sixty six", "us 66", "mother road"],
     "answers": ["Route 66 ran about 2,400 miles from Chicago to Santa Monica through eight states: Illinois, Missouri, "
                 "Kansas, Oklahoma, Texas, New Mexico, Arizona and California. It was decommissioned in 1985, but about "
                 "85% is still drivable as Historic Route 66, and most people take about two weeks to enjoy the diners, "
                 "motels and small towns along the way."],
     "ask": ""},
    {"id": "transport.road_trip.stay_awake",
     "any": ["stay awake", "staying awake", "keep awake", "keep me awake", "stay alert", "staying alert", "falling asleep",
             "fall asleep", "drowsy", "sleepy", "tired", "fatigue", "fatigued", "nodding off", "dozing off", "doze off",
             "nod off"],
     "also": [["while driving", "when driving", "when i drive", "while i drive", "at the wheel", "behind the wheel",
               "road trip", "road trips", "long drive", "long drives", "night drive", "driving at night", "the drive",
               "on the highway", "driving long", "long distance driving", "drive long"]],
     "not": ["passenger", "after driving", "baby", "babies", "toddler", "kid", "kids", "dog", "dogs", "cat", "puppy",
             "in the car seat"],
     "answers": ["Get a full night's sleep before you set off, share the driving and stop every 2 hours, and avoid driving "
                 "between about 2 and 6 am, when the body is sleepiest. Coffee helps for a while, and a 20-minute nap at "
                 "a rest stop helps more; if you're yawning, drifting or missing exits, pull over, since loud music and "
                 "an open window don't really work."],
     "ask": "",
     "weight": 0.1},
]
