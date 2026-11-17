"""Sports in general, when no one sport is named: watching without cable, score apps, sports movies,
gifts for a fan, popular sports by country, kids and sport, how pros train and eat, asthma, season
tickets, hand-eye coordination, office sports days and commentating. "Which sport is oldest,
hardest, best for bad knees..." is in choosing.py.

The examples module's "most popular sports" list (pybot/knowledge/lists/sports.py) has these words
in its `not` list, so a list ask about them gets one of these entries instead."""

_SPORTY = ["sport", "sports", "game", "games", "nfl", "nba", "mlb", "nhl", "soccer", "football", "basketball", "baseball",
           "hockey", "tennis", "golf", "cricket", "rugby", "f1", "formula 1", "ufc", "boxing"]

# Popular sports by country: (names in the message, answer).
_COUNTRIES = [
    (["japan", "japanese"], "Baseball and soccer are Japan's most popular sports, with the pro NPB baseball league and the "
                            "J.League, and sumo is the traditional national sport. Judo, rugby, tennis and figure skating "
                            "are big too."),
    (["india", "indian", "indians"], "Cricket is by far India's most popular sport, with the IPL one of the richest "
                                     "leagues in the world, followed by kabaddi, badminton, field hockey and soccer."),
    (["united states", "america", "americans", "usa"],
     "American football is the most popular sport in the US, with the NFL the most-watched league, followed by "
     "basketball and baseball. Ice hockey, soccer and college sports also draw huge crowds."),
    (["canada", "canadian", "canadians"], "Ice hockey is Canada's most popular sport and its national winter sport, and "
                                          "lacrosse is the national summer sport. Canadian football, basketball, soccer "
                                          "and curling are popular too."),
    (["brazil", "brazilian", "brazilians"], "Soccer is Brazil's passion, with a record five World Cup titles, followed by "
                                            "volleyball, both indoor and beach. MMA and Brazilian jiu-jitsu, basketball "
                                            "and motor racing are popular too."),
    (["england", "english", "britain", "british", "uk", "united kingdom", "scotland", "wales"],
     "Soccer is the most popular sport in Britain, with the Premier League watched worldwide, and cricket, rugby, "
     "tennis with Wimbledon, golf and horse racing all have big followings."),
    (["australia", "australian", "australians", "aussie"],
     "Australian rules football (the AFL) and cricket are Australia's most popular sports, with rugby league, rugby "
     "union, soccer, swimming and tennis close behind."),
    (["new zealand", "kiwis"], "Rugby union is New Zealand's national sport, with the All Blacks one of the most "
                               "successful teams in history, and cricket, netball and sailing are popular too."),
    (["china", "chinese"], "Table tennis is often called China's national sport, and basketball has the biggest "
                           "following, with badminton, soccer and volleyball also hugely popular."),
    (["korea", "south korea", "korean", "koreans"],
     "Baseball and soccer are South Korea's most popular sports, taekwondo is the national sport, and the country is a "
     "powerhouse in esports, archery and women's golf."),
    (["mexico", "mexican", "mexicans"], "Soccer is Mexico's most popular sport by far, followed by baseball and boxing, "
                                        "and lucha libre wrestling is a big part of the culture."),
    (["argentina", "argentinian", "argentine"], "Soccer is Argentina's passion, with three World Cup titles, and rugby, "
                                               "basketball, field hockey and tennis are popular too; pato, a game on "
                                               "horseback, is the official national sport."),
    (["france", "french"], "Soccer is France's most popular sport, followed by rugby, tennis, with the French Open, and "
                           "cycling, home of the Tour de France; handball and basketball are big too."),
    (["germany", "german", "germans"], "Soccer is Germany's most popular sport, with the Bundesliga drawing some of the "
                                       "biggest crowds in the world, followed by handball, motor racing, tennis and "
                                       "winter sports."),
    (["spain", "spanish"], "Soccer is Spain's most popular sport, with Real Madrid and Barcelona in La Liga, followed by "
                           "basketball, tennis, cycling and motorcycle racing."),
    (["italy", "italian", "italians"], "Soccer is Italy's most popular sport, with Serie A, followed by cycling and the "
                                       "Giro d'Italia, Formula 1 with Ferrari, volleyball and basketball."),
    (["ireland", "irish"], "Gaelic football and hurling, run by the GAA, are Ireland's most popular sports, with rugby, "
                           "soccer, golf and horse racing also big."),
    (["south africa", "south african"], "Soccer is South Africa's most popular sport, while rugby, with the "
                                         "Springboks, and cricket also have huge followings."),
    (["kenya", "kenyan", "ethiopia", "ethiopian"], "Distance running is the sport Kenya and Ethiopia are famous for, "
                                                   "producing many of the world's best marathon and track runners, and "
                                                   "soccer is the most popular sport to watch."),
    (["jamaica", "jamaican"], "Sprinting is Jamaica's signature sport, home of Usain Bolt and Shelly-Ann Fraser-Pryce, "
                              "and cricket and soccer are popular too."),
    (["cuba", "cuban", "dominican republic", "dominican"], "Baseball is the most popular sport in Cuba and the "
                                                           "Dominican Republic, both of which produce many Major League "
                                                           "players, with boxing big in Cuba too."),
    (["philippines", "filipino", "filipinos"], "Basketball is the Philippines' most popular sport by far, and boxing, "
                                               "with Manny Pacquiao, volleyball and billiards are big too."),
    (["pakistan", "pakistani"], "Cricket is Pakistan's most popular sport, field hockey is the national sport, and "
                                "squash has a proud history there."),
    (["norway", "norwegian", "sweden", "swedish", "finland", "finnish"],
     "Winter sports like cross-country skiing, biathlon and ice hockey are huge in the Nordic countries, along with "
     "soccer and handball."),
    (["netherlands", "dutch", "holland"], "Soccer is the most popular sport in the Netherlands, and the Dutch also excel "
                                          "at speed skating, field hockey and cycling."),
    (["thailand", "thai"], "Muay Thai is Thailand's national sport, and soccer is the most popular to watch, with sepak "
                           "takraw, a kind of volleyball played with the feet, also traditional."),
    (["indonesia", "indonesian", "malaysia", "malaysian"], "Badminton and soccer are the most popular sports in "
                                                           "Indonesia and Malaysia, both badminton powerhouses."),
    (["turkey", "turkish"], "Soccer is Turkey's most popular sport, followed by basketball and volleyball, and oil "
                            "wrestling is a centuries-old tradition."),
]

