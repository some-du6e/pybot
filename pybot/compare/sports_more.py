"""Sports and gear people compare or mix up: skating, boards, climbing, combat styles, endurance
races, cue sports, leagues and formats, Olympic Games, and common gear choices. More sport pairs
are in leisure.py. Format in pybot/modules/compare.py."""

PAIRS = [
    # ---- Kinds of sport ----
    {"id": "sport.team_individual",
     "sides": [["team sports", "team sport", "team"], ["individual sports", "individual sport", "individual", "solo sports",
                                                       "solo sport", "solo"]],
     "also": [["sport", "sports", "athlete", "athletes", "play", "playing"]],
     # choosing for a child is general.py's sports.team_vs_individual
     "not": ["son", "daughter", "kid", "kids", "child", "children", "toddler", "teen", "teenager", "boy", "girl"],
     "answer": "In team sports, like soccer, basketball and volleyball, players work together against another team, so "
               "they teach cooperation, communication and handling wins and losses together. In individual sports, "
               "like tennis, swimming, running or gymnastics, you compete alone, which builds self-reliance and "
               "focus. Both are great exercise, and many people enjoy one of each."},
    # ---- Skating ----
    {"id": "skating.figure_ice",
     "sides": [["figure skating", "figure skater"], ["ice skating", "recreational skating", "public skating"]],
     "answer": "Ice skating is the general activity of gliding on ice, for fun at a rink or as a sport. Figure "
               "skating is the competitive form, with jumps, spins and footwork set to music and judged on "
               "difficulty and artistry, while speed skating and hockey are the other ice-skating sports. Figure "
               "skates have toe picks at the front."},
    {"id": "skating.disciplines",
     "sides": [["figure skating", "singles skating", "pairs skating", "pair skating"], ["ice dance", "ice dancing"],
               ["speed skating", "short track", "short track speed skating"]],
     "answer": "Figure skating singles and pairs feature big jumps and spins, plus lifts and throws in pairs, judged "
               "on difficulty and artistry. Ice dance is for couples and focuses on rhythm, footwork and close "
               "partnering, with no big jumps. Speed skating is a race on long blades, against the clock on a 400 m "
               "oval or in packs on a short track."},
    {"id": "skating.jumps",
     "sides": [["axel", "axel jump"], ["lutz", "lutz jump"], ["flip", "flip jump"], ["loop", "loop jump"],
               ["salchow", "salchow jump"], ["toe loop", "toe loop jump", "toeloop"]],
     "also": [["skating", "skater", "skaters", "skate", "skates", "jump", "jumps", "axel", "lutz", "salchow", "ice",
               "olympics"]],
     "answer": "They differ in the take-off. Three use a tap of the other skate's toe pick: the toe loop off a back "
               "outside edge (the easiest), the flip off a back inside edge, and the lutz off a back outside edge "
               "against the curve. The salchow (back inside edge) and loop (back outside edge) take off from the blade "
               "alone, and the axel is the only one taken off forward, adding a half turn."},
    {"id": "skating.rotations",
     "sides": [["single", "single jump"], ["double", "double jump"], ["triple", "triple jump"], ["quad", "quad jump",
                                                                                                 "quadruple"]],
     "also": [["axel", "axels", "lutz", "salchow", "toe loop", "skating", "skater", "skaters", "skate"]],
     "answer": "It's the number of turns in the air: one for a single, two for a double, three for a triple and four "
               "for a quad. The axel adds half a turn to each, since it's taken off forward, so a triple axel is "
               "three and a half rotations. Top men land quads, and most elite women do triples."},
    {"id": "skating.singles_pairs",
     "sides": [["singles", "singles skating", "single skating"], ["pairs", "pairs skating", "pair skating"]],
     "also": [["skating", "skater", "skaters", "skate", "figure"]],
     "answer": "Singles skaters perform alone, with the hardest jumps and spins. Pairs skaters are a man and a woman "
               "doing side-by-side jumps and spins plus moves only pairs do: overhead lifts, twist lifts, throw jumps, "
               "where he launches her into the air, and the death spiral."},
    {"id": "skating.short_free",
     "sides": [["short program", "short"], ["free skate", "free skating", "long program", "free program", "free"]],
     "also": [["skating", "skater", "skaters", "skate", "program", "programs"]],
     "answer": "The short program, about 2 minutes 40 seconds, has a fixed list of required elements, like set jumps, "
               "a combination, spins and footwork. The free skate, about 4 minutes, gives skaters more freedom to "
               "choose their jumps and spins and is worth about twice as much, and the two scores are added."},
    {"id": "skating.figure_gymnastics",
     "sides": [["figure skating", "figure skater", "figure skaters"], ["gymnastics", "gymnast", "gymnasts"]],
     "answer": "Both are judged on the difficulty and execution of jumps, spins or flips plus artistry, but skaters "
               "perform for three to four minutes on ice to music, while gymnasts do short routines on apparatus like "
               "the beam, bars and floor. Gymnasts tend to start and peak younger, and each takes years of daily "
               "training."},
    {"id": "skating.figure_hockey",
     "sides": [["figure skating", "figure skater", "figure skaters"], ["hockey", "ice hockey", "hockey player",
                                                                      "hockey players"]],
     "answer": "Figure skating is a solo or pairs sport judged on jumps, spins, footwork and artistry, on skates with "
               "long blades and toe picks. Hockey is a team game of six a side scoring goals with sticks and a puck, "
               "on shorter, curved blades built for speed and quick stops, with lots of contact."},
    {"id": "skating.long_short_track",
     "sides": [["long track", "long track speed skating", "long track skating"], ["short track",
                                                                                 "short track speed skating"]],
     "answer": "Long-track speed skaters race in pairs against the clock on a 400 m oval, so it's about pure speed and "
               "rhythm. Short track packs four to six skaters onto a 111 m track inside a hockey rink, racing each "
               "other head to head with tight turns, passing and frequent crashes."},
    {"id": "skating.figure_hockey_skates",
     "sides": [["figure skates", "figure skate"], ["hockey skates", "hockey skate"]],
     "answer": "Figure skates have a long blade with toe picks at the front for jumps and spins, and a tall, stiff "
               "boot. Hockey skates have a shorter, more curved blade with no toe pick, built for quick turns, stops "
               "and speed, in a protective boot. The longer figure blade feels steadier at first, but beginners can "
               "trip on the toe pick."},
    {"id": "skating.ice_roller",
     "sides": [["ice skating", "ice skate", "ice skates"], ["roller skating", "roller skate", "roller skates",
                                                            "rollerblading", "rollerblades", "inline skating"]],
     "answer": "Ice skating glides on thin metal blades, so it's faster and slipperier and you stop with an edge, while "
               "roller skating rolls on wheels over pavement or a rink floor and stops with a toe stop or heel brake. "
               "The balance is similar, so each helps with the other, and roller skating works outdoors year-round."},
    {"id": "skating.quad_inline",
     "sides": [["roller skates", "quad skates", "quads", "roller skating"],
               ["inline skates", "rollerblades", "rollerblading", "inline skating"]],
     "answer": "Roller skates, or quads, have four wheels in two pairs and a toe stop, which makes them stable for "
               "beginners, rink skating and dance. Inline skates, often called Rollerblades after the brand, have "
               "three or four wheels in a line and usually a heel brake, so they're faster and better for distance "
               "and fitness."},
    # ---- Boards ----
    {"id": "boards.skateboard_longboard",
     "sides": [["skateboard", "skateboarding"], ["longboard", "longboarding"]],
     "answer": "A longboard is longer, about 33 to 59 inches, with big soft wheels, so it's stable and smooth for "
               "cruising, carving and hills. A standard skateboard is about 28 to 32 inches with a kicktail at both "
               "ends and small, hard wheels, made for tricks and skateparks. If you just want to ride around, a "
               "longboard or cruiser is easier to start on."},
    {"id": "boards.surf_bodyboard",
     "sides": [["surfing", "surfboard", "surf"], ["bodyboarding", "bodyboard", "boogie board", "boogie boarding"]],
     "answer": "Surfers stand up on a longer, hard board and ride along the face of the wave, which takes more balance "
               "and practice. Bodyboarders lie on a short foam board, often with swim fins, so catching waves is "
               "easier on day one. Many beginners start with a bodyboard or a soft-top surfboard."},
    # ---- Climbing ----
    {"id": "climbing.bouldering_rope",
     "sides": [["bouldering", "boulder"], ["rock climbing", "top rope", "top roping", "lead climbing", "rope climbing",
                                           "sport climbing"]],
     "answer": "Bouldering means climbing short walls, usually under about 15 feet (4.5 m), with no ropes, over thick "
               "crash pads, so you only need shoes and chalk. Rope climbing goes much higher: on top rope the rope "
               "runs through an anchor above you while a partner belays, and in lead climbing you clip it into bolts "
               "as you go. Bouldering is the easiest to try first."},
    # ---- Combat sports ----
    {"id": "martial.judo_bjj",
     "sides": [["judo"], ["brazilian jiu jitsu", "jiu jitsu", "bjj", "jujitsu", "jiujitsu"]],
     "answer": "Judo, from Japan, focuses on throws and takedowns from standing, and one clean throw can win the match; "
               "it's an Olympic sport. Brazilian jiu-jitsu grew out of judo and focuses on the ground, using "
               "positions, chokes and joint locks to make an opponent submit, which makes it popular for "
               "self-defense and MMA."},
    {"id": "martial.muay_thai_kickboxing",
     "sides": [["muay thai", "thai boxing"], ["kickboxing", "kick boxing"]],
     "answer": "Muay Thai, from Thailand, is the art of eight limbs: fighters use punches, kicks, elbows and knees, and "
               "grab each other in the clinch. Kickboxing usually allows only punches and kicks, with little clinching, "
               "so it's a bit simpler to learn. Both are great for fitness and self-defense."},
    {"id": "martial.mma_ufc",
     "sides": [["mma", "mixed martial arts"], ["ufc", "ultimate fighting championship"]],
     "answer": "MMA, mixed martial arts, is the sport itself, combining striking, wrestling and submissions. The UFC is "
               "the biggest company that runs MMA events, the way the NBA runs pro basketball; others include the PFL "
               "and ONE Championship."},
    {"id": "wrestling.freestyle_greco",
     "sides": [["freestyle wrestling", "freestyle"], ["greco roman", "greco roman wrestling"],
               ["folkstyle", "folkstyle wrestling", "collegiate wrestling"]],
     "also": [["wrestling", "wrestle", "wrestler", "wrestlers", "style", "styles"]],
     "answer": "In Greco-Roman wrestling you can't attack below the waist or use your legs to trip, so it's all "
               "upper-body throws and clinches. Freestyle allows leg attacks like single- and double-leg takedowns. "
               "Both are Olympic; US schools and colleges wrestle folkstyle, which is close to freestyle with more "
               "credit for control on the mat."},
    {"id": "wrestling.pro_amateur",
     "sides": [["wwe", "pro wrestling", "professional wrestling", "aew"], ["amateur wrestling", "olympic wrestling",
                                                                         "real wrestling", "high school wrestling",
                                                                         "college wrestling"]],
     "answer": "Pro wrestling like WWE is entertainment: matches are scripted, with planned winners and storylines, "
               "though the athleticism and the falls are real. Amateur wrestling, in schools and the Olympics, is a "
               "real contest where wrestlers score points for takedowns and pins, with no ropes or theatrics."},
    # ---- Gymnastics and athletics ----
    {"id": "gymnastics.artistic_rhythmic",
     "sides": [["artistic gymnastics", "artistic"], ["rhythmic gymnastics", "rhythmic"]],
     "also": [["gymnastics", "gymnast", "gymnasts"]],
     "answer": "Artistic gymnastics uses apparatus: women compete on vault, uneven bars, balance beam and floor, and "
               "men on six events including rings and pommel horse, with lots of flips and strength. Rhythmic "
               "gymnastics, a women's event at the Olympics, combines dance and flexibility with a ribbon, hoop, "
               "ball or clubs, set to music."},
    {"id": "athletics.decathlon_heptathlon",
     "sides": [["decathlon"], ["heptathlon"]],
     "answer": "The decathlon is ten track and field events over two days, the men's Olympic event: 100 m, long jump, "
               "shot put, high jump, 400 m, 110 m hurdles, discus, pole vault, javelin and 1,500 m. The heptathlon is "
               "seven events over two days, the women's Olympic event: 100 m hurdles, high jump, shot put, 200 m, "
               "long jump, javelin and 800 m."},
    {"id": "endurance.triathlon_ironman",
     "sides": [["triathlon", "sprint triathlon", "olympic triathlon"], ["ironman", "ironman triathlon"]],
     "answer": "A triathlon is any swim, bike and run race, from a sprint (750 m swim, 20 km ride, 5 km run) to the "
               "Olympic distance (1.5 km, 40 km, 10 km). An Ironman is the longest standard triathlon, a 2.4-mile "
               "(3.8 km) swim, 112-mile (180 km) ride and a full marathon, and Ironman is also the brand that runs "
               "those races."},
    {"id": "endurance.marathon_ultra",
     "sides": [["marathon"], ["ultramarathon", "ultra marathon", "ultra", "ultras", "ultramarathons"]],
     "answer": "A marathon is exactly 26.2 miles (42.195 km). An ultramarathon is any race longer than that, most often "
               "50 km, 50 miles, 100 km or 100 miles, usually on trails, so runners walk the climbs and eat as they "
               "go. Most people run a marathon or two before trying an ultra."},
    # ---- Cue sports ----
    {"id": "cue.pool_snooker_billiards",
     "sides": [["pool", "pool table", "eight ball", "8 ball"], ["snooker"], ["billiards", "carom"]],
     "answer": "Billiards is the family name for cue sports. Pool is played on a six-pocket table with 15 numbered "
               "balls and the cue ball, in games like 8-ball and 9-ball. Snooker uses a bigger table, smaller balls, "
               "15 reds and six colors, and you score by potting a red, then a color. Carom billiards has no pockets "
               "at all."},
    # ---- Ball games people mix up ----
    {"id": "sport.baseball_cricket",
     "sides": [["baseball"], ["cricket"]],
     "answer": "Both are bat-and-ball games, but baseball is played on a diamond with four bases: batters must run "
               "after a fair hit, swing a round bat and get three strikes, over nine innings. Cricket is played on an "
               "oval around a central pitch with two wickets, batters use a flat bat and choose when to run, and "
               "matches run from a three-hour T20 to a five-day Test."},
    {"id": "sport.basketball_netball",
     "sides": [["basketball"], ["netball"]],
     "answer": "In netball you can't dribble or run with the ball: you must pass within three seconds, each of the "
               "seven players is limited to certain zones, and the hoop has no backboard. Basketball has five "
               "players a side who dribble anywhere on the court. Netball is mostly played by women in the UK, "
               "Australia and New Zealand."},
    {"id": "sport.hockey_lacrosse",
     "sides": [["hockey", "ice hockey"], ["lacrosse"]],
     "answer": "Ice hockey is played on skates with a flat stick and a puck, while lacrosse is played on a field with a "
               "stick that has a net pocket for catching, carrying and throwing a rubber ball. Both have goalies and "
               "lots of contact, and box lacrosse, played indoors, is the closest to hockey."},
    {"id": "sport.futsal_soccer",
     "sides": [["futsal", "indoor soccer"], ["soccer", "outdoor soccer", "football"]],
     "answer": "Futsal is five-a-side indoor soccer on a hard court with a smaller, heavier ball that bounces less, two "
               "20-minute halves on a stopping clock and unlimited substitutions. Soccer is 11 a side on grass over "
               "two 45-minute halves. The tight space builds close control, so many academies use futsal to train "
               "young players."},
    {"id": "sport.aussie_rules_rugby",
     "sides": [["australian rules", "australian rules football", "aussie rules", "afl"], ["rugby", "rugby union",
                                                                                         "rugby league"]],
     "answer": "Australian rules football is played on a huge oval with 18 players a side: you score by kicking "
               "between the posts, pass by kicking or punching the ball, and there's no offside. In rugby, 15 "
               "(union) or 13 (league) players carry the ball forward and may pass only backward, scoring tries by "
               "grounding it over the line."},
    {"id": "sport.gaelic_soccer",
     "sides": [["gaelic football", "gaelic"], ["soccer", "football"]],
     "also": [["gaelic", "ireland", "irish", "gaa"]],
     "answer": "Gaelic football, Ireland's most popular sport, is 15 a side with a round ball you can catch, carry for "
               "four steps, bounce or kick to yourself, and punch or kick to teammates. A goal under the crossbar is "
               "worth 3 points and a kick over it 1. In soccer only the goalkeeper may use their hands."},
    {"id": "sport.ultimate_disc_golf",
     "sides": [["ultimate", "ultimate frisbee"], ["disc golf", "frisbee golf", "frolf"]],
     "answer": "Ultimate is a fast team sport: seven players a side pass a flying disc down a field and score by "
               "catching it in the end zone, with no running while holding it. Disc golf is played like golf: you "
               "throw a disc into raised metal baskets around a course in as few throws as possible."},
    {"id": "sport.squash_racquetball",
     "sides": [["squash"], ["racquetball", "racketball"]],
     "answer": "Squash uses a small, low-bounce ball and a longer, lighter racket, and every shot must hit the front "
               "wall above a low strip, so rallies are long and tactical. Racquetball uses a bigger, bouncier ball "
               "and a short racket, and any wall, even the ceiling, is in play, so it's faster and easier to pick "
               "up. Squash is bigger worldwide, racquetball in the US."},
    {"id": "rugby.sevens_fifteens",
     "sides": [["rugby sevens", "sevens"], ["fifteens", "rugby union", "15s", "fifteen a side"]],
     "also": [["rugby", "sevens", "union"]],
     "answer": "Rugby sevens has seven players a side on a full-size field with 7-minute halves, so it's fast, open "
               "and high-scoring, and it's the version played at the Olympics. Fifteens, standard rugby union, has "
               "15 players and 40-minute halves, with more scrums, rucks and kicking."},
    # ---- Leagues, formats and Games ----
    {"id": "basketball.nba_college",
     "sides": [["nba", "pro basketball", "professional basketball"], ["college basketball", "ncaa basketball", "ncaa",
                                                                      "march madness"]],
     "answer": "NBA games are four 12-minute quarters with a 24-second shot clock and a deeper three-point line, over an "
               "82-game season. Men's college basketball plays two 20-minute halves with a 30-second shot clock, and "
               "its season ends in the 68-team March Madness tournament. The NBA has the best players; college games "
               "are known for school spirit and upsets."},
    {"id": "football.nfl_college",
     "sides": [["nfl", "pro football", "professional football"], ["college football", "ncaa football"]],
     "answer": "In college football a catch needs only one foot in bounds instead of two, the clock briefly stops after "
               "each first down, and overtime gives each team a possession from the 25-yard line. The NFL has the "
               "best players, a 17-game season and the Super Bowl; college football has more teams, huge rivalries "
               "and the College Football Playoff."},
    {"id": "golf.stroke_match_play",
     "sides": [["stroke play", "medal play"], ["match play"]],
     "answer": "In stroke play every shot counts and the lowest total over the round or tournament wins, which is how "
               "most pro events work. In match play you win or lose each hole against your opponent, and whoever "
               "wins more holes wins, so one bad hole costs only that hole. The Ryder Cup uses match play."},
    {"id": "golf.pga_lpga",
     "sides": [["pga", "pga tour"], ["lpga", "lpga tour"]],
     "answer": "The PGA Tour is the main men's professional golf tour, based in the US, and the LPGA Tour is the top "
               "women's tour. The PGA of America, a separate body for club pros, runs the PGA Championship and the "
               "Ryder Cup, and the DP World Tour is Europe's main men's tour."},
    {"id": "olympics.olympics_paralympics",
     "sides": [["olympics", "olympic games", "olympic"], ["paralympics", "paralympic games", "paralympic"]],
     "answer": "The Paralympics are the Games for athletes with physical, visual or intellectual impairments, held in "
               "the same host city a couple of weeks after the Olympics, with sports like wheelchair basketball, para "
               "swimming and goalball. Both have Summer and Winter editions every four years."},
    {"id": "olympics.paralympics_special",
     "sides": [["paralympics", "paralympic games", "paralympic"], ["special olympics"]],
     "answer": "The Paralympics are elite Games for athletes with physical, visual or intellectual impairments, held "
               "right after the Olympics. The Special Olympics is a year-round program, with its own World Games, for "
               "people with intellectual disabilities at every ability level, focused on taking part and inclusion."},
    {"id": "olympics.summer_winter",
     "sides": [["summer olympics", "summer games"], ["winter olympics", "winter games"]],
     "answer": "The Summer Olympics are the bigger Games, with over 10,000 athletes in more than 30 sports such as "
               "athletics, swimming and gymnastics. The Winter Olympics have about 3,000 athletes in snow and ice "
               "sports like skiing, figure skating and ice hockey. Each is held every four years, two years apart."},
    # ---- Winter sports ----
    {"id": "skiing.alpine_cross_country",
     "sides": [["alpine skiing", "downhill skiing", "alpine", "downhill"], ["cross country skiing", "cross country",
                                                                          "nordic skiing", "nordic"]],
     "also": [["ski", "skiing", "skis", "skier", "skiers"]],
     "answer": "Alpine, or downhill, skiing goes down slopes using lifts, with your heels locked into stiff boots, so "
               "it's about turning and speed. Cross-country skiing covers flat and rolling trails on long, thin skis "
               "with only the toe attached, so you push and glide with poles, a great full-body workout."},
    {"id": "sliding.bobsled_luge_skeleton",
     "sides": [["bobsled", "bobsleigh", "bobsledding"], ["luge"], ["skeleton"]],
     "answer": "In bobsled, teams of two or four push a steered sled and jump in. In luge, athletes lie on their back "
               "feet first and steer with their legs and shoulders, and in skeleton they slide head first on their "
               "stomach. All three race down the same icy track at well over 120 km/h (75 mph)."},
    # ---- Gear ----
    {"id": "gear.indoor_outdoor_basketball",
     "sides": [["indoor basketball", "indoor ball", "leather basketball", "indoor"],
               ["outdoor basketball", "outdoor ball", "rubber basketball", "outdoor"]],
     "also": [["basketball", "basketballs"]],
     "answer": "Indoor basketballs have a leather or soft composite cover that grips well on wood floors but wears out "
               "fast on pavement. Outdoor balls are rubber or tough composite, built for asphalt and concrete. An "
               "indoor/outdoor composite ball works for both; men use size 7, and women and kids 12 and up size 6."},
    {"id": "gear.wood_metal_bats",
     "sides": [["wood bat", "wooden bat", "wood", "wooden", "maple"],
               ["aluminum bat", "metal bat", "composite bat", "aluminum", "aluminium", "metal", "composite", "alloy"]],
     "also": [["bat", "bats"]],
     "answer": "Aluminum and composite bats are lighter with a bigger sweet spot, so the ball comes off faster, which is "
               "why youth, high school and college leagues use them. Wood bats, usually maple, ash or birch, are "
               "required in pro baseball; they're heavier, have a smaller sweet spot and can break, so they reward "
               "good technique."},
    {"id": "gear.cleats_turf_shoes",
     "sides": [["cleats", "football boots", "studs"], ["turf shoes", "turfs", "indoor shoes", "futsal shoes"]],
     "answer": "Cleats have studs that dig into grass for grip on natural fields. Turf shoes have a flat sole with many "
               "small rubber nubs for artificial turf and hard ground, and indoor shoes have flat gum soles for "
               "courts. Wearing the wrong type means slipping or sore joints."},
    {"id": "tennis.court_surfaces",
     "sides": [["grass court", "grass courts", "grass"], ["clay court", "clay courts", "clay"], ["hard court",
                                                                                                 "hard courts"]],
     "also": [["tennis", "court", "courts", "surface", "surfaces", "wimbledon", "french open", "us open"]],
     "answer": "Grass, as at Wimbledon, is the fastest surface, with low, skidding bounces that favor big serves. Clay, "
               "as at the French Open, is the slowest, with high bounces and sliding, so rallies are long. Hard "
               "courts, used at the US and Australian Opens, sit in between and are the most common."},
]
