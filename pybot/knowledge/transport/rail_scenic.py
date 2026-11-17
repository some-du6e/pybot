"""Scenic train rides (task #564): which route to pick for views, by region or season ("a train
to see fall foliage", "the most scenic train in Europe"), what a named route is like and whether
it is worth it ("Is the Glacier Express worth the money?"), and the two upgrade asks people make
before a long ride: a sleeper cabin over a seat, and first class.

lists/travel_transport.py lists famous train journeys for "what are some famous train trips";
these answer the ask that names a region, a season or a route."""

_TRAIN = ["train", "trains", "train ride", "train rides", "train trip", "train trips", "train route", "train routes",
          "train journey", "train journeys", "railway", "railways", "railroad", "railroads", "rail", "amtrak",
          "via rail", "by train", "by rail", "rail journey", "rail journeys", "rail trip", "rail trips"]
_VIEWS = ["scenic", "scenery", "views", "view", "foliage", "fall colors", "fall colours", "fall color",
          "autumn colors", "autumn colours", "fall leaves", "autumn leaves", "leaf peeping", "leaf peepers",
          "beautiful", "most beautiful", "prettiest", "picturesque", "breathtaking", "stunning",
          "sightseeing", "landscape", "landscapes"]
_NOT_SCENIC = ["subway", "subways", "metro", "underground", "tube", "model train", "model trains", "toy train",
               "toy trains", "train set", "train sets", "lego", "thomas", "puppy", "dog", "dogs", "marathon",
               "workout", "station", "stations", "high speed", "bullet train", "cheapest", "cheap", "tickets"]


_REGIONS = [
    (("switzerland", "swiss", "alps", "zermatt", "st moritz", "interlaken", "lucerne"),
     "Switzerland has the most famous ones: the Glacier Express from Zermatt to St. Moritz (about 8 hours over 291 "
     "bridges and the Oberalp Pass), the Bernina Express from Chur over the Alps to Tirano in Italy (about 4 hours, "
     "a UNESCO-listed line), and the GoldenPass line from Montreux to Interlaken past lakes and vineyards. A Swiss "
     "Travel Pass covers the fares; the panoramic trains need a seat reservation."),
    (("norway", "norwegian", "scandinavia", "fjord", "fjords", "bergen", "oslo"),
     "In Norway, ride the Bergen Line from Oslo to Bergen (about 7 hours across the snowy Hardangervidda plateau) "
     "and change at Myrdal for the Flam Railway, which drops some 860 m in an hour past waterfalls to the head of a "
     "fjord. Book the Flam train ahead in summer and sit on the left going down."),
    (("scotland", "scottish", "highlands", "uk", "britain", "england", "wales", "ireland"),
     "Britain's best is the West Highland Line from Glasgow to Fort William and Mallaig, across Rannoch Moor and the "
     "Glenfinnan Viaduct from the Harry Potter films; in summer the Jacobite steam train runs the last stretch. The "
     "Settle to Carlisle line in northern England and the Cambrian Coast line in Wales are lovely too."),
    (("canada", "canadian", "canadian rockies", "banff", "jasper", "vancouver"),
     "In Canada the Rocky Mountaineer runs from Vancouver to Banff or Jasper over two days, all in daylight with a "
     "hotel night in Kamloops; it's a splurge, often well over $1,500 a person. VIA Rail's Canadian crosses the "
     "Rockies from Vancouver to Toronto in four nights for less, with sleeper cabins and a glass-domed car."),
    (("europe", "european", "italy", "france", "germany", "austria", "portugal", "spain"),
     "Europe's standouts are Switzerland's Glacier and Bernina Express over the Alps, Norway's Bergen Line and Flam "
     "Railway, Scotland's West Highland Line, Austria's Semmering railway and Portugal's Douro line along the "
     "vineyards from Porto. A Eurail pass covers most of them; the Swiss panoramic trains need a seat reservation."),
    (("japan", "japanese", "india", "peru", "machu picchu", "asia", "south america", "africa", "australia"),
     "Famous ones beyond Europe and North America include India's Darjeeling Himalayan toy train, Peru's train from "
     "Cusco to Machu Picchu along the Urubamba gorge, Japan's Kurobe Gorge railway and coastal Gono Line, and "
     "Australia's Ghan from Adelaide to Darwin through the outback."),
    (("foliage", "fall colors", "fall colours", "fall color", "autumn colors", "autumn colours", "fall leaves",
      "autumn leaves", "leaf peeping", "leaf peepers", "october", "autumn", "fall"),
     "For fall color, Amtrak's Adirondack is the classic: about 11 hours from New York City to Montreal up the "
     "Hudson Valley and along Lake Champlain, best in early to mid October (sit on the left heading north for the "
     "river). The Vermonter and the Ethan Allen Express cross Vermont's hills, and shorter excursion trains like "
     "New Hampshire's Conway Scenic Railroad make a relaxed day trip."),
    (("in the us", "the us", "usa", "u s", "united states", "america", "american", "west", "western", "colorado", "california",
      "alaska", "pacific", "coast", "cross country", "across the country", "amtrak"),
     "The California Zephyr is Amtrak's showpiece: Chicago to the San Francisco Bay over two nights, through the "
     "Colorado Rockies and the Sierra Nevada, with the best views between Denver and Salt Lake City. The Coast "
     "Starlight (Seattle to Los Angeles along the Pacific) and the Empire Builder past Glacier National Park are "
     "close seconds; book a roomette for a bed and included meals."),
]
_GENERAL = ("Top picks are the California Zephyr across the Rockies and Sierra Nevada in the US, the Glacier Express "
            "through the Swiss Alps, the Rocky Mountaineer in Canada, Norway's Flam Railway down to a fjord and "
            "Scotland's West Highland Line over the Glenfinnan Viaduct. For a shorter trip, a local heritage steam "
            "railway makes a relaxed day out.")