ENTRIES = [
    {"id": "sports.watch_without_cable",
     "any": ["without cable", "cut the cord", "cutting the cord", "cord cutting", "cord cutter*", "stream sports",
             "streaming sports", "watch sports online", "sports streaming", "stream the game*",
             "without a cable", "no cable", "cancelled cable", "canceled cable", "cancel cable", "cancelled our cable",
             "canceled our cable", "got rid of cable", "dropped cable", "do not have cable", "no longer have cable"],
     "not": ["video game*", "twitch", "gaming", "console"],
     "also": [_SPORTY],
     "answers": ["Live TV streaming services like YouTube TV, Hulu + Live TV, Sling TV and Fubo carry most sports "
                 "channels, including ESPN and local networks, and ESPN+, Peacock, Paramount+ and Prime Video stream "
                 "many games too. Leagues sell their own passes, like NBA League Pass and MLB.TV, and an HD antenna "
                 "picks up local broadcasts of big games for free."]},
    {"id": "sports.score_apps",
     "any": ["app", "apps"],
     "also": [["score", "scores", "standings", "sports news", "follow sports", "sports updates", "live scores", "game scores",
               "sports app", "sports apps"]],
     "not": ["test", "tests", "credit", "exam", "exams", "sat", "act", "gre", "school", "grades", "blood", "lab", "golf"],
     "answers": ["ESPN and theScore are the most popular all-round sports apps, with live scores, alerts and news, and "
                 "Yahoo Sports and CBS Sports are good too. For soccer, FotMob and OneFootball are favorites, and each "
                 "league's own app, like the NBA or MLB app, has the most detail for that sport."]},
    {"id": "sports.movies",
     "any": ["sports movie*", "sports film*", "movie* about sport*", "film* about sport*", "sport movie*",
             "sports documentar*", "movie* about football", "movie* about baseball", "movie* about basketball",
             "movie* about boxing"],
     "weight": 0.15,   # over the general movie list (0.60), which named no sports films
     "answers": ["Great sports movies include Rocky, Remember the Titans, Moneyball, Hoosiers, Miracle, Rudy, A League "
                 "of Their Own, The Blind Side, Creed, Million Dollar Baby, Ford v Ferrari and Bend It Like Beckham. "
                 "For something lighter, try Cool Runnings or The Sandlot."]},
    {"id": "sports.fan_gifts",
     "any": ["gift*", "present*", "stocking stuffer*"],
     "also": [["sports fan*", "sports lover*", "sports fanatic*", "loves sports", "into sports", "sports nut",
               "football fan*", "soccer fan*", "basketball fan*", "baseball fan*", "hockey fan*"]],
     "weight": 0.15,   # over the general gift list (0.60)
     "answers": ["A jersey or cap from their favorite team is a sure bet, and tickets to a game make a great "
                 "experience gift. Other ideas are signed memorabilia, a framed print of their team's stadium, a "
                 "streaming subscription or league pass, a book by a sports legend, or team-themed mugs, blankets "
                 "or a cornhole set for game days."]},
    {"id": "sports.new_to_try",
     "any": ["new sport", "sport to try", "sports to try", "sport to pick up", "sport to take up", "try a new sport",
             "sport i can try", "sport to get into", "sport i could try", "start a new sport", "new sports"],
     "not": ["kid", "kids", "child", "children", "son", "daughter", "bar", "bars", "car", "cars", "cheap", "cheapest",
             "affordable", "budget", "expensive", "easy", "easiest", "hard", "hardest", "knee", "knees", "back", "joints",
             "older", "senior", "seniors", "teen", "teens", "shy", "adhd", "friends", "calories", "confidence", "lose weight",
             "weight loss", "alone", "solo", "indoor", "winter", "summer camp"],   # choosing.py answers by criterion
     "weight": 0.15,   # over the world's most popular sports list, which isn't advice on what to try
     "answers": ["Pickleball, tennis, swimming, cycling, bouldering and martial arts are all easy to start as an adult "
                 "and need little gear, and a rec league in volleyball, soccer or softball is great if you want a team. "
                 "Pick by what you enjoy: being outdoors, playing with friends or a solo workout, and try a beginner "
                 "class first."]},
    {"id": "sports.kids_interest",
     "any": ["interested in sport*", "into sports", "into sport", "love sports", "like sports", "enjoy sports",
             "excited about sport*", "get into sport*", "getting into sport*", "try sports", "try a sport"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "toddler*", "teen*", "grandkid*", "grandson",
               "granddaughter"]],
     "answers": ["Keep it fun and low-pressure: play catch, kick a ball or swim together, take them to a local game, and "
                 "let them try a few different sports in short rec seasons rather than picking one for them. Praise "
                 "effort over results, and look for a team where their friends play, since that keeps most kids coming "
                 "back."]},
    {"id": "sports.kids_benefits",
     "any": ["sports important", "sport important", "importance of sport*", "benefits of sport*",
             "sports good for", "sport good for", "why sports", "why should kids play", "why should children play",
             "benefits of playing sport*", "benefits of team sport*"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "teen*", "students", "youth"]],
     "answers": ["Sports keep kids active and healthy, and they also teach teamwork, discipline, handling wins and "
                 "losses, and setting goals. Kids who play tend to be more confident, sleep better, make friends more "
                 "easily and often do better in school, so the key is finding a sport they enjoy."]},
    {"id": "sports.team_vs_individual",
     "any": ["team sports or individual", "team sport or individual", "team sport or an individual",
             "team sports or an individual", "individual sports or team", "individual sport or team",
             "team sports vs", "team or individual", "team versus individual", "individual or team", "team sports versus"],
     "answers": ["Both are good: team sports teach cooperation, communication and handling pressure together and suit "
                 "kids who love being with friends, while individual sports like swimming, tennis or martial arts "
                 "build self-reliance and let a child progress at their own pace. Many kids try one of each and keep "
                 "the one they enjoy most."]},
    {"id": "sports.pro_training",
     "any": ["professional athletes train", "pro athletes train", "athletes train", "professional athlete train*",
             "olympians train", "typical day for an athlete", "athlete's day", "athletes day"],
     "answers": ["Most pro athletes train two sessions a day: skill and tactical practice for their sport plus strength, "
                 "speed and conditioning work, adding up to four to six hours with warm-ups and film study. Recovery is "
                 "part of the job, with physio, massage, ice baths, naps and eight to ten hours of sleep, and many take "
                 "one full rest day a week."]},
    {"id": "sports.pro_diet",
     "any": ["athletes eat", "athlete eat*", "athletes diet", "athlete's diet", "athlete diet", "olympians eat",
             "professional athletes eat", "pro athletes eat"],
     "answers": ["Pro athletes eat a lot, often 3,000 to 5,000 calories a day or more in hard training, built around "
                 "carbs for energy (rice, pasta, oats, potatoes), lean protein at every meal (chicken, fish, eggs, "
                 "Greek yogurt) and plenty of fruit and vegetables. They time snacks and shakes around training, drink "
                 "constantly, and many work with a sports dietitian."]},
    {"id": "sports.asthma",
     "any": ["asthma", "asthmatic"],
     "also": [["sport", "sports", "play", "playing", "team", "practice", "exercise", "athlete", "athletes", "run", "running",
               "swim", "swimming", "soccer", "basketball", "football", "tennis"]],
     "answers": ["Yes, most people with asthma can play sports, and many Olympians have it. Use your reliever inhaler 15 "
                 "minutes before exercise if your doctor advises it, warm up gradually, and keep it with you. Swimming "
                 "suits many people with asthma, while cold, dry air can be a trigger, so check your asthma plan with "
                 "your doctor."]},
    {"id": "sports.season_tickets",
     "any": ["season ticket*"],
     "not": ["theater", "theatre", "opera", "symphony", "orchestra", "ballet", "broadway", "musical", "musicals", "museum",
             "ski", "skiing", "pool", "concert", "concerts", "zoo", "train", "bus"],
     "answers": ["Season tickets pay off if you'll go to most home games: they're usually cheaper per game, keep the same "
                 "seats and give you first dibs on playoff tickets. If you'll only make a handful of games, buying "
                 "single tickets or splitting a plan with friends, which many teams offer as partial plans, costs "
                 "less."]},
    {"id": "sports.hand_eye",
     "any": ["hand eye coordination", "hand eye", "reaction time", "reflexes", "reaction speed"],
     "also": [["sport", "sports", "play", "game", "games", "tennis", "baseball", "basketball", "goalie", "goalkeeper",
               "catch", "catching", "hit", "hitting", "improve", "better"]],
     "answers": ["Juggling, throwing a tennis ball against a wall and catching it with alternating hands, and reaction-ball "
                 "drills are simple ways to sharpen hand-eye coordination and reflexes. Table tennis, catching with your "
                 "weaker hand and short daily sessions of the skill itself, like hitting off a tee, help too, along "
                 "with good sleep."]},
    {"id": "sports.office_sports_day",
     "any": ["sports day", "field day", "office olympics", "company olympics", "work olympics", "team olympics"],
     # A school sports day is Education's (val: a school prompt lost to this answer).
     "also": [["office", "work", "company", "coworkers", "co workers", "colleagues", "workplace", "staff", "employees",
               "corporate", "team building", "olympics"]],
     "answers": ["Mix easy, silly games everyone can play: relay races, tug of war, sack and three-legged races, an "
                 "egg-and-spoon race, cornhole, a water balloon toss and a short round of kickball or dodgeball. Split "
                 "people into mixed teams, keep a points board, and finish with medals and food."]},
    {"id": "sports.commentator",
     "any": ["sports commentator*", "sports broadcaster*", "sports announcer*", "sports journalis*", "sports reporter*",
             "sports writer*", "sportscaster*", "play by play", "color commentator*", "commentating"],
     "answers": ["Start by commentating where you can: student radio, local high school games, YouTube or a podcast, "
                 "recording yourself calling games to build a demo reel. A degree in journalism or communications helps, "
                 "and so do internships at a local station and knowing a sport inside out."]},
]

