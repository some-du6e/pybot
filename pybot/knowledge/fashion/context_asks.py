"""Fashion asks that follow a personal sentence (task #928): "My grandpa left me his old watch. Is a
vintage watch worth fixing?", "My husband wants a watch for our anniversary. Is automatic or quartz
better?", "My dog chewed a small hole in my sweater. How do I fix it?", "I just had a baby and
nothing fits. What should I wear?". Before this file they went to the context's row (grandparents,
anniversaries, dog chewing) or to the general fashion fallback. Triggers sit in the ask, or name the
garment and the repair together when the ask is a bare "How do I fix it?"."""

_KNITS = ["sweater", "sweaters", "jumper", "jumpers", "cardigan", "cardigans", "knit", "knits", "knitted",
          "wool", "woolen", "woollen", "cashmere", "merino", "beanie", "knit scarf", "knit hat", "turtleneck"]

_FIX = ["fix", "fixing", "repair", "repairs", "repairing", "mend", "mending", "patch", "patching", "sew", "sewing",
        "darn", "darning", "close it", "close up", "save it", "salvage"]

ENTRIES = [
    {"id": "fashion.watch.automatic_vs_quartz",
     "any": ["automatic or quartz", "quartz or automatic", "automatic vs quartz", "quartz vs automatic",
             "automatic versus quartz", "quartz versus automatic", "automatic and quartz", "quartz and automatic",
             "automatic and a quartz", "quartz and an automatic", "automatic than quartz", "quartz than automatic",
             "automatic than a quartz", "mechanical or quartz", "quartz or mechanical", "mechanical vs quartz",
             "mechanical and quartz", "automatic watch", "automatic watches", "self winding watch*",
             "mechanical watch", "mechanical watches", "quartz watch", "quartz watches"],
     "not": ["car", "cars", "transmission", "gearbox", "manual car", "driving", "countertop*", "counter top*",
             "kitchen", "sink", "stone", "crystal healing", "smartwatch*", "smart watch*", "apple watch",
             "wind", "winding", "winder", "wind it", "stopped", "battery died", "battery replacement"],
     "answers": ["Quartz runs on a battery, keeps time to within about 15 seconds a month and only needs a new "
                 "battery every few years, so it's the practical pick. An automatic winds itself from the "
                 "movement of your wrist, gains or loses a few seconds a day and needs a service every 5 to 10 "
                 "years, but people love the craftsmanship and the smooth sweep of the second hand. Seiko, "
                 "Tissot, Citizen and Hamilton make good ones of both kinds."],
     "ask": "",
     "weight": 0.2},
    {"id": "fashion.watch.vintage_repair",
     "any": ["old watch", "vintage watch", "vintage watches", "antique watch", "heirloom watch", "inherited watch",
             "pocket watch", "grandfather's watch", "grandpa's watch", "dad's watch", "father's watch",
             "his old watch", "her old watch", "old wristwatch", "family watch"],
     "also": [["fix", "fixing", "fixed", "repair*", "service*", "servicing", "restore*", "restoration", "worth",
               "value", "valuable", "stopped", "not working", "broken", "doesn't work", "does not work", "cost"]],
     "not": ["sell", "selling", "pawn", "smartwatch*", "smart watch*", "apple watch", "fitbit", "phone"],
     "answers": ["Look for a maker's name on the dial or case back, like Omega, Rolex, Longines, Hamilton or Seiko, "
                 "and get a quote from an independent watchmaker: a full service on a mechanical watch usually "
                 "costs $150 to $400. Brand-name and sentimental pieces are usually worth it, while for a "
                 "mass-market watch the repair can cost more than the watch is worth, unless it matters to you."],
     "ask": "",
     "weight": 0.15},
    {"id": "fashion.care.knit_hole_repair",
     "any": ["hole in my", "holes in my", "hole in a", "holes in a", "hole in the", "holes in the", "small hole",
             "tiny hole", "little hole", "a hole", "holes", "chewed a hole", "chewed holes", "ripped", "rip in",
             "tear in", "torn", "unraveling", "unravelling"],
     "also": [_KNITS, _FIX],
     "not": ["moth*", "jeans", "pants", "trousers", "leggings", "socks", "sock", "shoe*", "sneaker*", "boot*",
             "wall", "walls", "drywall", "screen", "tire", "tyre", "bag", "pocket", "lining", "pool", "roof"],
     "answers": ["Darn a small hole in a knit: turn it inside out, run matching yarn with a blunt needle in rows "
                 "across the hole, then weave across those rows, catching a few sound stitches on each side so it "
                 "can't run further. For bigger holes or fine cashmere, an iron-on knit patch inside or a tailor's "
                 "invisible mending works, and a contrasting patch or embroidery can turn it into a feature."],
     "ask": "",
     "weight": 0.1},
    {"id": "fashion.care.stretched_knit",
     "any": ["stretched out", "stretched", "lost its shape", "lost their shape", "out of shape", "baggy", "saggy",
             "bagged out", "loose now", "too loose now"],
     "also": [_KNITS + ["dress", "neckline", "collar", "cuffs", "t shirt", "t shirts", "tee", "shirt", "top",
                        "waistband", "hoodie"],
              ["fix", "shrink back", "shrink it", "shrink it back", "get it back", "restore", "reshape", "tighten",
               "back to", "go back", "save it", "undo"]],
     "not": ["jeans", "pants", "leggings", "shoe*", "boot*", "elastic band", "hair", "skin", "stretch marks",
             "canvas", "muscle*"],
     "answers": ["Cotton and wool knits can usually be shrunk back a little: soak the stretched part in warm water, "
                 "gently squeeze it out without wringing, then lay it flat on a towel and pat it into shape to dry, "
                 "or give cotton a short warm tumble dry, checking every 10 minutes. Steam saggy cuffs and "
                 "necklines with an iron held just above them. Acrylic and polyester won't shrink back."],
     "ask": "",
     "weight": 0.1},
    {"id": "fashion.wear.postpartum",
     "any": ["after having a baby", "after having the baby", "after the baby", "after giving birth", "gave birth",
             "giving birth", "postpartum",
             "post partum", "just had a baby", "just had my baby", "nursing", "breastfeeding", "body is changing",
             "my body changed", "since the baby", "since having the baby", "after pregnancy", "post pregnancy",
             "fourth trimester", "c section", "new mom", "new mum"],
     "also": [["wear", "wearing", "clothes", "clothing", "outfit", "outfits", "nothing fits", "fit", "fits", "dress",
               "dresses", "jeans", "bra", "bras", "wardrobe"]],
     "not": ["baby clothes", "for the baby", "baby's clothes", "newborn clothes", "dress the baby", "dress my baby",
             "dress a baby", "dress a newborn", "dress my newborn", "onesie*", "swaddle*", "diaper*", "nursing home",
             "nursing school", "nursing job", "nurse", "nursing student", "pajama*", "pyjama*", "sleep", "baby wear"],
     "answers": ["Go for stretchy, forgiving pieces for the first few months: high-waisted leggings or your maternity "
                 "jeans, wrap dresses, and button-down or wrap tops, which also make nursing easy, plus a few soft "
                 "nursing bras instead of underwire. Buy only a couple of things in your current size rather than "
                 "a new wardrobe, since most bodies keep changing for 6 to 12 months."],
     "ask": "",
     "weight": 0.1},
]
