"""Creative hobbies narrowed by what the user wants from one: "I want a creative pastime. Can
you suggest something relaxing?" (format in __init__.py: rows have
`names`, the qualifier phrases, and `text`). Rows answer only when the message asks for something
creative, so each list holds creative picks for that need, except rows with "creative": False,
which answer any hobby need the examples lists don't cover (sporty, challenging, with kids)."""

KINDS = [
    {"id": "untalented",
     "names": ["not artistic", "not very artistic", "not creative", "not very creative", "no talent",
               "not talented", "cannot draw", "can not draw", "bad at art", "not good at art", "not good at drawing",
               "not artsy", "not that creative", "not that artistic", "not naturally creative"],
     "text": "You don't need talent to start: crochet, embroidery kits, paint-by-numbers, origami, polymer clay and "
             "phone photography all follow clear steps, and drawing is a skill anyone can learn with 15 minutes a "
             "day. Everyone's first pieces are wobbly, and that's part of the fun."},
    {"id": "relaxing",
     "names": ["relaxing", "relax", "calming", "calm", "peaceful", "stress relief", "relieve stress", "unwind",
               "de stress", "destress", "anxiety", "mindful", "therapeutic", "soothing", "chill"],
     "text": "Relaxing creative hobbies include knitting or crochet, embroidery and cross-stitch, watercolor painting, "
             "adult coloring books, journaling, origami and pottery. Repetitive, hands-on crafts like knitting calm "
             "the mind much like meditation."},
    {"id": "home",
     "names": ["at home", "from home", "indoors", "indoor", "in my apartment", "small apartment", "small space",
               "without leaving the house", "in the house"],
     "text": "Creative hobbies you can do at home include drawing and watercolor, knitting or crochet, embroidery, "
             "baking and cake decorating, candle making, digital art, creative writing and learning an instrument "
             "with online lessons. Most need only a small table and a few supplies."},
    {"id": "cheap",
     "names": ["cheap", "inexpensive", "affordable", "on a budget", "tight budget", "low cost", "not expensive",
               "without spending", "much money", "a lot of money", "for free", "costs nothing", "low budget"],
     "text": "Cheap creative hobbies include drawing (just a pencil and sketchbook), origami, crochet, embroidery, "
             "creative writing, phone photography, singing and watercolor with a student set. Most cost under $20 to "
             "start, and your library has free how-to books."},
    {"id": "social",
     "names": ["social", "with friends", "meet people", "meet new people", "make friends", "making friends",
               "with others", "with other people", "in a group", "group activity"],
     "text": "Social creative hobbies include a community choir, pottery or painting classes, improv or community "
             "theater, a knitting circle, a writing group and dance classes. A weekly class is the easiest way to "
             "make friends who share the interest."},
    {"id": "quick",
     "names": ["quick", "much time", "a lot of time", "little time", "limited time", "busy", "few minutes",
               "15 minutes", "30 minutes", "lunch break", "short bursts"],
     "text": "Creative hobbies that fit into 15 to 30 minutes are sketching, journaling, crochet, embroidery, origami, "
             "phone photography and calligraphy practice. Keep your supplies out where you can grab them, and a "
             "little every day adds up fast."},
    {"id": "beginner",
     "names": ["easy", "easiest", "beginner", "beginners", "simple", "easy to learn", "easy to start", "never done",
               "complete beginner", "total beginner", "no experience"],
     "text": "Easy creative hobbies for beginners are drawing, watercolor painting, crochet, embroidery, "
             "paint-by-numbers kits, origami, polymer clay and phone photography. All are cheap to start and have "
             "great free tutorials on YouTube."},
    {"id": "unique",
     "names": ["unique", "unusual", "out of the box", "uncommon", "niche", "not mainstream", "offbeat", "quirky"],
     "text": "Unusual creative hobbies to try are linocut printmaking, bookbinding, stained glass, resin art, needle "
             "felting, terrarium building, calligraphy and macrame. Craft stores and community centers often run "
             "one-day workshops to try them."},
    {"id": "outdoors",
     "names": ["outdoors", "outdoor", "outside", "in nature", "fresh air"],
     "text": "Creative hobbies you can do outdoors include nature and landscape photography, sketching or watercolor "
             "painting on location, gardening and flower arranging, and nature journaling. A small sketchbook and "
             "your phone camera are all you need to start."},
    {"id": "useful",
     "names": ["useful", "practical", "functional", "things i can use", "things i can actually use"],
     "text": "Creative hobbies that make useful things are sewing and mending, knitting or crochet (hats, scarves, "
             "blankets), woodworking (shelves, cutting boards), pottery (mugs, bowls), candle and soap making, and "
             "baking bread."},
    {"id": "sporty", "creative": False,
     "names": ["sporty", "athletic", "active", "physical", "keep fit", "stay fit", "get fit", "get in shape",
               "stay active", "keep me active", "exercise"],
     "text": "Sporty hobbies that are easy to pick up are swimming, cycling, running, pickleball, tennis, badminton, "
             "bouldering at a climbing gym, martial arts and dance classes, or a recreational volleyball or soccer "
             "league. A beginner class or league is the easiest way in, and it's social too."},
    {"id": "challenging", "creative": False,
     "names": ["challenging", "a challenge", "mentally stimulating", "keep my mind sharp", "keeps my mind sharp",
               "keep my brain", "brain", "intellectual", "stimulating", "something difficult"],
     "text": "Challenging hobbies that reward practice are learning an instrument or a new language, chess, coding, "
             "rock climbing, woodworking, oil painting and training for a half marathon. Pick one with clear "
             "milestones so you can see your progress."},
    {"id": "family", "creative": False,
     "names": ["with my kids", "with my children", "with my son", "with my daughter", "with the kids", "with kids",
               "with my family", "family friendly", "whole family", "with my grandkids", "with my grandchildren"],
     "text": "Hobbies to share with kids are baking, gardening, hiking with a nature scavenger hunt, board games, LEGO, "
             "painting and simple crafts like origami, birdwatching, cycling and stargazing. Pick something where "
             "they use their hands and see results quickly."},
    {"id": "family_creative",
     "names": ["with my kids", "with my children", "with my son", "with my daughter", "with the kids", "with kids",
               "with my family", "family friendly", "whole family", "with my grandkids", "with my grandchildren"],
     "text": "Creative hobbies to share with kids are baking and decorating cookies, painting rocks or flower pots, "
             "simple crafts like friendship bracelets, paper mache and origami, LEGO building, sunflowers and radishes "
             "in the garden, and making a family photo book. Pick projects they can finish in one sitting."},
]