ENTRIES += [
    {"id": "sports.sports_bar_tips",
     "any": ["sports bar*"],
     "not": ["near me", "nearby", "in my area", "around here", "open now", "tonight", "best sports bar", "good sports bar",
             "recommend a sports bar", "look for"],
     "answers": ["Get there early for a big game, since the good tables go fast, and ask for a spot facing a screen with "
                 "your game on, or call ahead to check they'll show it with sound. Order steadily rather than nursing "
                 "one drink for hours, tip your server well, and cheer along with the room while keeping any trash talk "
                 "friendly."]},
    {"id": "sports.good_sports_bar",
     "any": ["good sports bar", "great sports bar", "best sports bar", "look for in a sports bar", "makes a good sports bar",
             "look for in a good one"],
     "also": [["sports bar", "sports bars", "bar", "bars", "the game"]],
     "not": ["near me", "nearby", "in my area", "around here"],
     "answers": ["A good sports bar has plenty of big screens with clear sightlines, the main game on with sound, a lively "
                 "crowd, solid bar food like wings and burgers, and game-day specials. The best ones let you reserve a "
                 "table for big games and show several matchups at once."]},
    {"id": "sports.sports_medicine",
     "any": ["sports medicine", "sports doctor*", "sports physician*", "sports physio*"],
     "answers": ["Sports medicine is the branch of medicine that prevents and treats injuries from sport and exercise, "
                 "from sprains and ACL tears to concussions, and helps athletes recover and perform. Sports doctors, "
                 "physical therapists and athletic trainers all work in it, often with team or school programs."]},
    {"id": "sports.motorsport_types",
     "any": ["motorsport*", "motor sport*", "motor racing", "auto racing", "car racing", "types of racing",
             "kinds of racing", "forms of racing"],
     "not": ["horse", "horses", "bike", "bikes", "cycling", "running", "boat", "boats"],
     "answers": ["The main kinds of motorsport are open-wheel racing like Formula 1 and IndyCar, stock cars like NASCAR, "
                 "sports-car endurance racing like the 24 Hours of Le Mans, rallying on closed roads and dirt, touring "
                 "cars, drag racing, karting, where most drivers start, and motorcycle racing like MotoGP."]},
    {"id": "sports.why_love",
     "any": ["love sports so much", "like sports so much", "people love sports", "people like sports", "obsessed with sports",
             "why do people watch sports", "why people watch sports", "appeal of sports", "why are sports so popular",
             "why sports are so popular", "people care about sports", "love watching sports"],
     "answers": ["Sports give real drama with no script: anything can happen, and you feel it live with friends, family and "
                 "a whole city. A team gives people belonging and a shared identity that lasts a lifetime, and watching "
                 "the best in the world do things at the edge of human ability is thrilling. Playing adds fitness, "
                 "friendship and the fun of competing."]},
    {"id": "sports.most_watched_world",
     "any": ["most watched sporting event*", "most watched sports event*", "most watched event*", "most viewed sporting event*",
             "biggest audience", "most watched sport*", "most viewed sport*", "largest audience",
             "biggest sporting event*", "biggest sports event*", "largest sporting event*",
             "biggest event in sports", "biggest sporting competition*"],
     "answers": ["The FIFA World Cup final is the most-watched sporting event, with about 1.5 billion people tuning in to "
                 "the 2022 final, and the Summer Olympics draw the biggest total audience across their two weeks. In the "
                 "US, the Super Bowl is the biggest single broadcast every year, with well over 100 million viewers."]},
    {"id": "sports.ice_baths",
     "any": ["ice bath*", "cold plunge*", "cold water immersion", "cold tub*"],
     "answers": ["Athletes take ice baths, usually 10 to 15 minutes at about 10 to 15°C (50 to 59°F), to ease muscle "
                 "soreness and swelling after hard games or training: the cold narrows blood vessels and dulls nerve "
                 "signals, and many feel fresher the next day. The trade-off is that regular ice baths right after "
                 "strength training can blunt muscle gains, so many save them for competition weeks."]},
    {"id": "sports.sportsmanship",
     "any": ["sportsmanship", "good sport", "sore loser*", "good loser", "gracious loser", "good sportsman*", "sportsmanlike",
             "unsportsmanlike", "lose gracefully", "losing gracefully", "handle losing", "deal with losing"],
     # "what's a good sport for someone who isn't athletic?" picks a sport (school.fitness.first_sport)
     "not": ["good sport for", "good sport to", "a good sport if", "good sport that"],
     "answers": ["Being a good sport means playing fair, respecting opponents, teammates and officials, and handling both "
                 "wins and losses with grace. After a loss, shake hands and congratulate the other side even when it "
                 "stings, keep your frustration off the field, and talk about what you can learn instead of blaming the "
                 "referee or teammates."]},
    {"id": "sports.sports_watch",
     "any": ["sports watch*", "running watch*", "gps watch*", "triathlon watch*", "multisport watch*", "watch for running",
             "watch for training", "watch for triathlon"],
     "answers": ["Garmin's Forerunner line is the favorite of runners and triathletes, with accurate GPS, training plans "
                 "and long battery life, while the Apple Watch is the best all-rounder if you have an iPhone. Coros and "
                 "Polar are great value, and for hiking or ultras a Garmin Fenix or Coros Apex lasts for days."]},
    {"id": "sports.sports_vacation",
     "any": ["sports themed vacation*", "sports vacation*", "sports trip*", "sports holiday*", "sports travel",
             "sports tourism", "sports themed trip*", "sports getaway*"],
     "weight": 0.15,   # over the travel list of vacation types (0.60)
     "answers": ["Plan it around a big event, like the Masters, Wimbledon, a Grand Prix or a Champions League match, or "
                 "tour famous stadiums such as Fenway Park, Lambeau Field or Camp Nou. Baseball's spring training in "
                 "Arizona or Florida is cheap and relaxed, or make it active with skiing in the Alps, surfing in Hawaii "
                 "or golf in Scotland."]},
    {"id": "sports.build_muscle",
     "any": ["build muscle", "building muscle", "gain muscle", "muscle building", "build strength", "get stronger",
             "build muscles", "most muscle"],
     "also": [["sport", "sports"]],
     "not": ["sports drink*", "sports bra*", "supplement*", "protein powder"],
     "weight": 0.1,   # over the world's most popular sports list
     "answers": ["Rowing, wrestling, gymnastics, rugby, swimming and rock climbing build the most muscle, since they make "
                 "you push, pull and lift your own body weight against resistance. For real size and strength, pair "
                 "your sport with two or three strength-training sessions a week and enough protein."]},
    {"id": "sports.womens_sports_attention",
     "any": ["less popular", "not as popular", "less attention", "less coverage", "paid less", "get paid less", "less money",
             "pay gap", "fewer fans", "less viewers", "fewer viewers", "less watched", "underrated"],
     "also": [["women's sports", "womens sports", "women's sport", "female sports", "female athletes", "women athletes",
               "women's soccer", "women's basketball", "wnba", "women's teams", "women's leagues"]],
     "answers": ["Mostly history and exposure: women were kept out of many sports and pro leagues for decades, and they "
                 "still get only a small share of TV time and media coverage, so fewer fans got the chance to follow "
                 "them. That's changing fast, with record crowds and TV audiences for the Women's World Cup, women's "
                 "college basketball, the WNBA and the NWSL once games are easy to watch."]},
]

ENTRIES += [
    {"id": "sports.country.%s" % names[0].replace(" ", "_"),
     "any": names + [n + "'s" for n in names if not n.endswith("s")],
     "also": [["sport", "sports", "national sport", "popular sport", "favorite sport", "favourite sport", "athletes"]],
     "not": ["food", "dish", "dishes", "cuisine", "language", "music", "car", "cars", "movie", "movies", "visa",
             "flight", "flights", "hotel", "hotels", "horn", "checkers", "drama", "thanksgiving", "shepherd", "dog",
             "sports car", "sports cars", "sports bar", "sports bars"],
     "answers": [answer]}
    for names, answer in _COUNTRIES]
