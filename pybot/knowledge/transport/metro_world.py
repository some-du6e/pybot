"""Metro stations worth a look (task #564): the most beautiful or art-filled stations by city
("Stockholm's metro is like an art gallery, which stations should I see?"), the deepest stations
("Which Kyiv station is so deep?") and the busiest station in the world.

modes_city.py and lists/ answer what a city's subway is, how to ride it and system records
(oldest, longest); these answer asks about single stations."""

_METRO = ["metro", "metros", "subway", "subways", "underground", "tube", "t bana", "tunnelbana", "u bahn",
          "metro station", "metro stations", "subway station", "subway stations", "tube station", "tube stations"]

_ART_CITIES = [
    (("stockholm", "sweden", "swedish"),
     "Stockholm's tunnelbana is called the world's longest art gallery, with art in over 90 of its 100 stations. "
     "Start at T-Centralen, where blue vines climb the cave walls, then see Kungstradgarden's garden grotto, Solna "
     "Centrum's red sky over a painted forest, Stadion's rainbow and Radhuset's bare bedrock. One ticket covers 75 "
     "minutes of hopping, and SL runs free guided art walks in summer."),
    (("moscow",),
     "Moscow's grandest stations are mostly on the Circle Line: Komsomolskaya with its yellow baroque ceiling and "
     "chandeliers, Novoslobodskaya's stained-glass panels, Kiyevskaya's mosaics, Mayakovskaya's Art Deco steel "
     "arches and Ploshchad Revolyutsii, where passengers rub the bronze dog's nose for luck. One fare lets you ride "
     "as long as you stay inside."),
    (("st petersburg", "saint petersburg", "petersburg"),
     "St. Petersburg's metro has palace-like stations too: Avtovo with its glass-clad columns and chandeliers, "
     "Kirovsky Zavod, Narvskaya's carved reliefs and Admiralteyskaya, one of the deepest stations in the world. "
     "They're on the red line south of the center, so one ride covers several."),
    (("naples", "napoli"),
     "Naples has the Art Stations of its metro Line 1: Toledo, with a deep-blue mosaic shaft that feels like being "
     "underwater, is often called Europe's most beautiful station, and Universita's bright pop design, Garibaldi "
     "and Municipio's Roman ruins are close by on the same line."),
    (("munich", "munchen"),
     "Munich's U-Bahn has some striking stations: Westfriedhof under giant colored lamps, Candidplatz in rainbow "
     "colors, the bright orange walls of Marienplatz, and Georg-Brauchle-Ring's mosaic panels, all a few stops "
     "apart on the U1, U3 and U6."),
    (("paris", "france"),
     "In Paris, look for Arts et Metiers on line 11, clad in copper like a Jules Verne submarine, Concorde's "
     "lettered tiles spelling out the Declaration of the Rights of Man, Louvre-Rivoli with museum replicas on the "
     "platform, and the Art Nouveau glass entrances by Hector Guimard at Abbesses and Porte Dauphine."),
    (("kyiv", "kiev", "ukraine"),
     "In Kyiv, see Zoloti Vorota with its Byzantine-style mosaics and chandeliers, Universytet's columns and "
     "busts, and Arsenalna, the deepest station in the world at about 105 m (346 ft), with escalators that take "
     "around five minutes."),
    (("lisbon", "portugal"),
     "Lisbon's metro is full of azulejo tile art: Olaias with its bright colored pillars, Oriente's underwater "
     "tile murals, Parque and the Cidade Universitaria panels by Maria Helena Vieira da Silva."),
    (("montreal", "canada"),
     "Every Montreal metro station was designed by a different architect: see Champ-de-Mars for its huge stained "
     "glass, Berri-UQAM, Peel and the colorful glass at Square-Victoria, which also has an original Paris Metro "
     "entrance."),
    (("taiwan", "kaohsiung", "taipei"),
     "Kaohsiung's Formosa Boulevard station has the Dome of Light, one of the largest glass artworks in the world, "
     "and its Central Park station is open and garden-like; in Taipei, Taipei 101 and Daan Park stations are the "
     "modern highlights."),
    (("new york", "nyc", "manhattan"),
     "In New York, look for the mosaics at 81st Street under the Museum of Natural History, the sculptures of "
     "Life Underground at 14th Street-Eighth Avenue, the art at Second Avenue's new stations, and the old City "
     "Hall station, which you can glimpse by staying on the 6 train as it loops at Brooklyn Bridge."),
    (("london", "england", "uk"),
     "On the London Underground, see Westminster's soaring concrete and steel, Canary Wharf's cathedral-like hall, "
     "Baker Street's original 1863 platforms, Gants Hill's Moscow-style vault and Tottenham Court Road's "
     "Paolozzi mosaics."),
]
_ART_GENERAL = ("The most admired metro stations are in Moscow (Komsomolskaya and Mayakovskaya), Stockholm, where over "
                "90 stations are decorated (T-Centralen and Solna Centrum), Naples (Toledo), Munich (Westfriedhof), "
                "Kaohsiung (Formosa Boulevard's Dome of Light) and Kyiv (Zoloti Vorota). In most of them one ticket "
                "lets you hop between stations as long as you stay inside.")


def _art(turn, ctx):
    for words, answer in _ART_CITIES:
        if turn.has_any(words):
            return answer
    return _ART_GENERAL


