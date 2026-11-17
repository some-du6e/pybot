"""Countries as flight ends for pybot/modules/routes.py (task #57): "a trip to Australia from the UK, how
long is the flight?" is timed between each country's main long-haul airport city, and the reply names
both cities. FLIGHT_ALIASES stand in only for flights: a drive, train or bus between two countries is
left to other modules. The US has no entry, since its coasts are hours apart and the travel_destinations
flight_time cells give US-origin times by coast, and neither do countries whose name is also a common
word (Turkey, Chile, Georgia, Jordan). No cities or roads of its own."""

CITIES = {}
CORRIDORS = []
ALIASES = {}

FLIGHT_ALIASES = {
    "the uk": "london", "uk": "london", "the u k": "london", "england": "london", "britain": "london",
    "great britain": "london", "the united kingdom": "london", "united kingdom": "london",
    "france": "paris", "japan": "tokyo", "italy": "rome", "spain": "madrid", "germany": "frankfurt",
    "the netherlands": "amsterdam", "netherlands": "amsterdam", "holland": "amsterdam", "ireland": "dublin",
    "portugal": "lisbon", "greece": "athens", "egypt": "cairo", "south africa": "johannesburg", "kenya": "nairobi",
    "the uae": "dubai", "uae": "dubai", "the united arab emirates": "dubai", "qatar": "doha", "india": "delhi",
    "thailand": "bangkok", "malaysia": "kuala lumpur", "the philippines": "manila", "philippines": "manila",
    "south korea": "seoul", "korea": "seoul", "china": "beijing", "australia": "sydney", "new zealand": "auckland",
    "canada": "toronto", "mexico": "mexico city", "colombia": "bogota", "peru": "lima", "brazil": "sao paulo",
    "argentina": "buenos aires", "iceland": "reykjavik", "sweden": "stockholm", "denmark": "copenhagen",
    "the czech republic": "prague", "czech republic": "prague", "czechia": "prague", "austria": "vienna",
    "switzerland": "zurich", "israel": "tel aviv",
}
