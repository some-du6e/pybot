"""Hobby terms people ask about after "I'm interested in X. What is it?": making games, photography
genres, music making, crafts, the cooking arts, garden methods and sports science."""

_FOOD = ["food", "dish", "dishes", "cook", "cooking", "chef", "chefs", "restaurant", "meal", "meals", "plate", "plates",
         "presentation", "dinner", "hobby", "creative"]

TERMS = [
    # making games
    {"term": "game development", "aka": ["game dev", "video game development", "gamedev"], "no_plural": True,
     "def": "Game development is the process of making video games: designing the rules and levels, programming them in "
            "an engine like Unity, Unreal or Godot, and creating the art, sound and music. Indie developers often do it "
            "all alone or in tiny teams, while big studios have hundreds of specialists."},
    {"term": "game design", "aka": ["video game design"], "no_plural": True,
     "def": "Game design is planning how a game plays: its rules, goals, controls, levels and difficulty, so it feels fun "
            "and fair. It's separate from programming and art, and designers often test ideas on paper or in a quick "
            "prototype before anything is polished."},
    {"term": "level design", "no_plural": True,
     "def": "Level design is building the stages, maps or missions of a game: their layout, challenges, enemies, secrets "
            "and pacing. Good levels teach the player new moves without words, like the first screen of Super Mario "
            "Bros."},
    {"term": "pixel art", "no_plural": True,
     "def": "Pixel art is digital art drawn one pixel at a time on a small grid with a limited palette, the look of "
            "classic games like Super Mario Bros. and modern indies like Stardew Valley and Celeste. Aseprite and free "
            "Piskel are the favorite tools."},
    {"term": "3d modeling", "aka": ["3d modelling", "3d modeling software"], "no_plural": True,
     "def": "3D modeling is creating three-dimensional objects and characters on a computer for games, films, animation "
            "and 3D printing. Blender is the free all-round favorite, and Maya and ZBrush are industry standards."},
    {"term": "speedrunning", "aka": ["speedrun", "speed running", "speedrunner"],
     "def": "Speedrunning is playing a video game from start to finish as fast as possible, often with clever routes and "
            "glitches, and comparing times on leaderboards at speedrun.com. Events like Games Done Quick stream "
            "speedruns to raise money for charity."},
    {"term": "modding", "aka": ["game modding", "game mods", "video game mods"], "no_plural": True,
     "def": "Modding is changing or adding to a video game with fan-made modifications, or mods: new items, maps, "
            "characters, fixes or whole new stories. Minecraft, Skyrim and The Sims have huge modding communities, with "
            "mods shared on sites like Nexus Mods and CurseForge."},
    {"term": "tabletop role playing games", "aka": ["tabletop role playing game", "tabletop rpg", "tabletop rpgs", "ttrpg",
                                                    "ttrpgs", "pen and paper rpg", "pen and paper role playing"],
     "no_plural": True,
     "def": "Tabletop role-playing games (TTRPGs) are games where players create characters and tell a story together "
            "around a table, guided by a game master and dice rolls. Dungeons & Dragons is the best known, and "
            "Pathfinder and Call of Cthulhu are popular too."},
    {"term": "podcasting", "aka": ["making a podcast", "starting a podcast"], "no_plural": True,
     "def": "Podcasting is making your own podcast: recording audio episodes about a topic you love and publishing them "
            "to apps like Spotify and Apple Podcasts. A USB microphone like the Samson Q2U, free software like Audacity "
            "and a free host are enough to start."},
    # photography genres
    {"term": "street photography", "no_plural": True,
     "def": "Street photography captures candid moments of everyday life in public places, like people, crowds, shadows "
            "and city scenes, usually unposed. Henri Cartier-Bresson and Vivian Maier made it famous, and a small camera "
            "or phone with a 28 or 35 mm lens is the classic choice."},
    {"term": "macro photography", "no_plural": True,
     "def": "Macro photography is extreme close-up photography that shows small subjects like insects, flowers, water "
            "drops and textures life-size or larger. It uses a macro lens, such as a 100 mm macro, or a clip-on macro "
            "lens for a phone."},
    {"term": "landscape photography", "no_plural": True,
     "def": "Landscape photography captures natural scenery like mountains, coasts, forests and skies. Photographers "
            "usually shoot at golden hour with a wide-angle lens, a small aperture like f/8 to f/11 so everything is "
            "sharp, and a tripod; Ansel Adams is the most famous."},
    {"term": "food photography", "no_plural": True,
     "def": "Food photography is taking appetizing photos of dishes for menus, cookbooks, blogs and social media. It "
            "relies on soft side light from a window, a simple background, careful styling, and shooting from overhead "
            "or at about a 45-degree angle."},
    # music making
    {"term": "music production", "aka": ["producing music"], "no_plural": True,
     "def": "Music production is creating a finished song: writing or arranging the parts, recording or programming them, "
            "then mixing and mastering the sound. Producers work in software called a DAW, like GarageBand, FL Studio "
            "or Ableton Live."},
    {"term": "songwriting", "aka": ["song writing"], "no_plural": True,
     "def": "Songwriting is creating songs: writing the lyrics and the melody, and usually the chords that go with them. "
            "Most songs follow a verse-chorus structure with a catchy hook in the chorus, and many songwriters work "
            "things out on guitar or piano."},
    {"term": "beatboxing", "aka": ["beatbox", "beat boxing", "beatboxer"],
     "def": "Beatboxing is making drum beats, rhythms and sound effects with your mouth, lips, tongue and voice, like a "
            "kick drum 'b', a hi-hat 't' and a snare 'pf'. It grew out of 1980s hip-hop and now has world "
            "championships."},
    # crafts
    {"term": "zentangle", "aka": ["zentangles", "zentangle art"], "no_plural": True,
     "def": "Zentangle is a relaxing drawing method: you build patterns from simple repeated strokes, like lines, dots, "
            "curves and orbs, inside small paper squares called tiles. Rick Roberts and Maria Thomas created it in the "
            "2000s, and all you need is a fine pen and paper."},
    {"term": "decoupage", "no_plural": True,
     "def": "Decoupage is decorating an object, like a box, jar, tray or piece of furniture, by gluing paper cutouts onto "
            "it and sealing them under layers of varnish or Mod Podge, so the pictures look painted on. Napkins, "
            "magazine pages and wrapping paper are popular materials."},
    {"term": "quilling", "aka": ["paper quilling", "paper filigree"], "no_plural": True,
     "def": "Quilling is a paper craft where thin strips of paper are rolled, shaped and glued into coils and scrolls to "
            "make designs like flowers, cards and wall art. All you need is a slotted quilling tool, paper strips and "
            "glue."},
    {"term": "amigurumi", "no_plural": True,
     "def": "Amigurumi is the Japanese art of crocheting, or sometimes knitting, small stuffed toys like animals, dolls and "
            "food with cute faces. They're worked in tight spirals of single crochet, often from a magic ring, and "
            "stuffed with fiberfill."},
    {"term": "pyrography", "aka": ["woodburning art", "wood burning art"], "no_plural": True,
     "def": "Pyrography is the art of decorating wood or leather with burn marks from a heated pen, called a wood burning "
            "tool. Different tips and temperatures make lines, shading and lettering on signs, spoons and cutting "
            "boards."},
    {"term": "woodturning", "aka": ["wood turning"], "no_plural": True,
     "def": "Woodturning is shaping wood on a lathe: the wood spins while you cut it with chisels called gouges to make "
            "round things like bowls, pens, spindles and table legs. Turning pens on a small lathe is a popular way to "
            "start."},
    {"term": "lapidary", "no_plural": True,
     "def": "Lapidary is the craft of cutting, shaping and polishing stones and gems into cabochons, faceted gems, beads "
            "and carvings. Many hobbyists start with a rock tumbler, which polishes rough stones over a few weeks."},
    # the cooking arts
    {"term": "food styling", "no_plural": True,
     "def": "Food styling is preparing and arranging food so it looks its best in photos, films and ads. Food stylists "
            "undercook vegetables so they stay bright, brush food with oil for shine, and build each plate with fresh "
            "herbs, sauces and props."},
    {"term": "plating", "aka": ["food plating"], "sense": _FOOD, "no_plural": True,
     "def": "Plating is arranging food on a plate so it looks as good as it tastes: choosing the plate, placing the main "
            "item, sauce and sides with balance and a little height, and finishing with a garnish. Chefs often use white "
            "plates and odd numbers of items."},
    {"term": "recipe development", "no_plural": True,
     "def": "Recipe development is creating and testing new recipes until they work every time: starting from an idea, "
            "changing one ingredient or technique at a time, cooking several versions and writing exact amounts and "
            "steps others can follow. Food bloggers, cookbook writers and test kitchens do it for a living."},
    {"term": "cake decorating", "no_plural": True,
     "def": "Cake decorating is finishing cakes with frosting, piping, fondant, sprinkles and edible decorations, from "
            "smooth buttercream and piped rosettes to sculpted 3D cakes. Beginners start with a turntable, an offset "
            "spatula and a few piping tips."},
    {"term": "molecular gastronomy", "no_plural": True,
     "def": "Molecular gastronomy is cooking that uses science to change the texture and form of food, like turning juice "
            "into caviar-like spheres with alginate, making foams, or freezing with liquid nitrogen. Ferran Adrià's "
            "restaurant elBulli made it famous."},
    # garden methods
    {"term": "permaculture", "no_plural": True,
     "def": "Permaculture is a way of designing gardens and farms to work like natural ecosystems, with perennial plants, "
            "layered food forests, composting, mulch and rainwater catchment, so the land needs little digging, water or "
            "chemicals. Bill Mollison and David Holmgren coined it in Australia in the 1970s."},
    {"term": "vermicomposting", "aka": ["vermiculture", "worm composting", "vermicompost"], "no_plural": True,
     "def": "Vermicomposting is composting with worms, usually red wigglers, which eat fruit and vegetable scraps in a bin "
            "and turn them into rich, crumbly castings that plants love. It works indoors, doesn't smell when done "
            "right and suits apartments."},
    # sports science
    {"term": "kinesiology", "no_plural": True,
     "def": "Kinesiology is the scientific study of human movement: how muscles, bones and joints work together in "
            "exercise, sport and daily life. It's the usual degree for physical therapists, athletic trainers, coaches "
            "and sports scientists."},
    {"term": "sports medicine", "aka": ["sport medicine"], "no_plural": True,
     "def": "Sports medicine is the branch of medicine that treats and prevents injuries from sport and exercise, like "
            "sprains, tendinitis and ACL tears, and helps athletes recover and perform. Its doctors work with physical "
            "therapists, athletic trainers and orthopedic surgeons."},
    {"term": "mental training", "aka": ["mental skills training", "mental performance training"], "no_plural": True,
     "def": "Mental training is practicing the mind like a muscle to perform better: visualization, goal setting, "
            "self-talk, breathing and focus routines that help athletes stay calm and confident under pressure. Sports "
            "psychologists and mental performance coaches teach it."},
    {"term": "speedcubing", "aka": ["speed cubing", "speedcuber"],
     "def": "Speedcubing is solving a Rubik's Cube and similar puzzles as fast as possible using memorized move sequences "
            "called algorithms. Top cubers solve the classic 3x3 in under 4 seconds, and the World Cube Association "
            "runs official competitions."},
    {"term": "orienteering", "no_plural": True,
     "def": "Orienteering is a sport where you race across unfamiliar ground, usually woods or parks, with a map and "
            "compass to find a series of checkpoints called controls. Local clubs set beginner-friendly courses for all "
            "ages."},
]
