"""Train times between well-known city pairs, for pybot/modules/routes.py ("How long is the train
from New York to Washington?"), plus the rail cities routes.py lacks (task #147).

RAIL: (city key, city key, text). The text holds {a} and {b}, filled with the cities in the order
the user named them, so it must read the same both ways. Times are typical scheduled times on the
fastest regular trains, rounded; pairs not listed get no train answer (routes stays quiet rather
than giving a drive time to someone taking the train). CORRIDORS is empty: this module only adds
cities and aliases to the routes data."""

CITIES = {
    "brussels": ("Brussels", 50.85, 4.35, "Belgium", True),
    "edinburgh": ("Edinburgh", 55.95, -3.19, "the UK", True),
    "lyon": ("Lyon", 45.76, 4.84, "France", True),
    "milan": ("Milan", 45.46, 9.19, "Italy", True),
    "florence italy": ("Florence", 43.77, 11.26, "Italy", True),
    "venice italy": ("Venice", 45.44, 12.32, "Italy", True),
    "naples italy": ("Naples", 40.85, 14.27, "Italy", True),
    "kyoto": ("Kyoto", 35.01, 135.77, "Japan", True),
    "busan": ("Busan", 35.18, 129.08, "South Korea", True),
}

# Bare "naples" stays unmatched: Naples, Florida is a routes city too.
ALIASES = {"florence": "florence italy", "venice": "venice italy", "milano": "milan", "firenze": "florence italy",
           "venezia": "venice italy"}

CORRIDORS = []

