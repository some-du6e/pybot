"""Gear for the weather: fabrics that block wind, UPF clothing against the sun, what to sweat in, the
avalanche kit for the backcountry, and how much wind is too much for a small sailboat. Task #573
(Weather twins). Outfits for a named condition are modules/weather_wear.py and weather.wear.*."""

_UPF = ("UPF 50+ fabric blocks at least 98% of UV rays, while a typical white cotton T-shirt is only about UPF 5 to "
        "7, letting through around a sixth of the UV, and less still once it's wet or stretched. Tight weaves, darker "
        "colors and synthetic fibers protect more, so for long sunny hikes a UPF shirt with sleeves and a collar saves a "
        "lot of sunscreen.")


_WHAT_IS = (" what does ", " what do ", " what is ", " what are ", " mean ", " means ", " stand for ", " stands for ")


def _upf(turn, ctx):
    # "What does UPF mean?" gets what the rating is. Every other ask gets the verdict first, including "Is
    # that actually better than a cotton tee?", which does not always parse as a yes/no ask.
    if turn.qtype != "yesno" and any(w in turn.padded for w in _WHAT_IS):
        return "UPF (ultraviolet protection factor) rates how much UV gets through a fabric: " + _UPF
    return "Yes, noticeably: " + _UPF


ENTRIES = [
    {"id": "weather.gear.windproof_fabric",
     "any": ["block wind", "blocks wind", "blocking wind", "block the wind", "blocks the wind", "blocking the wind",
             "windproof", "wind proof", "wind resistant", "wind-resistant", "windbreaker*", "wind breaker*",
             "stop the wind", "cut the wind", "keep the wind out", "wind shell*", "wind jacket*", "softshell*",
             "soft shell*"],
     "also": [["fabric*", "material*", "best", "which", "what", "fleece", "wool", "nylon", "polyester", "cotton",
               "jacket*", "layer*", "worth it", "need", "difference"]],
     "not": ["window*", "door*", "house", "tent", "fence", "garden", "plants", "candle*", "lighter", "hair", "dog*",
             "brand", "brands", "buy", "cheap", "price", "cost", "recommend*", "wash*", "clean*", "dry clean*"],
     "answers": ["Tightly woven synthetics block wind best: a nylon or polyester shell, like a windbreaker or a "
                 "softshell, stops most of it, and membrane jackets such as Gore-Tex or Windstopper stop all of it. "
                 "Fleece and knit wool let wind straight through, so wear them under a shell; for a breezy hike a "
                 "light, packable wind jacket over a wicking base layer is often all you need."],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.gear.upf_clothing",
     "any": ["upf", "upf 50", "upf 50+", "sun shirt*", "sun protective clothing", "sun protection clothing",
             "uv protection clothing", "uv shirt*", "uv clothing", "rash guard*", "rashguard*"],
     "also": [["better", "worth", "work", "works", "really", "actually", "mean", "means", "versus", "vs", "regular",
               "cotton", "t shirt*", "tee", "difference", "need", "what is"]],
     "answers": [_upf],
     "weight": 0.1,
     "ask": ""},

    {"id": "weather.gear.sweat_fabric",
     "any": ["cotton", "polyester", "merino", "wicking", "moisture wicking", "synthetic", "dri fit", "dry fit",
             "technical fabric*", "technical shirt*", "bamboo", "made of", "what material", "what fabric",
             "best fabric", "best material", "which fabric", "which material"],
     "also": [["shirt*", "tee", "tees", "t shirt*", "top", "tops", "clothes", "clothing", "gear", "socks", "leggings",
               "shorts", "fabric*", "material*", "wear"],
              ["run", "running", "runs", "workout*", "work out", "working out", "gym", "exercise*", "exercising",
               "training", "sweat", "sweaty", "sweating", "hike", "hiking", "cycling", "sports", "tennis"]],
     "not": ["cold", "winter", "snow", "freezing", "sheets", "bedding", "pajamas", "baby", "babies", "towel*",
             "shrink*", "wash*", "stain*", "dry clean*", "iron*"],
     "answers": ["Skip cotton for sweaty workouts: it soaks up sweat and stays wet, so it gets heavy, clings, chafes "
                 "and chills you when you stop. Pick polyester or nylon blends, often labeled moisture-wicking, or "
                 "merino wool, which also resists odor; they pull sweat off your skin and dry in minutes, and loose, "
                 "light-colored ones work best in summer heat."],
     "weight": 0.15,
     "ask": ""},

    {"id": "weather.gear.avalanche_kit",
     "any": ["avalanche*", "backcountry", "snowshoe*", "ski touring", "splitboard*", "off piste", "out of bounds"],
     "also": [["avalanche*"],
              ["gear", "equipment", "kit", "beacon*", "transceiver*", "probe*", "shovel*", "airbag*", "bring", "pack",
               "carry", "need to know how", "how to use", "what do i need", "what should i bring", "essentials"]],
     "not": ["hockey", "nhl", "colorado avalanche", "debt*", "loan*", "snowball"],
     "answers": ["Everyone in the group needs three things: an avalanche transceiver (beacon) worn on your body and "
                 "switched to send, a probe and a metal shovel, plus an airbag pack if you can afford one. And yes, "
                 "you must know how to use them, because a buried friend has about 15 minutes, so practice beacon "
                 "searches together and take an avalanche course before your first trip, then check the local "
                 "avalanche forecast the morning you go."],
     "weight": 0.05,
     "ask": ""},

    {"id": "weather.gear.sailing_wind",
     "any": ["sail", "sailing", "sailboat*", "dinghy", "dinghies", "laser", "sunfish", "catamaran*", "sailor*",
             "sail boat*"],
     "also": [["wind", "winds", "windy", "knots", "mph", "gust", "gusts", "gusty", "breeze", "breezy"],
              ["too strong", "too windy", "too much wind", "too much", "safe", "safely", "how windy", "how much wind",
               "what wind", "wind speed", "max*", "limit*", "beginner*", "new to", "learning", "learner*"]],
     "not": ["ship", "cruise", "ferry", "yacht race", "america's cup"],
     "answers": ["For a beginner in a small dinghy, about 5 to 10 knots (6 to 12 mph) is ideal; at 12 to 15 knots it "
                 "turns into hard work and capsizes get likely, and most sailing schools keep beginners ashore above "
                 "about 15 knots or when gusts run 10 knots over the average. Check the gusts as well as the average "
                 "in the forecast, reef or pick a smaller sail when it builds, and stay near shore with someone "
                 "watching."],
     "weight": 0.1,
     "ask": ""},
]