def _scenic(turn, ctx):
    for words, answer in _REGIONS:
        if turn.has_any(words):
            return answer
    return _GENERAL


_ROUTES = [
    (("glacier express",),
     "The Glacier Express runs about 8 hours between Zermatt and St. Moritz in panoramic cars, over 291 bridges and "
     "the 2,033 m Oberalp Pass. It's worth it if a slow, comfortable day of Alpine views appeals; if that sounds "
     "long, ride one section such as Brig to Andermatt. A Swiss Travel Pass covers the fare, but the seat "
     "reservation costs extra, so book it early for summer."),
    (("bernina express",),
     "The Bernina Express climbs from Chur or St. Moritz over the Bernina Pass to Tirano in Italy in about 4 hours, "
     "past glaciers, the Brusio spiral viaduct and the Landwasser Viaduct, on a UNESCO-listed line. It's shorter "
     "and more dramatic than the Glacier Express; regular regional trains run the same track without the "
     "reservation fee if you'd rather open a window."),
    (("rocky mountaineer",),
     "The Rocky Mountaineer is a daylight-only luxury train from Vancouver to Banff or Jasper: two days with a hotel "
     "night in Kamloops, meals served at your seat and glass-domed cars in the top class. It's pricey, often well "
     "over $1,500 a person, so it's worth it as a special trip; VIA Rail's Canadian sees similar scenery for less."),
    (("california zephyr", "zephyr"),
     "The California Zephyr runs daily from Chicago to Emeryville, across the bay from San Francisco, in about 51 "
     "hours (two nights), through the Colorado Rockies, Glenwood Canyon and the Sierra Nevada. The stretch from "
     "Denver to Salt Lake City is the most scenic; a roomette gives you a bed and includes meals in the dining car."),
    (("coast starlight",),
     "The Coast Starlight runs daily between Seattle and Los Angeles in about 35 hours, past the Cascades and Mount "
     "Shasta, with the Pacific shoreline north of Santa Barbara as the highlight; sit on the right heading south "
     "for the ocean. The sightseer lounge car has big windows for everyone."),
    (("empire builder",),
     "The Empire Builder runs from Chicago to Seattle or Portland in about 46 hours (two nights), along the "
     "Mississippi and across the plains to the edge of Glacier National Park, with stops at East and West Glacier "
     "for park visits in summer."),
    (("flam railway", "flam line", "flamsbana"),
     "The Flam Railway runs 20 km from Myrdal on the Oslo to Bergen line down to Flam on a fjord, dropping about "
     "860 m in an hour through tunnels and past waterfalls, with a photo stop at the Kjosfossen falls. Book ahead "
     "in summer, and combine it with a fjord cruise to Gudvangen for the classic Norway in a Nutshell loop."),
    (("west highland line", "jacobite", "hogwarts express", "glenfinnan"),
     "The West Highland Line runs from Glasgow to Fort William (about 4 hours) and on to Mallaig, across Rannoch "
     "Moor and over the Glenfinnan Viaduct. In summer the Jacobite steam train, the real Hogwarts Express, runs "
     "Fort William to Mallaig; book months ahead, and sit on the left going to Mallaig for the viaduct."),
]


