"""More sports terms: figure skating jumps and moves, and awards, trophies and races people ask
about by name. Terms that are also ordinary words carry a "sense" list. Format in
pybot/modules/glossary.py."""

_SKATING = ["skating", "skater", "skaters", "skate", "skates", "ice", "rink", "jump", "jumps", "olympics", "spin"]
_GOLF = ["golf", "golfer", "golfers", "golfing", "course", "round", "rounds", "par", "scratch", "masters", "augusta"]

TERMS = [
    # ---- Figure skating ----
    {"term": "axel", "aka": ["axel jump", "triple axel", "double axel", "quad axel"],
     "def": "An axel is the figure skating jump taken off forward, which makes it the hardest: it has an extra half "
            "rotation, so a triple axel is three and a half turns in the air. It's named after Norwegian skater Axel "
            "Paulsen, who first did it in 1882."},
    {"term": "lutz", "aka": ["lutz jump", "triple lutz"],
     "def": "A lutz is a figure skating jump taken off a back outside edge with a tap of the other skate's toe pick, "
            "rotating against the curve the skater was traveling on, which makes it one of the hardest jumps after "
            "the axel. It's named after Austrian skater Alois Lutz."},
    {"term": "salchow", "aka": ["salchow jump", "triple salchow"],
     "def": "A salchow is a figure skating jump taken off a back inside edge, with the free leg swinging around to "
            "start the turn, and landed on the other foot. It's named after Swedish skater Ulrich Salchow, who first "
            "did it in 1909."},
    {"term": "toe loop", "aka": ["toe loop jump", "triple toe loop"], "sense": _SKATING,
     "def": "A toe loop is the simplest figure skating jump: the skater takes off from a back outside edge with a "
            "tap of the other skate's toe pick and lands on the same foot, so it's often the second jump in a "
            "combination."},
    {"term": "death spiral", "sense": _SKATING,
     "def": "A death spiral is a pairs figure skating move: the man pivots in a low crouch holding the woman's hand "
            "while she circles around him on one edge, stretched out almost flat, with her head just above the ice."},
    {"term": "ice dance", "aka": ["ice dancing"],
     "def": "Ice dance is the figure skating discipline for couples that focuses on rhythm, footwork and close "
            "partnering, like ballroom dancing on ice: there are no big jumps or overhead lifts. It has been an "
            "Olympic event since 1976."},
    # ---- Kinds of sport ----
    {"term": "team sport", "aka": ["team sports"],
     "def": "A team sport is one where players work together on the same side against another team, like soccer, "
            "basketball, volleyball, baseball and hockey, so passing, communication and set positions matter. In "
            "individual sports, like tennis singles, golf, swimming or running, each athlete competes alone."},
    {"term": "individual sport", "aka": ["individual sports", "solo sport", "solo sports"],
     "def": "An individual sport is one where each athlete competes for themselves, like tennis singles, golf, "
            "swimming, running, gymnastics or boxing, so the result is all down to you. In team sports, like soccer "
            "or basketball, players work together against another team."},
    # ---- Golf ----
    {"term": "handicap", "aka": ["golf handicap", "handicap index"], "sense": _GOLF,
     "def": "A golf handicap measures a player's ability as roughly how many strokes over par they usually shoot, so "
            "players of different levels can compete fairly: a 10 handicap takes 10 strokes off their score in a "
            "net competition. A scratch golfer's handicap is 0, and the maximum is 54."},
    {"term": "green jacket", "sense": _GOLF,
     "def": "The green jacket is the prize for winning the Masters at Augusta National: the previous champion helps "
            "the new one into it, and the winner keeps it for a year before it returns to the club. Club members "
            "have worn green jackets since 1937, and champions since 1949."},
    # ---- Awards and races ----
    {"term": "ballon d'or", "aka": ["ballon dor", "ballon d or", "golden ball award"],
     "def": "The Ballon d'Or is soccer's most famous individual award, given every year by France Football magazine "
            "to the best player in the world. Lionel Messi has won it a record eight times, Cristiano Ronaldo five, "
            "and there has been a women's award since 2018."},
    {"term": "iditarod", "aka": ["iditarod race", "iditarod trail sled dog race"],
     "def": "The Iditarod is a sled dog race across Alaska, about 1,000 miles (1,600 km) from Anchorage to Nome, held "
            "every March since 1973. Mushers and teams of up to 14 dogs take about 8 to 15 days, and it honors the "
            "1925 serum run that rushed medicine to Nome."},
]
