"""Doneness temperature for chicken and how much stock risotto takes (task #977), asked on their own
("What temperature should chicken be cooked to?") or after a first answer about roasting or risotto
("What temperature should it be inside?", "How much broth per cup of rice?"), which the contextual layer
reads with the earlier message in front."""

ENTRIES = [
    {"id": "cooking.chicken.done_temperature",
     "any": ["chicken", "chickens", "turkey", "poultry", "drumstick*", "chicken breast*", "chicken thigh*"],
     "also": [["internal temp*", "inside reach", "inside be", "inside get", "inside temp*", "what temp*",
               "what temperature", "how hot should", "how hot does", "thermometer", "safe temp*", "when is it done",
               "know when it is done", "know it is done", "is it done", "cooked through", "degrees"]],
     "not": ["fridge", "freezer", "refrigerat*", "leftover*", "thaw*", "defrost*", "egg", "eggs", "chick", "chicks",
             "coop", "hen", "hens", "pet", "pets"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Take chicken to 165 F (74 C) inside. Use a meat thermometer: for a whole bird, check deep in the "
                 "thigh near the bone without touching it, since that part cooks slowest. Roast at 400 to 425 F (200 "
                 "to 220 C), then let it rest 10 to 15 minutes so it stays juicy."]},

    {"id": "cooking.risotto.stock_per_cup_rice",
     "any": ["rice"],
     "also": [["how much stock", "how much broth", "stock per", "broth per", "cups of stock", "cups of broth",
               "how much chicken stock", "how much vegetable stock"]],
     "not": ["rice cooker", "fried rice", "sushi", "pudding", "risotto"],
     "weight": 0.15,
     "ask": "",
     "answers": ["Risotto takes roughly 750 ml to 1 litre (3 to 4 cups) of simmering stock for each cup of rice, "
                 "poured in a ladleful at a time; a covered pilaf needs much less, about 1 1/2 to 2 cups per cup of "
                 "rice."]},

    {"id": "cooking.risotto.stock_ratio",
     "any": ["risotto", "risottos", "arborio", "carnaroli"],
     "also": [["how much stock", "how much broth", "how much liquid", "how much water", "stock per", "broth per",
               "liquid per", "per cup", "ratio", "how many cups", "how much do i need", "how much should i use"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["Risotto drinks a lot: count on roughly 750 ml to 1 litre (3 to 4 cups) of simmering stock for every "
                 "cup of rice. Pour it in a ladleful at a time, stirring until each is absorbed, for 18 to 20 minutes, "
                 "until it's creamy with a slight bite."]},
]
