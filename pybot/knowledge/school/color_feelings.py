"""Which color goes with a feeling or idea: "What color is linked with happiness?", "Which colour
represents peace?", "What's the color of jealousy?". colors_basics.py answers the other way round
(what a named color means) and how colors affect mood in general.

Each row is (key, words for the feeling or idea, answer). An entry needs one of those words and a
color ask (_ASK); decorating, clothes, lights and screens stay with their own areas (_NOT)."""

_ASK = ["what color", "what colour", "which color", "which colour", "what colors", "what colours",
        "which colors", "which colours", "color of", "colour of", "colors of", "colours of", "color for",
        "colour for", "colors for", "colours for", "color that", "colour that", "colors that", "colours that",
        "color is linked", "color is associated", "color associated", "colour associated", "colors associated",
        "color linked", "colour linked", "colors linked", "color represents", "colour represents",
        "color symbolizes", "colour symbolises", "color stands for", "colour stands for", "color means",
        "colour means"]

_NOT = ["wear", "wearing", "outfit", "clothes", "shirt", "dress", "pants", "jeans", "jacket", "shoes", "tie",
        "suit", "hair", "dye", "room", "wall", "walls", "bedroom", "kitchen", "bathroom", "office", "decor*",
        "paint", "painting", "paints", "car", "eyes", "eye", "skin", "nail*", "lipstick", "makeup", "logo",
        "website", "dream*", "aura*", "chakra*", "mood ring", "ring", "light", "lights", "lamp*", "bulb*", "led",
        "screen*", "wire", "wires", "wiring", "button", "cord", "cable*", "plug", "plugs", "outlet*", "charger",
        "battery", "power ranger*", "favorite", "favourite", "inside out", "sky", "ocean",
        "sea", "lake", "zodiac", "horoscope", "birthday", "my lucky", "should my", "should our", "should the",
        "invitation*", "wedding", "cake", "balloons", "decorations"]

