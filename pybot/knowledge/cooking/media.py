"""Cooking shows, chefs, cookbooks and ways to learn: what The Great British Bake Off, MasterChef, Chopped, Top
Chef, Hell's Kitchen and Nailed It! are, shows like MasterChef, baking competition shows, who a famous chef
is, famous chefs in general, cookbooks to learn from, cooking YouTube channels, cooking classes, and the best
way to learn to cook.

Plain "popular cooking shows" lists are the examples row ent.cooking_shows. Winners, new seasons, air times
and where a show streams right now are live asks, so the show entries skip them.
"""

from ._shared import has, is_yesno

NOT_LIVE = ["who won", "winner", "winners", "won the", "season", "seasons", "episode", "episodes", "tonight",
            "when does", "when is", "what time", "what channel", "where can i watch", "where to watch",
            "streaming", "stream", "tickets", "audition", "apply", "contestant", "contestants", "cast", "renewed"]
NOT_LEARN_LIVE = ["near me", "nearby", "in my area", "around here", "in my city", "in my town"]

_SHOWS = [
    (("bake off", "baking show", "gbbo", "great british baking"),
     "The Great British Bake Off is a gentle baking competition: a dozen amateur bakers meet in a tent in the "
     "English countryside, and each week brings a signature bake, a blind technical challenge and a showstopper "
     "before one baker goes home. Paul Hollywood and Prue Leith judge (Mary Berry did until 2016), and in the US "
     "it's called The Great British Baking Show."),
    (("masterchef", "master chef"),
     "MasterChef pits amateur home cooks against each other in timed challenges like the mystery box, invention "
     "tests and team service, and the judges send someone home each episode until one cook wins the title and a "
     "cash prize. It began in Britain in 1990; the US version, judged by Gordon Ramsay, started in 2010, and "
     "MasterChef Junior features cooks aged 8 to 13."),
    (("chopped",),
     "Chopped is a Food Network competition in which four chefs open baskets of mystery ingredients and must turn "
     "them into an appetizer, an entree and a dessert against the clock. After each round the judges 'chop' one "
     "chef, and the last one standing wins $10,000. Ted Allen has hosted it since 2009."),
    (("top chef",),
     "Top Chef is Bravo's competition for professional chefs: each episode has a quick-fire challenge and a "
     "bigger elimination challenge, judged by head judge Tom Colicchio and guests, until one chef takes the "
     "title. It has run since 2006 and is known for creative, high-level cooking."),
    (("hell's kitchen", "hells kitchen"),
     "Hell's Kitchen is Gordon Ramsay's competition in which two teams of chefs run a real dinner service each "
     "night under his famously fiery eye, and one chef is sent home after each service. The winner gets a head "
     "chef job at one of his restaurants. It has aired on Fox since 2005."),
    (("nailed it",),
     "Nailed It! is Netflix's comedy baking show: amateur bakers try to recreate elaborate cakes and desserts in "
     "a short time, usually with hilarious results, for a $10,000 prize. Nicole Byer hosts with chocolatier "
     "Jacques Torres as head judge."),
]

_LIKE_MASTERCHEF = ("If you like MasterChef, try MasterChef Junior, Top Chef (the closest, but with professional "
                    "chefs), Hell's Kitchen, Chopped and Next Level Chef. For something calmer, The Great British "
                    "Bake Off has the same tension with a much kinder mood.")

