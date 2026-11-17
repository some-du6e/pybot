"""Sports: positions, strokes, events, races and popular sports."""

LISTS = [
    {"id": "sports.swimming_strokes",
     "any": ["stroke*", "swimming style*", "swim style*", "styles of swimming", "types of swimming"],
     "also": [["swim*", "pool", "swimmer*"]],
     "answers": ["The four main swimming strokes are freestyle (front crawl, the fastest), backstroke, "
                 "breaststroke (the easiest for most beginners) and butterfly (the hardest). Sidestroke and "
                 "elementary backstroke are gentle extras often taught for safety and long distances."]},
    {"id": "sports.baseball_positions",
     "any": ["position*"],
     "also": [["baseball", "softball"]],
     "answers": ["Baseball has nine positions: pitcher, catcher, first base, second base, third base, "
                 "shortstop, left field, center field and right field. The pitcher and catcher are called the "
                 "battery, and the shortstop usually covers the most ground in the infield."]},
    {"id": "sports.basketball_positions",
     "any": ["position*"],
     "also": [["basketball"]],
     "answers": ["Basketball has five positions: point guard (runs the offense), shooting guard (scores from "
                 "outside), small forward (the versatile wing), power forward (strong near the basket) and "
                 "center (usually the tallest, protects the rim and rebounds)."]},
    {"id": "sports.soccer_positions",
     "any": ["position*"],
     "also": [["soccer", "football"]],
     "not": ["american football", "nfl", "quarterback*"],
     "answers": ["A soccer team has 11 players: a goalkeeper, defenders (center-backs and full-backs), "
                 "midfielders (defensive, central and attacking) and forwards (wingers and strikers). Common "
                 "formations are 4-4-2 and 4-3-3."]},
    {"id": "sports.football_positions",
     "any": ["position*"],
     "also": [["american football", "nfl", "football team", "quarterback*", "high school football"]],
     "answers": ["The main American football positions are quarterback, running back, wide receiver, tight "
                 "end and five offensive linemen on offense; defensive linemen, linebackers, cornerbacks and "
                 "safeties on defense; plus the kicker and punter on special teams."]},
    {"id": "sports.volleyball_positions",
     "any": ["position*"],
     "also": [["volleyball"]],
     "answers": ["Volleyball positions are the setter (runs the offense), outside hitter, opposite hitter, "
                 "middle blocker, libero (the defensive specialist in a different-colored shirt) and defensive "
                 "specialist. Six players are on the court at a time."]},
    {"id": "sports.hockey_positions",
     "any": ["position*"],
     "also": [["hockey"]],
     "answers": ["An ice hockey team has six players on the ice: a center, a left wing and a right wing "
                 "(the forwards), two defensemen and the goaltender. Lines of forwards and defense pairs "
                 "rotate every minute or so."]},
    {"id": "sports.cycling_races",
     "any": ["cycling race*", "bike race*", "bicycle race*", "race*", "event*", "competition*"],
     "also": [["cycling", "bike", "bikes", "bicycle*", "cyclist*", "tour de france"]],
     "answers": ["The most famous cycling races are the three Grand Tours, the Tour de France, Giro d'Italia "
                 "and Vuelta a Espana, and one-day classics like Paris-Roubaix and the Tour of Flanders. Other "
                 "types are time trials, criteriums (fast laps of a short course), track racing, mountain "
                 "biking, BMX and cyclocross."]},
    {"id": "sports.popular_sports",
     "any": ["sport", "sports"],
     "not": ["team sport*", "winter sport*", "water sport*", "extreme sport*", "olympic*", "injur*", "bar",
             "bars", "drink*", "car*", "shoe*", "nutrition", "equipment", "easy", "beginner*", "kids",
             "children", "adults", "brand*", "position*", "watch*", "movie*", "film*", "documentar*", "app", "apps",
             "gift*", "present*", "blog*", "podcast*", "career*", "job*", "scholarship*", "ticket*", "commentator*",
             "journalis*", "analytic*", "psycholog*", "betting", "asthma", "stream*", "cable", "coordination", "fantasy",
             "vacation*", "trip", "trips", "holiday*", "muscle*", "strength", "troph*", "superstition*", "mascot*",
             "rivalr*", "upset*", "quote*", "tailgat*", "hall of fame", "coach*", "memorabilia", "jersey*"],
     # (those asks are knowledge/sports/general.py's: a list of the world's top sports doesn't answer them)
     "answers": ["The most popular sports in the world are soccer (football), cricket, basketball, field "
                 "hockey, tennis, volleyball and table tennis, with American football and baseball huge in the "
                 "US. Soccer is number one by far, with billions of fans."]},
    {"id": "sports.easy_sports",
     "any": ["sport", "sports"],
     "also": [["easy", "easiest", "beginner*", "simple", "easy to learn", "to pick up"]],
     "not": ["team", "injur*", "nutrition", "kids", "children"],
     "answers": ["Sports that are easy to pick up are swimming, cycling, badminton, table tennis, pickleball, "
                 "bowling, golf at a driving range and volleyball. Pickleball is especially beginner-friendly: "
                 "a small court, light paddles and lots of social games."]},
    {"id": "sports.kids_sports",
     "any": ["sport", "sports", "activit*"],
     "also": [["kids", "kid", "children", "child", "son", "daughter", "toddler*"]],
     "not": ["injur*"],
     "answers": ["Great sports for kids are soccer, swimming, gymnastics, basketball, martial arts like karate "
                 "or taekwondo, tennis and dance. Soccer and swimming are the easiest starting points, and "
                 "trying a few seasons of different sports is better than specializing early."]},
    {"id": "sports.olympic_sports",
     "any": ["olympic sport*", "olympic event*", "sports in the olympics", "olympics", "olympic games",
             "olympic"],
     "not": ["winter olympic*", "winter games"],
     "answers": ["The Summer Olympics include athletics (track and field), swimming, gymnastics, cycling, "
                 "rowing, boxing, soccer, basketball, tennis and newer sports like skateboarding, surfing and "
                 "sport climbing. The Winter Games add skiing, snowboarding, figure skating, ice hockey, "
                 "speed skating, bobsled and curling."]},
    {"id": "sports.winter_sports",
     "any": ["winter sport*", "snow sport*", "winter olympic*", "winter games", "winter activit*", "snow activit*"],
     "answers": ["Popular winter sports are downhill skiing, snowboarding, ice skating, ice hockey, sledding, "
                 "snowshoeing, cross-country skiing and curling. Snowshoeing and sledding need almost no "
                 "experience, so they are great first tries."]},
    {"id": "sports.water_sports",
     "any": ["water sport*", "water activit*", "watersport*", "ocean sport*", "beach sport*"],
     "answers": ["Popular water sports include surfing, kayaking, stand-up paddleboarding, snorkeling, scuba "
                 "diving, waterskiing, wakeboarding, sailing and jet skiing. Paddleboarding and kayaking are "
                 "the easiest to try as a beginner."]},
    {"id": "sports.extreme_sports",
     "any": ["extreme sport*", "adventure sport*", "adrenaline sport*", "action sport*", "thrill*"],
     "answers": ["Popular extreme sports include skydiving, bungee jumping, rock climbing, white-water "
                 "rafting, paragliding, big-wave surfing, mountain biking and snowboarding in the backcountry. "
                 "Indoor climbing walls and tandem skydives are the safest ways to try them first."]},
    {"id": "sports.tennis_grand_slams",
     "any": ["grand slam*", "tennis tournament*", "majors", "major tournament*"],
     "also": [["tennis", "grand slam*"]],
     "answers": ["The four tennis Grand Slams are the Australian Open (January, hard courts), the French Open "
                 "or Roland Garros (May to June, clay), Wimbledon (July, grass) and the US Open (August to "
                 "September, hard courts)."]},
    {"id": "sports.golf_clubs",
     "any": ["golf club*", "clubs", "golf equipment"],
     "also": [["golf*"]],
     "answers": ["The main golf clubs are the driver (for long tee shots), fairway woods, hybrids, irons "
                 "(numbered 3 to 9), wedges (pitching, sand and lob) and the putter. A beginner set with a "
                 "driver, a hybrid, a few irons, a wedge and a putter is plenty."]},
    {"id": "sports.famous_athletes",
     "any": ["athlete*", "sports star*", "sportsmen", "sports player*", "sports figure*",
             "sports legend*", "sportspeople"],
     "not": ["female", "women", "woman", "women's", "womens", "ladies", "sportswomen"],   # sports.female_athletes
     "answers": ["Some of the most famous athletes of all time are Michael Jordan (basketball), Serena Williams "
                 "(tennis), Usain Bolt (sprinting), Lionel Messi and Cristiano Ronaldo (soccer), Michael Phelps "
                 "(swimming), Simone Biles (gymnastics), Muhammad Ali (boxing) and Wayne Gretzky (hockey)."]},
    {"id": "sports.track_field",
     "any": ["track and field event*", "athletics event*", "field event*", "track event*", "track and field"],
     "answers": ["Track events are the sprints (100m, 200m, 400m), middle and long distance (800m to "
                 "10,000m), hurdles, relays and the steeplechase. Field events are the long jump, triple jump, "
                 "high jump, pole vault, shot put, discus, javelin and hammer throw."]},
    {"id": "sports.gymnastics",
     "any": ["gymnastic*"],
     "answers": ["Women's artistic gymnastics has four events: vault, uneven bars, balance beam and floor. Men "
                 "compete on six: floor, pommel horse, rings, vault, parallel bars and high bar. Rhythmic "
                 "gymnastics and trampoline are separate Olympic disciplines."]},
    {"id": "sports.equipment_tennis",
     "any": ["equipment", "gear", "things i need"],
     "also": [["tennis"]],
     "answers": ["For tennis you need a racket that suits your level (a lighter, larger-head racket helps "
                 "beginners), a can of balls, tennis shoes with good lateral support, comfortable moisture-"
                 "wicking clothes, and a water bottle. A small bag and a spare overgrip are handy extras."]},
    {"id": "sports.sports_bars_food",
     "any": ["game day food*", "game day snack*", "super bowl food*", "super bowl snack*", "tailgate food*",
             "tailgating food*"],
     "answers": ["Game-day favorites are buffalo wings, nachos, sliders, chili, pizza, seven-layer dip, "
                 "pigs in a blanket and guacamole with chips. Make a big batch of chili or wings in advance "
                 "so you can watch the game instead of cooking."]},
    {"id": "sports.big_events",
     "any": ["sporting event*", "sports event*", "events", "tournament*", "competition*"],
     "also": [["sport*", "sporting", "biggest", "famous", "major", "world"]],
     "not": ["cycling", "bike*", "tennis", "local", "kids"],
     "answers": ["The biggest sporting events are the FIFA World Cup, the Summer and Winter Olympics, the Super Bowl, "
                 "the UEFA Champions League final, the Tour de France, Wimbledon and the other tennis Grand Slams, "
                 "the Cricket World Cup, the NBA Finals and the World Series. The World Cup final draws the most "
                 "viewers on Earth."]},
    {"id": "sports.racket_sports",
     "any": ["racket sport*", "racquet sport*", "paddle sport*"],
     "answers": ["Popular racket sports are tennis, badminton, squash, table tennis (ping pong), pickleball, padel "
                 "and racquetball. Pickleball and padel are the fastest growing because they're easy to learn and "
                 "very social."]},
    {"id": "sports.individual_sports",
     "any": ["individual sport*", "solo sport*", "sports i can do alone", "sports to do alone", "sports to do on my own"],
     "answers": ["Great individual sports are running, swimming, cycling, tennis, golf, martial arts, climbing, "
                 "gymnastics, skiing and snowboarding, surfing and skateboarding. Running and swimming need the "
                 "least gear, and climbing gyms are friendly places to start."]},
    # Sports to play without a team or partner ("sports I can play by myself", "a sport for one person").
    {"id": "sports.solo_sports",
     "any": ["sport", "sports"],
     "also": [["alone", "by myself", "on my own", "by yourself", "on your own", "one person",
               "solo", "without a team", "without a partner", "no team", "not on a team", "single player",
               "one player", "by himself", "by herself", "by themselves", "without anyone", "no partner"]],
     "not": ["watch*", "fan", "fans", "bar", "bars", "tickets", "stream*", "bet", "betting", "team sport*",
             "feel alone", "feels alone", "felt alone", "lonely"],
     "answers": ["Running, swimming and cycling are the easiest sports to do on your own: they need little gear "
                 "and fit around any schedule. Golf or disc golf, bouldering at a climbing gym, skateboarding, "
                 "archery and shooting hoops work solo too, and a practice wall lets you play tennis without a "
                 "partner."]},
    {"id": "sports.soccer_gear",
     "any": ["equipment", "gear", "things i need", "what i need", "essentials", "items"],
     "also": [["soccer", "football"]],
     "not": ["american football", "nfl"],
     "answers": ["For soccer you need cleats (molded studs for grass, turf shoes for artificial pitches), shin "
                 "guards, long socks, a size 5 ball (size 4 for ages 8 to 12), comfortable athletic clothes and a "
                 "water bottle. Goalkeepers also need padded gloves."]},
    {"id": "sports.basketball_gear",
     "any": ["equipment", "gear", "things i need", "what i need", "essentials", "items", "shoes"],
     "also": [["basketball"]],
     "answers": ["For basketball you need supportive high-top or mid-top basketball shoes, a ball (size 7 for men, "
                 "6 for women and teens, 5 for younger kids), breathable shorts and a top, good socks and a water "
                 "bottle. Ankle braces and a mouthguard help if you've had injuries."]},
    {"id": "sports.baseball_gear",
     "any": ["equipment", "gear", "things i need", "what i need", "essentials", "items"],
     "also": [["baseball", "softball", "t ball", "tee ball"]],
     "answers": ["For baseball you need a glove sized for your position and age, a bat of the right length and "
                 "weight, a batting helmet, cleats, baseball pants, a protective cup for boys, and a bag to carry it "
                 "all. Catchers add a mask, chest protector and shin guards."]},
    {"id": "sports.basketball_players",
     "any": ["basketball player*", "players", "nba player*", "basketball legend*", "athlete*"],
     "also": [["basketball", "nba"]],
     "answers": ["Some of the greatest basketball players are Michael Jordan (six NBA titles), LeBron James (the "
                 "league's all-time leading scorer), Kareem Abdul-Jabbar, Magic Johnson, Larry Bird, Kobe Bryant, "
                 "Stephen Curry (who changed the game with three-pointers), Tim Duncan and Bill Russell."]},
    {"id": "sports.soccer_players",
     "any": ["soccer player*", "football player*", "players", "footballer*", "soccer legend*", "athlete*"],
     "also": [["soccer", "football", "footballer*"]],
     "not": ["american football", "nfl", "quarterback*"],
     "answers": ["Some of the greatest soccer players are Lionel Messi, Cristiano Ronaldo, Pele, Diego Maradona, "
                 "Johan Cruyff, Zinedine Zidane, Ronaldo Nazario and Franz Beckenbauer, and today Kylian Mbappe and "
                 "Erling Haaland are among the biggest stars."]},
    {"id": "sports.tennis_players",
     "any": ["tennis player*", "players", "athlete*"],
     "also": [["tennis"]],
     "answers": ["Some of the greatest tennis players are Novak Djokovic, Rafael Nadal and Roger Federer, Serena and "
                 "Venus Williams, Steffi Graf, Martina Navratilova, Rod Laver and Pete Sampras, with Carlos Alcaraz "
                 "and Jannik Sinner leading the new generation."]},
    {"id": "sports.teams",
     "any": ["sports team*", "teams", "clubs", "franchise*"],
     "also": [["famous", "popular", "best", "biggest", "most successful", "world"]],
     "not": ["local", "kids", "school", "high school", "near"],
     "answers": ["Famous sports teams include Real Madrid, FC Barcelona and Manchester United in soccer, the New "
                 "York Yankees in baseball, the Boston Celtics and Los Angeles Lakers in basketball, the Dallas "
                 "Cowboys and New England Patriots in American football, and New Zealand's All Blacks in rugby."]},
    {"id": "sports.stadiums",
     "any": ["stadium*", "arena*", "sports venue*"],
     # A stadium show or tour is a concert, and what to bring or wear is a packing ask, not a list.
     "not": ["show", "shows", "concert*", "gig", "gigs", "tour", "bring", "pack", "packing", "wear"],
     "answers": ["Famous stadiums include Wembley in London, the Maracana in Rio, Camp Nou in Barcelona, Santiago "
                 "Bernabeu in Madrid, Old Trafford in Manchester, Yankee Stadium and Madison Square Garden in New "
                 "York, Lambeau Field in Wisconsin and the Melbourne Cricket Ground."]},
]