_ROWS = [
    ("happiness", ["happiness", "happy", "happiest", "joy", "joyful", "joyous", "cheerful", "cheerfulness",
                   "optimism", "optimistic"],
     "Yellow is the color most linked with happiness. It's the color of sunshine, so it feels warm, bright "
     "and cheerful, which is why smiley faces are yellow. Orange comes close, standing for fun and "
     "enthusiasm."),
    ("love", ["love", "romance", "romantic", "passion", "passionate", "valentine*"],
     "Red is the color of love and passion, which is why Valentine's Day is full of red hearts and red roses. "
     "Pink stands for a gentler kind of love: sweetness, affection and caring."),
    ("anger", ["anger", "angry", "rage", "fury", "furious"],
     "Red is the color of anger. An angry face flushes red, and people say they're \"seeing red\" when "
     "they're furious. Red is also the color of danger and alarm, which fits that hot, worked-up feeling."),
    ("danger", ["danger", "dangerous", "warning", "warnings", "alarm", "emergency", "emergencies", "hazard",
                "hazards"],
     "Red is the color of danger and warning, which is why stop signs, fire alarms and emergency buttons are "
     "red. Yellow means caution, and bright orange is used for things that must be seen, like traffic cones "
     "and safety vests."),
    ("caution", ["caution", "cautious", "slow down"],
     "Yellow means caution, as on a yellow traffic light, wet-floor signs and school-zone signs: slow down and "
     "pay attention. Red is the stronger warning, meaning stop or danger."),
    ("calm", ["calm*", "relax*", "peaceful", "tranquil*", "serene", "serenity", "soothing", "restful"],
     "Blue is the color most linked with calm. It reminds us of a clear sky and still water, which is why "
     "it's popular in spas and hospitals. Soft greens feel restful too, because they remind us of nature."),
    ("peace", ["peace", "truce", "harmony"],
     "White is the classic color of peace: a white dove is the symbol of peace and a white flag signals a "
     "truce. Light blue stands for peace too, which is why the United Nations flag is blue."),
    ("sadness", ["sad", "sadness", "sorrow", "sorrowful", "depressed", "depression", "melancholy", "gloomy",
                 "unhappy", "unhappiness"],
     "Blue is the color most linked with sadness, which is why people say they're \"feeling blue\" and sad "
     "songs are called the blues. Gray goes with gloomy moods too, like a dull, cloudy day."),
    ("jealousy", ["jealous", "jealousy", "envy", "envious"],
     "Green is the color of jealousy and envy. People say someone is \"green with envy,\" and Shakespeare "
     "called jealousy \"the green-eyed monster\" in his play Othello."),
    ("hunger", ["hungry", "hunger", "appetite", "appetizing"],
     "Red is the color most often said to make people hungry, with yellow and orange close behind, which is "
     "why so many fast-food signs use them. Blue is said to curb appetite, since very few natural foods "
     "are blue."),
    ("trust", ["trust", "trustworthy", "loyal", "loyalty", "honesty", "honest", "reliable", "dependable",
               "stability"],
     "Blue is the color most linked with trust and loyalty, which is why so many banks, hospitals and tech "
     "companies use it. People even call a loyal friend \"true blue.\""),
    ("royalty", ["royal", "royalty", "luxury", "luxurious", "nobility", "kings", "queens", "emperors"],
     "Purple is the color of royalty and luxury. Purple dye was once so rare and costly, made from thousands "
     "of tiny sea snails, that only kings, queens and emperors could afford it. Gold stands for royalty and "
     "riches too."),
    ("wealth", ["money", "wealth", "wealthy", "riches", "prosperity", "success", "successful"],
     "Gold is the color of wealth and success almost everywhere, and in the US green is linked with money "
     "because dollar bills are green. In China red and gold stand for prosperity, so they fill New Year "
     "decorations and gift envelopes."),
    ("nature", ["nature", "growth", "environment", "environmental", "eco", "ecology", "renewal", "new life"],
     "Green is the color of nature and growth, like fresh leaves and grass, so it stands for the environment, "
     "health and new life. That's why eco-friendly products and recycling signs so often use it."),
    ("luck", ["luck", "lucky", "good fortune"],
     "Green is the lucky color in many Western countries, thanks to Ireland and the four-leaf clover. In China "
     "red is the color of luck, so it's used for weddings, New Year decorations and money envelopes."),
    ("purity", ["purity", "pure", "innocence", "innocent", "cleanliness", "new beginnings", "fresh start"],
     "White stands for purity and innocence in many cultures, which is why brides often wear white. It also "
     "suggests cleanliness and a fresh start, like a blank page or new snow."),
    ("mourning", ["death", "mourning", "mourn", "grief", "grieving", "funeral", "funerals"],
     "In many Western countries black is the color of mourning, so people wear it to funerals. In China, "
     "Japan and other parts of East Asia, and at Hindu funerals in India, white is traditionally worn for "
     "mourning instead."),
    ("fear", ["fear", "scary", "spooky", "evil", "mystery", "mysterious"],
     "Black is the color most linked with fear, mystery and evil, because it's the color of darkness and the "
     "unknown, which is why villains and Halloween decorations use so much of it. Yellow is an old symbol "
     "of cowardice, as in calling someone \"yellow.\""),
    ("courage", ["courage", "courageous", "brave", "bravery", "valor", "valour", "strength", "power",
                 "powerful"],
     "Red is the color most linked with courage, strength and power. It's the color of fire and blood, and "
     "many national flags use red to honor bravery. Black stands for power and authority too, which is why "
     "judges wear black robes."),
    ("hope", ["hope", "hopeful"],
     "Green is often linked with hope, because it's the color of new leaves in spring. Yellow stands for hope "
     "too: people tie yellow ribbons while they wait for loved ones to come home safely."),
    ("friendship", ["friendship", "friendly"],
     "Yellow is the color most linked with friendship, which is why yellow roses are the classic flower to "
     "give a friend. Its sunny, cheerful feel says warmth without the romance of red."),
    ("creativity", ["creativity", "creative", "imagination", "imaginative", "inspiration"],
     "Purple is the color most linked with creativity and imagination, mixing calm blue with lively red. "
     "Orange goes with creativity too, standing for enthusiasm and fun."),
    ("wisdom", ["wisdom", "wise", "intelligence", "intelligent"],
     "Purple is often linked with wisdom and dignity, and blue with intelligence and clear, calm thinking. "
     "Both feel serious and thoughtful, unlike playful yellow or orange."),
    ("excitement", ["excitement", "exciting", "excited", "enthusiasm", "enthusiastic", "energetic"],
     "Red and orange are the colors most linked with excitement and energy: red for passion and action, "
     "orange for enthusiasm and fun. That's why sports teams, sale signs and fast-food brands use them "
     "so much."),
]


def _entries():
    out = []
    for key, words, answer in _ROWS:
        # "the happiest color", "a calming colour": the feeling word itself can frame the ask
        paired = ["%s %s" % (w, c) for w in words if not w.endswith("*")
                  for c in ("color", "colour", "colors", "colours")]
        out.append({"id": "school.colors.feeling_" + key,
                    "any": words,
                    "also": [_ASK + paired],
                    "not": _NOT,
                    "answers": [answer]})
    return out


ENTRIES = _entries()