_DEEP_CITIES = [
    (("kyiv", "kiev", "ukraine"),
     "That's Arsenalna, on the red line near the Kyiv Pechersk Lavra: at about 105 m (346 ft) underground it's the "
     "deepest metro station in the world, because the city sits on high hills above the Dnipro. Two long "
     "escalators take around four to five minutes, so stand on the right and enjoy the ride."),
    (("moscow",),
     "Moscow's deepest is Park Pobedy, about 84 m (276 ft) underground, with escalators over 120 m long that take "
     "around three minutes. St. Petersburg's Admiralteyskaya is a little deeper, and Kyiv's Arsenalna, at about "
     "105 m, is the deepest in the world."),
    (("st petersburg", "saint petersburg", "petersburg"),
     "St. Petersburg's metro is one of the deepest anywhere, since it runs beneath soft, waterlogged ground: "
     "Admiralteyskaya is about 86 m (282 ft) down, the deepest in the city, and many stations need escalator "
     "rides of two to three minutes."),
    (("new york", "nyc", "manhattan"),
     "New York's deepest station is 191st Street on the 1 train in Washington Heights, about 55 m (180 ft) below "
     "the street, reached by elevators and a long tunnel; 190th Street on the A is nearly as deep."),
    (("london",),
     "London's deepest Tube station below ground level is Hampstead on the Northern line, about 58 m (192 ft) "
     "down, since it sits on a hill; take the lifts, or the 320 steps if you're feeling fit."),
    (("washington", "dc", "d c"),
     "Washington's deepest Metro station is Forest Glen on the Red Line, about 60 m (196 ft) down, reached only by "
     "high-speed elevators; next-door Wheaton has the longest escalators in the Western Hemisphere, about 70 m "
     "(230 ft)."),
    (("portland", "oregon"),
     "Portland's Washington Park station on the MAX light rail is about 79 m (260 ft) underground, the deepest "
     "transit station in North America, with a core sample of the rock on display on the platform."),
]
_DEEP_GENERAL = ("The deepest metro station in the world is Arsenalna in Kyiv, about 105 m (346 ft) underground, "
                 "followed by Admiralteyskaya in St. Petersburg (86 m) and Park Pobedy in Moscow (84 m). In North "
                 "America the deepest is Portland's Washington Park (79 m), and New York's is 191st Street (55 m).")


def _deep(turn, ctx):
    for words, answer in _DEEP_CITIES:
        if turn.has_any(words):
            return answer
    return _DEEP_GENERAL


ENTRIES = [
    {"id": "transport.metro.art_stations",
     "any": ["beautiful", "most beautiful", "prettiest", "gorgeous", "stunning", "art", "artwork", "artworks",
             "art gallery", "mosaic", "mosaics", "chandelier", "chandeliers", "decorated",
             "architecture", "must see", "worth seeing", "worth a visit", "check out", "famous", "coolest",
             "impressive", "metro stations", "subway stations", "stations"],
     "also": [["beautiful", "most beautiful", "prettiest", "gorgeous", "stunning", "art", "artwork", "artworks",
               "art gallery", "mosaic", "mosaics", "chandelier", "chandeliers", "decorated",
               "architecture", "must see", "worth seeing", "worth a visit", "check out", "famous", "coolest",
               "impressive"],
              _METRO],
     "not": ["deepest", "busiest", "oldest", "map", "fare", "fares", "ticket", "tickets", "safe", "safety",
             "museum pass", "near the museum", "to the museum", "get to"],
     "answers": [_art],
     "ask": ""},
    {"id": "transport.metro.deepest_station",
     "any": ["deepest", "how deep", "so deep", "super deep", "really deep", "very deep", "deep underground",
             "farthest underground", "furthest underground", "longest escalator", "longest escalators",
             "station", "stations", "metro", "subway"],
     "also": [["deepest", "how deep", "so deep", "super deep", "really deep", "very deep", "deep underground",
               "farthest underground", "furthest underground", "longest escalator", "longest escalators"],
              ["station", "stations", "metro", "metros", "subway", "subways", "underground", "tube", "escalator",
               "escalators"]],
     "not": ["ocean", "sea", "lake", "well", "mine", "cave", "pool", "dive", "diving", "snow", "sleep", "fryer",
             "freezer", "river", "trench", "tunnel boring"],
     "answers": [_deep],
     "ask": ""},
    {"id": "transport.metro.busiest_station_world",
     "any": ["busiest station", "busiest train station", "busiest railway station", "busiest subway station",
             "busiest metro station", "busiest stations", "most crowded station", "most used station",
             "most platforms", "in the world", "world", "on earth"],
     "also": [["busiest", "most crowded", "most used", "most passengers", "most platforms"],
              ["in the world", "world s", "world", "on earth", "globally", "anywhere"]],
     "not": ["gas station", "radio station", "space station", "fire station", "police station", "weather station",
             "power station", "airport", "airports", "highway", "road", "city", "port", "system", "systems",
             "network", "networks"],
     "answers": ["The busiest station in the world is Shinjuku in Tokyo, where around 3.5 million people a day pass "
                 "through its dozen rail and subway lines and more than 200 exits. Japan holds most of the top spots; "
                 "outside Asia, Paris Gare du Nord is Europe's busiest, and New York's Grand Central Terminal has the "
                 "most platforms of any station, 44."],
     "ask": ""},
]
