"""Olympic facts: firsts, records, oldest and youngest, dropped and new sports, hosting, why the
Games run the way they do. Rows are (regexes, answer), matched on the ask clause before the broad
olympics cells (origin, records, host); the first row that matches wins, so narrow rows go first.
Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "olympics",
     # Games named by host and year mean the Olympics: "Which country topped the medal table at Paris 2024?"
     "aka": ["paris 2024", "tokyo 2020", "rio 2016", "london 2012", "beijing 2008", "la 2028", "los angeles 2028",
             "brisbane 2032"],
     "facts": [
         ([r"longest (\w+ )?(race|races|event|events|distance)"],
          "The marathon, 42.195 km or 26.2 miles, is the longest running race at the Olympics, and the 10 km "
          "marathon swim is the longest swim. The longest race of all is the cycling road race, which covers more "
          "than 250 km."),
         ([r"shortest (\w+ )?(race|races|event|events|sprint|distance)"],
          "The 100 m sprint is the shortest race at the Olympics, run in under 10 seconds by the best men, and Usain "
          "Bolt's 9.63 at London 2012 is the Olympic record. In the pool, the 50 m freestyle is the shortest."),
         ([r"(first|oldest|earliest) (\w+ )?(olympic )?(sport|sports|event|events|race)",
           r"(sport|event) with the longest history"],
          "The first recorded Olympic event was the stadion, a sprint of about 192 m along the stadium at Olympia, "
          "won by a cook named Koroibos in 776 BC. Running, wrestling and boxing are the oldest sports still at the "
          "Games."),
         ([r"(sport|sports|event|events) (\w+ ){0,3}(removed|dropped|discontinued|cut|taken out|eliminated|scrapped)",
           r"(removed|dropped|discontinued|cut|taken out|eliminated|scrapped) (from|out of) the (olympics|olympic games|"
           r"games|olympic program)", r"no longer (in|part of) the (olympics|olympic games|games)"],
          "Tug of war, held from 1900 to 1920, is the best-known sport dropped from the Olympics, along with polo, "
          "croquet and live pigeon shooting. Baseball and softball were cut after 2008 and came back for Tokyo 2020, "
          "and cricket, last played in 1900, returns at Los Angeles 2028."),
         ([r"(newest|latest|new|recent) (\w+ )?(olympic )?(sport|sports|event|events)",
           r"(sport|sports|events?) (were |was |will be |are being |got )?added",
           r"(added|adding|joining) (\w+ ){0,3}(olympics|2028|los angeles)"],
          "Breaking made its Olympic debut at Paris 2024, after skateboarding, surfing, sport climbing and karate at "
          "Tokyo 2020. Los Angeles 2028 adds cricket, flag football, lacrosse and squash, and brings back baseball "
          "and softball."),
         ([r"first (woman|women|female|lady)", r"women (first )?(compete|competed|allowed|start|started|join|joined)",
           r"when (were|did) women"],
          "Women first competed at the Olympics in Paris in 1900, and British tennis player Charlotte Cooper became "
          "the first female Olympic champion. Paris 2024 was the first Games with as many women as men competing."),
         ([r"fastest (\w+ )?(man|woman|person|human|sprinter|sprinters|runner|runners|olympian|athlete)"],
          "Usain Bolt is the fastest man ever: he set the 100 m world record of 9.58 seconds in 2009 and won the "
          "Olympic 100 m three Games in a row, from 2008 to 2016. Florence Griffith-Joyner's 10.49 from 1988 is still "
          "the women's record."),
         ([r"fastest (olympic |winter |summer )?(sport|sports|event|events)"],
          "The sliding sports are the fastest at the Olympics: luge and bobsled hit about 90 mph, or 145 km/h, and "
          "downhill skiers top 80 mph."),
         ([r"most (medal )?events", r"(sport|sports) (has|have|with) the most (medals|events)"],
          "Athletics, or track and field, has the most events at the Summer Olympics, 48 at Paris 2024, followed by "
          "swimming, which is why runners and swimmers like Michael Phelps can win so many medals."),
         ([r"youngest (?!age)(\w+ ){0,2}(olympian|olympians|champion|champions|medalist|medallist|athlete|athletes|"
           r"competitor|person|gold|winner|ever|of all time)"],
          "Greek gymnast Dimitrios Loundras, who won a team bronze at Athens 1896 at age 10, is the youngest known "
          "Olympic medalist, and American diver Marjorie Gestring, 13 at Berlin 1936, is the youngest individual "
          "gold medalist."),
         ([r"oldest (\w+ )?(olympian|olympians|champion|champions|medalist|medallist|athlete|competitor|person|gold "
           r"medalist|winner)"],
          "Swedish shooter Oscar Swahn is the oldest Olympic champion, winning gold at 64 in 1912, and his silver at "
          "72 in 1920 makes him the oldest medalist too."),
         ([r"most (watched|viewed|popular to watch)", r"biggest (tv )?audience"],
          "The opening ceremony and the men's 100 m final usually draw the biggest audiences of the Games, with "
          "hundreds of millions watching around the world, and gymnastics, swimming and basketball finals are "
          "close behind."),
         ([r"(2024|paris) (\w+ ){0,4}(medal table|medal count|most medals|most golds|most gold medals)",
           r"(topped|top|won|led|lead|win) (\w+ ){0,2}(medal table|medal count|most medals|most golds|most gold medals)"
           r" (\w+ ){0,3}(2024|paris)"],
          "The United States topped the Paris 2024 medal table with 126 medals, 40 of them gold, level on golds with "
          "China, which won 91 in all. Japan, Australia and the hosts, France, came next."),
         ([r"medal (table|count|standings|tally)", r"medals table"],
          "The medal table ranks countries by the medals their athletes win, usually by golds first, then silvers and "
          "bronzes, though US media often rank by total medals. The United States has topped the Summer Olympics "
          "table most often."),
         ([r"(happens|happen|goes on|go on) (at|during|in) (the |an )?(opening|closing) ceremon\w*"],
          "The opening ceremony starts with a big cultural show from the host country, then the parade of nations, "
          "led by Greece with the hosts last, the Olympic oath and the lighting of the cauldron with the flame from "
          "Olympia. The closing ceremony hands the Olympic flag to the next host city."),
         ([r"what (does|do) (the )?(word |name |term )?olympics? mean", r"meaning of (the )?(word |name )?olympics?"],
          "Olympic means of Olympia, the sanctuary of Zeus in southern Greece where the ancient Games were held from "
          "776 BC, and today it's used for anything to do with the Olympic Games."),
         ([r"(why|how come) (\w+ ){0,5}(every|once every|each) (four|4) years", r"why (\w+ ){0,4}(four|4) years"],
          "The four-year gap comes from ancient Greece, where the Games at Olympia were held every four years and the "
          "span between them, an Olympiad, was used to count time. Pierre de Coubertin kept the cycle when he "
          "revived the Games in 1896."),
         ([r"why (are|is) (they |it |the olympics |the olympic games )?called", r"named after"],
          "They're named after Olympia, the sanctuary of Zeus in southern Greece where the ancient Games were held "
          "from 776 BC; Olympic just means of Olympia."),
         ([r"alternat\w*", r"(two|2) years apart", r"why (are|do|is) (the )?(summer and winter|winter and summer)"],
          "The Summer and Winter Games were held in the same year until 1992. The IOC then split them so each gets "
          "more attention and sponsors, and since Lillehammer 1994 they alternate every two years."),
         ([r"(1916|1940|1944)", r"(cancel\w*|postponed?) (\w+ ){0,3}(olympics|games)", r"world wars?"],
          "The Olympics have been canceled three times, all because of the World Wars: 1916 in Berlin, and 1940 and "
          "1944, planned for Tokyo and then Helsinki, and for London. Tokyo 2020 was the first to be postponed, by a "
          "year, because of COVID-19."),
         ([r"(how (heavy|much does)|weigh\w*) (\w+ ){0,4}medals?", r"medals? (weigh|weighs|weight)"],
          "Olympic medals usually weigh about 500 grams; the Paris 2024 golds weighed 529 grams, mostly silver with 6 "
          "grams of gold plating and a hexagon of iron from the Eiffel Tower set in the middle."),
         ([r"(how much|what) (do|does|did|will) (\w+ ){0,3}(get|earn|make|receive|win) (\w+ ){0,3}(medal|gold|winning)",
           r"prize money", r"(paid|money|cash|bonus) for (\w+ ){0,2}(a )?(medal|gold|winning)"],
          "The IOC pays nothing for a medal, but most countries do: the US gives $37,500 for a gold, and Singapore and "
          "Hong Kong pay several hundred thousand. At Paris 2024 World Athletics also paid each track and field "
          "champion $50,000."),
         ([r"how many (countries|nations|teams) (\w+ ){0,3}(compete|competed|take part|took part|participate|go|are "
           r"there)", r"how many (countries|nations) (are )?(in|at)"],
          "Athletes from more than 200 nations take part, plus the Refugee Olympic Team: Paris 2024 had 206 teams and "
          "about 10,500 athletes."),
         ([r"how many (athletes|competitors|olympians|people|players) (\w+ ){0,3}(compete|competed|take part|"
           r"participate|in|at|go)"],
          "About 10,500 athletes competed at the Paris 2024 Summer Olympics, from more than 200 nations, and roughly "
          "2,900 at the Milan Cortina 2026 Winter Games."),
         ([r"ancient (olympics|olympic games|games) like", r"like (at|in) the ancient"],
          "The ancient Olympics were a festival for Zeus at Olympia, held every four years from 776 BC: only freeborn "
          "Greek men competed, often naked, in running, wrestling, boxing, the pentathlon and chariot races, and "
          "winners got an olive wreath and lifelong fame."),
         ([r"(carry|carries|carrying|bear|bears|bearing|hold|holds) (\w+ ){0,2}flags?", r"flag ?bearers?"],
          "Each country picks its own flag bearers, usually a star or a veteran athlete, and since Tokyo 2020 teams "
          "have been encouraged to name a man and a woman to carry the flag together in the parade of nations."),
         ([r"bit(e|es|ing) (\w+ ){0,3}medals?"],
          "Mostly because photographers ask for the pose. The habit may come from traders biting gold coins to test "
          "them, since real gold is soft enough to dent, but today's gold medals are mostly silver anyway."),
         ([r"can (anyone|anybody|someone|amateurs|normal people|regular people) (compete|go|enter|participate|be)"],
          "No, not just anyone: you have to meet your sport's qualifying standard or ranking, be picked by your "
          "national Olympic committee and hold that country's citizenship. Amateurs and pros can both go, and some "
          "sports keep a few places for small nations."),
         ([r"(become|be) an olympi(an|c athlete)", r"(become|be) an athlete (in|at|for) the olympics"],
          "Choose a sport you love and can start young, join a club with good coaching and climb through regional "
          "and national competitions, where federations spot talent. Most Olympians train for ten years or more "
          "and qualify through world rankings or set standards."),
         ([r"why (are|is) (the )?(olympics|olympic games) (so )?(important|special|significant|a big deal)",
           r"importance of the olympics"],
          "The Olympics bring almost every country together in peaceful competition, show the best athletes on Earth "
          "and inspire millions of kids to take up sport, and they give small sports and small nations a global "
          "stage."),
         ([r"(cost|costs|expensive|price|benefits?|pros|good|worth it|money) (\w+ ){0,3}host\w*",
           r"host\w* (\w+ ){0,3}(cost|costs|expensive|benefits?|worth it|pay off)"],
          "Hosting is very expensive, often $10 billion or more and usually over budget, because of venues, "
          "transport and security. In return hosts get tourism, worldwide attention and new infrastructure, though "
          "several cities were left with empty stadiums afterward."),
         ([r"how long (do|does|will|is|are) (the )?(olympics|olympic games|games|summer olympics|winter olympics|"
           r"summer games|winter games)( last| go on| run| take)?"],
          "The Summer Olympics run for about 16 to 17 days from the opening to the closing ceremony, and the Winter "
          "Olympics about the same; the Paralympics follow about two weeks later and last around 12 days."),
         ([r"(highest|how high|how tall) (\w+ ){0,3}(diving board|diving boards|platform|platforms|dive)", r"diving boards?"],
          "Olympic divers compete from a 10 m platform and a 3 m springboard; the 10 m platform is the highest, about "
          "as tall as a three-story building, and divers hit the water at around 35 mph."),
         ([r"(how (big|long|deep|large|wide)|size of|dimensions of) (\w+ ){0,2}(olympic )?(size |sized )?(swimming )?"
           r"pools?"],
          "An Olympic-size pool is 50 m long and 25 m wide, with ten lanes and a depth of at least 2 m, and holds "
          "about 2.5 million liters, or 660,000 gallons, of water."),
     ]},
    {"id": "swimming",
     "facts": [
         ([r"fastest (\w+ ){0,3}(stroke|strokes|style|swim)", r"(stroke|strokes|style) (is|are) (the )?fastest"],
          "Freestyle, or front crawl, is the fastest stroke, which is why swimmers choose it in freestyle races, with "
          "butterfly second, backstroke third and breaststroke the slowest. Front crawl is also the most efficient "
          "for fitness laps."),
         ([r"slowest (\w+ ){0,3}(stroke|strokes|style)", r"(stroke|strokes|style) (is|are) (the )?slowest"],
          "Breaststroke is the slowest of the four racing strokes, since the arms and legs recover underwater, but "
          "it's the easiest to learn and lets you keep your head up to look around."),
         ([r"(hardest|most difficult|toughest) (\w+ ){0,3}(stroke|strokes|style)",
           r"(stroke|strokes|style) (is|are) (the )?(hardest|most difficult|toughest)"],
          "Butterfly is usually called the hardest stroke: it takes strong shoulders, a two-beat dolphin kick and "
          "precise timing to keep the body rolling forward, so most swimmers learn it last."),
         ([r"(easiest|simplest) (\w+ ){0,3}(stroke|strokes|style)", r"(stroke|strokes|style) (is|are) (the )?(easiest|simplest)"],
          "Breaststroke is usually the easiest stroke for beginners, since you can keep your head above water, with "
          "backstroke a close second because breathing is never a problem. Freestyle comes next, once you can "
          "breathe to the side."),
         ([r"longest (\w+ ){0,3}(race|races|event|events|distance)"],
          "The longest Olympic pool race is the 1500 m freestyle, 30 lengths of a 50 m pool, and the 10 km marathon "
          "swim in open water is the longest swim of all."),
         ([r"shortest (\w+ ){0,3}(race|races|event|events|distance)"],
          "The 50 m freestyle, a single length of an Olympic pool, is the shortest swimming race, over in about 21 "
          "seconds for the best men."),
     ]},
    {"id": "archery",
     "facts": [
         ([r"(what|how) (is )?(the )?(\w+ ){0,2}(distance|far)", r"how far (away )?(is|are) the targets?"],
          "Olympic archers shoot recurve bows at targets 70 meters away; the target face is 122 cm across, and its "
          "12.2 cm gold center scores 10 points."),
     ]},
    {"id": "track",
     "facts": [
         ([r"race ?walk\w*", r"racewalk\w*"],
          "Olympic race walking is 20 km for men and women, after the 50 km race was dropped, and Paris 2024 added a "
          "mixed marathon relay. Walkers must keep one foot on the ground and the front leg straight."),
     ]},
]
