"""Grade-school climate facts: which gases trap heat, how cutting down forests and melting ice
change the climate, what climate change does to animals, and what tropical, desert, polar and
temperate climates are like.

The compare tables hold weather vs climate and global warming vs climate change, the glossary
defines the greenhouse effect, carbon footprints and El Nino, and earth_weather_basics.py has
the causes of the seasons and why the equator is hot."""

_TRIP = ["travel*", "trip", "vacation", "holiday", "honeymoon", "cruise", "resort", "visit*", "pack", "packing",
         "wear", "outfit", "clothes"]
_WARMING = ["climate change", "global warming", "warming planet", "warmer planet", "rising temperatures",
            "temperatures rise", "temperature rise", "changing climate", "climate crisis", "warming", "warmer"]

ENTRIES = [
    {"id": "school.climate.greenhouse_gases",
     "any": ["greenhouse gas", "greenhouse gases", "gases trap heat", "gas traps heat", "gases that trap",
             "gas that traps", "trap heat", "traps heat", "trapping heat", "heat trapping", "gases cause",
             "gases that cause", "gas that causes", "gas causes", "gases contribute", "gases are responsible",
             "gases warm"],
     "also": [["which", "what", "name", "list", "examples", "main", "types", "kinds", "atmosphere"],
              ["greenhouse", "global warming", "climate", "atmosphere", "warming", "heat", "planet", "earth"]],
     "not": ["house", "home", "insulat*", "car", "attic", "window*", "greenhouse for", "build a greenhouse",
             "my greenhouse", "garden*", "jacket", "coat", "clothing", "sleeping bag", "tent", "reduce", "cut",
             "lower", "plants absorb"],
     "answers": ["The main gases that trap heat in the atmosphere are carbon dioxide, from burning coal, oil and gas "
                 "and cutting down forests; methane, from cattle, rice paddies, landfills and gas leaks; nitrous "
                 "oxide, from fertilizers; and water vapor. They let sunlight in but absorb the heat Earth gives off, "
                 "a bit like the glass of a greenhouse, so more of them warms the planet."]},
    {"id": "school.climate.deforestation",
     "any": ["deforestation", "cutting down forests", "cutting down trees", "cut down forests", "cut down trees",
             "cutting down the rainforest", "cutting down rainforests", "losing forests", "loss of forests",
             "burning forests", "clearing forests", "chopping down trees", "chop down trees", "destroying forests",
             "destroying the rainforest", "cutting down the amazon"],
     "also": [["climate", "global warming", "warming", "carbon", "co2", "carbon dioxide", "greenhouse",
               "environment", "planet", "earth", "affect", "affects", "effect", "effects", "impact", "bad", "harm",
               "why", "problem", "consequences"]],
     "not": ["my yard", "my garden", "backyard", "permit", "chainsaw", "how to cut", "how do i cut",
             "christmas tree", "firewood", "stump", "should i cut"],
     "answers": ["Trees soak up carbon dioxide as they grow and store the carbon in their wood, so cutting down "
                 "forests warms the climate twice over: the forests stop absorbing CO2, and burning or rotting the "
                 "wood releases what they stored. Deforestation causes roughly a tenth of the world's greenhouse "
                 "gas emissions, and it also destroys animal habitats and can make the local climate drier."]},
    {"id": "school.climate.tropical_climate",
     "any": ["tropical climate", "tropical climates", "tropical zone", "tropical region", "tropical regions",
             "climate in the tropics", "weather in the tropics", "tropics like", "tropical weather"],
     "also": [["what", "like", "describe", "characteristics", "features", "how", "why", "where", "explain"]],
     "not": _TRIP + ["fish", "aquarium", "plant*", "fruit*", "smoothie", "storm", "cyclone", "hurricane",
                     "depression", "skin", "hair"],
     "answers": ["A tropical climate is hot all year, with every month averaging above about 18°C (64°F), because it "
                 "lies near the equator where the Sun stays high in the sky. Rainforest areas like the Amazon get "
                 "heavy rain almost every day, while tropical savannas have a long wet season and a dry season "
                 "instead of summer and winter."]},
    {"id": "school.climate.desert_climate",
     "any": ["desert climate", "desert climates", "climate in the desert", "climate in a desert",
             "climate like in a desert", "climate like in the desert", "deserts so dry", "desert so dry",
             "deserts dry", "deserts hot", "desert hot", "deserts so hot", "desert so hot", "deserts cold at night",
             "desert cold at night", "cold at night in the desert", "deserts get cold", "desert get cold",
             "weather in the desert", "weather in a desert", "weather like in the desert",
             "weather like in a desert", "deserts get so little rain", "deserts get little rain"],
     "not": _TRIP + ["hike", "hiking", "camp*", "las vegas", "dubai", "phoenix", "plant*", "succulent*", "cactus",
                     "dessert*"],
     "answers": ["A desert climate is very dry, with less than about 250 mm (10 inches) of rain a year, usually "
                 "because dry, sinking air or a mountain range keeps rain clouds away. With so little moisture and "
                 "few clouds, hot deserts like the Sahara can pass 40°C (104°F) by day and drop close to freezing at "
                 "night. Cold deserts, like Antarctica and the Gobi, are just as dry but icy."]},
    {"id": "school.climate.polar_climate",
     "any": ["polar climate", "polar climates", "polar region", "polar regions", "arctic climate",
             "antarctic climate", "climate in antarctica", "climate in the arctic", "weather in antarctica",
             "weather in the arctic", "poles so cold", "north pole so cold", "south pole so cold", "arctic so cold",
             "antarctica so cold", "poles cold", "climate at the poles", "climate of antarctica",
             "climate like in antarctica", "climate like in the arctic", "weather like in antarctica",
             "weather like in the arctic", "antarctica climate", "arctic weather", "antarctica weather",
             "climate of the arctic", "climate like at the poles", "climate like at the north pole",
             "climate like at the south pole"],
     "not": _TRIP + ["bear*", "penguin*", "animal*", "expedition", "polar vortex", "melting", "melt*", "ice caps"],
     "answers": ["Polar climates, around the Arctic and Antarctica, are freezing most of the year because sunlight "
                 "hits there at a low slant and much of it bounces off the white ice and snow. Winters bring weeks "
                 "of darkness and summers weeks of daylight, and it's very dry: Antarctica counts as the largest "
                 "desert on Earth, and its interior averages about -60°C (-76°F) in winter."]},
    {"id": "school.climate.temperate_climate",
     "any": ["temperate climate", "temperate climates", "temperate zone", "temperate zones", "temperate region",
             "temperate regions"],
     "not": _TRIP + ["plant*", "garden*", "rainforest"],
     "answers": ["A temperate climate has four clear seasons, warm summers and cool or cold winters, without the "
                 "extremes of the tropics or the poles. It covers the middle latitudes between them, including most "
                 "of Europe, much of the United States, China and Japan, and New Zealand, and rain usually falls "
                 "throughout the year."]},
    {"id": "school.climate.change_and_animals",
     "any": ["affect animals", "affects animals", "affecting animals", "effect on animals", "effects on animals",
             "impact on animals", "impact animals", "impacts animals", "animals affected", "harm animals",
             "harming animals", "hurt animals", "hurting animals", "wildlife", "animals survive", "polar bears",
             "polar bear", "species extinct", "extinction", "animals and plants", "plants and animals"],
     "also": [_WARMING],
     "not": ["pet", "pets", "dog", "dogs", "cat", "cats", "zoo", "documentary", "movie", "film"],
     "answers": ["Climate change makes life harder for many animals because their homes and food change faster than "
                 "they can adapt. Polar bears lose the sea ice they hunt seals from, warmer seas bleach coral reefs "
                 "that a quarter of all sea life depends on, and many birds, fish and insects are moving toward the "
                 "poles or up mountains, or arriving out of step with the food they need."]},
    {"id": "school.climate.ice_melting",
     "any": ["ice caps melting", "ice caps melt", "ice cap melting", "polar ice", "glaciers melting",
             "glaciers melt", "glacier melting", "ice is melting", "ice sheets", "ice sheet", "sea ice", "arctic ice",
             "antarctic ice", "melting ice caps", "melting glaciers", "melting of glaciers", "melting of the ice",
             "ice caps are melting", "glaciers are melting"],
     "also": [["why", "what happens", "what will happen", "cause", "causes", "causing", "effect", "effects",
               "affect", "impact", "sea level*", "how", "climate", "warming", "problem", "bad"]],
     "not": ["drink", "freezer", "fridge", "cooler", "cocktail", "skating", "rink", "road*", "driveway", "sidewalk",
             "salt", "windshield", "car", "pipes", "lake", "pond", "fishing", "dog", "cat"],
     "answers": ["The polar ice caps and glaciers are melting mainly because the planet is warming, as greenhouse "
                 "gases from burning fossil fuels trap more heat. The Arctic is warming about four times faster than "
                 "the world as a whole, partly because dark open water absorbs the sunlight that bright ice used to "
                 "reflect. Melting ice on land, in Greenland, Antarctica and mountain glaciers, raises sea levels."]},
]
