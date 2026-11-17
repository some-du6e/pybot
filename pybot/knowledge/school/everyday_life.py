"""Everyday asks the sets file under seasons, climate, sound and life cycles: fall foliage
timing, winter skin, diet and recycling against climate change, ringing ears, headphone
volume, echoes, soundproofing, raising a caterpillar, tadpoles and sprouting seeds (task #267).
Answer first, two to four sentences."""

from ..weather.climate import DENIAL as CLIMATE_DENIAL

_PETS =["dog", "dogs", "dog's", "puppy", "puppies", "puppy's", "cat", "cats", "cat's", "kitten", "kittens",
         "kitten's", "pet", "pets", "pet's"]

ENTRIES = [
    # ---- seasons ----
    {"id": "school.seasons.foliage_timing",
     "any": ["leaves start changing", "leaves start to change", "leaves change color", "leaves change colour",
             "leaves turn color", "leaves turn colour", "leaves start turning", "leaves turn", "fall foliage",
             "fall colors", "fall colours", "autumn colors", "autumn colours", "autumn leaves", "peak foliage",
             "leaf peeping", "fall leaves"],
     "also": [["when", "what month", "what time of year", "best time", "how long", "peak", "where to see",
               "best place*"]],
     "not": ["why", "what makes", "what causes", "how do leaves", "rake", "raking", "compost", "mulch", "lawn"],
     "answers": ["In most of the northern US, Canada and Europe the leaves start turning in late September, peak in "
                 "early to mid October, and are mostly down by early November. Color comes first in the far north "
                 "and in the mountains and a few weeks later farther south, so a fall foliage map for your area shows "
                 "the peak week. Sunny days and cool nights bring the brightest reds."],
     "ask": ""},
    {"id": "school.seasons.winter_dry_skin",
     "any": ["dry skin", "skin", "lips", "hands", "heels"],
     "also": [["dry", "dries", "drying", "cracked", "crack", "cracking", "chapped", "flaky", "itchy", "peeling"],
              ["winter", "cold weather", "the cold", "heating", "heater"]],
     "not": _PETS + ["baby", "newborn", "eczema", "psoriasis"],
     "answers": ["Switch to a thicker, fragrance-free cream with ceramides, glycerin or shea butter and put it on "
                 "right after a shower while your skin is still damp. Keep showers short and warm rather than hot, "
                 "run a humidifier at night, wear gloves outside, and use a lip balm with petrolatum. Drinking more "
                 "water helps less than you'd think; the cream does most of the work."],
     "ask": ""},

    {"id": "school.seasons.animals",
     "any": ["seasons affect animals", "seasons change animals", "animals in different seasons",
             "animals react to the seasons", "animals react to seasons", "animals and the seasons",
             "animals change with the seasons", "seasons affect wildlife", "animals adapt to the seasons",
             "animals adapt to seasons", "animals do when the seasons change"],
     "answers": ["Animals change with the seasons in a few big ways: many birds and some butterflies migrate somewhere "
                 "warmer for winter, bears, bats and groundhogs hibernate, and squirrels store food in the fall. Others "
                 "grow thicker coats or turn white, like the arctic fox and snowshoe hare, and spring brings the "
                 "breeding season, when most babies are born while food is plentiful."],
     "ask": ""},
    # ---- climate ----
    {"id": "school.climate.diet",
     "any": ["eating less meat", "eat less meat", "eating meat", "eat meat", "going vegan", "go vegan",
             "going vegetarian", "go vegetarian", "vegan diet", "vegetarian diet", "plant based diet",
             "plant-based diet", "beef", "cutting out meat", "cut out meat", "less meat", "red meat",
             "stop eating meat", "quit eating meat", "give up meat", "giving up meat", "stop eating beef"],
     "also": [["climate", "planet", "environment", "environmental", "emissions", "carbon footprint",
               "global warming", "greenhouse"]],
     "answers": ["Yes, it's one of the biggest food changes you can make: beef and lamb cause several times more "
                 "greenhouse gas per gram of protein than chicken, pork, beans or tofu, mostly from cows' methane and "
                 "the land cleared for grazing. Cutting red meat a few days a week, or swapping beef for chicken, "
                 "beans or lentils, lowers your diet's footprint a lot without going fully vegetarian."],
     "ask": ""},
    {"id": "school.climate.recycling_help",
     "any": ["recycling", "recycle"],
     "also": [["climate", "global warming", "emissions", "carbon", "greenhouse"]],
     "answers": ["It helps a little: making cans, paper and glass from recycled material takes less energy than "
                 "making them new (recycled aluminum saves about 95%), so it trims some emissions. But it's small "
                 "next to driving, flying, heating your home and eating beef, and much plastic never gets recycled, "
                 "so buying less and reusing what you have matter more."],
     "ask": ""},
    {"id": "school.climate.explain_kids",
     "any": ["climate change", "global warming"],
     "also": [["explain", "talk to", "teach", "tell"],
              ["kid", "kids", "child", "children", "my son", "my daughter", "students", "my class", "toddler",
               "year old", "preschooler", "grandkids"]],
     "answers": ["Keep it simple and hopeful: burning coal, oil and gas for cars, electricity and factories puts "
                 "gases in the air that work like a blanket around Earth, trapping heat, so the planet is slowly "
                 "warming and the weather is getting more extreme. Then focus on what people are doing, like solar and "
                 "wind power and electric cars, and on things your family can do together, such as biking, saving "
                 "energy and planting trees."],
     "ask": ""},
    {"id": "school.climate.human_caused",
     "any": ["humans", "human", "people", "us", "man made", "manmade", "real", "natural cycle",
             "natural causes", "naturally", "scientists agree", "proof", "evidence", "really happening"],
     "also": [["climate change", "global warming", "climate is changing", "planet is warming"],
              ["caused", "causing", "cause", "fault", "responsible", "real", "natural cycle",
               "natural causes", "naturally", "proof", "evidence", "agree", "made", "really happening"]],
     "not": ["adapt", "affect", "affects", "effects", "impact", "what can", "how can", "help", "stop", "fight",
             "how do", "how does", "how are", "how have", "how is", "in what ways", "what are", "what is", "which"]
            + CLIMATE_DENIAL,  # "Is it a hoax?" is weather.climate.hoax: a "Yes." here would read backwards
     "answers": ["Yes. Carbon dioxide in the air has risen about 50% since the 1800s, almost all of it from burning "
                 "coal, oil and gas, and the planet has warmed by more than 1 °C (2 °F) since then. Natural causes "
                 "like changes in the Sun and volcanoes would have cooled Earth slightly over that time, so they "
                 "can't explain it, and nearly all climate scientists agree that humans are the cause."],
     "ask": ""},

    {"id": "school.climate.governments",
     "any": ["governments", "government", "countries", "politicians", "leaders", "world leaders"],
     "also": [["climate change", "global warming", "emissions", "climate crisis"],
              ["do", "doing", "can", "should", "help", "stop", "fight"]],
     "not": ["cause", "caused", "causing", "hoax", "affect", "affects", "hit hardest"],
     "answers": ["The biggest levers are cleaner electricity from wind, solar and nuclear power, a price on carbon or "
                 "firm emission limits, and help for people switching to electric cars, heat pumps and better public "
                 "transit. Governments also set efficiency standards for buildings and appliances, protect forests, "
                 "fund research, and cooperate through deals like the 2015 Paris Agreement, which aims to keep warming "
                 "well below 2 °C."],
     "ask": ""},
    {"id": "school.climate.droughts",
     "any": ["drought", "droughts"],
     "also": [["what causes", "cause", "causes", "why do", "why does", "what is a", "how do", "how does", "happen"]],
     "not": ["lawn", "garden", "plants", "dog", "restrictions"],
     "answers": ["A drought happens when a region gets much less rain or snow than usual for months or years, often "
                 "because a high-pressure system parks over it and blocks storms, or because ocean patterns like El "
                 "Niño and La Niña shift the rainfall. Heat makes it worse by drying out soil and plants faster, and "
                 "heavy use of rivers and groundwater adds to the shortage. Climate change is making droughts hotter "
                 "and more frequent in many places."],
     "ask": ""},
    {"id": "school.climate.why_hotter",
     "any": ["some places hotter", "places hotter than others", "some places colder", "places colder than others",
             "hotter near the equator", "colder at the poles", "hot at the equator", "equator hot", "equator so hot",
             "poles cold", "poles so cold", "colder at the poles", "some countries hotter", "countries hotter than others",
             "some places warmer", "places warmer than others"],
     "answers": ["Mostly because of how directly sunlight hits: near the equator the Sun is high overhead and its "
                 "energy lands on a small area, while near the poles it arrives at a low slant and spreads out, so "
                 "each patch of ground gets less. Height matters too, since air gets about 6.5 °C colder per kilometer "
                 "up, and so does the ocean, which keeps coasts milder than places far inland."],
     "ask": ""},
    # ---- sound ----
    {"id": "school.sound.ears_ringing",
     "any": ["ringing", "ring", "rings", "tinnitus", "buzzing", "buzz"],
     "also": [["ear", "ears", "tinnitus"]],
     "not": _PETS + ["phone", "doorbell", "earring*", "piercing"],
     "answers": ["That ringing, called tinnitus, means the loud sound overworked the tiny hair cells in your inner "
                 "ear. It usually fades within a day or two, but repeated exposure causes permanent damage, so wear "
                 "earplugs at concerts and keep headphones below about 60% volume. If the ringing lasts more than a "
                 "few days, or comes with hearing loss or dizziness, see a doctor."],
     "ask": ""},
    {"id": "school.sound.headphone_volume",
     "any": ["too loud", "how loud", "safe volume", "volume", "loud", "decibel*", "damage my hearing",
             "hurt my hearing", "hearing damage", "ruin my hearing", "damage my ears", "hurt my ears", "hearing"],
     "also": [["headphones", "headphone", "earbuds", "earbud", "earphones", "airpods"]],
     "not": _PETS + ["concert", "concerts", "festival", "turn up", "increase", "louder", "connect", "pair",
                     "bluetooth", "not working", "too quiet", "quiet", "one side", "max volume", "buy", "best",
                     "recommend", "noise cancel*", "hearing aid*"],
     "answers": ["Keep the volume under about 60% of the maximum for no more than 60 minutes at a time, the 60/60 "
                 "rule, which stays below about 85 decibels. If someone an arm's length away can hear your music, or "
                 "you can't hear people talking to you, it's too loud. Noise-canceling headphones help, because you "
                 "won't need to turn them up over background noise."],
     "ask": ""},
    {"id": "school.sound.white_noise_sleep",
     "any": ["white noise", "pink noise", "brown noise", "noise machine", "sound machine"],
     "also": [["sleep", "sleeping", "asleep", "insomnia", "bed", "bedtime", "night"]],
     "not": _PETS + ["baby", "babies", "newborn", "infant", "toddler"],
     "answers": ["It helps many people: steady white noise masks sudden sounds like traffic, a snoring partner or a "
                 "neighbor's door, which makes it easier to fall and stay asleep, especially for light sleepers in "
                 "noisy places. Keep it low and steady, about as loud as a quiet shower, and try pink or brown noise "
                 "if white noise sounds too hissy. A fan or a free app works as well as a machine."],
     "ask": ""},
    {"id": "school.sound.seashell_ocean",
     "any": ["ocean in a seashell", "sea in a seashell", "ocean in a shell", "sea in a shell", "hear the ocean",
             "hear the sea", "seashell to my ear", "shell to my ear", "seashell to your ear", "shell to your ear",
             "ocean sound in a shell"],
     "answers": ["It isn't the ocean: the shell's curved, hollow inside catches the quiet background sounds around "
                 "you and echoes some pitches more than others, which makes a whoosh like waves. A cup or even your "
                 "cupped hand over your ear does the same, and the sound changes with the noise in the room."],
     "ask": ""},
    {"id": "school.sound.room_echo",
     "any": ["echo in my", "echo in the", "echoes in my", "room echoes", "room echo", "echoey", "echoes so much",
             "echo so much", "reduce echo", "reduce the echo", "stop the echo", "less echo", "get rid of the echo",
             "get rid of echo", "echo in an empty"],
     "not": ["amazon echo", "alexa", "echo dot", "phone", "call", "calls", "zoom", "microphone", "mic"],
     "answers": ["Sound bounces off hard, flat surfaces like bare walls, floors and windows, and in an empty room "
                 "nothing soaks it up, so you hear the reflections as an echo. Rugs, curtains, a sofa, cushions, "
                 "bookshelves and wall hangings absorb and scatter sound, so the echo fades as you furnish the room; "
                 "acoustic foam panels help in a home office."],
     "ask": ""},
    {"id": "school.sound.soundproof_room",
     "any": ["soundproof*", "block out noise", "block out the noise", "block noise", "block out sound",
             "block out the sound", "make my room quieter", "make my apartment quieter", "make my bedroom quieter",
             "quieter room", "noise coming through the wall*", "hear my neighbors through"],
     "not": ["headphones", "earbuds", "car", "cars", "dog", "dogs", "baby", "study*", "focus", "concentrat*"],
     "answers": ["Most noise sneaks in through gaps, so seal them first: a door sweep and weatherstripping on the "
                 "door, and acoustic caulk around windows and outlets. Then add mass and soft surfaces: heavy "
                 "acoustic or blackout curtains, a thick rug with a pad, and a full bookcase against the shared wall. "
                 "A white noise machine or earplugs cover what's left."],
     "ask": ""},

    # ---- life cycles ----
    {"id": "school.life.raise_caterpillar",
     "any": ["raise a caterpillar", "raise caterpillars", "raising caterpillars", "raising a caterpillar",
             "caterpillar", "caterpillars", "raise it into a butterfly", "raise a butterfly", "raise butterflies"],
     "also": [["raise", "raising", "keep", "keep it", "care", "take care", "feed", "turn into a butterfly",
               "into a butterfly", "found", "jar", "what do i", "what should i"]],
     "not": ["eating my", "get rid", "kill", "pest*", "destroying", "holes in", "hungry caterpillar", "book",
             "how long", "life cycle"],
     "answers": ["Put it in a large jar or mesh cage with air holes and fresh leaves from the plant you found it on, "
                 "since most caterpillars eat only one kind (milkweed for monarchs). Add new leaves every day, clean "
                 "out the droppings, and lean a stick inside for it to hang from. In a week or two it forms a "
                 "chrysalis, and about 10 to 14 days later the butterfly comes out; let its wings dry for a few hours, "
                 "then let it go."],
     "ask": ""},
    {"id": "school.life.tadpole_food",
     "any": ["tadpoles", "tadpole", "frog eggs", "frogspawn", "frog spawn", "toad eggs", "polliwog*"],
     "also": [["eat", "eats", "feed", "feeding", "food"]],
     "answers": ["Young tadpoles eat algae and soft pond plants, so in a tank give them pond water with some weed, "
                 "plus a little boiled lettuce or spinach and a pinch of fish flakes every day or two. As their back "
                 "legs grow they eat more protein, and once the front legs appear and the tail shrinks they need a "
                 "rock or floating plant to climb onto, or they can drown."],
     "ask": ""},
    {"id": "school.life.frog_eggs_found",
     "any": ["frog eggs", "frogspawn", "frog spawn", "toad eggs", "tadpoles in our pond", "tadpoles in my pond",
             "tadpoles in the pond", "found tadpoles", "found some tadpoles"],
     "also": [["found", "pond", "what should", "what do", "leave", "move", "should we", "should i", "take care"]],
     "not": ["eat", "eats", "feed", "feeding", "food", "how long"],
     "answers": ["The best thing is usually to leave them where they are: frog eggs hatch into tadpoles in 1 to 3 "
                 "weeks, and the tadpoles turn into froglets in about 12 to 16 weeks. Keep pets and chemicals out of "
                 "the pond and leave plants and a sloping edge so the young frogs can climb out. In many places it's "
                 "illegal to move wild frogspawn, so watch them grow there."],
     "ask": ""},
    {"id": "school.life.chrysalis_inside",
     "any": ["inside the chrysalis", "inside a chrysalis", "in the chrysalis", "in a chrysalis", "inside the cocoon",
             "inside a cocoon", "in a cocoon", "in the cocoon", "during the pupa stage", "pupa stage"],
     "also": [["what happens", "happen", "happens", "what goes on", "what does", "inside", "how does"]],
     "answers": ["Inside the chrysalis the caterpillar breaks most of its body down into a kind of soup, while small "
                 "groups of cells it has carried since hatching build the adult parts: wings, legs, eyes and antennae. "
                 "For many butterflies this takes about one to two weeks, and then the butterfly splits the case, "
                 "pumps fluid into its crumpled wings and waits for them to dry before flying."],
     "ask": ""},
    {"id": "school.life.seed_sprout_time",
     "any": ["sprout", "to germinate", "germination", "seeds to grow", "seed to grow", "seed to sprout",
             "seeds to sprout", "seeds to come up", "come up"],
     "also": [["how long", "how many days", "how soon", "when will", "how quickly"],
              ["seed", "seeds", "bean", "beans", "plant", "plants", "sunflower*", "pea", "peas", "grass", "flower*",
               "vegetable*", "tomato*"]],
     "not": ["brussels", "sprouts", "bean sprouts", "potato*", "eat", "tree", "trees", "harvest"],
     "answers": ["Most garden seeds sprout in about 5 to 10 days when kept warm and moist: beans, peas and radishes "
                 "often show up in 3 to 7 days, while peppers, parsley and some flowers can take two to three weeks. "
                 "Keep the soil damp but not soggy and at room temperature, and soak big seeds like beans overnight "
                 "to speed things up."],
     "ask": ""},
    {"id": "school.life.seed_to_tree",
     "any": ["seed to grow into a tree", "seed to become a tree", "seed to turn into a tree", "tree to grow",
             "trees to grow", "grow a tree from a seed", "grow a tree from seed", "tree from a seed",
             "tree from seed", "tree to grow up", "tree grow from a seed", "trees grow"],
     "also": [["how long", "how many years", "how fast", "how quickly"]],
     "not": ["christmas", "family tree", "fruit"],
     "answers": ["It depends on the tree: fast growers like willows, poplars and silver maples can reach 3 to 4.5 m "
                 "(10 to 15 feet) in about five years, while oaks take 20 years or more to look like big trees and "
                 "often 20 to 50 years to make acorns. Fruit trees grown from seed usually take 5 to 10 years to bear "
                 "fruit, which is why growers plant grafted young trees instead."],
     "ask": ""},
]
