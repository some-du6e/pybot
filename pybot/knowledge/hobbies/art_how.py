"""Painting asks inside the painting hobby that the skill rows miss: starting abstract painting, and the two
basic watercolor methods (wet-on-wet and wet-on-dry). Also acrylics drying too fast."""

ENTRIES = [
    {"id": "hobbies.art_how.abstract_start",
     "any": ["abstract art", "abstract painting*", "abstract piece*", "abstract work", "abstract canvas*",
             "abstract acrylic*", "paint abstract", "painting abstract", "abstracts", "abstract style"],
     "also": [["start", "begin", "where do i", "how do i paint", "how to paint", "how can i paint", "how do i make",
               "how to make", "how do i get into", "first", "tips", "advice", "get into", "try", "learn to", "ideas",
               "new to"]],
     "not": ["abstract expressionis*", "abstract noun*", "abstract thinking", "abstract concept*", "abstract class*",
             "math", "algebra", "essay", "paper", "research", "museum", "buy", "sell*", "worth", "price", "explain",
             "appreciate", "understand", "interpret*", "meaning", "kids", "child*", "students", "history"],
     "answers": ["Start with a limited palette of three colors plus white, and a big brush or palette knife on cheap "
                 "canvas paper so you feel free to experiment. Pick one idea to build around, like a mood, a piece of "
                 "music or a zoomed-in photo, and play with contrast: thick against thin, dark against light, busy "
                 "against calm. Paint fast, step back often, and stop before it gets muddy."],
     "ask": ""},
    {"id": "hobbies.art_how.wet_on_wet",
     "any": ["wet on wet", "wet on dry", "wet in wet", "wet into wet", "wet and dry", "wet or dry"],
     "also": [["watercolor*", "watercolour*", "paint", "painting", "paints", "technique*", "wash", "washes"]],
     "not": ["bob ross", "oil*", "sanding", "sandpaper", "cat food", "dog food", "vacuum*", "suit", "suits", "wetsuit*",
             "hair", "shave", "shaving", "cough"],
     "answers": ["Wet-on-wet means painting onto paper you've already dampened, so colors bloom and blend into soft, "
                 "fuzzy edges, which is great for skies, water and backgrounds. Wet-on-dry means painting on dry "
                 "paper, so strokes keep crisp, hard edges, which is better for details and shapes. Most paintings "
                 "use both: wet-on-wet first for the big soft areas, then wet-on-dry once it has dried."],
     "ask": ""},
    {"id": "hobbies.painting.acrylic_drying",
     "any": ["drying so fast", "drying too fast", "dries so fast", "dries too fast", "dry so fast", "dry too fast",
             "drying too quickly", "dries too quickly", "dry too quickly",
             "keep my paint wet", "keep acrylics wet", "keep paint wet", "slow down drying", "slow drying",
             "longer working time", "working time", "open time", "drying on my palette", "dries on my palette", "dry on my palette",
             "dry before i", "dries before i", "drying before i"],
     "also": [["acrylic", "acrylics", "acrylic paint*", "paint", "paints", "palette"]],
     "not": ["nail*", "nail polish", "wall*", "house", "spray*", "car", "hair", "skin", "lips", "eyes", "clay",
             "glue", "concrete", "caulk", "wood stain*", "oil paint*", "oils", "watercolor*"],
     "answers": ["Use a stay-wet palette: a damp sponge or paper towel under baking parchment in a lidded box keeps "
                 "acrylics workable for days. Mist your paints and canvas lightly with a spray bottle, mix in a "
                 "retarder or slow-drying medium (about 10 to 15 percent), and squeeze out small amounts at a time. "
                 "Open-formula paints like Golden Open stay wet for hours."],
     "ask": ""},
]