def _route(turn, ctx):
    for words, answer in _ROUTES:
        if turn.has_any(words):
            return answer
    return _GENERAL


_NAMED = ["glacier express", "bernina express", "rocky mountaineer", "california zephyr", "zephyr", "coast starlight",
          "empire builder", "flam railway", "flam line", "flamsbana", "west highland line", "jacobite",
          "hogwarts express"]
_SLEEPER = ["sleeper", "sleepers", "sleeper cabin", "sleeper cabins", "sleeper car", "sleeper cars", "roomette",
            "roomettes", "bedroom", "berth", "berths", "couchette", "couchettes", "private cabin", "cabin",
            "compartment", "sleeping car"]

ENTRIES = [
    {"id": "transport.rail.scenic_routes",
     "any": _VIEWS + _TRAIN,
     "also": [_VIEWS, _TRAIN],
     "not": _NOT_SCENIC + ["window seat", "which side", "seat"],
     "answers": [_scenic],
     "ask": ""},
    {"id": "transport.rail.named_scenic_route",
     "any": _NAMED + ["train", "trains", "ride", "trip", "worth", "worth it", "how long", "book", "booking"],
     "also": [_NAMED],
     "not": ["lego", "model", "toy"],
     "answers": [_route],
     "ask": "",
     "weight": 0.2},
    {"id": "transport.rail.sleeper_worth_it",
     "any": _SLEEPER,
     "also": [["worth", "worth it", "pay extra", "paying extra", "pay more", "paying more", "the extra", "splurge",
               "upgrade", "instead of a seat", "or a seat", "regular seat", "a seat", "coach seat", "sit up",
               "sitting up"],
              ["train", "trains", "overnight", "night train", "amtrak", "rail"]],
     "not": ["cruise", "ship", "ferry", "plane", "flight", "sofa", "couch", "toddler", "baby"],
     "answers": ["Usually yes on a ride that runs through the night: a cabin or roomette gives you a flat bed, a door "
                 "that locks and some privacy, so you actually sleep and can skip a hotel night. A seat is fine if "
                 "you sleep anywhere or the trip is short; in Europe a shared couchette is the cheaper middle "
                 "ground, and on Amtrak's long routes a roomette includes your meals."],
     "ask": "",
     "weight": 0.1},
    {"id": "transport.rail.first_class_worth_it",
     "any": ["first class", "business class", "premium class", "1st class"],
     "also": [["worth", "worth it", "pay extra", "paying extra", "pay more", "the extra", "splurge", "upgrade"],
              ["train", "trains", "amtrak", "acela", "eurostar", "rail", "railway"]],
     "not": ["flight", "flights", "plane", "airline", "airlines", "fly", "flying"],
     "answers": ["On a long or busy route it often is: you get a wider reserved seat, a quieter car, more room for "
                 "bags and often a drink or meal, and booked early it can cost only a little more than standard. "
                 "For a short commute-length hop, standard class is fine."],
     "ask": "",
     "weight": 0.1},
]
