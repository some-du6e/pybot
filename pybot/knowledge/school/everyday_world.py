"""Everyday asks the sets file under culture, history, geography, arts and music: a Hindu
wedding, greeting people in France, hosting a guest from abroad, Lunar New Year, learning about
other cultures, why history matters, castles, learning the countries or state capitals, reading
maps, famous painters, better-sounding speakers and the afternoon slump (task #267).
Answer first, two to four sentences."""

_KIDS = ["kid", "kids", "child", "children", "my son", "my daughter", "toddler", "toddlers", "students",
         "grandkids", "preschool*"]

ENTRIES = [
    # ---- culture ----
    {"id": "school.culture.hindu_wedding",
     "any": ["hindu wedding", "indian wedding", "hindu weddings", "indian weddings", "hindu marriage ceremony",
             "indian wedding ceremony"],
     "also": [["expect", "wear", "attend", "attending", "going to", "invited", "etiquette", "gift", "what happens",
               "know", "first time"]],
     "answers": ["Expect a colorful, joyful event that can last hours or span several days: a mehndi (henna) night, "
                 "the baraat, when the groom arrives with music and dancing, and the ceremony around a sacred fire, "
                 "where the couple takes seven steps or circles together. Wear bright colors but skip white, black "
                 "and the bride's red, cover your shoulders for the ceremony, and be ready to take off your shoes. "
                 "Cash in a card, often an amount ending in 1, like $101, is a traditional gift."],
     "ask": ""},
    {"id": "school.culture.greet_france",
     "any": ["greet", "greeting", "greetings", "say hello", "kiss on the cheek", "la bise", "cheek kiss",
             "kiss on both cheeks"],
     "also": [["france", "french", "paris"]],
     "not": ["in french", "learn french", "word for"],
     "answers": ["Say \"Bonjour, madame\" or \"Bonjour, monsieur\" when you walk into a shop, café or office, and "
                 "\"Bonsoir\" in the evening; skipping it comes across as rude. Shake hands with people you've just "
                 "met in a work setting, while friends and family greet with la bise, light air kisses on each cheek, "
                 "two in Paris and up to four in some regions. Use \"vous\" until someone invites you to say "
                 "\"tu.\""],
     "ask": ""},
    {"id": "school.culture.host_guest_abroad",
     "any": ["friend from another country", "guest from another country", "visitor from another country",
             "friend from abroad", "exchange student", "hosting a friend from", "hosting someone from",
             "host a friend from", "international guest", "visiting from overseas", "foreign visitor",
             "foreign guest", "foreign friend", "friend from overseas", "guests from abroad", "visiting from abroad"],
     "also": [["welcome", "feel at home", "host", "hosting", "comfortable", "make them", "staying with"]],
     "answers": ["Ask before they arrive what foods they eat or avoid, and stock a few snacks from their home along "
                 "with local favorites. Give them a quick tour, the Wi-Fi password and a key, and help with practical "
                 "things like a transit card or a local SIM. Mix sightseeing with downtime, since travel and a new "
                 "language are tiring, and ask about their customs and holidays; interest in their home is the "
                 "warmest welcome."],
     "ask": ""},
    {"id": "school.culture.lunar_new_year",
     "any": ["lunar new year", "chinese new year", "spring festival", "tet", "seollal"],
     "also": [["celebrate", "celebrated", "celebrating", "celebration*", "traditions", "customs", "how do", "what do",
               "what is", "do people", "when is"]],
     "not": ["recipe", "recipes", "cook", "cooking", "dumplings recipe", "offensive", "war", "history of"],
     "answers": ["Lunar New Year falls between late January and mid-February and is the biggest holiday in China, "
                 "Vietnam (Tet) and Korea (Seollal), and for many communities worldwide. Families clean the house to "
                 "sweep out bad luck, gather for a big reunion dinner with dishes like dumplings and whole fish, and "
                 "give children red envelopes of money. Red decorations, firecrackers and lion dances bring good luck, "
                 "and the celebrations end with the Lantern Festival on the 15th day."],
     "ask": ""},
    {"id": "school.culture.teach_kids",
     "any": ["other cultures", "different cultures", "world cultures", "cultural diversity", "about diversity"],
     "also": [["teach", "teaching", "learn about", "show"], _KIDS],
     "answers": ["Make it hands-on and fun: cook a dish from another country together, read picture books and folk "
                 "tales from around the world, and listen to music or try a dance from another culture. Visit "
                 "cultural festivals, museums and restaurants nearby, find each country on a globe or map as it comes "
                 "up, and welcome questions. Friends and neighbors sharing their own holidays and foods teach the "
                 "most."]},
    {"id": "school.culture.learn_cultures",
     "any": ["learn about different cultures", "learning about different cultures", "learn about other cultures",
             "learning about other cultures", "learn more about other cultures", "learn about cultures",
             "explore different cultures", "learn about world cultures", "learning about cultures",
             "learn more about different cultures"],
     "also": [["start", "where", "how", "best way", "ways", "ideas", "tips", "begin"]],
     "not": ["teach"] + _KIDS,
     "answers": ["Start with what's easy to try: cook or eat food from another country, watch its films and "
                 "documentaries, and read novels by its writers. Visit local cultural festivals, museums and places "
                 "of worship that welcome visitors, and learn a few words of a language. Talking with people from "
                 "other backgrounds about their traditions, and traveling when you can, teaches the most."]},
    # ---- history ----
    {"id": "school.history.why_learn",
     "any": ["important to learn history", "important to study history", "why learn history", "why study history",
             "why is history important", "point of learning history", "point of history", "importance of history",
             "history matter", "history matters", "should we learn history", "learning history important",
             "why do we learn history", "why do we study history", "why should i learn history",
             "why should we study history"],
     "answers": ["History explains how the world got the way it is, from countries and borders to the rights we take "
                 "for granted, so it helps us understand the news and each other. It shows what has worked and what "
                 "has gone badly wrong before, which helps societies avoid old mistakes. And it builds skills that "
                 "matter everywhere: weighing evidence, spotting bias and seeing a story from more than one side."],
     "ask": ""},
    {"id": "school.history.castles",
     "any": ["castles", "castle"],
     "also": [["why", "built", "build", "purpose", "used for", "what were", "how were", "who lived"]],
     "not": ["bounce", "bouncy", "sand castle", "sandcastle", "sand castles", "disney", "visit", "hotel", "stay",
             "chess", "lego", "cake"],
     "answers": ["Castles were built in medieval Europe, mostly between about 1000 and 1500, as fortified homes for "
                 "kings and lords: thick stone walls, towers, moats and gatehouses protected them, their families and "
                 "soldiers from attack. They were also bases for ruling the land around them, collecting taxes and "
                 "holding court, and a show of the lord's power. Once cannons could knock walls down, castles gave way "
                 "to forts and palaces."],
     "ask": ""},
    # ---- geography ----
    {"id": "school.geo.learn_countries",
     "any": ["learn all the countries", "learn the countries", "memorize the countries", "memorize all the countries",
             "learn countries of the world", "learn the world map", "memorize the world map", "learn world geography",
             "countries of the world", "countries on a map", "countries on the map", "learn the world capitals",
             "memorize world capitals", "learn world capitals", "learn all the capitals", "memorize the flags",
             "learn the flags"],
     "also": [["learn", "memorize", "best way", "how", "tips", "remember"]],
     "answers": ["Go one continent at a time with a quiz game like Seterra or Sporcle, which makes it stick through "
                 "quick, repeated practice, and learn shapes and neighbors on a blank map rather than from a list. Use "
                 "silly memory hooks (Italy looks like a boot) and review a few minutes a day with flashcards in an "
                 "app like Anki. Most people can learn all 195 countries in a few weeks of 10-minute sessions."],
     "ask": ""},
    {"id": "school.geo.state_capitals",
     "any": ["state capitals", "memorize the states", "learn the states", "learn the 50 states", "memorize the 50 states",
             "50 states and capitals", "states and capitals", "learn the us states"],
     "also": [["learn", "memorize", "best way", "how", "tips", "remember"]],
     "answers": ["Learn them a region at a time, five or so at once, and practice on a blank map with a quiz game like "
                 "Seterra or Sporcle rather than reading a list. Memory hooks help (Juneau, Alaska: \"Do you know?\"; "
                 "Boise, Idaho: \"Boys, I da ho\"), and a capitals song on YouTube sticks fast. Review a few minutes "
                 "a day with flashcards, mixing in the ones you miss most."],
     "ask": ""},
    {"id": "school.geo.read_maps",
     "any": ["reading maps", "read a map", "read maps", "reading a map", "map reading", "use a map", "understand maps",
             "read a topographic map", "topographic map", "contour lines", "map skills", "read the map",
             "understand a map"],
     "not": ["google maps", "apple maps", "app", "gps"],
     "answers": ["Sure. Start with the legend, or key, which explains the symbols and colors, and the compass rose: "
                 "north is usually at the top. The scale bar shows how map distance converts to real distance, like 1 "
                 "cm for 1 km, and many maps use a grid of letters and numbers to find places. On hiking maps, contour "
                 "lines join points of the same height, and the closer together they are, the steeper the ground. "
                 "What kind of map are you working with?"]},
    {"id": "school.geo.teach_kids",
     "any": ["teach kids geography", "teach my kids geography", "teach geography", "teaching geography",
             "geography for kids", "learn geography", "kids about geography", "kids learn geography",
             "geography fun", "fun way to learn geography", "child about geography", "children about geography",
             "teach my kids about maps", "teach kids about maps"],
     "answers": ["Make it a game: hang a world map or get a globe and find the places from books, the news, food and "
                 "family trips, and play map puzzles or apps like Stack the Countries. Draw a map of your street or "
                 "home together, then your town, so kids see how maps work. Cook a dish or learn a word from a country "
                 "you look up, and collect postcards or flags to grow their curiosity."]},
    # ---- arts and music ----
    {"id": "school.arts.famous_painters",
     "any": ["famous painters", "famous artists", "great painters", "great artists", "famous paintings",
             "painters i should know", "artists i should know", "most famous painters", "best painters",
             "important painters", "well known painters", "well-known painters", "greatest painters",
             "greatest artists", "painters to know", "artists to know"],
     "not": ["living", "music", "musicians", "singers", "rappers", "tattoo", "makeup"],
     "answers": ["A good starting list: Leonardo da Vinci (the Mona Lisa), Michelangelo (the Sistine Chapel ceiling), "
                 "Rembrandt and Vermeer from the Dutch Golden Age, Claude Monet and the Impressionists, Vincent van "
                 "Gogh (The Starry Night), Pablo Picasso, Frida Kahlo, Georgia O'Keeffe and Andy Warhol. A big art "
                 "museum, or its free online collection, is the best way to find which styles you like."],
     "ask": ""},
    {"id": "school.sound.speakers_better",
     "any": ["speakers sound better", "speaker sound better", "improve my speakers", "better sound from my speakers",
             "speaker placement", "make my speakers", "improve speaker sound", "improve the sound of my speakers",
             "speakers sound good", "place my speakers", "position my speakers", "set up my speakers"],
     "not": ["bluetooth", "pair", "connect", "not working", "no sound", "car"],
     "answers": ["Placement makes the biggest difference: set the speakers at ear height, a foot or two from the wall "
                 "and angled toward where you sit, so they form a triangle with your seat. Put them on stands or foam "
                 "pads instead of a hollow desk or shelf to stop rattling, adjust the bass and treble in your phone or "
                 "amp settings, and use a wired connection or the highest streaming quality. Rugs and curtains also "
                 "tame echoes that muddy the sound."],
     "ask": ""},
    # ---- energy (the body's) ----
    {"id": "school.health.afternoon_slump",
     "any": ["tired in the afternoon", "afternoon slump", "afternoon crash", "sleepy after lunch", "tired after lunch",
             "energy in the afternoon", "afternoon energy", "crash in the afternoon", "sleepy in the afternoon",
             "tired every afternoon", "afternoon dip", "post-lunch dip", "after lunch slump"],
     "not": ["baby", "toddler", "dog", "cat"],
     "answers": ["The afternoon dip is partly your body clock, which naturally lulls in the early afternoon, and partly "
                 "lunch, since a big, carb-heavy meal makes it worse. Eat a lighter lunch with protein and vegetables, "
                 "take a 10-minute walk outside after eating, drink water, and keep caffeine before about 2 pm so it "
                 "doesn't spoil your sleep. A 10 to 20 minute nap helps if you can take one, and steady sleep at "
                 "night is the real fix."]},
]
