"""Hobbies, books, arts and crafts, photography and collecting."""

from .music_genres import GENRE_WORDS

LISTS = [
    {"id": "hobby.hobbies",
     "any": ["hobby", "hobbies", "pastime*", "new interest*"],
     "not": ["creative", "art", "arts", "garden*", "home", "indoor*", "outdoor*", "senior*", "retire*", "cheap",
             "free", "budget", "kids", "children", "couple*", "money"],
     "answers": ["Popular hobbies include reading, gardening, cooking and baking, hiking, photography, drawing "
                 "or painting, knitting, playing an instrument, board games, yoga, birdwatching and learning a "
                 "language. Try a beginner class or a cheap starter kit before buying lots of gear."]},
    {"id": "hobby.creative",
     "any": ["hobby", "hobbies", "activit*", "pastime*", "things to do"],
     "also": [["creative", "artistic", "art", "arts", "crafty", "make things"]],
     "answers": ["Creative hobbies to try are drawing or watercolor painting, photography, knitting or crochet, "
                 "pottery, creative writing or journaling, playing an instrument, baking and cake decorating, "
                 "calligraphy and digital art on a tablet. Watercolor and crochet are cheap to start and easy "
                 "to do at home."]},
    {"id": "hobby.gardeners",
     "any": ["hobby", "hobbies", "activit*", "pastime*"],
     "also": [["garden*"]],
     "answers": ["If you love gardening, you might also enjoy birdwatching, flower arranging, beekeeping, nature "
                 "photography, composting, foraging, botanical drawing, or growing bonsai or orchids. Many "
                 "gardeners also love visiting botanical gardens and joining plant swaps."]},
    {"id": "hobby.indoor",
     "any": ["hobby", "hobbies", "activit*", "pastime*", "things to do"],
     "also": [["home", "indoor*", "inside", "apartment", "rainy day*", "stuck inside"]],
     "not": ["kids", "children", "family"],
     "answers": ["Great hobbies to do at home are reading, baking, knitting or crochet, drawing and painting, "
                 "puzzles, learning an instrument, indoor plants, home workouts or yoga, writing or journaling, "
                 "and learning a language with an app. A jigsaw puzzle or a new recipe each week is an easy "
                 "start."]},
    {"id": "hobby.outdoor",
     "any": ["hobby", "hobbies", "activit*", "pastime*", "things to do"],
     "also": [["outdoor*", "outside", "nature"]],
     "not": ["kids", "children", "family", "wedding*", "party", "dog*"],
     "answers": ["Popular outdoor hobbies are hiking, cycling, camping, kayaking or paddleboarding, fishing, "
                 "gardening, rock climbing, birdwatching, geocaching and running. Hiking and birdwatching are "
                 "the cheapest to start, since you mostly need good shoes and curiosity."]},
    {"id": "hobby.seniors",
     "any": ["hobby", "hobbies", "activit*", "pastime*", "things to do"],
     "also": [["senior*", "retire*", "older adult*", "elderly", "grandparent*"]],
     "answers": ["Good hobbies for seniors are gardening, walking groups, swimming or water aerobics, tai chi, "
                 "painting, knitting, book clubs, card and board games, volunteering, genealogy and learning an "
                 "instrument. Group activities add friendship too, which is great for health."]},
    {"id": "hobby.cheap",
     "any": ["hobby", "hobbies", "activit*", "pastime*", "things to do"],
     # "free" only as a price: "something to do in my free time" is not a budget ask
     "also": [["cheap", "cheaply", "budget", "inexpensive", "affordable", "low cost", "for free", "free hobbies",
               "free hobby", "free activit*", "free things", "free or cheap", "are free", "is free", "free to do",
               "cost nothing", "costs nothing", "no money", "without spending", "do not cost"]],
     "not": ["kids", "children", "family"],
     "answers": ["Cheap or free hobbies include walking and hiking, running, reading with a library card, "
                 "drawing, journaling, bodyweight workouts, learning a language on Duolingo, birdwatching, "
                 "cooking new recipes, volunteering and joining free community events."]},
    {"id": "hobby.art_styles",
     "any": ["art style*", "style* of art", "painting style*", "art movement*", "style* of painting",
             "types of art", "kinds of art", "art form*", "forms of art", "art genre*", "type of art"],
     "answers": ["Popular art styles include realism, impressionism (soft light and visible brushstrokes, like "
                 "Monet), expressionism, abstract art, pop art (Warhol), surrealism (Dali), cubism (Picasso) and "
                 "minimalism. For a beginner painter, impressionist landscapes and loose abstracts are fun and "
                 "forgiving."]},
    {"id": "hobby.paint_types",
     "any": ["types of paint*", "kinds of paint*", "paints", "painting medium*", "art medium*", "mediums",
             "paint type*"],
     "not": ["wall*", "house", "room", "exterior", "interior", "car", "finish*", "spray"],
     "answers": ["The main types of paint for art are acrylic (dries fast and is easy for beginners), "
                 "watercolor (light and transparent), oil (rich and slow-drying, great for blending), gouache "
                 "(opaque watercolor) and pastels or ink as dry and liquid alternatives. Acrylics are the most "
                 "forgiving place to start."]},
    {"id": "hobby.famous_artists",
     "any": ["famous artist*", "famous painter*", "painters", "artists"],
     "also": [["art", "paint*", "famous", "painter*", "great", "artists"]],
     "not": ["music*", "song*", "singer*", "band*", "makeup", "tattoo*", "rap*", "record*", "listen*", "album*",
             "concert*", "playlist*", "spotify", "similar"] + GENRE_WORDS,
     "answers": ["Some of the most famous painters are Leonardo da Vinci (Mona Lisa), Vincent van Gogh (The "
                 "Starry Night), Pablo Picasso, Claude Monet, Michelangelo, Rembrandt, Frida Kahlo and Georgia "
                 "O'Keeffe. Monet's water lilies and Van Gogh's sunflowers are great introductions."]},
    {"id": "hobby.crafts",
     "any": ["craft", "crafts", "crafting activit*", "crafting", "craft project*", "craft idea*", "diy project*",
             "handicraft*", "arts and crafts"],
     "not": ["supplies", "material*", "tools", "souvenir*", "beer*", "local craft*", "traditional craft*",
             "kids", "children"],
     "answers": ["Popular crafts include knitting and crochet, sewing and embroidery, painting, woodworking, "
                 "pottery, jewelry and candle making, paper crafts like origami and scrapbooking, and upcycling, "
                 "turning old jars, clothes and furniture into something new. Embroidery, crochet and "
                 "paint-by-numbers kits are cheap and easy ways to start."]},
    {"id": "hobby.kids_crafts",
     "any": ["craft*", "arts and crafts", "art project*", "diy project*"],
     "also": [["kid", "kids", "child", "children", "toddler*", "preschool*"]],
     "answers": ["Easy crafts for kids are paper plate animals, salt dough ornaments, painted rocks, homemade "
                 "slime, toilet-roll creatures, friendship bracelets, collages from magazines, and potato or "
                 "sponge stamping. Keep a box of glue sticks, paper, pipe cleaners and pom-poms ready."]},
    {"id": "hobby.craft_supplies",
     "any": ["supplies", "material*", "tools", "essentials", "things i need"],
     "also": [["craft*", "art", "arts", "drawing", "sketch*", "creative"]],
     "not": ["school supplies", "garden*", "paint*", "watercolor*", "acrylic*"],
     "answers": ["Basic art and craft supplies are acrylic paints and brushes, colored pencils and markers, a "
                 "sketchbook, scissors, a glue gun and glue sticks, cardstock and colored paper, yarn, beads, "
                 "washi tape and a cutting mat with a craft knife. Start small and add supplies as projects "
                 "need them."]},
    {"id": "hobby.painting_supplies",
     "any": ["supplies", "material*", "tools", "things i need", "what i need", "equipment", "kit", "essentials",
             "art supplies", "painting supplies"],
     "also": [["paint*", "watercolor*", "acrylic*", "oil paint*"]],
     "not": ["house", "wall*", "room", "car", "fence", "nail*", "face"],
     "answers": ["To start painting you need a set of acrylic paints (forgiving and quick to dry) or watercolors, "
                 "three or four brushes (a large flat, a medium round and a small detail brush), canvas panels or "
                 "thick watercolor paper, a palette or old plate, a jar of water and paper towels. A pencil for "
                 "sketching and a cheap tabletop easel are nice extras."]},
    {"id": "hobby.knitting",
     "any": ["knitting*", "crochet*", "stitch*"],
     "also": [["knit*", "crochet*", "pattern*", "project*", "beginner*", "stitch*"]],
     "not": ["embroider*", "medical", "wound", "cut"],
     "answers": ["Good beginner knitting and crochet projects are a simple garter-stitch scarf, a dishcloth, a "
                 "chunky blanket, a beanie on circular needles, granny squares and amigurumi toys. The basic "
                 "stitches to learn first are knit and purl, or chain, single and double crochet."]},
    {"id": "hobby.underwater_cameras",
     "any": ["camera*"],
     "also": [["underwater", "snorkel*", "diving", "scuba", "waterproof", "reef", "swimming"]],
     "answers": ["For underwater photos, a GoPro or similar action camera in its waterproof housing, a rugged "
                 "waterproof compact like the OM System Tough TG-7, or a waterproof pouch for your phone all "
                 "work well. Near a reef, shoot close to your subject and near the surface, where the colors "
                 "are brightest, and a red filter helps."]},
    {"id": "hobby.photography",
     "any": ["photography", "kinds of photo*", "types of photo*", "photo style*", "photography style*",
             "photography genre*", "things to photograph", "subjects to photograph"],
     "not": ["camera*", "editing", "app*", "software", "tips"],
     "answers": ["Popular types of photography are portrait, landscape, street, wildlife, macro (close-ups), "
                 "astrophotography, sports, food and travel photography. Landscape and street photography are "
                 "great places to start, since you can practice anywhere with any camera."]},
    {"id": "hobby.cameras",
     "any": ["camera*"],
     "not": ["security camera*", "dash cam*", "doorbell*", "web cam*", "webcam*", "phone camera*", "ring",
             "camera bag*", "camera strap*"],
     "answers": ["The main camera types are smartphones, compact point-and-shoots, mirrorless cameras (light "
                 "with interchangeable lenses, the most popular choice now), DSLRs, action cameras like GoPro "
                 "and instant cameras like Fujifilm Instax. A beginner mirrorless kit such as the Sony a6400, "
                 "Canon EOS R50 or Nikon Z50 is a great start."],
     "pick": "For most beginners a mirrorless camera with a kit lens is the best buy: small, light and great in auto mode while you learn."},
    {"id": "hobby.collecting",
     "any": ["collect*", "collectible*", "collectable*", "things to collect"],
     "not": ["data", "rain*", "water", "trash", "garbage", "debt*", "tax*"],
     "answers": ["Popular things to collect are stamps, coins, trading cards (sports and Pokemon), vinyl "
                 "records, books, comics, vintage toys, postcards, rocks and minerals, and sneakers. The most "
                 "fun collections follow something you already love."]},
    {"id": "hobby.books",
     "any": ["book", "books", "novel*", "something to read", "things to read", "a good read"],
     "not": ["genre*", "award*", "prize*", "cook book*", "cookbook*", "textbook*", "comic*", "kids", "children",
             "audiobook*", "e book*", "ebook*", "reader*", "booking", "hotel*", "flight*", "appointment*",
             "recipe*", "photo book*", "scrapbook*", "guest book*", "address book*",
             "history", "business", "self help", "parenting", "club*", "fantasy", "romance", "mystery",
             "thriller*", "sci fi", "science fiction", "horror", "classic*", "non fiction", "nonfiction", "historical",
             "young adult", "ya", "teen", "teens", "teenager*", "memoir*", "biograph*", "autobiograph*"],
     "answers": ["Much-loved books worth reading are To Kill a Mockingbird, 1984, Pride and Prejudice, The "
                 "Hobbit, The Kite Runner, and modern favorites like Where the Crawdads Sing, Project Hail Mary "
                 "and The Midnight Library. Tell me a genre you enjoy and I can suggest more like it."],
     "now": "The New York Times best-seller list is the quickest way to see what people are reading this week."},
    {"id": "hobby.classic_books",
     "any": ["book*", "novel*", "literature", "read"],
     "also": [["classic*", "everyone should read", "must read*", "great"]],
     "answers": ["Classic novels everyone should read include Pride and Prejudice, To Kill a Mockingbird, 1984, "
                 "The Great Gatsby, Jane Eyre, Of Mice and Men, Frankenstein and One Hundred Years of Solitude. "
                 "Of Mice and Men and The Great Gatsby are short, gripping places to start."]},
    {"id": "hobby.fantasy_books",
     "any": ["book*", "novel*", "series", "read"],
     "also": [["fantasy"]],
     "answers": ["Popular fantasy books include The Lord of the Rings and The Hobbit, the Harry Potter series, "
                 "A Song of Ice and Fire, the Mistborn trilogy, The Name of the Wind, the Discworld novels and "
                 "Fourth Wing. Mistborn and The Hobbit are great entry points for new fantasy readers."]},
    {"id": "hobby.mystery_books",
     "any": ["book*", "novel*", "read"],
     "also": [["mystery", "mysteries", "thriller*", "crime", "detective*", "suspense"]],
     "answers": ["Great mystery and thriller books include Gone Girl, The Girl with the Dragon Tattoo, Agatha "
                 "Christie's And Then There Were None and Murder on the Orient Express, The Silent Patient, Big "
                 "Little Lies and The Thursday Murder Club. Agatha Christie is the perfect place to start."]},
    {"id": "hobby.romance_books",
     "any": ["book*", "novel*", "read"],
     "also": [["romance", "romantic", "love stor*"]],
     "answers": ["Popular romance novels include Pride and Prejudice, The Notebook, Outlander, Beach Read, The "
                 "Hating Game, Me Before You, It Ends with Us and People We Meet on Vacation. Emily Henry's "
                 "books are favorites for funny, modern romance."]},
    {"id": "hobby.scifi_books",
     "any": ["book*", "novel*", "read"],
     "also": [["sci fi", "science fiction", "scifi", "space"]],
     "answers": ["Great science fiction books include Dune, Project Hail Mary, The Hitchhiker's Guide to the "
                 "Galaxy, Ender's Game, The Martian, Foundation, The Left Hand of Darkness and The Three-Body "
                 "Problem. The Martian and Project Hail Mary are fun, page-turning starts."]},
    {"id": "hobby.kids_books",
     "any": ["book*", "stories", "read"],
     "also": [["kid", "kids", "child", "children", "toddler*", "son", "daughter", "bedtime", "young reader*"]],
     "answers": ["Beloved children's books include The Very Hungry Caterpillar, Where the Wild Things Are, "
                 "Goodnight Moon and the Gruffalo for little ones, and Charlotte's Web, Matilda, the Harry "
                 "Potter series, Diary of a Wimpy Kid and Percy Jackson for older kids."]},
    {"id": "hobby.self_help_books",
     "any": ["book*", "read"],
     "also": [["self help", "self improvement", "personal growth", "personal development", "productivity",
               "motivat*", "habits"]],
     "answers": ["Popular self-help books include Atomic Habits by James Clear, The 7 Habits of Highly Effective "
                 "People, How to Win Friends and Influence People, Mindset by Carol Dweck, The Power of Now and "
                 "Deep Work by Cal Newport. Atomic Habits is the most practical place to start."]},
    {"id": "hobby.nonfiction_books",
     "any": ["book*", "read", "reads"],
     "also": [["non fiction", "nonfiction", "true stor*", "based on real"]],
     "answers": ["Great nonfiction reads include Sapiens by Yuval Noah Harari, Educated by Tara Westover, Atomic "
                 "Habits by James Clear, Thinking, Fast and Slow by Daniel Kahneman, The Immortal Life of Henrietta "
                 "Lacks, Born a Crime by Trevor Noah and Into Thin Air by Jon Krakauer. Educated and Born a Crime "
                 "read like novels."]},
    {"id": "hobby.historical_fiction_books",
     "any": ["book*", "novel*", "read", "fiction"],
     "also": [["historical fiction", "historical novel*", "set in history", "historical"]],
     "answers": ["Much-loved historical fiction includes The Book Thief, All the Light We Cannot See, The Nightingale, "
                 "The Pillars of the Earth, Wolf Hall, The Help, Lincoln in the Bardo and Shogun. The Book Thief and "
                 "The Nightingale are moving, easy places to start."]},
    {"id": "hobby.ya_books",
     "any": ["book*", "novel*", "read", "fiction"],
     "also": [["young adult", "ya", "teen", "teens", "teenager*", "high school*"]],
     "answers": ["Popular young adult books include The Hunger Games, The Fault in Our Stars, Percy Jackson, The Hate "
                 "U Give, Six of Crows, The Perks of Being a Wallflower, A Good Girl's Guide to Murder and Harry "
                 "Potter. The Hunger Games is the classic page-turner to start with."]},
    {"id": "hobby.horror_books",
     "any": ["book*", "novel*", "read", "stories"],
     "also": [["horror", "scary", "creepy", "spooky"]],
     "answers": ["Great horror novels include Stephen King's The Shining, It and Pet Sematary, Shirley Jackson's The "
                 "Haunting of Hill House, Dracula, Frankenstein, Mexican Gothic and Bird Box. The Shining is the "
                 "classic place to start."]},
    {"id": "hobby.memoirs",
     "any": ["book*", "read", "memoir*", "biograph*", "autobiograph*"],
     "also": [["memoir*", "biograph*", "autobiograph*", "life stor*"]],
     "answers": ["Great memoirs and biographies include Educated by Tara Westover, Becoming by Michelle Obama, Steve "
                 "Jobs by Walter Isaacson, Born a Crime by Trevor Noah, I Know Why the Caged Bird Sings by Maya "
                 "Angelou, Shoe Dog by Phil Knight and The Diary of a Young Girl by Anne Frank."]},
    {"id": "hobby.book_genres",
     "any": ["genre*", "types of book*", "kinds of book*", "types of novel*", "kinds of novel*", "book type*",
             "types of literature", "literary genre*", "types of fiction", "categories of book*"],
     "also": [["book*", "novel*", "literature", "literary", "fiction", "reading", "read"]],
     "answers": ["The main book genres are fiction, including literary fiction, mystery and thriller, romance, "
                 "fantasy, science fiction, historical fiction and horror, and nonfiction, like biography and "
                 "memoir, self-help, history, science and true crime. Mysteries and fantasy are top picks for a "
                 "real page-turner."]},
    {"id": "hobby.literary_awards",
     "any": ["literary award*", "book award*", "literary prize*", "book prize*", "awards for books", "prizes for books",
             "writing award*", "award*", "prize*"],
     "also": [["book*", "literary", "literature", "novel*", "writing", "author*", "fiction"]],
     "answers": ["The best-known literary awards are the Nobel Prize in Literature, the Pulitzer Prize for "
                 "Fiction, the Booker Prize, the National Book Award, the Women's Prize for Fiction, and the "
                 "Hugo and Nebula Awards for science fiction and fantasy. Their shortlists are a great source "
                 "of next reads."]},
    {"id": "hobby.authors",
     "any": ["author*", "writer*", "novelist*"],
     "not": ["award*", "prize*", "songwriter*", "screenwriter*"],
     "answers": ["Famous authors include William Shakespeare, Jane Austen, Charles Dickens, Mark Twain, Leo "
                 "Tolstoy, Agatha Christie, J.K. Rowling, Stephen King, Toni Morrison and Gabriel Garcia "
                 "Marquez. Each one is a great doorway into a whole style of writing."]},
    {"id": "hobby.poets",
     "any": ["poet", "poets", "poem*", "poetry"],
     "not": ["type*", "kind*", "form*", "write*", "writing"],
     "answers": ["Famous poets include William Shakespeare, Emily Dickinson, Robert Frost, Maya Angelou, Langston "
                 "Hughes, Walt Whitman, William Wordsworth, Edgar Allan Poe and Mary Oliver. Robert Frost's 'The "
                 "Road Not Taken' and Maya Angelou's 'Still I Rise' are classic first reads."]},
    {"id": "hobby.instruments_learn",
     "any": ["instrument*"],
     "also": [["learn*", "beginner*", "adult*", "easiest", "easy", "start", "pick up", "take up"]],
     "not": ["weather", "science", "measur*"],
     "answers": ["Good instruments to learn as a beginner are the ukulele (four soft strings, quick to sound "
                 "good), keyboard or piano, acoustic guitar, cajon or hand drums, harmonica and recorder. The "
                 "ukulele and keyboard give the fastest results, and both are affordable to start."],
     "pick": "If you want quick results, start with the ukulele or keyboard."},
    {"id": "hobby.gardening_types",
     "any": ["type* of gardening", "kinds of gardening", "gardening style*", "garden style*", "types of garden*",
             "kinds of garden*", "garden type*"],
     "answers": ["Popular types of gardening are vegetable gardening, flower gardening, container and balcony "
                 "gardening, raised beds, herb gardens, indoor houseplants, hydroponics, permaculture and "
                 "native or pollinator gardens. Containers or one raised bed are the easiest way to start."]},
    {"id": "hobby.birds",
     "any": ["bird*", "birdwatching", "bird watching"],
     "also": [["watch*", "spot*", "garden", "backyard", "feeder*", "common", "see"]],
     "not": ["pet*", "cage*", "own", "keep"],
     "answers": ["Common backyard birds in North America include the American robin, northern cardinal, blue "
                 "jay, black-capped chickadee, mourning dove, house finch and downy woodpecker; in Britain, look "
                 "for robins, blue tits, blackbirds and goldfinches. A feeder with sunflower seeds attracts the "
                 "most species."]},
    {"id": "hobby.chess_openings",
     "any": ["chess opening*", "opening*", "chess strateg*"],
     "also": [["chess"]],
     "answers": ["Popular chess openings for beginners are the Italian Game (1.e4 e5 2.Nf3 Nc6 3.Bc4), the "
                 "Ruy Lopez, the Queen's Gambit, the London System, and the Sicilian Defense against 1.e4. "
                 "Focus on controlling the center, developing knights and bishops, and castling early."]},
    {"id": "hobby.telescopes",
     "any": ["telescope*", "stargazing gear", "astronomy gear", "astronomy equipment"],
     "answers": ["Good beginner telescopes are tabletop Dobsonians like the Sky-Watcher Heritage 130P or Zhumell "
                 "Z114, a 6 or 8 inch Dobsonian (the best value for planets and galaxies), and the Celestron "
                 "StarSense Explorer range, which uses your phone to find objects. A pair of 10x50 binoculars is "
                 "a great cheap start."]},
    {"id": "hobby.drawing_supplies",
     "any": ["supplies", "material*", "tools", "things i need", "what i need", "kit", "essentials", "art supplies"],
     "also": [["draw*", "sketch*", "illustrat*"]],
     "answers": ["Basic drawing supplies are a set of graphite pencils (2H to 6B), a kneaded eraser and a regular "
                 "eraser, a sharpener, a sketchbook with smooth paper, a few fineliner pens, and blending stumps. "
                 "Colored pencils like Prismacolor or Faber-Castell are a great next step."]},
    {"id": "hobby.sewing_supplies",
     "any": ["supplies", "material*", "tools", "things i need", "what i need", "kit", "essentials", "machine*"],
     "also": [["sew*", "quilt*", "embroider*"]],
     "answers": ["Sewing basics are sharp fabric scissors, pins and a pincushion, hand needles, all-purpose thread, "
                 "a seam ripper, a measuring tape, tailor's chalk and an iron. A simple machine like the Brother "
                 "CS7000X or Singer Heavy Duty is plenty for beginners."]},
    {"id": "hobby.woodworking_tools",
     "any": ["tool*", "supplies", "equipment", "things i need", "what i need", "essentials"],
     "also": [["woodwork*", "carpentry", "wood carving", "whittling"]],
     "answers": ["Starter woodworking tools are a tape measure and combination square, a good handsaw or circular "
                 "saw, a cordless drill and driver, clamps (you can never have too many), chisels, sandpaper or a "
                 "random orbit sander, wood glue, and safety glasses and ear protection."]},
    {"id": "hobby.fishing_gear",
     "any": ["gear", "equipment", "supplies", "things i need", "what i need", "essentials", "tackle"],
     "also": [["fishing", "fish", "angling"]],
     "not": ["aquarium*", "tank*", "pet*"],
     "answers": ["Beginner fishing gear is a medium spinning rod and reel combo, 6 to 10 lb line, a few hooks, "
                 "sinkers and bobbers, soft plastic lures or live bait like worms, needle-nose pliers, a tackle box "
                 "and a fishing license. Ask at a local tackle shop what's biting nearby."]},
    {"id": "hobby.couples",
     "any": ["hobby", "hobbies", "activit*", "things to do"],
     "also": [["couple*", "partner", "together", "my wife", "my husband", "my boyfriend", "my girlfriend"]],
     "not": ["kid*", "child*", "family"],
     "answers": ["Fun hobbies for couples are cooking new recipes together, dance classes, hiking, tennis or "
                 "pickleball, pottery, gardening, board games, a book club for two, learning a language, "
                 "volunteering and planning small trips. Taking a class together gives you a shared goal."]},
    {"id": "hobby.relaxing",
     "any": ["hobby", "hobbies", "pastime*"],
     "also": [["relax*", "calm*", "stress*", "anxiety", "mindful*", "peaceful", "unwind"]],
     "answers": ["Relaxing hobbies include knitting or crochet, gardening, jigsaw puzzles, reading, journaling, "
                 "watercolor painting, yoga, baking, birdwatching and coloring books for adults. Repetitive, "
                 "hands-on hobbies like knitting are especially calming."]},
    {"id": "hobby.social",
     "any": ["hobby", "hobbies", "activit*", "ways to meet people", "clubs"],
     "also": [["meet people", "make friends", "social", "new people", "lonely"]],
     "answers": ["Social hobbies that help you meet people are joining a running or walking club, a sports league "
                 "like volleyball or pickleball, a choir or community theater, a book club, dance classes, "
                 "volunteering, board game cafes, climbing gyms and classes at a community center. Going to the same "
                 "group weekly is what turns faces into friends."]},
    {"id": "hobby.money_hobbies",
     "any": ["hobby", "hobbies"],
     "also": [["money", "earn", "profit*", "income", "side hustle*", "sell"]],
     "answers": ["Hobbies that can earn money are photography, baking, knitting or crafts sold on Etsy, "
                 "woodworking, writing or blogging, graphic design, tutoring, gardening (selling plants or "
                 "produce), reselling thrift finds, and music lessons. Start by selling to friends to test "
                 "demand."]},
]
