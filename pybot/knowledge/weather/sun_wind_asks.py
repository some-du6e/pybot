"""Sun, beach and wind asks with no answer, or the wrong one, elsewhere (task #700, third batch): the
cloudiest places, sun through a window, solar panels in snow and cold, reapplying sunscreen, beach
warning flags, tanning beds, gusts versus sustained wind, wind speeds that do damage, tying things
down before a windstorm, windburn, fans in a heat wave and wind tunnels (the first, the biggest and
the ones athletes use)."""

_WIND = ["wind", "winds", "windy", "windstorm*", "wind storm*", "gale", "gales", "storm", "storms",
         "hurricane*", "high winds", "gust", "gusts", "gusty", "blow away", "blown away", "blowing away",
         "blow over", "blown over", "fly away"]

_TUNNEL = ["wind tunnel", "wind tunnels"]

_BEDS = ("tanning bed", "sunbed", "sun bed", "tanning salon", "tanning booth", "solarium", "tanning lamp")


def _tanning(turn, ctx):
    if "base tan" in turn.text and not any(w in turn.text for w in _BEDS):
        return ("Not much: a base tan only gives protection about equal to SPF 3 or 4, far too little to stop a "
                "burn on a beach holiday, and the tan itself is a sign the UV has already damaged your skin. "
                "You'll stay safer with SPF 30 or higher reapplied every 2 hours, a hat and shade around midday.")
    return ("No, they're not safer: tanning beds give off mostly UVA at several times the strength of midday sun, "
            "and the World Health Organization lists them as a known cause of cancer. Starting before 35 raises "
            "melanoma risk by roughly 60 to 75%, and a base tan only protects about as much as SPF 3 or 4. For "
            "the look without the damage, a self-tanner or spray tan is the safe route.")