_CHEFS = [
    (("gordon ramsay", "ramsay"),
     "Gordon Ramsay is a Scottish-born British chef famous for his fiery temper on TV shows like Hell's Kitchen, "
     "Kitchen Nightmares and MasterChef. He trained under Marco Pierre White and in Paris, his restaurants have "
     "earned 17 Michelin stars over his career, and Restaurant Gordon Ramsay in London has held three since 2001."),
    (("julia child",),
     "Julia Child was an American cook who brought French cuisine to American home kitchens with her 1961 cookbook "
     "Mastering the Art of French Cooking and her TV show The French Chef, which began in 1963. She trained at Le "
     "Cordon Bleu in Paris, and the 2009 film Julie & Julia, with Meryl Streep, tells part of her story."),
    (("jamie oliver",),
     "Jamie Oliver is an English chef who became famous with The Naked Chef in 1999 and is known for quick, "
     "simple home cooking, with books like 30-Minute Meals and 5 Ingredients. He also campaigned for healthier "
     "school meals in Jamie's School Dinners."),
    (("anthony bourdain", "bourdain"),
     "Anthony Bourdain was an American chef, writer and TV host whose 2000 book Kitchen Confidential revealed life "
     "behind restaurant doors. His travel shows No Reservations and Parts Unknown explored the world through food "
     "and the people who make it. He died in 2018."),
    (("ina garten", "barefoot contessa"),
     "Ina Garten is the Barefoot Contessa, a self-taught American cook known for elegant but simple recipes for "
     "entertaining, like her roast chicken and lemon cake. Her Food Network show began in 2002, and her many "
     "cookbooks are bestsellers."),
    (("bobby flay",),
     "Bobby Flay is an American chef and Food Network star known for grilling and bold Southwestern flavors, with "
     "shows like Beat Bobby Flay, Throwdown and Iron Chef America. He opened his first restaurant, Mesa Grill, in "
     "New York in 1991."),
    (("guy fieri",),
     "Guy Fieri is the spiky-haired Food Network host of Diners, Drive-Ins and Dives, which has toured American "
     "comfort-food spots since 2007, and Guy's Grocery Games. He got his start by winning The Next Food Network "
     "Star in 2006."),
    (("wolfgang puck",),
     "Wolfgang Puck is an Austrian-born American chef who helped create California cuisine at Spago, his Los "
     "Angeles restaurant opened in 1982, famous for gourmet pizzas. He has catered the Oscars' Governors Ball for "
     "decades."),
    (("nigella lawson", "nigella"),
     "Nigella Lawson is an English food writer and TV cook known for relaxed, indulgent home cooking, with books "
     "like How to Eat and How to Be a Domestic Goddess and shows like Nigella Bites."),
    (("mary berry",),
     "Mary Berry is an English baker and food writer who judged The Great British Bake Off from 2010 to 2016. She "
     "has written more than 75 cookbooks, including Mary Berry's Baking Bible, and is loved for classic, "
     "reliable recipes like her lemon drizzle and Victoria sponge."),
    (("paul hollywood",),
     "Paul Hollywood is an English baker who has judged The Great British Bake Off since it began in 2010. He's an "
     "expert in bread, and his rare 'Hollywood handshake' is the show's highest praise."),
    (("martha stewart",),
     "Martha Stewart is an American businesswoman and TV host who built an empire on cooking, entertaining and "
     "home-making, starting with her 1982 book Entertaining and later Martha Stewart Living magazine."),
    (("emeril lagasse", "emeril"),
     "Emeril Lagasse is an American chef famous for New Orleans Creole and Cajun cooking at his restaurant Emeril's "
     "and for shouting 'Bam!' on Food Network shows like Emeril Live."),
    (("rachael ray", "rachel ray"),
     "Rachael Ray is an American TV cook best known for 30 Minute Meals on Food Network, which made quick, "
     "no-fuss dinners popular, and for her daytime talk show."),
    (("alton brown",),
     "Alton Brown is an American TV cook who explains the science behind cooking, most famously on Good Eats, "
     "which began in 1999. He also hosted Iron Chef America and Cutthroat Kitchen."),
    (("massimo bottura",),
     "Massimo Bottura is an Italian chef whose restaurant Osteria Francescana in Modena has three Michelin stars "
     "and was twice named the world's best restaurant. He's known for playful takes on Italian classics and for "
     "fighting food waste."),
    (("jose andres", "josé andrés"),
     "Jose Andres is a Spanish-American chef who brought tapas to the US and founded World Central Kitchen, which "
     "serves fresh meals to people hit by disasters and war around the world."),
    (("marco pierre white",),
     "Marco Pierre White is an English chef who in 1995 became the youngest chef at the time to win three "
     "Michelin stars, at 33. Famous for his temper and talent, he trained Gordon Ramsay, among others."),
]
CHEF_NAMES = [name for names, _ in _CHEFS for name in names]


def _show(turn, ctx):
    if has(turn, ("masterchef",)) or turn.has_any(("master chef",)):
        if turn.has_any(("like it", "like that", "similar", "other shows", "shows like", "more shows", "else to watch",
                         "something like")):
            return _LIKE_MASTERCHEF
    for keys, text in _SHOWS:
        if turn.has_any(keys):
            return ("Yes, it's a favorite. " + text) if is_yesno(turn) else text
    return _SHOWS[0][1]


