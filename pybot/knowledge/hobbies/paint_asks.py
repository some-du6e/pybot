"""Painting sub-asks a beginner has after the first few sessions: paper that buckles under watercolor,
blending acrylics, which brushes to buy first, and what acrylics can go on. Washes, brush care, paint
grades and drying times are in skills.py, art_care.py, art_paints.py and art_how.py."""

_PAINT = ["paint", "paints", "painting", "paintings", "painted", "acrylic*", "watercolor*", "watercolour*",
          "gouache", "oil paint*", "oils", "artist*", "art", "canvas*"]

# House and craft painting, hair and make-up use the same words.
_NOT_ART = ["wall", "walls", "room", "rooms", "ceiling*", "house", "fence*", "deck", "door*", "cabinet*",
            "furniture", "car", "nail polish", "nails", "makeup", "make up", "foundation", "eyeshadow", "my hair",
            "hair dye*", "hair colo*",
            "teeth", "toothbrush*", "dog", "cat", "roller*", "spray paint*", "drywall", "wallpaper"]

ENTRIES = [
    {"id": "hobbies.paint.paper_buckling",
     "any": ["buckl*", "warp*", "cockl*", "wrinkl*", "rippl*", "wavy", "curl up", "curls up", "curling up",
             "bubbl*", "not flat", "stay flat", "keep it flat", "lie flat", "stretch* paper", "stretch* the paper",
             "stretch* watercolor paper", "stretch* watercolour paper", "stretch* my paper",
             "tape it down", "tape down", "tape the paper", "tape my paper"],
     "also": [["paper", "papers", "sheet", "sheets", "sketchbook*", "page", "pages", "pad"],
              ["watercolor*", "watercolour*", "gouache", "paint*", "wet", "wash*", "ink"]],
     "not": _NOT_ART + ["wood", "floor*", "laminate", "vinyl", "record*", "book cover*", "printer", "print*",
                        "photo*", "poster*", "lp", "lps"],
     "answers": ["Use heavier paper, at least 300 gsm (140 lb), which barely moves when it gets wet, and tape every "
                 "edge to a board with gummed paper tape or masking tape before you paint. For big washes, "
                 "stretch it: soak the sheet for a few minutes, tape it down wet and let it dry overnight, or buy "
                 "a watercolor block glued on all four sides. A sheet that has already rippled goes flat under "
                 "heavy books once it's dry."],
     "ask": ""},
    {"id": "hobbies.paint.blend_acrylics",
     "any": ["blend*", "gradient*", "gradation*", "smooth transition*", "soft transition*", "fade one color",
             "fade into", "fading into", "ombre"],
     "also": [["acrylic*", "oil paint*", "oils", "gouache", "paint", "paints", "painting", "colors on canvas",
               "canvas*"]],
     "not": _NOT_ART + ["blender*", "smoothie*", "coffee", "tea", "whisky", "whiskey", "family", "families",
                        "blended famil*", "in with", "fit in", "learning", "school", "photo*", "photoshop",
                        "procreate", "digital", "layers app"],
     "answers": ["Work in small sections and blend while both colors are still wet: lay them side by side, then "
                 "brush back and forth across the join with a soft, slightly damp flat brush, wiping it often. A "
                 "mist from a spray bottle or a few drops of slow-drying medium (retarder) gives you more time. "
                 "For a very smooth gradient, mix two or three in-between shades on the palette and build it up "
                 "in thin layers."],
     "ask": "",
     "weight": 0.1},
    {"id": "hobbies.paint.first_brushes",
     "any": ["brush", "brushes", "paintbrush*", "paint brush*"],
     "also": [["buy", "buying", "get", "need", "start*", "beginner*", "first", "which", "what kind", "what type",
               "what size*", "sizes", "best", "recommend*", "set", "sets", "synthetic", "natural hair",
               "sable", "worth", "cheap", "expensive", "good"],
              _PAINT],
     "not": _NOT_ART + ["clean*", "wash*", "stiff", "hard", "harden*", "dried", "store", "storing", "storage",
                        "ruin*", "ruined", "fray*", "shed*", "toilet", "wire brush*", "bristles falling",
                        "dry out", "drying", "makeup brush*", "hair brush*", "hairbrush*"],
     "answers": ["Start with a small set of synthetic brushes, which suit acrylics and cost little: a 1-inch flat "
                 "for big areas, a 1/2-inch flat, a size 6 to 8 round for most work, a filbert for soft edges and "
                 "a tiny liner or size 0 round for details. Sets like Princeton Select or Royal & Langnickel are "
                 "good value, and a plastic palette knife helps with mixing. Upgrade the one you use most first."],
     "ask": "What do you like to paint?"},
    {"id": "hobbies.paint.acrylic_surfaces",
     "any": ["on paper", "on canvas", "canvas", "canvases", "canvas board*", "canvas panel*", "surface",
             "surfaces", "what to paint on", "what can i paint on", "paint on", "painting on", "mixed media paper",
             "acrylic paper", "wood panel*", "cardboard", "gesso"],
     "also": [["acrylic*", "oil paint*", "oils", "gouache"],
              ["paper", "canvas*", "surface*", "board*", "panel*", "wood", "cardboard", "gesso", "prime", "primer"]],
     "not": _NOT_ART + ["rock*", "stone*", "pebble*", "glass", "mug*", "fabric", "shoe*", "sneaker*", "jean*",
                        "denim", "clothes", "shirt*", "t shirt*", "clean*", "remove", "removing", "stain*",
                        "brush*", "frame*", "hang*", "varnish*", "sell*", "ship*", "price*", "blend*", "mix*"],
     "answers": ["Yes, acrylics work on paper as long as it's heavy: acrylic or mixed-media paper of 300 gsm "
                 "(140 lb) or more won't buckle. Canvas panels and boards are cheap and great for practice, "
                 "stretched canvas is nicer for finished pieces, and wood, cardboard or MDF work too. A coat of "
                 "gesso first stops a thin or absorbent surface soaking up the paint."],
     "ask": ""},
]
