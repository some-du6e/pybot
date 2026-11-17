"""Water and winter activities: kayaking, canoeing, paddleboarding, sailing, scuba diving,
snorkeling, water skiing, curling and snowshoeing. Format in pybot/modules/sports.py; how to
add a row in docs/activities.md."""

_KAYAK_START = ("Start on a calm lake or slow river with a guided tour or an intro lesson, in a wide sit-on-top kayak "
                "that's hard to tip. Wear your life jacket the whole time, paddle by rotating your torso rather than "
                "pulling with your arms, stay near shore and go with a friend. Paddle out against the wind so it "
                "helps bring you home.")

_CANOE_START = ("Start on a calm lake with a partner: the more experienced paddler sits in the back (stern) and "
                "steers, while the front (bow) paddler supplies power. Paddle on opposite sides, keep your weight "
                "low and centered, step into the middle of the canoe when you get in, and always wear a life jacket.")

_SUP_START = ("Start on flat, calm water on a wide, stable board about 10 to 11 feet long. Kneel first, then stand one "
              "foot at a time in the middle of the board with your feet hip-width apart, keep your knees soft and "
              "look at the horizon, not your feet. Wear a life jacket and a leash.")

_SCUBA_START = ("Sign up for an Open Water Diver course with PADI or SSI at a dive shop or resort: online theory, "
                "pool sessions and four open-water dives over three or four days. You'll need to swim 200 meters "
                "and float for 10 minutes and fill in a medical form, and then you can dive to 18 meters (60 feet) "
                "with a buddy anywhere in the world.")

_SNORKEL_START = ("Practice in a pool or shallow water first: fit your mask so it seals without the strap, breathe "
                  "slowly and deeply through your mouth, and float face down, kicking gently from the hips. Pick a "
                  "calm, sheltered beach, go with a buddy, and wear a snorkel vest if you're not a strong swimmer.")

_WATERSKI_START = ("Start in deep water on two wide skis, knees bent to your chest, arms straight and the rope "
                   "between your ski tips, like sitting in a chair. Let the boat pull you up slowly, don't pull on "
                   "the rope, stand up gradually and keep your weight back. If you fall, just let go of the handle.")

_SNOWSHOE_START = ("Rent snowshoes and poles from an outdoor shop or a Nordic center, start on a packed trail of a "
                   "few miles, and dress in layers with waterproof boots. Walk with a slightly wider stance so the "
                   "shoes don't clip, use the poles for balance and kick steps into the snow on steep slopes.")