ENTRIES = [
    {"id": "weather.sun.cloudiest_places",
     "any": ["cloudiest", "least sunny", "least sunshine", "least sun", "least amount of sun*", "gloomiest",
             "most overcast", "fewest sunny", "fewest hours of sun*", "grayest", "greyest", "dreariest",
             "most cloudy", "most clouds", "least sunniest", "darkest city", "darkest country"],
     "also": [["place", "places", "city", "cities", "country", "countries", "town", "towns", "state", "states",
               "world", "earth", "planet", "europe", "us", "usa", "america", "uk", "britain", "where", "which"]],
     "not": ["room", "rooms", "apartment", "house", "garden", "yard", "plant*", "office"],
     "answers": ["Among the cloudiest places people live are Tórshavn in the Faroe Islands, with only about 840 "
                 "hours of sunshine a year, Alaska's Aleutian Islands and the Sichuan Basin around Chengdu and "
                 "Chongqing in China, gray so often that an old saying has the dogs barking at the sun. In "
                 "Europe, Scotland, Iceland and the Norwegian coast are overcast much of the year, and in the US "
                 "the Pacific Northwest is the cloudiest corner of the lower 48."],
     "ask": ""},

    {"id": "weather.sun.through_window",
     "any": ["window", "windows", "glass", "windshield", "windscreen", "car window*"],
     "also": [["tan", "tanning", "tanned", "sunburn*", "burn", "burned", "burnt", "vitamin d", "uv", "uva", "uvb",
               "sun damage", "ultraviolet"],
              ["through", "behind", "past", "inside", "indoors", "car", "office", "desk", "sit", "sitting",
               "near", "by", "next to"]],
     "not": ["solar panel*", "screen protector", "phone", "curtain*", "blind*", "tint*", "clean*", "greenhouse",
             "plant*"],
     "answers": ["Mostly no: ordinary window glass blocks almost all UVB, the rays that make vitamin D and cause "
                 "sunburn, so sitting by a sunny window won't top up your vitamin D or burn you. It lets plenty of "
                 "UVA through, though, which ages skin and can slowly darken it, which is why drivers often have "
                 "more sun damage on the side next to the window. For vitamin D you need sun on bare skin "
                 "outdoors."],
     "ask": ""},

    {"id": "weather.sun.solar_snow",
     "any": ["solar panel*", "solar array*", "solar", "panels", "pv"],
     "also": [["solar panel*", "solar array*", "solar", "pv", "photovoltaic*"],
              ["snow", "snowy", "snowfall", "snowed", "snows", "frost", "frosty", "ice", "icy"]],
     "not": ["solar system", "eclipse", "flare*", "storm", "planet*"],
     "answers": ["Usually you can leave it: panels are tilted, slick and dark, so a light dusting slides or melts "
                 "off within a day or so of sun, and winter output is small anyway. If heavy snow sits for days, "
                 "pull it off from the ground with a soft foam-headed roof rake, but don't climb onto a snowy "
                 "roof, pour hot water on the glass or use a shovel or anything metal that can scratch or crack "
                 "the panels."],
     "ask": ""},

    {"id": "weather.sun.solar_temperature",
     "any": ["solar panel*", "solar array*", "solar", "panels", "pv"],
     "also": [["solar panel*", "solar array*", "solar", "pv", "photovoltaic*"],
              ["cold", "colder", "freezing", "winter", "temperature*", "heat", "hot", "hotter", "summer",
               "heat wave", "heatwave", "warm", "warmer", "efficien*", "degrees"]],
     "not": ["snow", "snowy", "snowfall", "frost", "ice", "icy", "cloud*", "overcast", "rain*", "water heater*",
             "solar system", "eclipse", "flare*", "storm", "planet*", "pool", "oven", "cooker", "lights",
             "light", "charger*"],
     "answers": ["Yes, and the cold actually helps: panels work more efficiently when they're cool, losing about "
                 "0.3 to 0.5% of their output for every degree above 25 °C (77 °F), so a clear, frosty day can be "
                 "very productive. Winter totals are lower mainly because days are short and the sun sits low, "
                 "and in a summer heat wave hot panels lose around a tenth of their rated power even in full sun."],
     "ask": ""},

    {"id": "weather.sun.sunscreen_reapply",
     "any": ["reapply*", "re apply*", "reapplication", "put more on", "put it back on", "put on more", "top up",
             "how often", "wear off", "wears off", "wearing off", "last", "lasts"],
     "also": [["sunscreen*", "sun screen*", "sunblock*", "sun block*", "suncream*", "sun cream*", "spf",
               "sun lotion*"]],
     "not": ["expire*", "expiry", "expiration", "shelf life", "out of date", "old sunscreen", "last year",
             "last summer", "bottle", "bottles", "tube"],
     "answers": ["Reapply at least every 2 hours, and right after swimming, heavy sweating or toweling off, even if "
                 "the bottle says water-resistant, which only means it holds up for 40 or 80 minutes in the "
                 "water. Use plenty, about a shot glass (30 ml, 1 oz) for your whole body, and put the first coat "
                 "on 15 minutes before you head out."],
     "ask": ""},

    {"id": "weather.beach.flags",
     "any": ["flag", "flags", "red flag*", "yellow flag*", "purple flag*", "double red", "green flag*",
             "red and yellow flag*"],
     "also": [["beach", "beaches", "lifeguard*", "swim", "swimming", "swimmer*", "ocean", "sea", "surf", "waves",
               "water", "shore", "coast"]],
     "not": ["red flag warning*", "fire", "fires", "relationship*", "dating", "partner", "boyfriend", "girlfriend",
             "date", "job", "interview", "golf", "football", "soccer", "race", "racing", "nascar", "f1",
             "country flag*", "national flag*", "flag of", "flags of", "pride", "capture the flag"],
     "answers": ["Beach flags vary a little by country, but the usual code is: green means calm water, yellow means "
                 "moderate surf or currents, so swim with care, red means high hazard from strong surf or rip "
                 "currents, and double red means the water is closed. Purple warns of dangerous sea life like "
                 "jellyfish or stingrays. In the UK and Australia, swim between the red-and-yellow flags, which "
                 "mark the area lifeguards watch."],
     "ask": ""},

    {"id": "weather.sun.tanning_beds",
     "any": ["tanning bed*", "sunbed*", "sun bed*", "tanning salon*", "tanning booth*", "solarium*", "base tan*",
             "tanning lamp*"],
     "not": ["pool", "pools", "poolside", "hotel", "resort", "reserve", "reserving", "towel", "towels",
             "lounger*", "nail*", "gel"],
     "answers": [_tanning],
     "ask": ""},

    {"id": "weather.wind.gusts_vs_sustained",
     "any": ["gust", "gusts", "gusty", "gusting", "sustained", "sustained wind*", "wind gust*"],
     "also": [["difference", "differences", "vs", "versus", "mean", "means", "meaning", "what is", "what are",
               "what does", "explain*", "defin*", "compar*", "between", "how are"]],
     "not": ["sustained effort", "sustained energy", "workout", "career", "record*", "strongest", "fastest",
             "highest", "ever"],
     "answers": ["Sustained wind is the average speed over a couple of minutes (10 minutes outside the US), while "
                 "gusts are brief bursts of a few seconds, usually 30 to 50% stronger. So a forecast of 20 mph "
                 "gusting to 40 means a steady 20 mph with sudden jolts up to 40, and it's the gusts that snap "
                 "branches, shove cars sideways and knock over cyclists and small boats."],
     "ask": ""},

    {"id": "weather.wind.damaging_speeds",
     "any": ["wind speed*", "wind", "winds", "gust", "gusts"],
     "also": [["tree", "trees", "branch*", "power line*", "powerline*", "roof*", "fence*", "shingle*", "damage*",
               "dangerous", "danger", "knock*", "topple*", "uproot*", "blow down", "blow over", "bring down",
               "strong", "severe", "destructive", "harmful", "unsafe"],
              ["wind speed*", "how strong", "how fast", "how windy", "what speed", "which speed", "at what speed",
               "how many mph", "how much wind", "mph", "km h", "kmh", "knots", "miles per hour",
               "kilometers per hour", "kilometres per hour"]],
     "not": ["sail*", "boat*", "kayak*", "paddle*", "kite*", "fly", "flight*", "plane*", "drone*", "cycl*", "bike*",
             "run", "running", "drive", "driving", "car", "truck", "camping", "tent", "hurricane categor*",
             "category", "record", "fastest", "strongest ever", "tornado*"],
     "answers": ["Forecasters call winds of about 25 mph (40 km/h) and up strong, and damage starts around 40 mph "
                 "(65 km/h), when small branches snap and loose things fly. Gusts of 50 to 60 mph (80 to 95 km/h) "
                 "bring down weak trees, big limbs and power lines, which is why US severe weather warnings start "
                 "at 58 mph gusts, and above about 75 mph (120 km/h), hurricane force, even healthy trees go over. "
                 "Soaked ground or trees in full leaf make every level worse."],
     "ask": ""},

    {"id": "weather.wind.secure_outdoor_items",
     "any": ["patio furniture", "garden furniture", "outdoor furniture", "lawn furniture", "deck furniture",
             "trampoline*", "patio umbrella*", "parasol*", "garden umbrella*", "cushions", "bins", "trash can*",
             "garbage can*", "wheelie bin*", "grill", "bbq", "barbecue", "plant pot*", "potted plant*", "planters",
             "gazebo*", "pergola*", "canopy", "canopies", "chairs", "furniture", "decorations", "inflatable*",
             "outdoor stuff", "outdoor things", "outdoor items", "loose items", "yard", "garden", "patio", "deck"],
     "also": [_WIND,
              ["secure", "securing", "tie down", "tie it down", "tie them down", "tied down", "anchor*",
               "weigh down", "weigh it down", "weigh them down", "protect*", "prepare*", "prep", "keep", "stop",
               "prevent", "what do i do with", "bring in", "put away", "store"]],
     "not": ["flip*", "inside out", "walking", "carry*", "insurance", "claim*", "repair*", "fix", "fixing",
             "build", "buy", "buying", "cheap", "brand*"],
     "answers": ["Bring in anything light enough to fly, like cushions, toys, plant pots, grill covers and "
                 "decorations, and close patio umbrellas and lift them out of their stands. Stack chairs and push "
                 "tables against the house or lay them flat, tied together or to a railing, anchor a trampoline "
                 "with ground stakes or turn it upside down, and tie bins shut. If you can, park the car away from "
                 "big trees."],
     "ask": ""},

    {"id": "weather.wind.windburn",
     "any": ["windburn*", "wind burn*", "windburned", "windburnt", "chapped", "face", "cheeks", "lips", "skin"],
     "also": [["wind", "winds", "windy", "windburn*", "wind burn*", "windburned", "windburnt", "gale*",
               "blustery"],
              ["protect*", "prevent*", "avoid*", "stop*", "keep", "cover*", "treat*", "heal*", "soothe*", "help*",
               "red", "raw", "sting*", "dry", "chapped", "cracked", "sore", "burn*", "what", "how"]],
     "not": ["hair", "eyes", "glasses", "makeup", "wind chill", "windchill", "turbine*", "instrument*"],
     "answers": ["Cover up and add a barrier: a scarf, neck gaiter or balaclava over your cheeks and nose blocks "
                 "most of it, and a thick, fragrance-free moisturizer or a thin layer of petroleum jelly stops the "
                 "wind stripping your skin's oils. Use a lip balm with SPF and sunscreen too, since windburned "
                 "skin is often sunburned as well, especially on snow. If you're already raw, wash with lukewarm "
                 "water and skip scrubs and retinoids until it heals."],
     "ask": ""},

    {"id": "weather.heat.fans",
     "any": ["fan", "fans", "ceiling fan*", "box fan*", "desk fan*", "electric fan*", "pedestal fan*",
             "tower fan*"],
     "also": [["hot", "heat", "heat wave*", "heatwave*", "sweltering", "summer", "warm", "cool", "cooler",
               "cooling", "temperature*", "degrees"],
              ["help", "helps", "work", "works", "effective", "actually", "really", "just", "only", "blow*",
               "hot air", "point*", "useless", "worth", "better", "enough"]],
     "not": ["fan club", "fans of", "football", "soccer", "team", "teams", "concert", "band", "singer", "celebrity",
             "baseball", "basketball", "sport*", "laptop", "computer", "cpu", "gpu", "pc", "car", "engine",
             "exhaust fan*", "bathroom", "kitchen", "noise", "noisy", "white noise", "baby", "babies", "infant*",
             "dog", "dogs", "cat", "cats", "pet", "pets"],
     "answers": ["Fans help up to a point: they don't cool the air, but moving air over your skin speeds up the "
                 "sweat evaporating, which makes you feel a few degrees cooler. Once it's hotter than about 35 °C "
                 "(95 °F), though, a fan just blows hot air at you and can dry you out faster, so then a cool "
                 "shower, a damp cloth on your neck or a few hours somewhere air-conditioned works better. A bowl "
                 "of ice in front of the fan gives a quick boost."],
     "ask": ""},

    {"id": "weather.wind.tunnel_first",
     "any": _TUNNEL + ["first", "invent*", "who built", "who made", "who created", "history", "wright brothers",
                       "wright brother*", "wenham", "oldest", "earliest"],
     "also": [_TUNNEL,
              ["first", "invent*", "who built", "who made", "who created", "history", "wright brothers",
               "wright brother*", "wenham", "oldest", "earliest", "start*", "begin*", "began"]],
     "not": ["skydiv*", "indoor", "ifly"],
     "answers": ["The first enclosed wind tunnel was built by Frank Wenham in Britain in 1871, to measure the lift "
                 "of flat plates. The most famous early one belonged to the Wright brothers: in 1901 they built a "
                 "6-foot (1.8 m) wooden tunnel with a fan in their Dayton bicycle shop and tested about 200 small "
                 "wing shapes, and that data made their 1903 Flyer work."],
     "ask": ""},

    {"id": "weather.wind.tunnel_biggest",
     "any": _TUNNEL + ["biggest", "largest", "huge", "giant", "fastest", "most powerful", "how big", "size"],
     "also": [_TUNNEL,
              ["biggest", "largest", "huge", "giant", "fastest", "most powerful", "how big", "size", "record*"]],
     "not": ["skydiv*", "indoor", "ifly"],
     "answers": ["The largest is NASA's National Full-Scale Aerodynamics Complex at Ames Research Center in "
                 "California: its biggest test section is 80 by 120 feet (24 by 37 m), roomy enough for a "
                 "full-size Boeing 737, and six fans 40 feet (12 m) across drive the air. The fastest are "
                 "hypersonic tunnels that blast air past models at more than five times the speed of sound for a "
                 "fraction of a second, to test spacecraft and missiles."],
     "ask": ""},

    {"id": "weather.wind.tunnel_sports",
     "any": _TUNNEL + ["cyclist*", "cycling", "bike*", "bicycle*", "rider*", "triathlet*", "skier*",
                       "ski racer*", "athlete*", "swimmer*", "runner*", "f1", "formula 1", "formula one",
                       "race car*", "racing", "nascar", "helmet*", "skinsuit*", "golf ball*", "sport", "sports"],
     "also": [_TUNNEL,
              ["cyclist*", "cycling", "bike*", "bicycle*", "rider*", "triathlet*", "skier*", "ski racer*",
               "athlete*", "swimmer*", "runner*", "f1", "formula 1", "formula one", "race car*", "racing",
               "nascar", "helmet*", "skinsuit*", "golf ball*", "sport", "sports"]],
     "not": ["skydiv*", "indoor", "ifly"],
     "weight": 0.1,
     "answers": ["Yes, pro cycling teams, triathletes, Formula 1 teams and ski racers all test in wind tunnels, "
                 "because at racing speed air resistance is most of what you push against, about 80 to 90% of a "
                 "cyclist's effort above 30 km/h (19 mph). Sensors measure the drag while riders try different "
                 "positions, helmets, skinsuits and wheels, and small changes can save 10 to 30 watts, worth "
                 "minutes over a long time trial."],
     "ask": ""},
]
