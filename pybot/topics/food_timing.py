"""Food questions about when and how long: food left out, eating late at night. Mostly asked
as yes/no questions ("Is it safe to eat pizza that sat out overnight?", "Is it bad to eat
before bed?"), so each carries yes/no cells (format in pybot/topics/verdicts/__init__.py)."""

_FOODS = ["food", "foods", "pizza", "rice", "chicken", "meat", "leftover*", "soup", "milk", "egg", "eggs", "pasta",
          "cake", "cooked", "dinner", "takeout", "take out", "curry", "stew", "sushi", "cheese", "salad", "fish",
          "turkey", "ham", "sandwich*", "meal", "meals"]

TOPICS = [
    {"id": "food.left_out",
     "any": ["left out", "sat out", "sitting out", "out overnight", "out all night", "left on the counter",
             "on the counter overnight", "at room temperature", "out of the fridge", "unrefrigerated",
             "not refrigerated", "in a hot car"],
     "also": [_FOODS],
     "tip": "Cooked food shouldn't sit out more than 2 hours, or 1 hour above 32°C (90°F), because bacteria multiply "
            "fast at room temperature. Cool leftovers quickly, refrigerate them in shallow containers and eat them "
            "within 3 to 4 days.",
     "yesno": {
         "safe": "No, cooked food shouldn't sit out for more than 2 hours (1 hour above 32°C or 90°F), because bacteria "
                 "multiply fast at room temperature and reheating won't destroy every toxin. Toss anything left out "
                 "overnight.",
     },
     "ask": "How long was it out?"},
    {"id": "food.late_eating",
     "any": ["eat late", "eating late", "eat before bed", "eating before bed", "eat right before bed", "late dinner*",
             "eat at night", "eating at night", "eat late at night", "food before bed", "snack before bed",
             "snacking before bed", "eat after 8", "eating after 8", "midnight snack*", "dinner late"],
     "tip": "Try to finish dinner 2 to 3 hours before bed, and if you're hungry later, keep it small: yogurt, a banana, "
            "a handful of nuts or toast. Heavy, spicy or fatty meals late at night are the ones that cause heartburn "
            "and restless sleep.",
     "yesno": {
         "okay": "A light snack is fine; what matters most is how much you eat over the whole day. A big, spicy or "
                 "fatty meal in the 2 to 3 hours before bed can cause heartburn and poorer sleep, so keep late bites "
                 "small.",
     },
     "ask": "Is it a snack or a full meal you're having late?"},
]