SPORTS = [
    {"id": "kayaking",
     "names": ["kayaking", "kayak", "kayaks", "kayaker", "kayakers", "sea kayaking", "whitewater kayaking",
               "white water kayaking", "kayak trip", "kayaking trip", "sit on top kayak"],
     "overview": "Kayaking is paddling a small, narrow boat with a double-bladed paddle while you sit facing forward. "
                 "Most people start on calm lakes in wide, stable recreational or sit-on-top kayaks, and move on to "
                 "sea kayaking or whitewater as their skills grow.",
     "beginner": _KAYAK_START,
     "first_time": _KAYAK_START,
     "equipment": "You need a kayak, a paddle of the right length (about 220 to 240 cm for most adults) and a "
                  "properly fitted life jacket that you always wear. Add a whistle, a dry bag for your phone and keys, "
                  "sun protection and water. Rent at first, since a decent recreational kayak costs $300 to $1,000.",
     "wear": "Dress for the water temperature, not the air: quick-drying synthetic layers or a swimsuit with a rash "
             "guard, never cotton, plus water shoes or strapped sandals, a hat and sunglasses. In cold water wear a "
             "wetsuit or drysuit, and always your life jacket.",
     "safety": "Kayaking is safe with a few rules: always wear a life jacket, check the weather and wind, stay near "
               "shore on your first trips, never paddle alone, and practice getting back in after a capsize. Cold "
               "water is the biggest danger, so dress for a swim when it's below about 60 °F (15 °C).",
     "learn_time": "Kayaking is easy to start: most people paddle comfortably on calm water within an hour or two, "
                   "especially in a sit-on-top. Efficient strokes, steering in wind and skills like the Eskimo roll "
                   "take longer, and a lesson or two speeds that up a lot.",
     "muscles": "Kayaking works your upper body and core most: your back, shoulders, arms and especially your "
                "obliques, since good strokes come from rotating your torso. Your legs brace against the footpegs, "
                "so they get some work too.",
     "benefits": "Kayaking is a low-impact workout that builds upper-body and core strength and cardio fitness, "
                 "burning around 300 to 500 calories an hour, and it's easy on your joints. Being out on the water "
                 "is a great stress reliever too.",
     "skills": [
         ([r"sit on tops?", r"sit in(side)?", r"(which|what) (kind|type) of kayak", r"(buy|buying|choose|pick) (a |my first )?kayak"],
          "Sit-on-top kayaks are wide, stable and easy to climb back onto, which makes them best for beginners, warm "
          "weather and fishing. Sit-inside kayaks keep you drier and warmer and are faster for touring, but they're "
          "harder to get back into if you tip. For calm lakes, a 10 to 12 foot recreational kayak suits most people."),
         ([r"tip (over|out)", r"capsiz\w*", r"flip(s|ped)? over", r"fall (in|out)"],
          "If you tip over, stay calm and keep hold of your paddle and kayak. Flip a sit-on-top back over, grab the "
          "far side and kick yourself up onto it belly first, then swing around into the seat. With a sit-inside, "
          "swim it to shore or use a paddle float, so practice a re-entry in shallow water first."),
     ]},

    {"id": "canoeing",
     "names": ["canoeing", "canoe", "canoes", "canoe trip", "canoeing trip", "canoeist", "canoeists"],
     "overview": "Canoeing is paddling an open boat with a single-bladed paddle, kneeling or sitting on a raised seat, "
                 "usually two to a boat. Canoes carry plenty of gear, which makes them great for lake trips and "
                 "multi-day routes like Minnesota's Boundary Waters or Algonquin Park in Ontario.",
     "beginner": _CANOE_START,
     "first_time": _CANOE_START,
     "equipment": "You need a canoe, a single-bladed paddle for each person (standing, it should reach about your "
                  "chin) and a life jacket for everyone. Bring a bailer or sponge, a whistle, a dry bag and a spare "
                  "paddle, and rent at first: most lakes and outfitters rent canoes by the hour or day.",
     "safety": "Always wear a life jacket, keep your weight low and centered, and stay close to shore when it's "
               "windy, since canoes catch the wind. Check the forecast, tell someone your route, and dress for the "
               "water temperature in case you go in.",
     "skills": [
         ([r"j ?stroke", r"steer\w*", r"(go|going|paddle|paddling|keep it) straight", r"(goes|going|turns?|turning) in circles"],
          "To keep a canoe straight from the back, use the J-stroke: pull the paddle back alongside the boat, then "
          "turn the blade outward at the end of the stroke, like drawing a J, to push the stern back on course. The "
          "front paddler just paddles forward, and you both switch sides now and then."),
     ]},

    {"id": "paddleboarding",
     "names": ["paddleboarding", "paddle boarding", "paddleboard", "paddleboards", "paddle board", "paddle boards",
               "stand up paddleboarding", "stand up paddle boarding", "stand up paddle", "sup board", "sup boards",
               "sup yoga", "paddleboarder", "paddleboarders"],
     "weak": ["sup"],
     "cues": ["board", "boards", "paddle", "paddling", "lake", "water", "beach", "inflatable"],
     "overview": "Stand-up paddleboarding (SUP) means standing on a large, stable board and paddling with a long "
                 "single-bladed paddle. It grew out of Hawaiian surf culture and took off worldwide in the 2000s, "
                 "and it's done mostly on lakes, calm bays and slow rivers.",
     "beginner": _SUP_START,
     "first_time": _SUP_START,
     "learn_time": "Paddleboarding is one of the easiest water sports to learn: most people stand up and paddle "
                   "within their first hour on calm water. Start on your knees, stand one foot at a time in the "
                   "middle of the board, keep your knees soft and look at the horizon rather than your feet.",
     "equipment": "You need a board, an adjustable paddle about 8 to 10 inches taller than you, a leash and a life "
                  "jacket, which US rules require outside swimming areas. Inflatable boards ($300 to $800) are tough "
                  "and easy to store, while hard boards glide better; rent first to see what you like.",
     "benefits": "Paddleboarding is a full-body, low-impact workout: balancing works your core and legs, paddling "
                 "works your shoulders, back and arms, and an hour burns about 300 to 450 calories. It's also calm "
                 "and meditative, which is why SUP yoga is popular.",
     "muscles": "Paddleboarding works your core hardest, since you balance the whole time, plus your shoulders, back "
                "and arms from paddling and your legs and feet for stability. Good strokes come from twisting your "
                "torso rather than pulling with your arms.",
     "safety": "Wear a life jacket and a leash so the board stays with you if you fall, stay on calm water near shore "
               "at first, and check the wind, since an offshore breeze can push you out fast. When you fall, fall "
               "away from the board, not onto it.",
     },

    {"id": "sailing",
     "names": ["sailing", "sailboat", "sailboats", "sailing lessons", "sailing lesson", "learn to sail",
               "learning to sail", "dinghy sailing", "yacht racing", "sailing club", "sailing course",
               "sailing courses", "sailing school", "how to sail"],
     "not": ["smooth sailing", "plain sailing", "sailing through", "cruise", "cruises", "cruise ship", "sailing date",
             "sailing on a cruise", "ferry"],
     "overview": "Sailing is using the wind to move a boat, from small dinghies on a lake to keelboats and racing "
                 "yachts. Sails work like wings, so you can sail at almost any angle except straight into the wind, "
                 "which you reach by zigzagging, called tacking.",
     "beginner": "The best way to learn is a beginner course at a sailing school or club, like ASA 101 or US Sailing "
                 "Basic Keelboat in the US or an RYA course in the UK, usually two to five days on the water. Many "
                 "clubs also have small dinghies to learn in, which teach you to feel the wind quickly.",
     "learn_time": "You can learn the basics, steering, trimming the sails, tacking and gybing, in a weekend course, "
                   "and most people can skipper a small boat in light wind after a week or two of lessons. Reading "
                   "the weather, docking and sailing in strong wind take a few seasons.",
     "cost": "Sailing doesn't have to be expensive: a beginner course costs about $300 to $1,000, and a club or "
             "sailing co-op gives you boats to use for a few hundred dollars a year. Crewing for boat owners, who "
             "often need crew for club races, is free. Owning a boat is the big expense.",
     "wear": "Wear quick-drying layers, a waterproof jacket, non-marking deck shoes or grippy sneakers, sunglasses "
             "with a strap, a hat and sunscreen, and always a life jacket. Sailing gloves help with the ropes, and "
             "it's colder on the water than on shore, so bring an extra layer.",
     "safety": "Always wear a life jacket, check the forecast and avoid strong or gusty wind while learning, tell "
               "someone your plans and learn the man-overboard drill. Watch out for the boom when the boat changes "
               "direction: it's the most common way beginners get hurt.",
     "events": "The America's Cup, first raced in 1851, is sailing's oldest and most famous trophy. The Vendée Globe, "
               "a solo nonstop race around the world, and The Ocean Race are the great offshore events, and sailing "
               "has been an Olympic sport since 1900.",
     },

    {"id": "scuba",
     "names": ["scuba diving", "scuba", "scuba diver", "scuba divers", "scuba certification", "scuba certified",
               "padi", "open water certification", "open water diver", "diving certification", "dive certification",
               "learn to dive", "learning to dive", "certified diver", "scuba lessons", "scuba course", "dive course"],
     "overview": "Scuba diving is swimming underwater with a tank of compressed air, a regulator to breathe from and "
                 "a buoyancy jacket. After a first certification you can dive to 18 meters (60 feet), and famous spots "
                 "include the Great Barrier Reef, the Red Sea and Raja Ampat in Indonesia.",
     "beginner": _SCUBA_START,
     "first_time": _SCUBA_START,
     "cost": "An Open Water certification usually costs $400 to $700 in the US or Europe, and often less in places "
             "like Thailand, Honduras or Egypt. After that, guided dives run about $50 to $150 each with gear rental; "
             "buy your own mask, fins and dive computer first.",
     "safety": "Scuba diving is safe when you follow your training: never hold your breath, ascend slowly with a "
               "three-minute safety stop at 5 meters (15 feet), always dive with a buddy and stay within your "
               "certified depth. Wait 18 to 24 hours before flying, and don't dive with a cold.",
     "age": "Kids can try scuba in a pool from age 8 with PADI's Bubblemaker and earn a Junior Open Water "
            "certification from 10, with depth limits until 15. There's no upper age limit: healthy adults dive "
            "well into their 70s, with a doctor's OK for heart or lung conditions.",
     "learn_time": "The Open Water course takes three or four days, or a few weekends at a local dive shop, and most "
                   "people feel at home underwater after 10 to 20 dives. Buoyancy control, the key skill, keeps "
                   "improving for years.",
     "equipment": "Rent the tank, weights, regulator and BCD (buoyancy jacket) at first, and buy your own "
                  "well-fitting mask, snorkel, fins and boots early, then a dive computer to track depth and time. "
                  "Wetsuit thickness depends on the water: about 3 mm in the tropics, 5 to 7 mm in cooler seas.",
     "skills": [
         ([r"certif\w*", r"(get|getting) (my |a )?(license|licence)", r"open water course"], _SCUBA_START),
     ],
     "places": "Top dive spots include the Great Barrier Reef, Raja Ampat and Komodo in Indonesia, the Red Sea in "
               "Egypt, Palau, the Maldives, Belize's Great Blue Hole and Cozumel in Mexico. For beginners, Koh Tao in "
               "Thailand, Roatán in Honduras and Bonaire have calm, clear water and good-value courses.",
     },

    {"id": "snorkeling",
     "names": ["snorkeling", "snorkelling", "snorkel", "snorkels", "snorkeler", "snorkelers", "snorkeling gear",
               "snorkel mask", "snorkel gear", "snorkeling trip"],
     "beginner": _SNORKEL_START,
     "first_time": _SNORKEL_START,
     "safety": "Snorkeling is safe for most people, kids included, in calm, sheltered water: wear a snorkel vest if "
               "you're not a strong swimmer, stay with a buddy, check for currents and boats and rest before you "
               "tire. Children can start around age 5 or 6 with well-fitting gear and an adult within arm's reach.",
     "age": "Kids can snorkel from about age 5 or 6 once they're comfortable in the water, with a child-sized mask, "
            "fins and a snorkel vest. Start in a pool or a calm, shallow beach and keep them within arm's reach; a "
            "classic mask and snorkel is safer for kids than a full-face mask.",
     "equipment": "You need a mask that seals on your face, a snorkel (a dry-top one keeps out splashes) and fins, "
                  "plus a snorkel vest if you're not a strong swimmer. Beach shops rent sets, but your own mask fits "
                  "best; cheap full-face masks can build up carbon dioxide, so many guides avoid them.",
     "places": "Great snorkeling spots include Hanauma Bay in Hawaii, the Great Barrier Reef, the Maldives, Belize's "
               "Hol Chan Marine Reserve, Akumal and Cozumel in Mexico, the Red Sea, Trunk Bay in the US Virgin "
               "Islands and the Gili Islands in Indonesia.",
     },

    {"id": "water_skiing",
     "names": ["water skiing", "water ski", "water skis", "waterskiing", "water skier", "water skiers"],
     "beginner": _WATERSKI_START,
     "first_time": _WATERSKI_START,
     "equipment": "You need water skis (wide combo skis for beginners), a ski rope with a handle, a well-fitted life "
                  "jacket, and a boat with a driver plus a spotter to watch you, which many states require. A wetsuit "
                  "helps in cool water.",
     "safety": "Always wear a life jacket, have a spotter in the boat besides the driver, agree on hand signals "
               "(thumbs up for faster, down for slower, a pat on the head to stop), and ski away from swimmers, "
               "docks and shallow water. Let go of the rope as soon as you fall.",
     "learn_time": "Most people get up on two skis within a few tries in their first session, especially with a "
                   "patient driver and a good start position. Skiing on one ski, called slalom, usually takes a "
                   "season or two of practice.",
     },

    {"id": "curling",
     "names": ["curling", "curling stone", "curling stones", "curling rink", "curling team", "curling club",
               "curling clubs", "curling broom", "learn to curl"],
     "not": ["curling iron", "curling irons", "curling wand", "curling my hair", "curling hair", "hair curling",
             "curl my hair", "bicep curl", "bicep curls", "curling weights", "curling lashes", "eyelash curling",
             "curling up", "toe curling", "hair"],
     "overview": "In curling, two teams of four take turns sliding 20 kg (44 lb) granite stones down a sheet of ice "
                 "toward a target called the house. Sweepers brush the ice in front of the stone to make it travel "
                 "farther and straighter, and the team closest to the center scores.",
     "rules": "Each team throws eight stones per end, two per player, sliding them toward the house while two "
              "sweepers brush the ice to guide them. When all 16 are thrown, the team with the stone closest to the "
              "center scores a point for each stone nearer than the other team's best, and a game is usually 8 or "
              "10 ends.",
     "scoring": "After all 16 stones of an end are thrown, only one team scores: the one with the stone closest to "
                "the center of the house, which gets a point for every stone closer than the opponent's nearest. "
                "Games run 8 or 10 ends, and the highest total wins.",
     "origin": "Curling began in Scotland in the early 1500s, played with river stones on frozen ponds, and the "
               "oldest known curling stone is dated 1511. Scots took it to Canada, now the sport's powerhouse, and "
               "it became an official Winter Olympic sport in 1998.",
     "popular": "Curling is most popular in Canada, which has about a thousand clubs and most of the world's "
                "curlers, and it's big in Scotland, Sweden, Switzerland, Norway and the northern US. Its TV ratings "
                "soar during every Winter Olympics.",
     "learn_time": "Curling is easy to try and hard to master: at a learn-to-curl session you'll be throwing stones "
                   "and sweeping within an hour. Consistent weight and aim take a season or two, and the strategy, "
                   "often called chess on ice, is a lifelong study.",
     "beginner": "Find a local club's learn-to-curl night, which usually costs $20 to $40 and includes all the gear, "
                 "then join a beginner league. Wear warm, stretchy clothes and clean sneakers; the club lends you a "
                 "slider for one shoe, a broom and a stabilizer.",
     "equipment": "You need a broom, curling shoes or a slip-on slider for one sneaker and a gripper for the other, "
                  "and warm, stretchy clothes. Clubs supply the stones and lend brooms and sliders to beginners, and "
                  "your own curling shoes cost about $100 to $250.",
     },

    {"id": "snowshoeing",
     "names": ["snowshoeing", "snowshoe", "snowshoes", "snow shoeing", "snow shoes", "snowshoe trail", "snowshoe trails"],
     "overview": "Snowshoeing is walking over deep snow on wide shoes that spread your weight so you don't sink. It's "
                 "one of the easiest winter sports, since if you can walk you can snowshoe, and it's a great workout "
                 "on winter trails.",
     "learn_time": "Snowshoeing is easy: if you can walk, you can snowshoe, and most people are comfortable within "
                   "minutes. Use a slightly wider stance so the shoes don't clip, lean into hills and dig in the toe "
                   "crampons for grip, and take poles for balance.",
     "beginner": _SNOWSHOE_START,
     "first_time": _SNOWSHOE_START,
     "benefits": "Snowshoeing is a great low-impact workout: walking in snow burns about 400 to 600 calories an hour, "
                 "more than hiking at the same pace, and builds leg strength and endurance. It's cheap, easy to "
                 "learn and gets you outside in winter.",
     "equipment": "You need snowshoes sized for your weight plus pack (about 25 inches long for most adults on packed "
                  "trails, bigger for deep powder), waterproof winter boots and adjustable poles with snow baskets. "
                  "Gaiters keep snow out of your boots, and you can rent all of it at first.",
     "wear": "Dress in layers you can shed as you warm up: a moisture-wicking base layer, a fleece and a waterproof "
             "shell, plus warm waterproof boots, wool socks, gaiters, gloves and a hat. You heat up fast, so start "
             "a little cool.",
     },
]
