"""Which color goes with a feeling or idea: "What color is linked with happiness?", "What color
represents love?", "Which color means danger?", "What color symbolizes peace?". The other way round
("What does the color red mean?") is colors_basics.py's; how colors affect mood in general is its
school.colors.mood entry. Painting a room or choosing an outfit is for home and fashion."""

_COLOR = ["color", "colour", "colors", "colours"]
_LINK = ["linked", "link", "links", "associated", "associate", "association", "represent", "represents",
         "representing", "symbolize", "symbolizes", "symbolise", "symbolises", "symbol", "stand for", "stands for",
         "mean", "means", "signify", "signifies", "connected", "related", "goes with", "go with", "show", "shows",
         "express", "expresses", "used for", "make you", "makes you", "make people", "makes people"]
# Decorating, dressing and branding asks: home, fashion and work answer those.
_NOT = ["paint", "painting", "room", "rooms", "bedroom", "wall", "walls", "kitchen", "office", "decor*", "wear",
        "wearing", "outfit", "dress", "shirt", "clothes", "tie", "suit", "hair", "nails", "logo", "brand*",
        "website", "marketing", "car", "flag", "flags", "aura", "chakra", "candle*", "rose", "roses", "flower*",
        "ribbon", "belt", "light", "lights", "led"]

# (key, words for the feeling or idea, answer)
_FEELINGS = [
    ("happiness", ["happiness", "happy", "joy", "joyful", "cheerful", "cheer", "optimism", "optimistic"],
     "Yellow is the color most often linked with happiness: it's bright and sunny, so it feels cheerful and "
     "optimistic. Orange, its warm neighbor, comes a close second."),
    ("calm", ["calm", "calmness", "calming", "relaxation", "relaxing", "relaxed", "tranquility", "serenity",
              "peaceful"],
     "Blue is the color most linked with calm, like a clear sky or still water, and soft greens feel restful "
     "too, which is why both are popular in spas and bedrooms."),
    ("peace", ["peace"],
     "White is the classic color of peace, as in the white dove and the white flag of truce, and soft blue is "
     "linked with peace and calm too."),
    ("sadness", ["sadness", "sad", "sorrow", "melancholy", "depression"],
     "Blue is the color most linked with sadness, which is why we say \"feeling blue\" and why sad music is "
     "called the blues. Gray goes with gloomy, low moods too."),
    ("love", ["love", "romance", "romantic", "passion", "passionate"],
     "Red is the color of love and passion, which is why hearts and Valentine's roses are red. Pink stands for "
     "a softer, sweeter kind of love and affection."),
    ("anger", ["anger", "angry", "rage", "fury", "mad"],
     "Red is the color most linked with anger, from \"seeing red\" to a face flushed red with rage, because it's "
     "the color of heat, blood and alarm."),
    ("danger", ["danger", "dangerous", "warning", "warnings", "alarm", "emergency", "stop"],
     "Red is the color of danger and stopping, which is why stop signs, fire alarms and warning lights are red. "
     "Yellow and orange mean caution, as on wet-floor signs and road-work cones."),
    ("trust", ["trust", "trustworthy", "loyalty", "loyal", "reliability", "reliable", "honesty", "security"],
     "Blue is the color most linked with trust and loyalty, which is why so many banks, hospitals and tech "
     "companies use it. A \"true blue\" friend is a loyal one."),
    ("envy", ["envy", "envious", "jealousy", "jealous"],
     "Green is the color of envy and jealousy, as in \"green with envy\" and Shakespeare's \"green-eyed "
     "monster\" in Othello."),
    ("nature", ["nature", "growth", "environment", "eco", "health", "freshness", "spring"],
     "Green is the color of nature, growth and health, the color of leaves and grass, which is why it's used "
     "for anything eco-friendly or fresh."),
    ("hope", ["hope", "hopeful", "renewal"],
     "Green is the color most linked with hope and new beginnings, like fresh leaves in spring, and some people "
     "link soft yellow with hope too."),
    ("royalty", ["royalty", "royal", "luxury", "wealth", "power", "nobility"],
     "Purple is the color of royalty and luxury, because its dye was once so rare and costly that only kings "
     "and emperors could afford it. Gold goes with wealth and success."),
    ("purity", ["purity", "pure", "innocence", "innocent", "cleanliness", "clean"],
     "White is the color of purity and innocence in many Western cultures, which is why it's worn by brides "
     "and used for doctors' coats."),
    ("death", ["death", "mourning", "funeral", "funerals", "grief"],
     "Black is the color of death and mourning in most Western countries, so people wear it to funerals, while "
     "in parts of East Asia white is the color of mourning."),
    ("energy", ["energy", "energetic", "excitement", "exciting", "enthusiasm", "warmth"],
     "Red and orange are the colors most linked with energy and excitement: they're warm and bold, and they "
     "can even make your heart beat a little faster."),
    ("creativity", ["creativity", "creative", "imagination", "mystery", "magic", "wisdom"],
     "Purple is the color most linked with creativity, imagination and a touch of mystery or magic, which is "
     "why it shows up so often in fantasy art and wizards' robes."),
    ("luck", ["luck", "lucky", "good fortune"],
     "Green is the lucky color in Ireland and much of the West, think four-leaf clovers, while in China red is "
     "the color of luck and good fortune, used for New Year envelopes and weddings."),
    ("fear", ["fear", "scary", "scared", "horror", "evil"],
     "Black is the color most linked with fear and the unknown, the color of darkness and night, and deep red "
     "adds a sense of danger in horror movies."),
    ("courage", ["courage", "bravery", "brave", "strength"],
     "Red is the color of courage and strength, which is why it appears on so many flags and in heroes' "
     "costumes."),
]

ENTRIES = [
    {"id": "school.colors.feeling_" + key,
     "any": words,
     "also": [_COLOR, _LINK],
     "not": _NOT,
     "answers": [answer],
     "ask": ""}
    for key, words, answer in _FEELINGS
]
