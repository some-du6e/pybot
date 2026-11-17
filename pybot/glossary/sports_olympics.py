"""Olympic terms: the IOC and its symbols, ceremonies, the village, records and medal tables,
the ancient Games, less familiar Olympic sports and the other multi-sport games. The Games
themselves, the Paralympics and the Special Olympics are in fitness_sports.py. Format in
pybot/modules/glossary.py."""

_OLYMPIC = ["olympic", "olympics", "olympian", "olympians", "games", "ioc", "athlete", "athletes", "sport", "sports",
            "medal", "medals", "winter", "summer", "paralympics", "paralympic"]
_TRACK = ["race", "races", "racing", "runner", "runners", "running", "sprint", "sprinter", "sprinters", "track",
          "athletics", "swimming", "swimmer", "swimmers", "olympic", "olympics", "meet", "marathon", "hurdles"]

TERMS = [
    # ---- The movement and its symbols ----
    {"term": "ioc", "aka": ["international olympic committee", "the ioc"],
     "def": "The IOC, the International Olympic Committee, is the Swiss-based body that runs the Olympic Games: it "
            "picks the host cities, decides which sports are included and owns the Olympic rings. Pierre de "
            "Coubertin founded it in Paris in 1894."},
    {"term": "olympic movement",
     "def": "The Olympic movement is everyone working under the Olympic Charter: the IOC, the international sports "
            "federations and the national Olympic committees, along with the athletes, judges and organizers."},
    {"term": "olympic charter",
     "def": "The Olympic Charter is the rulebook of the Olympic movement: it sets out the principles of Olympism and "
            "the rules for the IOC, the Games and the national Olympic committees."},
    {"term": "olympism", "aka": ["olympic values", "olympic spirit", "olympic ideals", "olympic ideal",
                                 "spirit of the olympics", "olympic principles"],
     "def": "Olympism is the idea behind the Olympics, set out by Pierre de Coubertin: sport blended with culture and "
            "education to build character, friendship and peace. Its three core values are excellence, friendship "
            "and respect."},
    {"term": "olympic creed",
     "def": "The Olympic creed says the most important thing is not to win but to take part, just as the most "
            "important thing in life is not the triumph but the struggle. Pierre de Coubertin adapted it from a 1908 "
            "sermon."},
    {"term": "citius altius fortius", "aka": ["citius, altius, fortius", "faster higher stronger",
                                              "faster, higher, stronger"],
     "def": "Citius, Altius, Fortius is the Olympic motto, Latin for Faster, Higher, Stronger. In 2021 the IOC added "
            "Communiter, which means Together."},
    {"term": "olympic oath", "aka": ["olympic oaths"],
     "def": "The Olympic oath is a promise made at the opening ceremony by an athlete, a judge and a coach on behalf "
            "of everyone taking part, to compete fairly, respect the rules and stay clean of doping. It was first "
            "sworn at Antwerp in 1920."},
    {"term": "olympic truce",
     "def": "The Olympic truce goes back to ancient Greece, when wars paused so athletes and fans could travel safely "
            "to Olympia. Today the UN passes a resolution before each Games calling for a ceasefire from a week "
            "before the Olympics to a week after the Paralympics."},
    {"term": "olympic flag",
     "def": "The Olympic flag shows five interlocking rings, blue, yellow, black, green and red, on a white "
            "background, and every nation's flag contains at least one of those six colors. Pierre de Coubertin "
            "designed it, and it was first flown at the Games in Antwerp in 1920."},
    {"term": "olympic anthem", "aka": ["olympic hymn"],
     "def": "The Olympic anthem, or Olympic Hymn, was composed by Spyridon Samaras with words by Kostis Palamas for "
            "the first modern Games in Athens in 1896. It's played as the Olympic flag is raised at the opening "
            "ceremony."},
    {"term": "olympian",
     "def": "An Olympian is anyone who has competed at the Olympic Games, with or without a medal, and the title is "
            "for life. Swimmer Michael Phelps, with 28 medals, is the most decorated Olympian ever."},
    # ---- At the Games ----
    {"term": "opening ceremony", "aka": ["olympic opening ceremony", "opening ceremonies"],
     "def": "The opening ceremony starts the Olympics with a big cultural show from the host country, then the parade "
            "of nations, led by Greece with the hosts last, the Olympic oath and the lighting of the cauldron with the "
            "flame carried from Olympia."},
    {"term": "closing ceremony", "aka": ["olympic closing ceremony", "closing ceremonies"],
     "def": "The closing ceremony ends the Olympics: athletes walk in together rather than by country, the Olympic "
            "flag is handed to the mayor of the next host city, and the flame in the cauldron is put out."},
    {"term": "medal ceremony", "aka": ["victory ceremony", "medal ceremonies", "olympic podium", "podium"],
     "sense": _OLYMPIC + ["gold", "silver", "bronze"],
     "def": "At an Olympic medal ceremony the top three stand on the podium, the gold medalist on the highest step in "
            "the middle and the silver and bronze medalists on either side. The medals are presented, the three "
            "flags go up and the winner's national anthem plays."},
    {"term": "olympic village", "aka": ["athletes village", "athletes' village", "athlete village"],
     "def": "The Olympic Village is the housing complex where athletes stay during the Games, with dining halls, "
            "gyms, clinics and shops. Los Angeles built the first true one in 1932, and most become apartments "
            "afterward."},
    {"term": "olympic stadium",
     "def": "The Olympic stadium is the main venue of the Games, home to the opening and closing ceremonies and the "
            "track and field events. Famous ones include Beijing's Bird's Nest and the Stade de France, used for "
            "Paris 2024."},
    {"term": "olympic museum",
     "def": "The Olympic Museum in Lausanne, Switzerland, near the IOC's headquarters, tells the story of the Games "
            "from ancient Greece to today with torches, medals, posters and athletes' kit."},
    {"term": "olympic program", "aka": ["olympic programme", "olympic schedule"],
     "def": "The Olympic program is the list of sports and events at a Games, set by the IOC. Paris 2024 had 32 sports "
            "and 329 events, and hosts may propose extras, like breaking at Paris or cricket and flag football for "
            "Los Angeles 2028."},
    {"term": "olympic trials", "aka": ["olympic trial", "us olympic trials"],
     "def": "Olympic trials are the meets some countries, like the US in swimming and track and field, use to pick "
            "their Olympic team: usually the top two or three finishers who have met the qualifying standard make "
            "it."},
    {"term": "refugee olympic team", "aka": ["olympic refugee team", "refugee team"],
     "def": "The Refugee Olympic Team is made up of athletes who have had to flee their home countries, competing "
            "under the Olympic flag. It first took part at Rio 2016, and boxer Cindy Ngamba won its first medal, a "
            "bronze, at Paris 2024."},
    {"term": "medal table", "aka": ["medal count", "medals table", "medal standings", "olympic medal table",
                                    "olympic medal count"],
     "def": "The medal table ranks countries by the medals their athletes win at a Games, usually by golds first, "
            "then silvers and bronzes, though US media often rank by total medals. The United States has topped the "
            "Summer Olympics table most often."},
    {"term": "gold medal", "aka": ["olympic gold medal", "gold medals"],
     "def": "A gold medal goes to the winner of an Olympic event, silver to second place and bronze to third. "
            "Olympic golds are mostly silver underneath, plated with about 6 grams of gold, and solid gold medals "
            "were last given in 1912."},
    {"term": "olympic record", "aka": ["olympic records"],
     "def": "An Olympic record is the best mark ever set at the Olympic Games in an event, which can be short of the "
            "world record set elsewhere. Usain Bolt's 9.63 seconds in the 100 m at London 2012 is the men's Olympic "
            "record."},
    {"term": "world record", "aka": ["world records"], "sense": _TRACK + _OLYMPIC,
     "def": "A world record is the best performance ever officially recorded in an event anywhere, ratified by the "
            "sport's governing body. Usain Bolt's 9.58 seconds in the 100 m, from 2009, is one of the most famous."},
    {"term": "personal best", "aka": ["personal record", "pb", "pr", "personal bests"],
     "sense": _TRACK + ["time", "lift", "workout", "5k", "10k", "gym"],
     "def": "A personal best, or PB, is your own best ever time, distance or score in an event. Runners often say PR, "
            "for personal record."},
    {"term": "photo finish",
     "def": "A photo finish is a race result settled by a high-speed camera at the finish line because the leaders "
            "cross too close to call by eye. In running the winner is the first whose torso, not head or arm, "
            "reaches the line."},
    {"term": "false start", "aka": ["false starts"], "sense": _TRACK + ["blocks", "gun", "football", "swim"],
     "def": "A false start is leaving the blocks or the line before the starting gun. In Olympic sprints a single "
            "false start disqualifies you, and reacting within a tenth of a second of the gun counts as one."},
    {"term": "olympic size swimming pool", "aka": ["olympic sized swimming pool", "olympic-size swimming pool",
                                                   "olympic-sized swimming pool", "olympic pool", "olympic size pool",
                                                   "olympic sized pool", "olympic-size pool", "olympic-sized pool"],
     "def": "An Olympic-size swimming pool is 50 m long and 25 m wide, with ten lanes and a depth of at least 2 m, "
            "and holds about 2.5 million liters, or 660,000 gallons, of water."},
    {"term": "olympic weightlifting", "aka": ["olympic lifts", "olympic lift", "olympic lifting"],
     "def": "Olympic weightlifting has two lifts: the snatch, taking the bar from the floor to overhead in one move, "
            "and the clean and jerk, to the shoulders and then overhead. Lifters get three tries at each, and their "
            "best snatch plus their best clean and jerk make their total."},
    # ---- The ancient Games ----
    {"term": "ancient olympics", "aka": ["ancient olympic games", "ancient games", "original olympics"],
     "def": "The ancient Olympic Games were held every four years at Olympia, Greece, from 776 BC until about AD 393, "
            "in honor of Zeus. Only freeborn Greek men could compete, in events like the stadion sprint, wrestling, "
            "boxing, chariot racing and the pentathlon, and winners got an olive wreath."},
    {"term": "olympia",
     "def": "Olympia is the ancient sanctuary of Zeus in western Greece where the ancient Olympic Games were held "
            "from 776 BC. Its ruins include the old stadium and the Temple of Hera, where the Olympic flame is lit "
            "today."},
    {"term": "mount olympus", "aka": ["olympus"],
     "def": "Mount Olympus is Greece's highest mountain, 2,917 m, and in Greek myth the home of the twelve Olympian "
            "gods led by Zeus. The Olympic Games are named after Olympia, a sanctuary in a different part of "
            "Greece."},
    # ---- Olympic sports people ask about ----
    {"term": "modern pentathlon",
     "def": "Modern pentathlon is an Olympic sport that packs five events into one day: fencing, a 200 m swim, show "
            "jumping on horseback and a final laser-run mixing pistol shooting with running. From Los Angeles 2028 "
            "an obstacle course replaces the riding."},
    {"term": "biathlon",
     "def": "Biathlon is a winter sport that combines cross-country skiing with rifle shooting: athletes ski laps "
            "carrying a small-bore rifle and stop to shoot at five targets, lying down and standing, with a penalty "
            "loop or extra time for each miss. It's hugely popular in Norway and Germany."},
    {"term": "bobsled", "aka": ["bobsleigh", "bobsledding", "bobsleighing", "bobsled racing"],
     "def": "Bobsled is a Winter Olympic sport where teams of two or four sprint pushing a heavy sled, jump in and "
            "steer it down a twisting ice track at up to about 90 mph. The lowest total time over four runs wins."},
    {"term": "luge",
     "def": "Luge is a Winter Olympic sliding sport where athletes lie on their backs, feet first, on a small sled "
            "and steer with their calves and shoulders down an ice track at up to about 90 mph, the fastest of the "
            "sliding sports."},
    {"term": "skeleton", "aka": ["skeleton racing", "skeleton sled"],
     "sense": _OLYMPIC + ["sled", "sledding", "sliding", "bobsled", "luge", "track", "race", "racing"],
     "def": "Skeleton is a Winter Olympic sliding sport where athletes ride a small sled head first and face down "
            "along an ice track, reaching about 80 mph with their chin just inches above the ice."},
    {"term": "nordic combined",
     "def": "Nordic combined is a Winter Olympic sport that mixes ski jumping with cross-country skiing: the jump "
            "scores set staggered starts for the ski race, so whoever crosses the line first wins. Norway has long "
            "dominated it."},
    {"term": "ski jumping",
     "def": "Ski jumping is a winter sport where skiers race down a steep ramp and launch off it, flying over 100 m "
            "in a V shape before landing. Judges score distance and style, and the longest flights top 250 m."},
    {"term": "rhythmic gymnastics",
     "def": "Rhythmic gymnastics is an Olympic sport where gymnasts perform dance-like routines to music with a hoop, "
            "ball, clubs or ribbon, judged on difficulty and artistry. Women compete, solo or in groups of five, and "
            "Russia and Bulgaria have long been the powers."},
    {"term": "artistic gymnastics",
     "def": "Artistic gymnastics is the best-known kind: women compete on vault, uneven bars, balance beam and floor, "
            "and men on floor, pommel horse, rings, vault, parallel bars and high bar. Simone Biles is its biggest "
            "star today."},
    {"term": "artistic swimming", "aka": ["synchronized swimming", "synchronised swimming", "synchro swimming",
                                          "synchro"],
     "def": "Artistic swimming, once called synchronized swimming, is an Olympic sport where swimmers perform "
            "routines to music in perfect sync, with lifts, spins and leg moves above the water, judged on execution "
            "and artistry. Men could compete at the Olympics from Paris 2024."},
    {"term": "dressage",
     "def": "Dressage is the equestrian event often called horse ballet: horse and rider perform precise set "
            "movements like pirouettes, piaffe and flying changes, judged on control and harmony. Men and women "
            "compete against each other at the Olympics."},
    {"term": "show jumping", "aka": ["showjumping"],
     "def": "Show jumping is the equestrian event where horse and rider jump a course of colored fences in a set "
            "order against the clock, with penalty points for knocking down a rail or a refusal. Men and women "
            "compete together at the Olympics."},
    {"term": "eventing", "aka": ["three day eventing", "three-day event", "horse trials"],
     "def": "Eventing is the equestrian triathlon: the same horse and rider do dressage, a cross-country course over "
            "solid jumps and show jumping, and the lowest penalty total wins."},
    {"term": "steeplechase", "aka": ["3000m steeplechase", "3000 m steeplechase"],
     "def": "The steeplechase is a 3,000 m track race with 28 barriers and 7 water jumps along the way. Kenyan men "
            "won it at every Olympics they entered from 1968 to 2016. In horse racing, a steeplechase is a race over "
            "fences."},
    {"term": "relay race", "aka": ["4x100 relay", "4x400 relay", "4x100", "4x400", "4 x 100 relay", "4 x 400 relay",
                                   "relay races", "relays"],
     "def": "A relay is a team race where four runners or swimmers each cover one leg, passing a baton to the next "
            "runner or touching the wall in the pool. The 4x100 m and 4x400 m are the Olympic track relays, and "
            "clean baton passes inside the exchange zone win them."},
    {"term": "breaking", "aka": ["breakdancing", "break dancing", "breakdance"], "sense": _OLYMPIC,
     "def": "Breaking, or breakdancing, is a street dance style judged in one-on-one battles of power moves, "
            "footwork and freezes. It made its Olympic debut at Paris 2024 but isn't on the program for Los Angeles "
            "2028."},
    {"term": "sport climbing", "aka": ["competition climbing", "olympic climbing"],
     "def": "Sport climbing became an Olympic sport at Tokyo 2020, with three disciplines: speed, racing up a 15 m "
            "wall; bouldering, short hard problems without ropes; and lead, climbing as high as you can on a tall "
            "wall in a set time."},
    # ---- Other multi-sport games ----
    {"term": "youth olympic games", "aka": ["youth olympics", "youth olympic"],
     "def": "The Youth Olympic Games are an Olympic event for athletes aged 15 to 18, first held in Singapore in 2010, "
            "with summer and winter editions every four years and a few sports not yet in the Olympics."},
    {"term": "commonwealth games",
     "def": "The Commonwealth Games are a multi-sport event held every four years for the nations of the "
            "Commonwealth, most of them former British territories. Australia, England and Canada usually top the "
            "medal table, and the program includes netball and lawn bowls."},
    {"term": "asian games",
     "def": "The Asian Games are the multi-sport event for Asian nations, held every four years since 1951 with more "
            "sports than the Olympics, including kabaddi and cricket. China has topped the medal table at every "
            "edition since 1982."},
    {"term": "pan american games", "aka": ["pan am games", "pan-american games", "panam games"],
     "def": "The Pan American Games are the multi-sport event for the countries of North, Central and South America "
            "and the Caribbean, held every four years, the year before the Summer Olympics. The United States has won "
            "the most medals."},
    {"term": "world games",
     "def": "The World Games are an international multi-sport event for sports outside the Olympics, like korfball, "
            "flying disc, orienteering and tug of war, held every four years since 1981."},
    {"term": "deaflympics", "aka": ["deaf olympics", "deaflympic games"],
     "def": "The Deaflympics are the Olympic-style Games for deaf athletes, held every four years since 1924, which "
            "makes them the oldest multi-sport event after the Olympics."},
]
