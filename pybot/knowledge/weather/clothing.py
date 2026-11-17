"""Dressing for the weather: wind, humidity, kids in the snow, snow hikes, cotton in the cold and colors
in the sun. Yes/no asks about one piece ("Should I wear boots?") are fashion.weather.should_i_wear;
plain hot-day and cold-day outfits are fashion entries and the fallback's weather rows."""

_WEAR = ["wear", "wearing", "dress", "dressed", "outfit", "outfits", "clothes", "clothing", "layer", "layers",
         "layering", "jacket", "coat"]

ENTRIES = [
    {"id": "weather.wear.wind",
     "any": ["windy", "wind", "winds", "windchill", "wind chill", "gusty", "breezy", "blustery", "cold and windy",
             "windy and cold"],
     "also": [_WEAR],
     "not": ["kite*", "sail*", "boat*", "kayak*", "hair", "umbrella", "windbreaker brand*", "wind turbine*", "hot",
             "humid", "beach"],
     "answers": ["Wind is what makes cold feel brutal, so a windproof outer layer matters most: a shell or softshell "
                 "jacket with a hood over a warm sweater or fleece. Add a hat or headband that won't blow off, gloves "
                 "and a scarf or neck gaiter, and choose fitted clothes over loose ones that flap and let the wind "
                 "in."],
     "ask": ""},

    {"id": "weather.wear.humid",
     "any": ["humid", "humidity", "muggy", "sticky weather", "tropical weather", "hot and humid", "humid weather"],
     "also": [_WEAR],
     "not": ["hair", "frizz*", "guitar", "baby", "house", "home", "room", "fabric*", "material*"],
     "answers": ["Loose, light clothes in breathable fabrics: linen, lightweight cotton or moisture-wicking "
                 "sportswear, in light colors. Skip denim, polyester blends and anything tight, which trap sweat "
                 "against your skin. Sandals or breathable sneakers, a hat in the sun and a spare shirt for a long "
                 "day out help too."],
     "ask": ""},

    {"id": "weather.wear.kids_snow",
     "any": ["play in the snow", "playing in the snow", "snow play", "sledding", "sledging", "build a snowman",
             "snowman", "snow day", "snowball*", "in the snow", "snowsuit*", "snow suit*", "snow pants"],
     "also": [["kid", "kids", "child", "children", "toddler*", "son", "daughter", "little one*", "boys", "girls"],
              _WEAR + ["gear", "snowsuit*", "boots", "mittens", "gloves"]],
     "not": ["dog", "dogs", "baby", "infant", "newborn"],
     "answers": ["Start with a thermal base layer (not cotton), add a fleece or wool middle layer, and top it with "
                 "waterproof snow pants and a jacket or a one-piece snowsuit. Waterproof boots over wool socks, "
                 "waterproof mittens, a hat that covers the ears and a neck gaiter finish it off. Kids chill fast, "
                 "so bring them in to warm up every 30 to 60 minutes."],
     "ask": ""},

    {"id": "weather.wear.snow_hike",
     "any": ["hike in the snow", "hiking in the snow", "winter hike*", "winter hiking", "snow hike*", "snowshoe*",
             "hike", "hikes", "hiking", "walk in the snow", "walking in the snow", "winter walk*"],
     "also": [["snow", "snowy", "winter", "icy", "freezing", "below freezing"],
              _WEAR + ["boots", "shoes", "gear", "pants"]],
     "not": ["dog", "dogs", "kid", "kids", "child", "children"],
     "answers": ["Dress in three layers: a wool or synthetic base layer, a fleece or light puffy, and a waterproof, "
                 "breathable shell, with waterproof pants over leggings. Wear insulated waterproof boots with wool "
                 "socks, gaiters if the snow is deep, a hat, gloves and sunglasses, and bring microspikes for icy "
                 "trails. Start a little cold, since you'll warm up fast once you're moving."],
     "ask": ""},

    {"id": "weather.wear.cotton_cold",
     "any": ["cotton"],
     "also": [["cold weather", "cold", "winter", "freezing", "hiking", "hike", "skiing", "snow", "warm enough",
               "keep warm", "stay warm", "base layer*"]],
     "not": ["hot", "summer", "sheet*", "bedding", "towel*", "pajama*", "baby", "wash*", "dry", "shrink*", "candy",
             "swab*", "ball*"],
     "answers": ["Not next to your skin. Cotton soaks up sweat and rain and holds on to it, so it chills you as soon "
                 "as you stop moving, which is why hikers say \"cotton kills\". Wear wool or synthetic base layers in "
                 "the cold, and keep cotton for dry, mild days or a top layer you won't sweat in."],
     "ask": ""},

    {"id": "weather.wear.sun_colors",
     "any": ["color", "colors", "colour", "colours", "white clothes", "black clothes", "dark clothes",
             "light colored", "light coloured", "dark colored", "dark coloured", "wear black", "wear white"],
     "also": [["sun", "sunny", "hot", "heat", "summer", "cool", "cooler", "coolest", "keep cool", "stay cool"],
              _WEAR + ["shirt", "shirts", "wear"]],
     "not": ["hair", "car", "paint*", "room", "wall*", "trend*", "popular", "fashion*", "match*", "season", "eyes",
             "skin tone", "wedding", "funeral", "interview"],
     "answers": ["Light colors like white, beige and pastels reflect more sunlight, so they keep you cooler in direct "
                 "sun, while dark colors soak it up and heat up. Fit and fabric matter even more: loose, breathable "
                 "clothes in linen or cotton let air move and sweat evaporate."],
     "ask": ""},
]
