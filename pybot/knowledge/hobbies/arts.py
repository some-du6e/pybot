"""Art, photography, music, writing and performing as hobbies (format in __init__.py). Camera
and lens asks belong to the devices module, music software to the knowledge files: these rows
give the bot's take and starter cells only."""

# House painting, nails and faces are not the art hobby.
_HOUSE = ["wall", "walls", "room", "rooms", "bedroom", "living room", "kitchen", "bathroom", "ceiling", "house",
          "fence", "deck", "cabinets", "exterior", "interior", "primer", "roller", "car", "nails", "trim", "door",
          "doors", "siding", "furniture"]

HOBBIES = [
    {"id": "painting",
     "names": ["acrylic painting", "oil painting", "oil paints", "acrylic paints", "painting as a hobby",
               "canvas painting", "landscape painting", "painting landscapes", "learn to paint", "learning to paint"],
     "loose": ["painting", "paint", "to paint"],
     "not": _HOUSE,
     "take": "Painting is a wonderful creative hobby: it's relaxing and absorbing, and you can see yourself improve "
             "within weeks. Acrylics are the best start, since they're cheap, quick to dry and forgiving, and simple "
             "subjects like fruit, skies or landscapes from photos are great practice.",
     "start": "Get a basic set of acrylics, three brushes (a large flat, a medium round and a small detail brush), "
              "canvas panels and a palette. Learn to mix colors from the three primaries plus white, paint simple "
              "subjects from life or photos, and follow beginner tutorials on YouTube.",
     "first": "Start with simple subjects: a piece of fruit, a mug, a sunset sky or an easy landscape from a photo. "
              "Block in the big shapes and colors first and add details last; Bob Ross videos are a fun way to finish "
              "whole landscapes.",
     "hard": "Not to start: anyone can enjoy painting from day one, and acrylics are forgiving because you can paint "
             "over mistakes. Realistic work takes years, but you'll see real progress within a few weeks of regular "
             "painting.",
     "improve": "Paint often, even small 20-minute studies, and copy paintings you admire to see how they were made. "
                "Squint or photograph your work in black and white to check the values, limit yourself to a few "
                "colors, and get feedback from a class or an online art group.",
     "techniques": "Good beginner techniques are blocking in big shapes before details, working dark to light with "
                   "acrylics, wet-on-wet blending, dry brushing for texture, glazing thin transparent layers, and "
                   "stippling or sponging for leaves. Practice each on scrap paper before a full painting.",
     "class": "A class is a great idea if you can: a teacher corrects habits early, and you learn color mixing and "
              "brushwork much faster. Community centers, art stores and colleges run beginner courses, and online "
              "classes on Domestika or Skillshare are cheaper and go at your pace.",
     "famous": "Famous painters worth knowing are Leonardo da Vinci (Mona Lisa), Vincent van Gogh (The Starry Night), "
               "Claude Monet (Water Lilies), Frida Kahlo (her self-portraits), Pablo Picasso (Guernica), Johannes "
               "Vermeer (Girl with a Pearl Earring) and Georgia O'Keeffe (her flower paintings).",
     "time": "Even 30 minutes two or three times a week is enough to improve steadily, and short regular sessions beat "
             "one long one. Most beginners see clear progress within a month or two.",
     "cost": "It can be cheap: a student set of acrylics, three brushes and a pad of canvas paper cost "
             "about $25 to $40, and watercolors even less. Artist-grade paints, big canvases and oils "
             "cost more, so start with student paints like Liquitex Basics or Winsor & Newton Cotman and "
             "upgrade the colors you use most.",
     "ask": "What would you like to paint?"},
    {"id": "watercolor",
     "names": ["watercolor", "watercolors", "watercolour", "watercolours", "watercolor painting",
               "watercolour painting"],
     "take": "Watercolor is a beautiful creative hobby: it's cheap to start, quick to set up and clean up, and gives "
             "lovely glowing, loose effects. Get a small pan set, a round brush and 100% cotton paper, and start with "
             "simple washes, skies and loose flowers.",
     "start": "Get a student pan set (Winsor & Newton Cotman is a classic), a size 8 or 10 round brush and 100% cotton "
              "watercolor paper, which handles water far better than cheap paper. Practice flat and graded washes and "
              "wet-on-wet blending, then paint skies, leaves and flowers, working from light to dark.",
     "supplies": "For watercolor you need a student pan set like Cotman, two or three round brushes (sizes 4, 8 and "
                 "12), 300 gsm (140 lb) cotton watercolor paper, two jars of water, a palette or white plate, masking "
                 "tape to hold the paper flat, and paper towels.",
     "first": "Start with color swatches and simple washes, then easy subjects like skies, loose flowers, leaves, a "
              "full moon or a simple landscape. Painting the same small scene several times teaches more than one "
              "big piece.",
     "hard": "Watercolor is easy to start but tricky to master, because the paint moves on its own and is hard to "
             "correct. Work light to dark on cotton paper, and expect a few weeks of practice before it clicks.",
     "ask": "What would you like to paint?"},
    {"id": "drawing",
     "names": ["drawing", "sketching", "learn to draw", "learning to draw", "to draw", "doodling", "urban sketching"],
     "not": ["drawing blood", "drawing up", "draw up", "drawing a bath", "drawing room", "drawing board",
             "draw blood", "draw a bath", "draw attention", "drawing attention", "lottery", "raffle", "prize draw"],
     "take": "Drawing is one of the easiest creative hobbies to start: all you need is a pencil and a sketchbook, and "
             "15 minutes a day brings quick progress. Draw everyday objects from life, and try a free course like "
             "Drawabox or Proko's videos on YouTube.",
     "start": "Get a sketchbook, an HB and a 2B pencil and an eraser, and draw a little every day from real life: mugs, "
              "shoes, plants, your own hand. Learn to see simple shapes (circles, boxes, cylinders) and basic "
              "shading, and follow a free course like Drawabox or Proko on YouTube.",
     "first": "Start with simple objects from real life, like a mug, an apple, a shoe or a houseplant, broken into "
              "basic shapes such as circles, boxes and cylinders. Then shade a sphere and a cube to learn light and "
              "shadow.",
     "hard": "Not to start: drawing is a skill, not a talent, and anyone who draws regularly improves. Fifteen minutes "
             "a day from real life, focusing on shapes and shading, brings visible progress within a month or two.",
     "supplies": "To start drawing you need a sketchbook with smooth, medium-weight paper, a few graphite pencils (an "
                 "HB, a 2B and a 4B or 6B), a kneaded eraser and a sharpener. Staedtler Mars Lumograph and "
                 "Faber-Castell 9000 are great pencils; add charcoal or ink pens later.",
     "class": "A class helps a lot: a teacher spots problems with proportions and shading early. Community colleges "
              "and art stores run beginner drawing courses, and free online lessons like Drawabox and Proko's "
              "YouTube videos are excellent if you'd rather learn at home.",
     "techniques": "Key beginner techniques are breaking objects into simple shapes, measuring proportions with your "
                   "pencil, contour drawing, hatching and cross-hatching for shading, and blending with a tissue or "
                   "stump. Quick 30 to 60 second gesture drawings loosen you up.",
     "cost": "Drawing is one of the cheapest hobbies: a sketchbook, a couple of graphite pencils like an "
             "HB and a 2B, an eraser and a sharpener cost under $20. Colored pencils, markers or an iPad "
             "with Procreate are optional upgrades later.",
     "time": "With 15 to 30 minutes of practice most days, you'll see clear progress in shapes, "
             "proportions and shading within a month or two, and drawing from life feels comfortable in "
             "six months to a year. Realistic portraits take a few years of steady practice.",
     "improve": "Draw a little every day, mostly from life, and warm up with quick gesture sketches. "
                "Study one fundamental at a time, like perspective, proportions or light and shadow, copy"
                " drawings by artists you admire, and use free courses like Proko or Drawabox to "
                "structure your practice.",
     "ask": "What would you like to draw?"},
    {"id": "digital_art",
     "names": ["digital art", "digital painting", "digital drawing", "digital illustration", "procreate",
               "drawing tablet", "drawing on an ipad", "drawing on my ipad", "pixel art"],
     "take": "Digital art is a great creative hobby: you can undo mistakes, try any style and never run out of "
             "supplies. An iPad with an Apple Pencil and Procreate is the popular setup, or a cheap drawing tablet "
             "with free Krita on a computer.",
     "start": "Pick a setup: an iPad with an Apple Pencil and Procreate (a one-time purchase of about $13), or a pen "
              "tablet like a Wacom One or Huion with free software such as Krita. Learn layers, brushes and undo "
              "first, then follow beginner tutorials and practice the same basics as drawing on paper.",
     "supplies": "For digital art you need something to draw on: an iPad with an Apple Pencil and Procreate, or a pen "
                 "tablet like a Wacom or Huion plugged into your computer. Free programs like Krita and Ibis Paint "
                 "are great to start with.",
     "hard": "It's no harder than drawing on paper, and undo, layers and zoom make it more forgiving. A pen tablet "
             "feels odd for the first few hours, but most people adapt within a week.",
     "cost": "It can be cheap: a pen tablet like a Huion or Wacom One costs about $40 to $80 and Krita is free. An "
             "iPad with an Apple Pencil costs a few hundred dollars more, plus about $13 for Procreate.",
     "ask": "What would you like to draw?"},
    {"id": "photography",
     "names": ["photography", "taking photos", "taking pictures", "take photos", "take pictures", "take better photos",
               "take better pictures", "taking better photos", "taking better pictures", "take good photos",
               "take good pictures", "take great photos", "take nice pictures", "better photos", "better pictures",
               "photographing", "photographs"],
     "not": ["photographer for", "hire", "hiring", "headshots", "passport photo"],
     "take": "Photography is a great creative hobby: it gets you out exploring, trains your eye for light and detail, "
             "and preserves memories. You can start with your phone by learning light and composition, then move to "
             "a mirrorless camera if you get hooked.",
     "class": "Free online lessons take you far: YouTube channels and sites like Cambridge in Colour explain exposure "
              "and composition well. A local class or photo walk is great for feedback, and a camera club gives you "
              "regular challenges and critiques.",
     "famous": "Famous photographers include Ansel Adams (black-and-white landscapes of Yosemite), Henri "
               "Cartier-Bresson (street photography and the 'decisive moment'), Dorothea Lange (Migrant Mother), "
               "Annie Leibovitz (celebrity portraits), Steve McCurry (Afghan Girl) and Vivian Maier, whose street "
               "photos were found after her death.",
     "improve": "Shoot a little every day and give yourself themes, like one color or shadows, then review your shots "
                "to see what works. Learn manual mode (aperture, shutter speed and ISO), study photographers you "
                "admire, edit lightly in Lightroom or Snapseed, and share your work in a camera club for feedback.",
     "hard": "No, photography is easy to start with your phone, since good light and composition matter more than gear. "
             "Learning manual exposure on a camera takes a few weeks of practice, and there's always more to explore.",
     "cost": "It doesn't have to be: your phone is enough to learn on. A used entry-level mirrorless camera with a kit "
             "lens costs about $400 to $600 and a 50 mm f/1.8 lens about $100 to $200; lenses are where costs add up.",
     "phone": "Yes, a recent phone is a great camera to learn on: it handles focus and exposure, so you can concentrate "
              "on light and composition. Turn on the grid, tap to focus, try Portrait and Night modes, and use the "
              "Pro or manual mode to learn shutter speed and ISO.",
     "start": "Start with the camera you have, even your phone: learn how light falls on a subject, the rule of thirds "
              "and the exposure triangle (aperture, shutter speed and ISO), then shoot a little every day and look back "
              "at what worked. Free YouTube lessons and a 30-day photo challenge with one theme a day build skills "
              "fast.",
     "first": "Great first subjects hold still and look good in soft light: flowers and leaves, a pet napping by a "
              "window, food on a table near daylight, your street at golden hour, reflections in puddles and portraits "
              "of patient friends.",
     "time": "You can learn the basics of light, composition and exposure in a few weeks of regular shooting, and most "
             "people feel at home in manual mode within three to six months. Consistently great photos take a couple "
             "of years of practice and honest feedback.",
     "supplies": "Your phone is enough to start. When you upgrade, a mirrorless camera with its kit lens, a 50 mm f/1.8 "
                 "prime for portraits, a spare battery, a fast SD card, a light tripod and a free editor like "
                 "Snapseed or Lightroom Mobile cover almost everything.",
     "ask": "What do you like to photograph?"},
    {"id": "music_making",
     "names": ["music production", "producing music", "making music", "make music", "make my own music",
               "making my own music", "making beats", "make beats", "beat making", "beatmaking", "producing beats",
               "music producing", "electronic music production"],
     "take": "Making music is a great creative hobby, and you can start for free: GarageBand on a Mac or iPhone, or "
             "BandLab in any browser, lets you build beats, record vocals and arrange songs. Start by recreating a "
             "song you like, which teaches rhythm, chords and structure quickly.",
     "start": "Start with a free app: GarageBand on Mac, iPhone or iPad, or BandLab in a browser or on Android. Learn "
              "beats, loops and simple chords by recreating a song you love, then add headphones and a small MIDI "
              "keyboard; FL Studio and Ableton Live are the next step when you outgrow the free apps.",
     "supplies": "To start making music you only need a computer or phone, headphones and a free app like GarageBand "
                 "or BandLab. Add a small MIDI keyboard like an Akai MPK Mini, and later an audio interface and a "
                 "microphone to record vocals or instruments.",
     "hard": "It's easy to start making beats with loops in GarageBand or BandLab, and you can finish a track in an "
             "evening. Mixing, sound design and music theory take longer, and you can learn them as you go.",
     "ask": "What kind of music would you like to make?"},
    {"id": "songwriting",
     "names": ["songwriting", "song writing", "writing songs", "write songs", "writing my own songs",
               "write my own songs", "writing lyrics", "write lyrics"],
     "take": "Songwriting is a wonderful creative hobby: you turn your own feelings and stories into music, and you "
             "only need a notebook and an instrument or app. Start with a simple verse and chorus over three or four "
             "chords, like C, G, Am and F.",
     "start": "Start with a simple verse-chorus structure over three or four chords, such as C, G, Am and F, and write "
              "lyrics about something specific you felt or saw. Record melody ideas as voice memos, study the "
              "structure of songs you love, and finish lots of short songs rather than polishing one.",
     "hard": "Anyone can start: a simple song needs a few chords and an honest idea. Writing great songs takes many "
             "tries, so finish lots of short ones and learn from each.",
     "ask": "Do you play an instrument?"},
    {"id": "instrument",
     "names": ["learning an instrument", "playing an instrument", "learn an instrument", "play an instrument",
               "learning a musical instrument", "learn a musical instrument", "playing a musical instrument",
               "learning to play an instrument", "learn to play an instrument", "playing music", "learning music",
               "play music", "learn music", "musician"],
     "loose": ["music"],
     "not": ["music festival", "concert", "concerts", "tickets", "playlist", "spotify", "listening", "music theory",
             "musical theory"],
     "take": "Learning an instrument is a great hobby: it's absorbing, good for your brain and fun to share with "
             "others. The ukulele and keyboard are the quickest to start, and 15 to 20 minutes of practice most days "
             "beats one long session a week.",
     "start": "Pick an instrument you love the sound of, ideally a quick starter like the ukulele or keyboard, and get a "
              "beginner book, app or teacher. Practice 15 to 20 minutes a day, learn a few chords or a simple scale "
              "first, then play along with songs you know.",
     "class": "Both work: a teacher fixes bad habits early and keeps you motivated, while free resources like "
              "JustinGuitar or apps like Simply Piano and Yousician suit self-starters. Many people mix them, with "
              "a few lessons to start and online lessons at home in between.",
     "time": "Practice 15 to 30 minutes a day, five or six days a week: short daily sessions build muscle memory far "
             "better than one long weekly one. Most beginners can play simple songs within one to three months.",
     "hard": "It depends on the instrument: the ukulele and keyboard give quick results, while violin and guitar take "
             "longer to sound good. With 15 to 30 minutes of practice a day, most beginners play simple songs within "
             "a few months.",
     "supplies": "An instrument, a tuner and a little time each day: a beginner acoustic guitar like the "
                 "Yamaha FG800, a 61-key keyboard or a ukulele, plus a clip-on tuner, a metronome app and"
                 " free lessons like JustinGuitar or Simply Piano. Rent band instruments like violin, "
                 "flute or trumpet before buying one.",
     "cost": "Starting can be affordable: a beginner guitar or ukulele costs about $50 to $200, a 61-key "
             "keyboard about $100 to $200, and many band instruments rent for $20 to $50 a month. Free "
             "apps and YouTube lessons cover the basics, and private lessons usually run $30 to $60 per "
             "half hour.",
     "improve": "Practice 15 to 30 minutes most days with a plan: warm up, work slowly on one hard "
                "passage or technique with a metronome, then play songs you enjoy. Record yourself to "
                "hear what to fix, learn some music theory, play with other people, and take a few "
                "lessons to catch bad habits early.",
     "ask": "Is there an instrument you've always wanted to play?"},
    {"id": "singing",
     "loose": ["singing", "to sing"],
     "names": ["joining a choir", "join a choir", "a choir", "community choir", "learning to sing", "learn to sing",
               "singing lessons", "voice lessons", "my voice", "my singing", "choir", "choirs", "i sing", "vocals",
               "vocalist", "singer"],
     "take": "Singing is a great hobby: it's free, it lifts your mood, and a community choir is one of the friendliest "
             "ways to meet people. Warm up first, sing along to songs in a comfortable range, and a few lessons will "
             "teach you breath support.",
     "start": "Warm up with humming and lip trills, breathe low from your belly, and sing along to songs in a "
              "comfortable range. Record yourself to hear your pitch, try a free pitch app, and take a few lessons or "
              "join a community choir to learn faster.",
     "improve": "Warm up every time, breathe low and steady from your belly, and practice scales and sirens to stretch "
                "your range gently. Record yourself to hear what to fix, stay hydrated, and a few lessons with a vocal "
                "coach make a big difference.",
     "hard": "Anyone can learn to sing better: pitch, breath support and tone all improve with practice. Most people "
             "hear clear progress after a few months of regular practice or lessons.",
     "class": "Lessons help a lot with breath support and avoiding strain, and even a few sessions with a vocal coach "
              "give you exercises to practice. A community choir is a cheap, friendly way to learn too, and YouTube "
              "has good free warm-ups.",
     "ask": ""},
    {"id": "creative_writing",
     "names": ["creative writing", "writing stories", "writing short stories", "short story writing", "story writing",
               "writing fiction", "fiction writing", "writing a novel", "write a novel", "writing a book",
               "write a book", "write stories", "write fiction"],
     "loose": ["writing", "to write"],
     "not": ["resume", "cover letter", "essay", "essays", "email", "emails", "report", "thesis", "speech", "letter",
             "business plan", "proposal", "grant", "paper", "papers", "check", "cursive", "handwriting"],
     "take": "Creative writing is a great hobby: all you need is a notebook or laptop, and it's a wonderful outlet for "
             "ideas and feelings. Start with short stories or a daily 10-minute freewrite from a prompt, and read "
             "widely in the genre you love.",
     "start": "Write a little every day, even 10 to 15 minutes, and start with short pieces you can finish: flash "
              "fiction, short stories or poems. Use writing prompts when you're stuck, read widely in your genre, and "
              "share drafts with a writing group for feedback.",
     "first": "Start with short pieces you can finish: a 500-word story from a prompt, a poem, or a scene based on a "
              "memory. Finishing small pieces teaches more than starting a novel you never end.",
     "hard": "Anyone can start writing, and you improve quickly by writing regularly and reading widely. Writing well "
             "takes practice, so finish short pieces and get feedback from a writing group.",
     "supplies": "Just a notebook or a laptop: Google Docs is free, and Scrivener is a favorite for long "
                 "projects. A book on craft like Stephen King's On Writing, weekly prompts from a site "
                 "like Reedsy, and a writing group or class for feedback round it out.",
     "time": "A short story or poem takes an evening or a weekend, and with regular practice most people "
             "see a big improvement within a few months. A first novel usually takes a year or more at a "
             "few hundred words most days.",
     "improve": "Write regularly, even 15 minutes a day, and read widely in the genre you love. Finish "
                "drafts before polishing, revise with fresh eyes, join a writing group or workshop for "
                "honest feedback, and study craft books like Stephen King's On Writing or Anne Lamott's "
                "Bird by Bird.",
     "ask": "What kind of stories do you like?"},
    {"id": "poetry",
     "names": ["poetry", "writing poetry", "write poetry", "writing poems", "write poems", "haiku"],
     "take": "Poetry is a lovely creative hobby: poems are short, so you can finish one in a sitting, and writing them "
             "trains you to notice small things. Read a poem a day, then try haiku or free verse about something you "
             "saw today.",
     "start": "Read a poem a day, from collections or the Poetry Foundation website, and notice what you like. Then "
              "write short poems about small, concrete things you see, try forms like haiku and sonnets, and read "
              "your drafts aloud to hear the rhythm.",
     "ask": ""},
    {"id": "dancing",
     "names": ["dance classes", "dance lessons", "salsa dancing", "ballroom dancing", "swing dancing", "line dancing"],
     "loose": ["dancing", "dance", "to dance"],
     "take": "Dancing is a great hobby: it's fun, social and a workout that doesn't feel like one. Try a beginner "
             "class in salsa, swing, hip-hop or ballroom, or follow free videos at home; most classes don't need a "
             "partner.",
     "ask": "What style of dance appeals to you?"},
    {"id": "filmmaking",
     "names": ["filmmaking", "film making", "making films", "making short films", "make short films",
               "making videos", "make videos", "video editing", "editing videos"],
     "take": "Making videos is a fun creative hobby you can start with just your phone: plan a short story or a day "
             "out, film in good light with steady shots, and edit it with free apps like CapCut or DaVinci Resolve.",
     "ask": "What kind of videos would you like to make?"},
    {"id": "acting",
     "names": ["community theater", "community theatre", "amateur dramatics", "improv", "improv classes",
               "local theater", "local theatre"],
     "loose": ["acting", "theater", "theatre"],
     "not": ["tickets", "show", "broadway", "musical", "play tonight", "etiquette"],
     "take": "Acting is a fun, confidence-building hobby: community theater and improv classes welcome beginners, and "
             "you make friends quickly in a cast. Watch for open auditions at local theaters, or start with an improv "
             "class, which needs no script.",
     "ask": ""},
    {"id": "game_dev",
     "names": ["game development", "game dev", "making games", "make games", "making video games",
               "make video games", "game design", "designing games", "developing games", "make my own game",
               "making my own game", "make a game", "making a game", "game developer", "indie game"],
     "take": "Game development is a great creative hobby: it mixes art, storytelling, music and problem-solving, and "
             "you can start for free. Godot and Unity are popular free engines, and finishing a tiny game like Pong "
             "teaches you a lot.",
     "start": "Pick one engine, like Godot or Unity, and follow a beginner tutorial to make a tiny 2D game such as "
              "Pong, Flappy Bird or a simple platformer. Finish small games before big ones, learn programming basics "
              "as you go, and join a game jam on itch.io for deadlines and feedback.",
     "hard": "It's easy to start but takes time to master: following a tutorial, you can make a simple 2D game in a "
             "weekend. Bigger games need programming, art and design skills, so keep early projects tiny and finish "
             "them.",
     "code": "Not at first: GameMaker, Construct and Unreal's Blueprints let you build games visually, and Scratch "
             "teaches game logic with blocks. To go further, learn the engine's language, such as C# for Unity or "
             "GDScript for Godot, which reads like Python.",
     "class": "Free courses go a long way: Brackeys and GDQuest on YouTube teach Unity and Godot, Unity Learn has free "
              "guided courses, and CS50's game development course is online for free. Game jams on itch.io are the "
              "best way to practice.",
     "time": "A tiny game like Pong or Flappy Bird takes a weekend to a couple of weeks with a tutorial, and a small, "
             "polished indie game usually takes a solo developer six months to two years. Big studio games take "
             "teams of hundreds three to five years, which is why it pays to start tiny and finish.",
     "cost": "You can start for free: Godot is free and open source, Unity is free until you earn $200,000 a year, and "
             "Unreal Engine is free with a 5% royalty only after a game makes $1 million. Free tools like Blender, "
             "Krita and Audacity cover art and sound, and an ordinary laptop runs 2D games fine.",
     "supplies": "All you need is a computer and free software: a game engine such as Godot, Unity or Unreal, a code "
                 "editor like Visual Studio Code, Aseprite or free Piskel for pixel art, Krita or Blender for drawn "
                 "art and 3D models, and Audacity or Bfxr for sound effects.",
     "first": "Start with tiny classics you can finish in a weekend: Pong, Breakout, Snake, Flappy Bird or a one-screen "
              "platformer. Remaking them teaches movement, collisions, scoring and menus, the building blocks of every "
              "bigger game.",
     "improve": "Finish lots of small games, join game jams on itch.io for deadlines and feedback, and study games you "
                "love to work out why they feel good. Let friends play early builds, watch where they get stuck, and "
                "keep a devlog so you can see your progress.",
     "ask": "What kind of game would you like to make?"},
    {"id": "creative",
     "generic": True,
     "names": ["creative hobbies", "creative hobby", "a creative hobby", "something creative", "being creative",
               "creative projects", "creative activities", "arts and crafts", "diy projects", "diy crafts",
               "crafting", "crafts", "creativity", "creative outlet"],
     "take": "Creative hobbies are great for you: they lower stress (repetitive crafts like knitting work almost like "
             "meditation), give you a sense of accomplishment, keep your brain sharp as you learn, and connect you "
             "with people through classes and groups. And you end up with things you made yourself.",
     "start": "Pick one hobby that excites you, get a beginner kit or the basic supplies, and follow a free YouTube "
              "tutorial or a beginner class for your first few projects. Give it a few weeks before you judge it, "
              "and keep your supplies out where you'll see them.",
     "class": "Domestika, Skillshare and Craftsy have affordable online classes in drawing, watercolor, knitting, "
              "calligraphy and more, and YouTube has excellent free ones, like Proko for drawing. Your library card "
              "may also give free access to Creativebug for craft classes.",
     "time": "Even 15 to 30 minutes a few times a week is enough to make progress and enjoy it: a short, regular habit "
             "beats long, rare sessions. Many people set aside one evening a week for a class or a bigger project.",
     "first": "Fun creative DIY projects are a macrame plant hanger, homemade candles, painted plant pots, a tie-dye "
              "T-shirt, a hand-lettered sign, string art, a photo collage wall and upcycled jar lanterns. Each takes "
              "an afternoon and costs little.",
     "cost": "Many creative hobbies cost very little to start: drawing, writing, journaling, phone "
             "photography and crochet need under $20, and libraries lend books and sometimes craft kits. "
             "Pottery, sewing, woodworking and canvas painting cost more, so try a beginner kit or a "
             "single class before buying gear.",
     "hard": "Not at all: most creative hobbies are easy to start and rewarding fast, especially crochet,"
             " watercolor, paint-by-numbers, origami and phone photography. Skill comes from regular "
             "practice rather than talent, so expect wobbly first projects and enjoy how quickly they "
             "improve.",
     "improve": "Practice a little and often, say 20 minutes most days, and work on one skill at a time. "
                "Copy work you admire to see how it's done, take a class or a structured online course, "
                "share your work in a group for feedback, and keep old projects to see how far you've "
                "come.",
     "ask": ""},
]
