"""Gear picks for hobbies: "What's the best paint for beginners?", "What kind of brushes should I
buy?", "Do I need an easel?" (format in __init__.py). `hobby` lists the HOBBIES ids an item
belongs to; `alone` items name their hobby by themselves and match in any message. Cameras and
lenses are the devices module's."""

_PAINT = ["painting", "watercolor"]
_ENGINE = ("Godot is a great first engine: it's free, light and its GDScript language reads like Python. Unity, with C#, "
           "has the most tutorials and powers many indie and mobile games, GameMaker is very easy for 2D, and Unreal "
           "Engine is best for high-end 3D.")

GEAR = [
    {"id": "painting.paint", "hobby": ["painting", "creative"],
     "names": ["paints", "acrylics", "acrylic paint", "acrylic paints", "type of paint", "kind of paint", "best paint",
               "good paint", "what paint", "which paint", "brand of paint", "oil paints", "paint set", "paint for"],
     "text": "Acrylics are the best paint for beginners: they're cheap, dry in minutes, clean up with water and let you "
             "paint over mistakes. A student set like Liquitex Basics or Winsor & Newton Galeria is plenty; "
             "watercolors are a nice second choice, and oils are best saved for later."},
    {"id": "painting.brushes", "hobby": _PAINT,
     "names": ["brush", "brushes", "paintbrush", "paintbrushes", "paint brushes", "paint brush"],
     "text": "Start with a few synthetic brushes, which work well with acrylics and watercolors: a large flat for big "
             "areas, a medium round for most work and a small round or liner for details. Princeton and Royal & "
             "Langnickel sets are affordable; wash brushes with soap and water before the paint dries."},
    {"id": "painting.canvas", "hobby": ["painting"],
     "names": ["canvas", "canvases", "canvas boards", "canvas panels", "surface", "what to paint on"],
     "text": "Start with pre-primed canvas panels or canvas boards, which are cheap and flat, in sizes like 8 x 10 or 9 "
             "x 12 inches. Stretched canvas is nicer for finished pieces, and a pad of acrylic or mixed-media paper is "
             "great for practice."},
    {"id": "painting.easel", "hobby": _PAINT, "alone": True,
     "names": ["easel", "easels"],
     "text": "Not at first: you can paint flat on a table or prop a panel against a box. A tabletop easel for about $15 "
             "to $30 lets you see your painting upright and is an easy first upgrade; a standing H-frame easel is "
             "worth it once you paint big canvases."},
    {"id": "painting.palette", "hobby": _PAINT,
     "names": ["palette", "palettes"],
     "text": "A palette can be anything non-porous: a white ceramic plate, a sheet of glass or a pad of disposable "
             "palette paper. For acrylics, a stay-wet palette, a damp sponge under parchment paper in a lidded box, "
             "keeps paint usable for days."},
    {"id": "watercolor.paper", "hobby": ["watercolor"], "alone": False,
     "names": ["paper", "watercolor paper", "watercolour paper"],
     "text": "Get 100% cotton watercolor paper of 300 gsm (140 lb), like Arches, Baohong or Fabriano Artistico: it holds "
             "water and blends far better than cheap wood-pulp paper. Cold-press paper, with a little texture, is the "
             "easiest to start on."},
    {"id": "watercolor.paints", "hobby": ["watercolor"],
     "names": ["paints", "watercolors", "watercolours", "watercolor paints", "watercolor set", "pan set", "best paint",
               "what paint", "which paint", "kind of paint", "paint set", "paint for"],
     "text": "A student pan set like Winsor & Newton Cotman or Sakura Koi is a great start: compact, cheap and easy to "
             "carry. Upgrade later to artist-grade tubes from Daniel Smith or Winsor & Newton, starting with a few "
             "primaries you can mix."},
    {"id": "drawing.pencils", "hobby": ["drawing", "creative"],
     "names": ["pencil", "pencils", "graphite pencils", "drawing pencils", "sketching pencils"],
     "text": "Start with a few graphite pencils, an HB, a 2B and a 4B or 6B, from Staedtler Mars Lumograph or "
             "Faber-Castell 9000. Add a kneaded eraser, a sharpener and a sketchbook with smooth, medium-weight paper; "
             "a mechanical pencil is great for fine lines."},
    {"id": "drawing.sketchbook", "hobby": ["drawing", "watercolor", "painting", "creative"], "alone": True,
     "names": ["sketchbook", "sketchbooks", "sketch book", "drawing paper"],
     "text": "A sketchbook with smooth, medium-weight paper, about 90 to 120 gsm, is perfect for pencil; the Canson XL "
             "and Strathmore 400 series are popular. For ink, markers or light washes, pick mixed-media paper, in a "
             "size you'll carry, like A5."},
    {"id": "calligraphy.pens", "hobby": ["calligraphy"], "alone": False,
     "names": ["pen", "pens", "brush pens", "brush pen", "nib", "nibs", "markers"],
     "text": "For modern calligraphy, start with a small brush pen like the Tombow Fudenosuke or Pentel Sign Touch, "
             "which are easy to control. For traditional pointed-pen work, get an oblique holder, a Nikko G nib and "
             "sumi or walnut ink."},
    {"id": "knitting.yarn", "hobby": ["knitting", "crochet"],
     "names": ["yarn", "wool", "type of yarn", "kind of yarn"],
     "text": "For a first project, choose smooth, light-colored worsted or medium-weight (#4) yarn so you can see your "
             "stitches; an acrylic or wool blend like Lion Brand Wool-Ease or Red Heart Super Saver is cheap and easy "
             "to work. Avoid fuzzy, dark or very thin yarn until you're comfortable."},
    {"id": "knitting.needles", "hobby": ["knitting"], "alone": False,
     "names": ["needles", "knitting needles", "needle size"],
     "text": "Start with a pair of 5 mm (US 8) straight needles in bamboo or wood, which grip the yarn better than "
             "slippery metal. Circular needles are worth getting later for hats and sweaters."},
    {"id": "crochet.hook", "hobby": ["crochet"], "alone": False,
     "names": ["hook", "hooks", "crochet hook", "crochet hooks", "hook size"],
     "text": "Start with a 5 mm (H-8) hook and medium-weight yarn. An ergonomic hook like the Clover Amour or Tulip "
             "Etimo is comfortable for long sessions, and a set of sizes is handy once you follow patterns."},
    {"id": "sewing.machine", "hobby": ["sewing", "quilting"], "alone": True,
     "names": ["sewing machine", "sewing machines"],
     "text": "Good beginner sewing machines are the Brother CS7000X and the Singer Heavy Duty 4423, or the simpler "
             "Brother XM2701 on a budget, roughly $150 to $250. Look for adjustable stitch length, a one-step "
             "buttonhole and a drop-in bobbin, and skip models with hundreds of stitches you won't use."},
    {"id": "pottery.clay", "hobby": ["pottery"], "alone": False,
     "names": ["clay", "type of clay", "kind of clay", "air dry clay"],
     "text": "For hand-building at home without a kiln, air-dry clay like DAS is easiest, or polymer clay for small "
             "pieces you bake in the oven. In a studio, a smooth stoneware clay is the usual beginner choice for the "
             "wheel."},
    {"id": "pottery.wheel", "hobby": ["pottery"], "alone": False,
     "names": ["wheel", "pottery wheel", "potter's wheel", "kiln"],
     "text": "Not at first: most beginners learn on a studio's wheels and kiln, and hand-building with air-dry clay "
             "needs neither. If you get hooked, a tabletop wheel costs a few hundred dollars, and many studios fire "
             "members' pieces for a small fee."},
    {"id": "music.guitar", "hobby": ["instrument", "guitar", "songwriting", "music_making", "creative"], "alone": True,
     "names": ["guitar", "guitars", "acoustic guitar", "electric guitar", "beginner guitar"],
     "text": "Great beginner acoustic guitars are the Yamaha FG800, the Fender CD-60S and the Epiphone DR-100, around "
             "$130 to $250. For electric, a Squier Stratocaster or Yamaha Pacifica with a small practice amp is a "
             "classic start. Have a music shop set it up so the strings are low and easy to press."},
    {"id": "music.keyboard", "hobby": ["instrument", "piano", "songwriting", "music_making"],
     "names": ["keyboard", "keyboards", "digital piano", "digital pianos", "piano keyboard"],
     "text": "If you can, get a digital piano with 88 weighted keys, like the Yamaha P-145, Casio CDP-S110 or Roland "
             "FP-10, for about $400 to $600. A 61-key portable keyboard from Yamaha or Casio for $100 to $200 is fine "
             "for casual playing, and add a sustain pedal."},
    {"id": "music.ukulele", "hobby": ["instrument", "ukulele", "songwriting"], "alone": True,
     "names": ["ukulele", "ukuleles", "uke"],
     "text": "A soprano or concert ukulele from Kala, Lanikai or Cordoba for about $50 to $100 is a great start; concert "
             "size is roomier for adult hands. Add a clip-on tuner, and expect new nylon strings to need retuning for "
             "the first week."},
    {"id": "music.midi", "hobby": ["music_making", "songwriting"],
     "names": ["midi keyboard", "midi controller", "audio interface", "microphone", "mic"],
     "text": "A compact MIDI keyboard like the Akai MPK Mini or Arturia MiniLab is the best first purchase for making "
             "music. Add an audio interface like the Focusrite Scarlett Solo and a microphone such as the Shure SM58 "
             "or Audio-Technica AT2020 when you want to record vocals or guitar."},
    {"id": "game_dev.engine", "hobby": ["game_dev"], "alone": True,
     "names": ["game engine", "game engines", "engine for games", "engine for making games"],
     "text": _ENGINE},
    {"id": "game_dev.software", "hobby": ["game_dev"],
     "names": ["engine", "engines", "software", "program", "programs", "tool", "tools", "platform"],
     "text": _ENGINE},
    {"id": "woodworking.saw", "hobby": ["woodworking"], "alone": False,
     "names": ["saw", "saws", "power tools", "first power tool", "drill"],
     "text": "A cordless drill-driver is the most useful first power tool, followed by a circular saw or a jigsaw for "
             "straight and curved cuts. A good Japanese pull saw is a great, quiet hand-tool option, and clamps and a "
             "square matter as much as any saw."},
    {"id": "photography.tripod", "hobby": ["photography"], "alone": True,
     "names": ["tripod", "tripods"],
     "text": "A tripod is worth it for night shots, long exposures, landscapes in low light and self-portraits. For a "
             "beginner, a light travel tripod from Manfrotto, K&F Concept or Ulanzi for $50 to $150 is plenty, and a "
             "small phone tripod with a clamp costs about $20."},
]