def _baking_shows(turn, ctx):
    return ("The Great British Bake Off (The Great British Baking Show in the US) is the gold standard for kind, "
            "skilled baking. Nailed It! is the funniest, Food Network's Holiday and Spring Baking Championships "
            "are fun seasonal picks, and Netflix has Sugar Rush and Zumbo's Just Desserts for over-the-top "
            "desserts.")


def _chef(turn, ctx):
    for keys, text in _CHEFS:
        if turn.has_any(keys):
            return text
    return _CHEFS[0][1]


def _famous_chefs(turn, ctx):
    return ("Famous chefs include Gordon Ramsay (Hell's Kitchen, MasterChef), Julia Child, who brought French "
            "cooking to American kitchens, Jamie Oliver, Anthony Bourdain, Ina Garten, Wolfgang Puck, Nigella "
            "Lawson and Massimo Bottura, whose Osteria Francescana has twice been named the world's best "
            "restaurant.")


def _cookbooks(turn, ctx):
    if has(turn, ("baking", "bake", "baker", "bread", "cakes", "pastry")):
        return ("For baking, Mary Berry's Baking Bible is full of reliable classics, The Bread Baker's Apprentice by "
                "Peter Reinhart teaches bread step by step, and Joanne Chang's Flour and Stella Parks' BraveTart "
                "are great for American-style cakes, cookies and pastries.")
    return ("For learning to cook, Salt, Fat, Acid, Heat by Samin Nosrat explains why food tastes good, and How to "
            "Cook Everything by Mark Bittman covers every basic. The Joy of Cooking is the classic all-rounder, The "
            "Food Lab by J. Kenji Lopez-Alt is great if you like the science, and Ottolenghi Simple is a lovely "
            "next step.")


def _youtube(turn, ctx):
    if has(turn, ("baking", "bake", "baker", "bread", "cakes", "desserts")):
        return ("For baking, Preppy Kitchen and Sally's Baking Addiction have clear, reliable recipes, Claire "
                "Saffitz teaches pastry in a relaxed way, and King Arthur Baking's channel covers bread and pie "
                "basics.")
    return ("Great cooking channels are Joshua Weissman and Babish Culinary Universe for ambitious recipes, Chef "
            "John's Food Wishes and Pro Home Cooks for everyday cooking, J. Kenji Lopez-Alt and Adam Ragusea for "
            "the why behind techniques, and Maangchi for Korean food. Gordon Ramsay's channel is good for quick "
            "technique videos too.")


def _classes(turn, ctx):
    return ("Kitchen stores like Sur La Table and Williams Sonoma, community colleges and adult-education centers "
            "run hands-on beginner classes, usually a few hours long and built around one menu. Online, MasterClass "
            "has courses from Gordon Ramsay and Thomas Keller, and free YouTube channels like Food Wishes teach the "
            "basics, such as knife skills.")


def _learn(turn, ctx):
    return ("Learn a few techniques rather than lots of recipes: knife skills, sauteing, roasting, boiling pasta and "
            "rice, and seasoning with salt and acid. Cook the same handful of dishes until you know them by heart, "
            "then change one thing at a time. Salt, Fat, Acid, Heat by Samin Nosrat, Serious Eats and Chef John's "
            "Food Wishes on YouTube are great teachers.")


