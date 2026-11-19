"""Picks among transport, scenic trains, parks, continents, oceans, planets, countries,
mountains and rivers."""

_TRANSIT = ["bus", "buses", "transit", "transport", "transportation", "commute", "commuting", "tram", "trams"]
_RAIL = ["train", "trains", "rail", "railway", "route", "routes", "journey", "journeys"]
_PARKS = ["park", "parks", "national park", "national parks"]
_CONTINENT = ["continent", "continents"]
_OCEAN = ["ocean", "oceans"]
_PLANET = ["planet", "planets", "solar system"]
_COUNTRY = ["country", "countries", "nation", "nations"]
_RIVER = ["river", "rivers"]

PICKS = [
    {"id": "travel.transit.subway",
     "domain": ["public transport", "public transportation", "public transit", "transit options"],
     "items": ["subway", "subways", "metro", "metros", "underground", "tube"],
     "with": _TRANSIT,
     "traits": ["fastest", "rush", "traffic", "reliable"],
     "answers": ["The subway or metro is usually the fastest way around a city: it runs on its own tracks with no "
                 "traffic and comes every few minutes at rush hour. Buses reach more stops but get stuck in "
                 "traffic, so they're usually slower."]},
    {"id": "travel.transit.train",
     "domain": ["public transport", "public transportation", "public transit", "transit options"],
     "items": ["train", "trains", "commuter rail", "commuter train"],
     "with": ["bus", "buses", "commute", "commuting", "transit", "transport", "transportation"],
     "traits": ["fastest", "comfortable", "reliable"],
     "answers": ["The train is usually faster: it runs on its own tracks with no traffic and makes fewer stops, "
                 "while a bus gets caught in the same jams as cars. Buses are often cheaper and stop closer to "
                 "where you're going."]},
    {"id": "travel.transit.bus",
     "domain": ["public transport", "public transportation", "public transit", "transit options"],
     "items": ["bus", "buses"], "with": _TRANSIT + _RAIL,
     "traits": ["cheapest"],
     "answers": ["The bus is usually the cheapest: fares are often lower than the train, day and weekly passes "
                 "cut the cost further, and routes reach more neighborhoods, though it's slower in traffic."]},

    {"id": "travel.rail.rocky_mountaineer",
     "domain": ["scenic train", "scenic trains", "train route", "train routes", "rail journey",
                "rail journeys", "train journey", "train journeys", "scenic railway", "scenic railways"],
     "items": ["rocky mountaineer"], "with": _RAIL,
     "traits": ["wildlife", "animal", "bear", "nature", "rockies", "canada"],
     "answers": ["The Rocky Mountaineer is the best for wildlife: it runs through the Canadian Rockies only in "
                 "daylight, and passengers often spot bears, elk, bighorn sheep and bald eagles from the "
                 "glass-domed coaches."]},
    {"id": "travel.rail.glacier_express",
     "domain": ["scenic train", "scenic trains", "train route", "train routes", "rail journey",
                "rail journeys", "train journey", "train journeys", "scenic railway", "scenic railways"],
     "items": ["glacier express"], "with": _RAIL,
     "traits": ["slowest", "alps", "mountain", "scenery", "scenic", "switzerland", "popular"],
     "answers": ["The Glacier Express is the classic for mountain scenery: about eight hours between Zermatt and "
                 "St. Moritz over 291 bridges and through 91 tunnels, which is why it's called the slowest "
                 "express train in the world."]},

    {"id": "travel.parks.smokies",
     "domain": ["national park", "national parks"],
     "items": ["great smoky", "smoky mountains", "smokies"], "with": _PARKS,
     "traits": ["popular"],
     "answers": ["Great Smoky Mountains is the most visited US national park, with more than 12 million visits a "
                 "year, thanks to no entrance fee and its spot within a day's drive of much of the eastern US. "
                 "The Grand Canyon and Zion come next."]},
    {"id": "travel.parks.yellowstone",
     "domain": ["national park", "national parks"],
     "items": ["yellowstone"], "with": _PARKS,
     "traits": ["oldest", "geyser", "wildlife"],
     "answers": ["Yellowstone is the oldest, made the world's first national park in 1872, and it's still a "
                 "favorite for its geysers like Old Faithful, colorful hot springs and wildlife such as bison, "
                 "elk and wolves."]},

    {"id": "geo.continent.asia",
     "domain": ["continent", "continents"],
     "items": ["asia"], "with": _CONTINENT,
     "traits": ["biggest", "populous", "population", "people"],
     "answers": ["Asia is the largest continent, covering about 30% of Earth's land, and it's home to around 4.8 "
                 "billion people, roughly 60% of the world's population. Africa is second in both."]},
    {"id": "geo.continent.australia",
     "domain": ["continent", "continents"],
     "items": ["australia", "oceania"], "with": _CONTINENT,
     "traits": ["smallest"],
     "answers": ["Australia is the smallest continent, about three-quarters the size of Europe, which is the "
                 "second smallest. With the Pacific islands it's often grouped as Oceania."]},
    {"id": "geo.continent.antarctica",
     "domain": ["continent", "continents"],
     "items": ["antarctica"], "with": _CONTINENT,
     "traits": ["coldest", "driest", "windiest", "tallest"],
     "answers": ["Antarctica is the coldest, driest and windiest continent: the lowest temperature ever recorded "
                 "there was -89.2°C (-128.6°F), and its thick ice sheet also makes it the highest continent on "
                 "average."]},
    {"id": "geo.ocean.pacific",
     "domain": ["ocean", "oceans"],
     "items": ["pacific"], "with": _OCEAN,
     "traits": ["biggest", "deepest"],
     "answers": ["The Pacific is the largest and deepest ocean, covering about a third of Earth's surface, more "
                 "than all the land combined, and it holds the deepest point, the Challenger Deep, about "
                 "11,000 m (36,000 ft) down."]},
    {"id": "geo.ocean.arctic",
     "domain": ["ocean", "oceans"],
     "items": ["arctic"], "with": _OCEAN,
     "traits": ["smallest", "shallowest", "coldest"],
     "answers": ["The Arctic Ocean is the smallest and shallowest of the five oceans, and much of it is covered "
                 "by sea ice for most of the year."]},

    {"id": "space.planet.jupiter",
     "domain": ["planet", "planets"],
     "items": ["jupiter"], "with": _PLANET,
     "traits": ["biggest", "heaviest"],
     "answers": ["Jupiter is the biggest planet, more than 11 times as wide as Earth and over twice as massive as "
                 "all the other planets combined. Saturn is second."]},
    {"id": "space.planet.mercury",
     "domain": ["planet", "planets"],
     "items": ["mercury"], "with": _PLANET,
     "traits": ["smallest", "closest", "nearest", "fastest"],
     "answers": ["Mercury is the smallest planet and the closest to the Sun, and it's the fastest too, circling "
                 "the Sun every 88 days."]},
    {"id": "space.planet.venus",
     "domain": ["planet", "planets"],
     "items": ["venus"], "with": _PLANET,
     "traits": ["hottest", "brightest"],
     "answers": ["Venus is the hottest planet, at about 465°C (870°F), even though Mercury is closer to the Sun: "
                 "its thick carbon dioxide atmosphere traps the heat. It's also the brightest planet in our "
                 "sky."]},
    {"id": "space.planet.uranus",
     "domain": ["planet", "planets"],
     "items": ["uranus"], "with": _PLANET,
     "traits": ["coldest"],
     "answers": ["Uranus is the coldest planet, with cloud tops down to about -224°C (-371°F), even colder than "
                 "Neptune, which is farther from the Sun."]},
    {"id": "space.planet.neptune",
     "domain": ["planet", "planets"],
     "items": ["neptune"], "with": _PLANET,
     "traits": ["farthest", "furthest", "windiest"],
     "answers": ["Neptune is the farthest planet from the Sun, about 4.5 billion km (30 times Earth's distance), "
                 "and the windiest, with gusts over 2,000 km/h (1,200 mph)."]},

    {"id": "geo.country.russia", "items": ["russia"], "with": _COUNTRY,
     "traits": ["biggest"],
     "answers": ["Russia is the biggest country, at about 17.1 million square km, nearly twice the size of "
                 "Canada, which is second."]},
    {"id": "geo.country.vatican", "items": ["vatican"], "with": _COUNTRY,
     "traits": ["smallest"],
     "answers": ["Vatican City is the smallest country, under half a square kilometer, entirely inside Rome."]},
    {"id": "geo.country.india", "items": ["india"], "with": _COUNTRY,
     "traits": ["populous", "population", "people"],
     "answers": ["India has the most people, about 1.45 billion, having passed China in 2023."]},
    {"id": "geo.mountain.everest", "items": ["everest"], "with": ["mountain", "mountains", "peak", "peaks"],
     "traits": ["tallest", "biggest"],
     "answers": ["Mount Everest is the highest, at 8,849 m (29,032 ft) above sea level on the Nepal-China border. "
                 "K2 is second, at 8,611 m."]},
    {"id": "geo.river.nile",
     "domain": ["rivers"],
     "items": ["nile"], "with": _RIVER,
     "traits": ["longest"],
     "answers": ["The Nile is usually named the longest river, at about 6,650 km (4,130 miles), though some "
                 "measurements give the Amazon a slight edge; the Amazon carries by far the most water."]},
    {"id": "geo.river.amazon",
     "domain": ["rivers"],
     "items": ["amazon"], "with": _RIVER,
     "traits": ["biggest"],
     "answers": ["The Amazon is the biggest river by far: it carries about a fifth of all the fresh water that "
                 "rivers pour into the oceans, more than the next seven largest rivers combined."]},
    {"id": "hist.wonders.pyramid",
     "domain": ["wonders of the world", "seven wonders", "7 wonders"],
     "items": ["great pyramid", "pyramid of giza", "pyramids"],
     "with": ["wonder", "wonders"],
     "traits": ["oldest", "standing", "surviving"],
     "answers": ["The Great Pyramid of Giza is the oldest of the Seven Wonders of the Ancient World, built around "
                 "2560 BC, and the only one still standing."]},
]