RAIL = [
    ("new york", "washington dc", "By train, {a} to {b} takes about 3 to 3.5 hours on Amtrak's Northeast Regional, or "
                                  "about 2 hours 45 minutes on the faster Acela, between Penn Station and Union Station, "
                                  "downtown to downtown."),
    ("new york", "boston", "By train, {a} to {b} takes about 3.5 to 4 hours on Amtrak's Acela, or about 4 to 4.5 hours on "
                           "the Northeast Regional, between Penn Station and Boston's South Station."),
    ("new york", "philadelphia", "By train, {a} to {b} takes about 1 hour 15 minutes to 1.5 hours on Amtrak, or about 2 "
                                 "hours on cheaper NJ Transit and SEPTA commuter trains with a change in Trenton."),
    ("philadelphia", "washington dc", "By train, {a} to {b} takes about 1 hour 45 minutes to 2 hours on Amtrak's "
                                      "Northeast Regional or Acela."),
    ("boston", "washington dc", "By train, {a} to {b} takes about 6.5 to 7 hours on Amtrak's Acela and about 8 hours on "
                                "the Northeast Regional, so many people fly, though the train runs downtown to downtown."),
    ("new york", "chicago", "By train, {a} to {b} takes about 19 to 20 hours overnight on Amtrak's Lake Shore Limited, so "
                            "most people fly, which takes about 2.5 hours."),
    ("new york", "montreal", "By train, {a} to {b} takes about 11 hours on Amtrak's Adirondack, a scenic ride along the "
                             "Hudson River and Lake Champlain."),
    ("chicago", "denver", "By train, {a} to {b} takes about 18 to 19 hours on Amtrak's California Zephyr, which runs "
                          "once a day and continues through the Rockies to the Bay Area."),
    ("chicago", "los angeles", "By train, {a} to {b} takes about 43 hours, two nights, on Amtrak's Southwest Chief "
                               "through Kansas, New Mexico and Arizona."),
    ("chicago", "seattle", "By train, {a} to {b} takes about 46 hours, two nights, on Amtrak's Empire Builder across the "
                           "northern plains and Glacier National Park."),
    ("chicago", "new orleans", "By train, {a} to {b} takes about 19 hours overnight on Amtrak's City of New Orleans."),
    ("chicago", "detroit", "By train, {a} to {b} takes about 5.5 hours on Amtrak's Wolverine."),
    ("chicago", "washington dc", "By train, {a} to {b} takes about 17 to 18 hours overnight on Amtrak, by way of "
                                 "Pittsburgh."),
    ("new york", "miami", "By train, {a} to {b} takes about 27 to 30 hours on Amtrak's Silver Meteor, with one night on "
                          "board."),
    ("new york", "toronto", "By train, {a} to {b} takes about 12.5 hours on Amtrak and VIA Rail's Maple Leaf, including "
                            "the border stop at Niagara Falls."),
    ("los angeles", "seattle", "By train, {a} to {b} takes about 35 hours on Amtrak's Coast Starlight, one of its most "
                               "scenic routes."),
    ("chicago", "milwaukee", "By train, {a} to {b} takes about 1.5 hours on Amtrak's Hiawatha, which runs several times "
                             "a day."),
    ("chicago", "st louis", "By train, {a} to {b} takes about 5 to 5.5 hours on Amtrak's Lincoln Service."),
    ("los angeles", "san diego", "By train, {a} to {b} takes about 3 hours on Amtrak's Pacific Surfliner, which runs along "
                                 "the coast."),
    ("los angeles", "san francisco", "There's no fast train yet: Amtrak's Coast Starlight takes about 11 hours between Los "
                                     "Angeles and the Bay Area (Oakland), so most people fly, about 1.5 hours, or drive "
                                     "about 6. California's high-speed line is still being built."),
    ("seattle", "portland or", "By train, {a} to {b} takes about 3.5 hours on Amtrak Cascades, often as quick as driving "
                               "in traffic."),
    ("seattle", "vancouver", "By train, {a} to {b} takes about 4 hours on Amtrak Cascades, including the border check."),
    ("toronto", "montreal", "By train, {a} to {b} takes about 5 hours on VIA Rail, downtown to downtown."),
    ("toronto", "vancouver", "By train, {a} to {b} takes about four days and four nights on VIA Rail's Canadian, "
                            "which runs a few times a week past lakes, prairies and the Rockies, with sleeper "
                            "cabins and dome cars."),
    ("london", "paris", "By train, {a} to {b} takes about 2 hours 20 minutes on the Eurostar between St Pancras and the "
                        "Gare du Nord, city center to city center; arrive about an hour early for passport checks."),
    ("london", "brussels", "By train, {a} to {b} takes about 2 hours on the Eurostar from London St Pancras."),
    ("london", "amsterdam", "By train, {a} to {b} takes about 4 hours on the direct Eurostar from London St Pancras."),
    ("london", "edinburgh", "By train, {a} to {b} takes about 4.5 hours on LNER from King's Cross, along the east coast."),
    ("paris", "brussels", "By train, {a} to {b} takes about 1 hour 25 minutes on the high-speed Eurostar."),
    ("paris", "amsterdam", "By train, {a} to {b} takes about 3 hours 20 minutes on the high-speed Eurostar."),
    ("paris", "lyon", "By train, {a} to {b} takes about 2 hours on the TGV."),
    ("paris", "zurich", "By train, {a} to {b} takes about 4 hours on the TGV Lyria."),
    ("paris", "barcelona", "By train, {a} to {b} takes about 6.5 hours on the direct high-speed TGV."),
    ("madrid", "barcelona", "By train, {a} to {b} takes about 2.5 to 3 hours on high-speed trains like Renfe's AVE, Iryo "
                            "or Ouigo, city center to city center."),
    ("berlin", "munich", "By train, {a} to {b} takes about 4 to 4.5 hours on Deutsche Bahn's ICE high-speed trains."),
    ("berlin", "frankfurt", "By train, {a} to {b} takes about 4 hours on Deutsche Bahn's ICE."),
    ("berlin", "amsterdam", "By train, {a} to {b} takes about 6 hours on the direct InterCity."),
    ("berlin", "prague", "By train, {a} to {b} takes about 4 to 4.5 hours, along the scenic Elbe valley."),
    ("munich", "vienna", "By train, {a} to {b} takes about 4 hours on Austria's Railjet."),
    ("vienna", "prague", "By train, {a} to {b} takes about 4 hours."),
    ("rome", "florence italy", "By train, {a} to {b} takes about 1.5 hours on high-speed Frecciarossa or Italo trains."),
    ("rome", "milan", "By train, {a} to {b} takes about 3 hours on high-speed Frecciarossa or Italo trains."),
    ("rome", "venice italy", "By train, {a} to {b} takes about 4 hours on high-speed trains, arriving at Venezia Santa "
                             "Lucia on the Grand Canal."),
    ("rome", "naples italy", "By train, {a} to {b} takes about 1 hour 10 minutes on high-speed trains."),
    ("florence italy", "venice italy", "By train, {a} to {b} takes about 2 hours on high-speed trains."),
    ("florence italy", "milan", "By train, {a} to {b} takes about 2 hours on high-speed trains."),
    ("milan", "venice italy", "By train, {a} to {b} takes about 2.5 hours."),
    ("tokyo", "osaka", "By bullet train, {a} to {b} takes about 2.5 hours on the Nozomi shinkansen, with trains every few "
                       "minutes."),
    ("tokyo", "kyoto", "By bullet train, {a} to {b} takes about 2 hours 15 minutes on the Nozomi shinkansen."),
    ("osaka", "kyoto", "By train, {a} to {b} takes about 15 minutes by shinkansen from Shin-Osaka, or about 30 minutes on "
                       "JR's Special Rapid from Osaka Station."),
    ("beijing", "shanghai", "By train, {a} to {b} takes about 4.5 to 6 hours on China's high-speed trains, the fastest "
                            "running at 350 km/h."),
    ("seoul", "busan", "By train, {a} to {b} takes about 2.5 hours on the KTX high-speed train."),
]
