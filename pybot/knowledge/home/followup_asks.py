"""Home and garden asks that come after a first answer: the best time of day to water, what to do
about a frayed cord, how often to change the air filter, what a wall-mounted bike rack is good for,
what light a houseplant needs. Each also answers the same ask as a first message (task #751)."""

_PLANTS = ["plant", "plants", "flower", "flowers", "garden", "gardens", "lawn", "lawns", "grass", "tomato*",
           "vegetable*", "veggies", "roses", "shrub*", "seedling*", "pots", "potted", "herbs", "succulent*",
           "houseplant*", "trees", "hanging baskets", "bed", "beds", "yard"]

ENTRIES = [
    {"id": "home.garden.watering_time_of_day",
     "any": ["time of day", "what time", "best time", "morning or evening", "morning or night", "evening or morning",
             "night or morning", "in the morning", "in the evening", "at night", "midday", "middle of the day",
             "when should i", "when is the best"],
     "also": [["water", "watering", "water my", "water them", "water it"], _PLANTS],
     "not": ["drink*", "hydrat*", "bottle", "dog", "cat", "pet", "fish", "heater", "bill", "softener", "pressure"],
     "answers": ["Early morning, before about 10 a.m., is best: the water soaks into cool soil before the sun "
                 "evaporates it, and the leaves dry off during the day, which keeps fungal diseases away. Late "
                 "afternoon is the next best time; avoid watering at night, and aim at the soil around the roots "
                 "rather than the leaves."]},

    {"id": "home.hazard.frayed_cord",
     "any": ["frayed", "fraying", "exposed wire*", "cracked cord*", "damaged cord*", "broken cord*", "cord is damaged",
             "wire is exposed", "wires are exposed"],
     "also": [["cord", "cords", "cable", "cables", "wire", "wires", "charger", "chargers", "plug", "lead",
               "extension"]],
     "not": ["rope", "jeans", "hem", "carpet", "rug", "shoelace*", "leash", "hair", "nerves"],
     "answers": ["Stop using it: unplug it at the wall, without touching the damaged part, and replace the cord or "
                 "the whole appliance, since a frayed cord can shock you or start a fire. Electrical tape is only a "
                 "stopgap, never a repair, and to keep new cords from fraying, pull plugs by the head and don't "
                 "run cords under rugs or pinch them behind furniture."]},

    {"id": "home.climate.air_filter_schedule",
     "any": ["air filter*", "furnace filter*", "hvac filter*", "ac filter*", "a c filter*"],
     "also": [["how often", "change", "changing", "replace", "replacing", "swap", "what kind", "which kind",
               "what type", "which type", "merv", "best filter*", "dirty"]],
     "not": ["car", "cars", "engine", "cabin", "vehicle", "truck", "motorcycle", "vacuum*", "purifier*", "pool",
             "aquarium", "fish", "dryer", "range hood", "water filter*", "camera*", "photo*"],
     "answers": ["Change a standard 1-inch furnace or AC filter every 1 to 3 months: monthly if you have pets or "
                 "allergies, every 3 months otherwise, and thicker 4-inch filters last about 6 months. A pleated "
                 "filter rated MERV 8 to 11 suits most homes, catching dust, pollen and pet dander without "
                 "choking the airflow; check the size printed on the old filter's frame."]},

    {"id": "home.storage.wall_bike_rack",
     "any": ["wall mounted", "wall mount*", "wall rack*", "wall hook*", "hang*", "hook*", "vertical"],
     "also": [["bike", "bikes", "bicycle", "bicycles"],
              ["advantage*", "benefit*", "good", "better", "worth", "why", "pros", "point", "help"]],
     "answers": ["It gets the bike off the floor, which frees up space in a garage, hallway or small apartment, and "
                 "keeps it from being knocked over, scratched or tripped over. Vertical hooks fit the most bikes in "
                 "the least space, and a mount at handlebar height makes it quick to grab and go; just screw it "
                 "into a stud or masonry so it holds the weight."]},

    {"id": "home.plants.light_needs",
     "any": ["light", "lighting", "sunlight", "sun", "grow light*", "grow lamp*"],
     "also": [["plant", "plants", "houseplant*", "succulent*", "seedling*", "herbs", "monstera", "pothos", "fern",
               "orchid*"],
              ["what kind", "which kind", "what type", "which type", "what sort", "best", "how much", "how many hours",
               "how bright"]],
     "not": ["power plant*", "plant based", "solar", "panel*", "photosynthesis", "why do", "why does",
             "do plants need", "does a plant need", "can plants", "without light", "without sunlight", "in the dark",
             "tomato*", "vegetable*", "garden*", "lawn*", "grass", "tree", "trees", "shrub*", "rose", "roses",
             "fruit*", "crop*", "aquarium", "tank"],
     "answers": ["Most houseplants do best in bright, indirect light, a few feet from a south- or west-facing window "
                 "or right beside an east-facing one. Succulents, cacti and herbs want several hours of direct sun, "
                 "while ferns, pothos and snake plants cope with lower light. In a dark room, a full-spectrum LED "
                 "grow light 15 to 30 cm above the plant for 12 to 14 hours a day works well."]},

    {"id": "home.garden.water_every_day",
     "any": ["water", "watering", "watered"],
     "also": [["every day", "everyday", "daily", "each day", "twice a day", "every other day", "how often",
               "how many times", "how frequently"],
              ["flower*", "garden*", "bed", "beds", "border*", "annual*", "perennial*", "roses", "tulips",
               "marigolds", "petunias", "zinnias", "sunflowers", "dahlias", "bulbs", "seedling*", "outdoor plant*",
               "vegetable garden", "veggie garden", "raised bed*", "them"]],
     "not": ["houseplant*", "indoor", "succulent*", "cactus", "cacti", "orchid*", "lawn", "grass", "drink",
             "drinking", "bottle*", "dog", "dogs", "cat", "cats", "pet", "pets", "fish", "tank", "aquarium",
             "chicken*", "bird*", "baby", "babies", "kids", "hydrat*", "tree", "trees", "shower", "bath"],
     "answers": ["Usually not: most garden flowers need about an inch (2.5 cm) of water a week, so a deep soak two "
                 "or three times a week works better than a daily sprinkle, which keeps roots shallow. Water daily "
                 "only for new seedlings, pots and hanging baskets, or in a heatwave, and check first by pushing "
                 "a finger into the soil: water when the top inch is dry."]},
]