ENTRIES = [
    {"id": "cooking.media.show",
     "any": ["bake off", "great british baking show", "gbbo", "masterchef", "master chef", "top chef",
             "hell's kitchen", "hells kitchen", "nailed it"],
     "not": NOT_LIVE + ["recipe", "recipes"],
     "weight": 0.1,
     "answers": [_show]},
    # "Chopped" is also a cooking word, so it needs a show word.
    {"id": "cooking.media.chopped",
     "any": ["chopped"],
     "also": [["show", "tv", "food network", "chopped about", "chopped work", "watch", "watching", "judges",
               "competition", "program", "series", "contestants"]],
     "not": NOT_LIVE + ["chopped onion", "chopped onions", "chopped garlic", "chopped vegetables", "chopped salad",
                        "chopped nuts", "chopped tomatoes", "chopped herbs", "finely", "roughly", "tree", "trees",
                        "wood", "hair", "recipe", "recipes"],
     "weight": 0.05,
     "answers": [_show]},
    {"id": "cooking.media.baking_shows",
     "any": ["baking show", "baking shows", "baking competition", "baking competitions", "baking competition show",
             "baking competition shows", "baking series", "baking program", "baking programs", "cake show",
             "cake shows", "dessert show", "dessert shows", "baking reality show", "baking reality shows"],
     "not": NOT_LIVE + ["recipe", "recipes", "enter", "join", "compete in"],
     "weight": 0.1,
     "answers": [_baking_shows]},
    {"id": "cooking.media.chef",
     "any": CHEF_NAMES,
     "not": ["recipe", "recipes", "how do i", "how to", "how does he", "how does she", "scrambled", "eggs", "steak",
             "beef wellington", "restaurant near", "reservation", "tickets", "net worth", "married", "wife",
             "husband", "kids", "daughter", "son", "age", "how old"],
     "weight": 0.05,
     "answers": [_chef]},
    {"id": "cooking.media.famous_chefs",
     "any": ["famous chef", "famous chefs", "celebrity chef", "celebrity chefs", "well known chefs",
             "best chefs", "greatest chefs", "great chefs", "top chefs in the world", "best chef in the world",
             "most famous chef", "renowned chefs", "chefs i should know", "tv chefs", "television chefs"],
     "not": NOT_LIVE + ["recipe", "recipes", "become a chef", "become a famous chef", "how to become"],
     "weight": 0.1,
     "answers": [_famous_chefs]},
    {"id": "cooking.media.cookbooks",
     "any": ["cookbook", "cookbooks", "cook book", "cook books", "recipe book", "recipe books", "baking book",
             "baking books", "cooking book", "cooking books"],
     "also": [["good", "best", "recommend", "recommendation", "recommendations", "suggest", "suggestions", "classic",
               "classics", "favorite", "every cook", "should own", "should i get", "should i buy", "beginner",
               "beginners", "learn", "learning", "start with", "any", "which", "great", "must have", "essential",
               "popular"]],
     "not": ["make a", "making a", "make my own", "create", "creating", "write", "writing", "print", "printing",
             "our family", "family recipes", "my family", "family cookbook", "my own", "grandma", "grandmother",
             "grandmother's", "grandma's", "mom's", "organize", "organizing", "publish", "self publish", "design",
             "template", "store", "storage", "shelf", "holder", "stand", "kids", "children", "toddler"],
     "weight": 0.1,
     "answers": [_cookbooks]},
    {"id": "cooking.media.youtube",
     "any": ["youtube", "youtube channel", "youtube channels", "youtuber", "youtubers", "cooking channel",
             "cooking channels", "baking channel", "baking channels"],
     "also": [["cook", "cooking", "recipe", "recipes", "chef", "chefs", "food", "baking", "bake", "kitchen"]],
     "not": ["start a", "start my own", "my channel", "my own channel", "grow", "subscribers", "monetize", "upload",
             "video editing", "camera", "film"],
     "weight": 0.1,
     "answers": [_youtube]},
    {"id": "cooking.media.classes",
     "any": ["cooking class", "cooking classes", "cooking course", "cooking courses", "cooking lesson",
             "cooking lessons", "culinary class", "culinary classes", "culinary course", "baking class",
             "baking classes", "baking course", "baking courses", "online cooking", "cooking workshop",
             "cooking workshops"],
     "not": NOT_LEARN_LIVE + ["culinary school", "chef school", "career", "degree", "teach a", "teaching a", "run a",
                              "host a", "gift", "date"],
     "weight": 0.05,
     "answers": [_classes]},
    {"id": "cooking.media.learn",
     "any": ["best way to learn to cook", "best way to learn how to cook", "best way to learn cooking",
             "teach myself to cook", "teach myself how to cook", "teach myself cooking", "get better at cooking",
             "become a better cook", "be a better cook", "improve my cooking", "improve my cooking skills",
             "better at cooking", "cooking skills", "learn to cook well", "learn cooking"],
     "not": NOT_LEARN_LIVE + ["recipe", "recipes", "dish", "dishes", "meal", "meals", "what to cook", "what to make",
                              "where to start", "where do i start", "not sure where", "do not know where",
                              "kids", "children", "son", "daughter", "class", "classes", "course", "courses"],
     "answers": [_learn]},
]
