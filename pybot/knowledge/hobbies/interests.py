"""Creative hobbies that build on what the user already likes: "I'm looking for a new hobby,
something creative. I've always liked music." (format in __init__.py). Names are matched in
the words after the liking verb, so loose names are not needed here."""

INTERESTS = [
    {"id": "music",
     "names": ["music", "songs", "singing", "to sing", "instruments", "an instrument", "guitar", "piano",
               "concerts", "playing music", "listening to music"],
     "text": "Since you love music, you could learn an instrument (the ukulele and keyboard are the quickest to "
             "start), join a community choir, write your own songs, or make beats and tracks for free in GarageBand "
             "or BandLab.",
     "ask": "Do you play anything already?"},
    {"id": "cooking",
     "names": ["cooking", "to cook", "recipes", "food", "trying new recipes", "the kitchen", "trying new foods"],
     "text": "Since you enjoy cooking, try developing your own recipes: change one ingredient or technique at a time "
             "and keep notes on what works. You could also take up bread baking or cake decorating, cook your way "
             "through a new cuisine each month, or photograph your dishes for a food blog.",
     "ask": "What kind of food do you like to cook?"},
    {"id": "baking",
     "names": ["baking", "to bake", "cakes", "desserts", "pastries", "sweets"],
     "text": "Since you like baking, try cake or cookie decorating with buttercream and piping tips, sourdough bread, "
             "French pastries like croissants or macarons, or creating your own recipes. Food photography is a fun "
             "way to show off what you make.",
     "ask": "What do you like to bake?"},
    {"id": "drawing",
     "names": ["drawing", "to draw", "sketching", "doodling", "to doodle", "art", "illustration", "being artistic"],
     "text": "If you like drawing and art, try watercolor or gouache painting, digital art on an iPad with Procreate, urban "
             "sketching on location, making comics, or calligraphy and hand lettering. Linocut printmaking is fun "
             "too: you carve your drawing into a block and print it on cards or tote bags.",
     "ask": "What do you like to draw?"},
    {"id": "painting",
     "names": ["painting", "to paint", "paint"],
     "text": "Since you enjoy painting, you could try a new medium like watercolor, gouache or oils, paint outdoors "
             "en plein air, paint pottery or furniture, or move into digital painting with Procreate. A local art "
             "group or class keeps you painting regularly.",
     "ask": "What do you usually paint?"},
    {"id": "writing",
     "names": ["writing", "to write", "stories", "writing stories", "poetry", "poems", "words", "storytelling"],
     "text": "If you love writing, try short stories or flash fiction from prompts, poetry, a creative journal, "
             "blogging, or fan fiction about stories you love. A writing group, online or at your library, gives you "
             "deadlines and feedback that keep you going.",
     "ask": "What kind of writing do you enjoy most?"},
    {"id": "reading",
     "names": ["reading", "to read", "books", "novels", "literature"],
     "text": "Since you love reading, you could join or start a book club, write your own short stories, review books "
             "on a blog or Goodreads, or learn bookbinding, which turns paper and thread into handmade journals.",
     "ask": "What kind of books do you enjoy?"},
    {"id": "photography",
     "names": ["photography", "taking pictures", "taking photos", "pictures", "photos", "photographs",
               "my camera", "taking selfies"],
     "text": "Since you enjoy taking pictures, try photo walks with a theme (doors, shadows, one color), learning to "
             "edit in Lightroom or Snapseed, film photography, or making a photo book of a trip. Learning manual "
             "mode on a camera gives you much more creative control.",
     "ask": "What do you like to photograph?"},
    {"id": "fashion",
     "names": ["fashion", "clothes", "clothing", "style", "outfits", "thrifting", "sewing", "shopping for clothes"],
     "text": "Since you love fashion, try sewing your own clothes, upcycling thrifted pieces, adding embroidery or "
             "patches to denim, knitting your own sweaters, or fashion illustration. A tote bag or an elastic-waist "
             "skirt is a great first sewing project.",
     "ask": "What's your style like?"},
    {"id": "hands",
     "names": ["working with my hands", "with my hands", "working with your hands", "making things",
               "building things", "fixing things", "diy", "tinkering", "hands on"],
     "text": "If you like working with your hands, try woodworking, pottery, knitting or crochet, jewelry making, "
             "leathercraft or model building. A beginner pottery or woodworking class lets you try the tools before "
             "you buy any.",
     "ask": "Would you rather make useful things or decorative ones?"},
    {"id": "nature",
     "names": ["nature", "the outdoors", "being outdoors", "being outside", "outdoors", "outside", "hiking",
               "walking", "fresh air", "being in nature", "the mountains", "the beach", "the ocean"],
     "text": "Since you love nature, try nature photography, birdwatching with the free Merlin app, sketching or "
             "watercolor painting outdoors, pressing flowers, or keeping a nature journal. Gardening and guided "
             "foraging walks are lovely too.",
     "ask": ""},
    {"id": "gardening",
     "names": ["gardening", "plants", "flowers", "the garden", "my garden", "growing things", "houseplants",
               "growing plants"],
     "text": "Since you enjoy gardening, you might also like flower arranging, pressed-flower art, botanical drawing or "
             "watercolor, building terrariums, bonsai, or nature photography. Many gardeners also love birdwatching "
             "and visiting botanical gardens.",
     "ask": ""},
    {"id": "animals",
     "names": ["animals", "pets", "dogs", "cats", "wildlife", "birds", "horses"],
     "text": "Since you love animals, try pet or wildlife photography, drawing or painting animals, birdwatching, or "
             "volunteering at an animal shelter. Knitting or sewing toys and blankets for shelter pets combines "
             "crafting with helping.",
     "ask": ""},
    {"id": "games",
     "names": ["video games", "gaming", "games", "board games", "playing games"],
     "text": "Since you like games, try making your own: Scratch and Godot are free and beginner-friendly for video "
             "games, and a board or card game needs only paper and dice to prototype. Pixel art and painting "
             "tabletop miniatures are creative sides of gaming too.",
     "ask": ""},
    {"id": "technology",
     "names": ["technology", "tech", "computers", "coding", "programming", "gadgets", "electronics"],
     "text": "Since you like technology, try creative tech hobbies: digital art, video editing, building a website, 3D "
             "printing, or electronics projects with an Arduino or Raspberry Pi. Coding simple games in Python is a "
             "great creative outlet too.",
     "ask": ""},
    {"id": "movies",
     "names": ["movies", "films", "film", "cinema", "tv shows", "watching movies", "watching films"],
     "text": "Since you love movies, try making short films on your phone and editing them in CapCut or DaVinci "
             "Resolve, writing a screenplay, or learning video editing. Reviewing films on Letterboxd or starting a "
             "film club are fun ways to go deeper.",
     "ask": ""},
    {"id": "dancing",
     "names": ["dancing", "to dance", "dance"],
     "text": "Since you like dancing, try a class in a new style like salsa, swing, contemporary or K-pop, choreograph "
             "your own routines, or join a dance group. Filming dance videos is a fun creative project too.",
     "ask": ""},
    {"id": "history",
     "names": ["history", "the past", "museums", "old things", "antiques"],
     "text": "Since you like history, try genealogy (tracing your family tree on FamilySearch or Ancestry), collecting "
             "coins, stamps or antiques, writing historical fiction, or restoring old furniture. Historical "
             "reenactment groups are fun if you like dressing up.",
     "ask": ""},
    {"id": "travel",
     "names": ["travel", "traveling", "travelling", "exploring", "new places", "exploring new places"],
     "text": "Since you love travel, try travel photography, keeping an illustrated travel journal, learning a "
             "language, or cooking dishes from places you've visited. A photo book or short video of each trip is a "
             "lovely creative project.",
     "ask": ""},
    {"id": "science",
     "names": ["science", "space", "the stars", "stars", "astronomy", "the night sky"],
     "text": "Since you like science, try astronomy with binoculars or a small telescope, astrophotography, building "
             "model rockets, or electronics kits. Scientific illustration and nature journaling mix science with "
             "art.",
     "ask": ""},
    {"id": "puzzles",
     "names": ["puzzles", "math", "maths", "logic", "problem solving", "brain teasers", "solving problems"],
     "text": "Since you like puzzles, try origami, which is surprisingly mathematical, coding, chess, cryptic "
             "crosswords, or designing your own puzzles. Building an escape-room style puzzle hunt for friends is a "
             "fun creative challenge.",
     "ask": ""},
    {"id": "decorating",
     "names": ["decorating", "interior design", "home decor", "design", "decorating my home"],
     "text": "Since you like decorating, try upcycling and painting old furniture, DIY decor like macrame wall "
             "hangings or candles, flower arranging, or making your own art prints. Sewing cushion covers and "
             "curtains is a practical creative skill too.",
     "ask": ""},
    {"id": "people",
     "names": ["people", "meeting people", "meeting new people", "socializing", "being social", "talking to people",
               "being around people"],
     "text": "If you enjoy being with people, try creative hobbies you do in a group: a community choir, improv or "
             "community theater, a pottery or painting class, a knitting circle, or a writing group. Classes make "
             "it easy to make friends who share the interest.",
     "ask": ""},
]
