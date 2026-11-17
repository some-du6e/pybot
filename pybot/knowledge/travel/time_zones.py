"""UTC offsets for the places in places_*.py, for two-place time asks ("What's the time difference
between Tokyo and Paris?"), which modules/travel_destinations.py answers by comparing January and July.

OFFSETS maps a place id to (standard UTC offset in hours, daylight saving rule):
    None     no daylight saving
    "north"  one hour ahead from about March to October/November (US, Canada, Europe, Egypt)
    "south"  one hour ahead from about October to April (Sydney, Melbourne, New Zealand)
A place spanning several zones takes its main city's. NAME_OFFSETS overrides a place for a city
name that sits in another zone ("vancouver" is a name of canada)."""

OFFSETS = {
    "uk": (0, "north"), "london": (0, "north"), "scotland": (0, "north"), "ireland": (0, "north"),
    "portugal": (0, "north"), "iceland": (0, None),
    "france": (1, "north"), "paris": (1, "north"), "italy": (1, "north"), "rome": (1, "north"),
    "venice": (1, "north"), "florence": (1, "north"), "spain": (1, "north"), "barcelona": (1, "north"),
    "madrid": (1, "north"), "amsterdam": (1, "north"), "germany": (1, "north"), "switzerland": (1, "north"),
    "prague": (1, "north"), "croatia": (1, "north"), "europe": (1, "north"), "morocco": (1, None),
    "greece": (2, "north"), "egypt": (2, "north"), "south_africa": (2, None), "istanbul": (3, None),
    "safari": (3, None), "dubai": (4, None), "maldives": (5, None), "india": (5.5, None),
    "thailand": (7, None), "vietnam": (7, None), "china": (8, None), "singapore": (8, None), "bali": (8, None),
    "japan": (9, None), "tokyo": (9, None), "kyoto": (9, None), "osaka": (9, None), "hiroshima": (9, None),
    "korea": (9, None), "australia": (10, "south"), "great_barrier_reef": (10, None),
    "new_zealand": (12, "south"),
    "nyc": (-5, "north"), "washington_dc": (-5, "north"), "miami": (-5, "north"), "disney_world": (-5, "north"),
    "canada": (-5, "north"), "cancun": (-5, None), "peru": (-5, None), "caribbean": (-4, None),
    "chicago": (-6, "north"), "new_orleans": (-6, "north"), "mexico": (-6, None), "mexico_city": (-6, None),
    "costa_rica": (-6, None), "yellowstone": (-7, "north"), "grand_canyon": (-7, None), "banff": (-7, "north"),
    "los_angeles": (-8, "north"), "san_francisco": (-8, "north"), "las_vegas": (-8, "north"),
    "yosemite": (-8, "north"), "alaska": (-9, "north"), "hawaii": (-10, None), "maui": (-10, None),
    "oahu": (-10, None), "kauai": (-10, None), "big_island": (-10, None),
}

NAME_OFFSETS = {
    "vancouver": (-8, "north"), "jamaica": (-5, None), "bahamas": (-5, "north"), "turks and caicos": (-5, "north"),
    "perth": (8, None), "brisbane": (10, None), "cairns": (10, None), "cape town": (2, None),
    "johannesburg": (2, None), "kenya": (3, None), "tanzania": (3, None), "botswana": (2, None),
    "namibia": (2, None), "zambia": (2, None), "zimbabwe": (2, None), "victoria falls": (2, None),
}

# Names that only matter for time asks: US states, Canadian provinces, the coasts, the zones themselves
# and big cities the places tables don't have ("I'm in California. What's the time difference with New
# York?"). They pair with a place, or with each other, in a time-difference ask and nowhere else.
ZONES = {
    "california": (-8, "north"), "oregon": (-8, "north"), "washington state": (-8, "north"), "nevada": (-8, "north"),
    "seattle": (-8, "north"), "san diego": (-8, "north"), "british columbia": (-8, "north"),
    "west coast": (-8, "north"), "pacific time": (-8, "north"),
    "arizona": (-7, None), "phoenix": (-7, None), "colorado": (-7, "north"), "denver": (-7, "north"),
    "utah": (-7, "north"), "salt lake city": (-7, "north"), "alberta": (-7, "north"), "calgary": (-7, "north"),
    "mountain time": (-7, "north"),
    "texas": (-6, "north"), "houston": (-6, "north"), "dallas": (-6, "north"), "austin": (-6, "north"),
    "illinois": (-6, "north"), "minnesota": (-6, "north"), "wisconsin": (-6, "north"), "missouri": (-6, "north"),
    "tennessee": (-6, "north"), "nashville": (-6, "north"), "central time": (-6, "north"),
    "florida": (-5, "north"), "georgia state": (-5, "north"), "atlanta": (-5, "north"), "boston": (-5, "north"),
    "massachusetts": (-5, "north"), "philadelphia": (-5, "north"), "pennsylvania": (-5, "north"),
    "new jersey": (-5, "north"), "ohio": (-5, "north"), "michigan": (-5, "north"), "detroit": (-5, "north"),
    "north carolina": (-5, "north"), "virginia": (-5, "north"), "toronto": (-5, "north"),
    "montreal": (-5, "north"), "ontario": (-5, "north"), "quebec": (-5, "north"), "east coast": (-5, "north"),
    "eastern time": (-5, "north"), "puerto rico": (-4, None),
}

# How a place reads in an answer, when its matched name will not do ("nyc", "uk").
DISPLAY = {"west coast": "the West Coast", "east coast": "the East Coast", "pacific time": "Pacific Time",
           "mountain time": "Mountain Time", "central time": "Central Time", "eastern time": "Eastern Time",
           "washington state": "Washington State", "georgia state": "Georgia", "nyc": "New York", "big apple": "New York", "manhattan": "New York", "uk": "the UK",
           "united kingdom": "the UK", "washington dc": "Washington, DC", "washington d c": "Washington, DC",
           "dc": "Washington, DC", "cdmx": "Mexico City", "nola": "New Orleans", "vegas": "Las Vegas",
           "south korea": "South Korea", "korea": "South Korea", "czech republic": "the Czech Republic",
           "netherlands": "the Netherlands", "maldives": "the Maldives", "caribbean": "the Caribbean",
           "grand canyon": "the Grand Canyon", "great barrier reef": "the Great Barrier Reef",
           "barrier reef": "the Great Barrier Reef", "big island": "the Big Island", "florida keys": "the Florida Keys",
           "riviera maya": "the Riviera Maya", "algarve": "the Algarve", "scottish highlands": "the Scottish Highlands",
           "isle of skye": "the Isle of Skye", "greek islands": "the Greek islands", "whitsundays": "the Whitsundays",
           "whitsunday islands": "the Whitsunday Islands", "canadian rockies": "the Canadian Rockies",
           "dominican republic": "the Dominican Republic", "bahamas": "the Bahamas", "masai mara": "the Masai Mara",
           "maasai mara": "the Maasai Mara", "serengeti": "the Serengeti", "okavango": "the Okavango"}
