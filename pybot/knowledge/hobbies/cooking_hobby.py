"""Cooking as a creative hobby ("I'm looking for a new hobby, something creative. <ask>?"): making food
look good on the plate, developing your own recipes, and the core techniques worth learning first.
Dish-by-dish cooking asks stay with pybot/knowledge/cooking/."""

# Food words; the trigger words themselves ("plating", "presentation") do not count.
_FOOD = ["food", "dish", "dishes", "meal", "meals", "cooking", "cook", "dinner", "dinners", "recipe*", "dessert*",
         "appetizer*", "cake*", "salad*", "chef*", "restaurant", "lunch", "brunch", "breakfast", "chicken", "roast",
         "steak", "salmon", "fish", "pasta", "turkey", "lamb", "soup", "curry"]

_ROASTS = ("roast", "roasted", "whole chicken", "turkey", "ham", "leg of lamb", "pork loin", "brisket", "prime rib")


def _presentation(turn, ctx):
    if turn.has_any(_ROASTS):
        return ("Carve it in the kitchen rather than at the table, then fan the slices on a warm platter over the "
                "roasted vegetables, with the legs and wings tucked at the ends. Spoon a little of the pan juices "
                "over the top, add lemon halves and a few sprigs of rosemary or thyme, and serve the rest of the "
                "gravy in a small jug.")
    return ("Plate on a plain white dish so the colors stand out, and leave some empty space instead of filling "
            "it edge to edge. Build a little height in the middle, use odd numbers of items, add contrast with a "
            "bright garnish like fresh herbs, a lemon wedge or a swirl of sauce, and wipe the rim clean before "
            "you serve.")


ENTRIES = [
    {"id": "hobbies.cooking.presentation",
     "any": ["food look*", "dish look*", "dishes look*", "plate look*", "meal look*", "meals look*", "dinner look*",
             "look more appealing", "look appealing", "look appetizing", "look more appetizing", "look prettier",
             "look fancy", "look fancier", "look impressive", "look elegant", "look festive", "look professional", "look like a restaurant", "restaurant quality",
             "presentation", "present my food", "present food", "present dishes", "present a dish", "plating",
             "plate my food", "plate food", "plate a dish", "plate dishes", "plate like", "garnish*", "food styling",
             "make food pretty", "make my food pretty", "make my dishes pretty", "presentable"],
     "also": [_FOOD],
     "not": ["work presentation", "presentation at work", "powerpoint", "slides", "slide deck", "public speaking",
             "speech", "interview", "school", "class project", "photo*", "picture*", "instagram", "camera", "dog", "cat",
             "makeup", "skin", "hair", "outfit", "clothes", "room", "house", "garden", "resume", "website", "business",
             "restaurant menu", "plate tectonic*", "license plate*", "gold", "silver", "chrome", "nickel", "metal",
             "jewelry", "electroplat*", "plated", "car", "bumper"],
     "weight": 0.1,
     "answers": [_presentation]},
    {"id": "hobbies.cooking.recipe_development",
     "any": ["my own recipe*", "own recipes", "create recipes", "create a recipe", "creating recipes", "create my own",
             "invent recipes", "invent a recipe", "make up recipes", "make up my own", "develop recipes",
             "develop a recipe", "developing recipes", "recipe development", "come up with recipes",
             "come up with a recipe", "come up with my own", "write a recipe", "writing recipes", "write recipes",
             "experiment with recipes", "experimenting with recipes", "tweak recipes", "tweak a recipe",
             "modify recipes", "modify a recipe", "adapt a recipe", "adapt recipes", "own twist", "my own twist",
             "recipe developer"],
     "also": [["recipe*", "dish", "dishes", "cook", "cooking", "food", "flavor*", "flavour*", "meal*", "baking", "bake",
               "kitchen", "ingredients"]],
     "not": ["cocktail*", "kids", "children", "school", "homework", "app", "website", "blog", "book deal", "sell",
             "business", "copyright"],
     "answers": ["Start from a recipe you already love and change one thing at a time, like a spice, a sauce or the "
                 "cooking method, so you know what made the difference. Balance salt, fat, acid and heat, taste as you "
                 "go, and write down exact amounts and times while you cook. When a version works, make it again to "
                 "check it, then let friends try it for honest feedback."]},
    {"id": "hobbies.cooking.techniques",
     "any": ["cooking techniques", "cooking skills", "basic techniques", "basic cooking", "cooking basics",
             "kitchen skills", "skills every cook", "techniques every cook", "techniques should i learn",
             "techniques i should learn", "skills should i learn", "skills i should learn", "cooking methods",
             "methods of cooking", "essential techniques", "basic skills", "fundamental techniques",
             "fundamentals of cooking"],
     "also": [["cook", "cooking", "cooks", "kitchen", "chef*", "culinary", "food", "recipes"]],
     "not": ["kids", "children", "toddler*", "camp*", "grill*", "bbq", "baking", "bake", "pastry", "knife sharpening",
             "job", "career", "culinary school", "resume", "photography", "painting", "drawing", "knitting"],
     "answers": ["Start with knife skills, since a sharp chef's knife and a steady dice and slice speed up everything. "
                 "Then learn to saute in a hot pan, roast vegetables and meat at about 200°C (400°F), boil and simmer "
                 "pasta, rice and soups, and make a quick pan sauce. Season with salt as you go and taste often: with "
                 "those skills you can cook most weeknight dinners."]},
]
