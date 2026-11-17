"""Big events and other sports: the Olympics, Paralympics, the FIFA World Cup, Formula 1, NASCAR,
horse racing, esports and fantasy sports. Format in pybot/modules/sports.py. Entries with
"event": True are multi-sport events; a sport named with them ("Olympic swimming") answers first."""

SPORTS = [
    {"id": "olympics", "event": True,
     "names": ["olympics", "olympic games", "olympic", "summer olympics", "summer games", "olympian", "olympians"],
     "not": ["special olympics", "paralympic", "paralympics", "olympic lifting", "olympic weightlifting lifts",
             "olympic size pool", "olympic sized"],
     "overview": "The Olympic Games are the world's biggest multi-sport event: the Summer Games, with over 10,000 "
                 "athletes in more than 30 sports, and the Winter Games are each held every four years, two years apart. "
                 "The modern Olympics began in Athens in 1896, reviving the ancient Greek games.",
     "qualify": "Each sport has its own Olympic qualifying system: world rankings, qualifying times or marks, or "
                 "continental qualifying tournaments for team sports. National Olympic committees then pick their team, and "
                 "most countries can enter only a few athletes per event, often up to three.",
     "paid": "The IOC doesn't pay athletes for competing, but many countries give medal bonuses (Team USA pays $37,500 "
                 "for gold), World Athletics paid $50,000 to each track and field champion at Paris 2024, and most Olympians "
                 "earn from sponsors, national funding or pro careers.",
     "origin": "The ancient Olympics were held at Olympia in Greece from 776 BC until about AD 393, in honor of Zeus. "
               "Frenchman Pierre de Coubertin revived them, the first modern Games were held in Athens in 1896, and the "
               "first Winter Olympics followed in Chamonix, France, in 1924.",
     "records": "Michael Phelps holds the records for the most Olympic medals, 28, and the most golds, 23, all in "
                "swimming. Larisa Latynina, a Soviet gymnast, won the most medals by a woman, 18, and Katie Ledecky and "
                "Latynina share the women's record of nine golds.",
     "frequency": "The Summer and Winter Olympics are each held every four years, staggered two years apart, so there's "
                  "an Olympics every two years. Paris hosted the 2024 Summer Games, Milan and Cortina d'Ampezzo the 2026 "
                  "Winter Games, and Los Angeles hosts the next Summer Games in 2028.",
     "host": "The next Summer Olympics are in Los Angeles in 2028, followed by the Winter Games in the French Alps in "
             "2030 and the Summer Games in Brisbane, Australia, in 2032; Salt Lake City is set for the 2034 Winter "
             "Games. Paris hosted in 2024 and Milan-Cortina in 2026.",
     "controversy": "Yes, quite a few. The US-led boycott of the 1980 Moscow Games over the Soviet invasion of "
                    "Afghanistan, the Soviet bloc's boycott of Los Angeles 1984, the 1972 Munich hostage attack, Ben "
                    "Johnson's 1988 steroid scandal and Russia's state-run doping at Sochi 2014 are among the best known.",
     "teams": "The United States has won the most Olympic medals by far, more than 2,500 at the Summer Games alone, and "
              "it topped the Paris 2024 medal table with 126 medals and 40 golds, level with China on golds. Norway "
              "has the most Winter Olympic medals.",
     "sports_list": "The Summer Olympics have over 30 sports, led by athletics (track and field), swimming and "
                    "gymnastics, plus team sports like basketball, soccer, volleyball, handball, hockey and rugby sevens, "
                    "combat sports like boxing, judo, wrestling and taekwondo, and newer events like skateboarding, "
                    "surfing and sport climbing.",
     "famous": "Famous Olympians include Michael Phelps (23 golds in swimming), Usain Bolt (eight sprint golds), Simone "
               "Biles (the most decorated gymnast), Jesse Owens (four golds at Berlin 1936), Carl Lewis, Nadia "
               "Comaneci, Larisa Latynina and Paavo Nurmi.",
     "made_of": "Olympic gold medals are mostly silver: they must be at least 92.5% silver, plated with about 6 grams of "
                "gold. Silver medals are sterling silver, and bronze medals are mostly copper. The last solid gold "
                "medals were awarded in 1912.",
     "popular": "The most-watched Summer Olympic sports are usually gymnastics, swimming, track and field, basketball "
                "and soccer, and in the Winter Games figure skating, alpine skiing and ice hockey. Billions of people "
                "watch some part of each Summer Games.",
     "watch": "In the US, NBC holds the Olympic rights, showing events on NBC, its cable channels and the Peacock "
              "streaming service, which carries every event live. In other countries, a national broadcaster or a "
              "pay service holds the rights.",
     "skills": [
         ([r"rings", r"symbol", r"logo"],
          "The five interlocking Olympic rings, designed by Pierre de Coubertin in 1913, stand for the five inhabited "
          "continents joined by the Games. Their colors, blue, yellow, black, green and red on a white background, "
          "were chosen because every nation's flag at the time had at least one of them."),
         ([r"torch", r"flame"],
          "The Olympic flame is lit at Olympia in Greece months before each Games using the sun's rays and a curved "
          "mirror, then carried by thousands of torchbearers in a relay to the host city, where it lights the cauldron "
          "at the opening ceremony. The torch relay began at Berlin 1936."),
         ([r"motto"],
          "The Olympic motto is 'Citius, Altius, Fortius', Latin for faster, higher, stronger, and in 2021 the IOC added "
          "'Communiter', together."),
     ],
     "age": "There's no general minimum age for the Olympics, but each sport sets its own: gymnasts must turn 16 in the "
            "Olympic year, for example. Competitors have ranged from about 10 to over 70 in the Games' history.",
    },

    {"id": "winter_olympics", "event": True, "parent": "olympics",
     "names": ["winter olympics", "winter olympic games", "winter games", "winter olympic"],
     "overview": "The Winter Olympics are held every four years, two years after each Summer Games, with sports on snow and "
                 "ice: alpine and cross-country skiing, ski jumping, snowboarding, biathlon, figure and speed skating, "
                 "ice hockey, curling, bobsled, luge and skeleton. The first were held in Chamonix, France, in 1924.",
     "sports_list": "The Winter Olympics include alpine skiing, cross-country skiing, ski jumping, Nordic combined, "
                    "freestyle skiing, snowboarding and biathlon on snow, and figure skating, speed skating, short track, "
                    "ice hockey and curling on ice, plus the sliding sports bobsled, luge and skeleton. Ski mountaineering "
                    "joined in 2026.",
     "origin": "The first Winter Olympics were held in Chamonix, France, in 1924, though figure skating and ice hockey "
               "had already appeared at the Summer Games. Until 1992 they were held in the same year as the Summer "
               "Games; since 1994 they have alternated, two years apart.",
     "host": "Milan and Cortina d'Ampezzo in Italy hosted the 2026 Winter Olympics, and next come the French Alps in 2030 "
             "and Salt Lake City in 2034.",
     "teams": "Norway has won the most Winter Olympic medals of any country, thanks above all to cross-country skiing and "
              "biathlon, ahead of the United States and Germany.",
    },

    {"id": "paralympics", "event": True,
     "names": ["paralympics", "paralympic", "paralympic games", "paralympian", "paralympians"],
     "overview": "The Paralympic Games are the major international multi-sport event for athletes with physical, visual "
                 "or intellectual impairments, held right after the Olympics in the same host city. Sports include "
                 "wheelchair basketball, para swimming, para athletics and goalball.",
     "origin": "The Paralympics grew from the 1948 Stoke Mandeville Games, which Dr Ludwig Guttmann organized in England "
               "for World War II veterans with spinal injuries. The first Paralympic Games were held in Rome in 1960, "
               "and the first Winter Paralympics in Sweden in 1976.",
     "records": "American swimmer Trischa Zorn holds the Paralympic record with 55 medals, 41 of them gold, won from 1980 "
                "to 2004.",
     "host": "The next Summer Paralympics are in Los Angeles in 2028, after Paris in 2024, and they're always held in the "
             "Olympic host city a couple of weeks after the Olympics.",
    },

    {"id": "world_cup", "event": True,
     "names": ["world cup", "fifa world cup", "world cups"],
     "not": ["rugby", "cricket", "ski", "skiing", "club world cup", "women's world cup", "womens world cup",
             "t20", "hockey world cup", "basketball world cup"],
     "overview": "The FIFA World Cup is the world's biggest single-sport event: national men's soccer teams qualify over "
                 "about three years, and the finals tournament, held every four years, lasts about a month. From 2026 it "
                 "has 48 teams, up from 32.",
     "origin": "The first FIFA World Cup was held in Uruguay in 1930, and the hosts won it, beating Argentina 4-2 in the "
               "final. It has been played every four years since, except in 1942 and 1946 because of World War II.",
     "records": "Brazil has won the most World Cups, five (1958, 1962, 1970, 1994 and 2002), followed by Germany and "
                "Italy with four each and Argentina with three. Germany's Miroslav Klose scored the most World Cup goals, "
                "16, and Lionel Messi has played the most World Cup matches.",
     "teams": "Brazil has won the most World Cups, five (1958, 1962, 1970, 1994 and 2002), followed by Germany and Italy "
              "with four each, Argentina with three, and France and Uruguay with two.",
     "frequency": "The World Cup is held every four years, with qualifying in the years between. The finals last about a "
                  "month, usually in June and July, though Qatar's 2022 edition was played in November and December.",
     "host": "The 2026 World Cup is shared by the United States, Canada and Mexico, the first with 48 teams; 2030 goes "
             "to Spain, Portugal and Morocco, with three centenary games in Uruguay, Argentina and Paraguay, and 2034 to "
             "Saudi Arabia.",
     "format": "The finals last about a month: from 2026, 48 teams play in 12 groups of four, the top two in each group "
               "and the eight best third-placed teams go into a 32-team knockout round, and the winner plays eight "
               "matches in all.",
     "controversy": "The biggest controversies include Maradona's Hand of God goal in 1986, the 2015 FIFA corruption "
                    "scandal that brought down Sepp Blatter, and the awarding of the 2022 tournament to Qatar, criticized "
                    "over the treatment of migrant workers.",
    },

    {"id": "womens_world_cup", "event": True,
     "names": ["women's world cup", "womens world cup", "fifa women's world cup"],
     "overview": "The FIFA Women's World Cup has been held every four years since 1991. The United States has won it a "
                 "record four times (1991, 1999, 2015 and 2019), and Spain won the 2023 tournament in Australia and New "
                 "Zealand; Brazil hosts in 2027.",
     "records": "The United States has won the most Women's World Cups, four, and Brazil's Marta has scored the most "
                "goals at World Cups, 17, more than any man or woman.",
     "host": "Brazil hosts the 2027 Women's World Cup, the first in South America, after Australia and New Zealand in "
             "2023, and the US, Mexico, Costa Rica and Jamaica are set to host in 2031.",
    },

    {"id": "formula1",
     "names": ["formula 1", "formula one", "f1", "grand prix", "grands prix"],
     "not": ["f1 visa", "f1 key", "f1 student"],
     "overview": "Formula 1 is the top level of single-seater motor racing: teams of two drivers race purpose-built "
                 "cars at over 300 km/h (about 200 mph) in about 24 Grands Prix around the world each season. Points "
                 "from each race decide the drivers' and constructors' world championships.",
     "scoring": "The top 10 finishers in each Grand Prix score points: 25 for a win, then 18, 15, 12, 10, 8, 6, 4, 2 "
                "and 1. Sprint races give points to the top eight, and the driver and team with the most points at the "
                "end of the season are champions.",
     "format": "A Grand Prix weekend has practice sessions, qualifying on Saturday to set the starting grid and the race "
               "on Sunday, about 305 km (190 miles), which usually takes 1.5 to 2 hours. Some weekends add a shorter "
               "Saturday sprint race.",
     "rules": "Cars must meet strict technical rules on size, weight, engines and aerodynamics, and teams are limited "
              "by a budget cap. In dry races each car must use two different tire compounds, so every driver makes at "
              "least one pit stop, and flags and the safety car control the race.",
     "goat": "Lewis Hamilton and Michael Schumacher share the record of seven world championships, and Hamilton holds "
             "the records for most wins (105) and pole positions (104). Ayrton Senna, Juan Manuel Fangio and four-time "
             "champion Max Verstappen are also among the greatest.",
     "records": "Lewis Hamilton and Michael Schumacher share the record of seven Formula 1 world championships, and "
                "Hamilton also has the most race wins (105) and pole positions (104). Max Verstappen won a record 19 "
                "races in a single season, 2023.",
     "teams": "Ferrari is the most successful F1 team, with the most race wins and 16 constructors' titles, followed by "
              "McLaren, Williams and Mercedes, which won eight titles in a row from 2014 to 2021.",
     "origin": "Grand Prix racing began in France in 1906, and the Formula 1 World Championship started in 1950 with the "
               "British Grand Prix at Silverstone, won by Giuseppe Farina. Ferrari is the only team to have raced in "
               "every season since.",
     "popular": "Formula 1 is one of the world's most-watched sports, strongest in Europe, Latin America and the Middle "
                "East, and it has grown fast in the US since the Netflix series Drive to Survive, with races in Miami, "
                "Austin and Las Vegas.",
     "beginner": "To follow F1, pick a driver or team to root for, learn the basics (qualifying sets the grid, tire "
                 "strategy and pit stops decide many races, points go to the top 10), and watch a season of Drive to "
                 "Survive. To drive, everyone starts in karting, usually as a child.",
    },

    {"id": "nascar",
     "names": ["nascar", "stock car racing", "daytona 500"],
     "overview": "NASCAR is America's top stock-car racing series: 36 races a season, mostly on oval tracks, with about 40 "
                 "cars running close together at up to about 200 mph. The Daytona 500, held each February, is its "
                 "biggest race.",
     "goat": "Richard Petty, The King, won a record 200 NASCAR Cup races and seven championships, a title count matched "
             "by Dale Earnhardt and Jimmie Johnson. Jeff Gordon and David Pearson are also among the greats.",
     "origin": "NASCAR was founded in 1948 by Bill France Sr. in Daytona Beach, Florida, and it grew out of Southern "
               "moonshine runners who souped up their cars to outrun the police. The first Daytona 500 was held in "
               "1959.",
     "popular": "NASCAR is one of the most-watched sports in the US, especially in the South and Midwest, and the "
                "Daytona 500 draws millions of TV viewers each February.",
    },

    {"id": "horse_racing",
     "names": ["horse racing", "horse race", "horse races", "kentucky derby", "triple crown", "preakness",
               "belmont stakes", "jockey", "jockeys", "thoroughbred", "thoroughbreds", "royal ascot", "grand national"],
     "overview": "Horse racing pits thoroughbreds ridden by jockeys against each other over set distances, on dirt, grass "
                 "or synthetic tracks. America's Triple Crown is the Kentucky Derby, the Preakness Stakes and the "
                 "Belmont Stakes, and Britain's biggest races include the Grand National and Royal Ascot.",
     "origin": "Horse racing is one of the oldest sports, held in ancient Greece and Rome, and modern thoroughbred "
               "racing took shape in England in the 1600s and 1700s. The Kentucky Derby, first run in 1875, is the "
               "oldest continuous sporting event in the US.",
     "goat": "Secretariat is usually named the greatest racehorse ever: he won the 1973 Triple Crown, setting records in "
             "all three races that still stand, including winning the Belmont Stakes by 31 lengths.",
     "events": "The Kentucky Derby, run at Churchill Downs in Louisville on the first Saturday in May, is America's most "
               "famous race and the first leg of the Triple Crown, followed by the Preakness and the Belmont Stakes. "
               "The Breeders' Cup, Royal Ascot, the Grand National and the Melbourne Cup are other big races.",
     "records": "Only 13 horses have won the US Triple Crown, most recently American Pharoah in 2015 and Justify in 2018, "
                "and Secretariat still holds the fastest times in all three races from 1973.",
    },

    {"id": "esports",
     "names": ["esports", "e sports", "esport", "competitive gaming", "pro gaming", "pro gamer", "pro gamers",
               "professional gamer", "professional gamers", "professional gaming", "professional video gamer"],
     "overview": "Esports are organized video game competitions, where pro players and teams compete in games like League "
                 "of Legends, Counter-Strike 2, Valorant, Dota 2 and Fortnite for big prize pools. Major tournaments "
                 "fill arenas and draw millions of online viewers.",
     "real": "Many people count esports as real sports: pro players train for hours a day, play in organized leagues "
             "and tournaments with coaches and big prize money, and many US colleges give esports scholarships. Critics "
             "argue they lack the physical exertion of traditional sports, so it's still debated.",
     "popular": "Yes, esports are very popular, with hundreds of millions of fans worldwide, especially in South Korea, "
                "China, the US and Europe. The League of Legends World Championship is one of the most-watched events "
                "online.",
     "beginner": "Pick one game you love and get really good at it: play ranked matches, study pro streams and VODs, "
                 "join a team or a school esports club and enter amateur tournaments. Few players go pro, so keep it "
                 "fun and balance it with sleep and exercise.",
     "events": "The biggest esports events are the League of Legends World Championship (Worlds), the most-watched of "
               "all, Dota 2's The International, the Counter-Strike Majors, Valorant Champions and the Esports World "
               "Cup in Riyadh, which has the largest total prize pool, over $70 million.",
     "watch": "Most esports stream free on Twitch and YouTube, on official channels like LoL Esports, ESL, BLAST and "
              "Valorant Esports, and big finals also fill arenas you can buy tickets for. Liquipedia lists the "
              "schedules and results for every game.",
     "go_pro": "Pick one game and climb to the top of its ranked ladder, where scouts look, then play amateur, college "
               "and online cups, stream or post clips to get noticed, and find teams and tryouts through the game's "
               "Discord communities. Very few players make a living, so keep school or work going alongside.",
     "teams": "The best-known esports teams are T1, home of League of Legends legend Faker, Natus Vincere (NAVI), Team "
              "Vitality, G2 Esports, Fnatic, Team Liquid, FaZe Clan, Cloud9 and Team Spirit.",
     "famous": "Famous esports players include Faker (League of Legends), s1mple and ZywOo (Counter-Strike), N0tail "
               "(Dota 2, a two-time The International winner), Bugha (the 2019 Fortnite World Cup champion) and TenZ "
               "(Valorant), and Ninja is the best-known gaming streamer.",
     "goat": "Faker, T1's League of Legends star, is widely called the greatest esports player ever, with more world "
             "titles than anyone since his first in 2013; s1mple is the usual pick as the greatest in Counter-Strike.",
     "origin": "Esports began with a 1972 Spacewar! contest at Stanford, and Atari's 1980 Space Invaders Championship "
               "drew 10,000 players. Pro gaming took off in South Korea around 2000 with StarCraft, and Twitch "
               "streaming from 2011 turned it into a global industry.",
     "scholarship": "Yes, hundreds of US colleges now have varsity esports teams, and many offer scholarships, often a "
                    "few thousand dollars a year and sometimes more; Robert Morris University started the first in "
                    "2014. NACE, the National Association of Collegiate Esports, lists member schools.",
     "age": "Most pro leagues set a minimum age of 16 to 18 (League of Legends pro play starts at 17), but players "
            "compete much younger in amateur, high school and online leagues.",
     "tickets": "Tickets for big esports events go on sale on the organizer's site, usually through Ticketmaster or AXS, "
                "and arena finals often sell out fast, while early group-stage days are cheaper and easier to get.",
    },

    {"id": "collectibles",
     "names": ["baseball card", "baseball cards", "sports card", "sports cards", "trading card", "trading cards",
               "rookie card", "rookie cards", "sports memorabilia", "memorabilia", "autograph", "autographs",
               "autographed", "signed jersey", "signed ball", "signed baseball", "game worn", "game used"],
     "overview": "The most valuable sports collectibles are rare trading cards, like the T206 Honus Wagner and the 1952 "
                 "Topps Mickey Mantle, which have sold for millions, plus game-worn jerseys, signed balls and "
                 "championship rings. Condition, rarity and authentication drive the price.",
     "skills": [
         ([r"autograph\w*", r"(real|fake|authentic|genuine|forged)", r"signed"],
          "Trust only autographs authenticated by PSA/DNA, JSA or Beckett, with a sticker or certificate you can look "
          "up online; a signing you saw yourself, with a photo, is safest. Be wary of cheap 'certificates of "
          "authenticity' from the seller, and look for natural, varying pen pressure rather than perfect copies."),
         ([r"(worth|value|valuable|price|sell|selling)", r"grad(e|ed|ing)"],
          "A card's value depends on the player, rarity, age and above all condition. Check recent sold prices on eBay "
          "or price guides like PSA's, and have valuable cards graded by PSA, Beckett or SGC, since a top grade can be "
          "worth many times an ungraded card. Rookie cards of stars and rare short prints are the most wanted."),
     ]},

    {"id": "chess",
     "names": ["chess"],
     "overview": "Chess is a strategy board game for two players on a 64-square board, where the goal is to checkmate the "
                 "opponent's king. It's played by hundreds of millions of people, and the world championship dates "
                 "back to 1886.",
     "real": "Chess is recognized as a sport by the International Olympic Committee and more than 100 countries, with "
             "FIDE as its world governing body, though it has never been in the Olympics. Whether it's truly a sport is "
             "debated, since it tests the mind rather than the body.",
    },

    {"id": "cheerleading",
     "names": ["cheerleading", "cheerleader", "cheerleaders", "competitive cheer", "cheer team", "cheer squad"],
     "overview": "Cheerleading began as crowd-leading at American college football games in the 1880s and is now also a "
                 "competitive sport, with teams judged on stunts, tumbling, jumps and dance in a two-and-a-half-minute "
                 "routine.",
     "real": "Competitive cheerleading is widely considered a sport: teams train year-round on difficult stunts, tumbling "
             "and pyramids, compete for titles, and the IOC gave the international federation full recognition in 2021. "
             "It also has one of the highest rates of catastrophic injuries among women's sports.",
    },

    {"id": "fantasy_sports",
     "names": ["fantasy football", "fantasy league", "fantasy leagues", "fantasy sports", "fantasy basketball",
               "fantasy baseball", "fantasy hockey", "fantasy team"],
     "overview": "In fantasy sports, you draft a team of real players and score points based on how they perform in real "
                 "games each week, like yards and touchdowns in fantasy football. You play head-to-head against others "
                 "in your league, and the best record makes the playoffs.",
     "rules": "Before the season your league holds a draft where each manager picks real players for their roster. "
              "Each week you set a lineup, usually a quarterback, two running backs, two or three wide receivers, a "
              "tight end, a flex, a kicker and a defense, and earn points from their real stats.",
     "draft": "In a fantasy draft, managers take turns picking real players, usually in a snake order that reverses each "
              "round. Take reliable running backs and wide receivers early, a top quarterback by the middle rounds, and "
              "leave kickers and defenses for the last two rounds; rankings from ESPN or FantasyPros help.",
     "beginner": "For your first fantasy football season, join a free league on ESPN, Yahoo or Sleeper, use the draft "
                 "rankings, and take running backs and wide receivers early, leaving kickers and defense for the last "
                 "rounds. Check injuries and set your lineup every week.",
     "scoring": "In standard fantasy football scoring, players get 1 point per 10 rushing or receiving yards, 1 per 25 "
                "passing yards, 6 per rushing or receiving touchdown and 4 per passing touchdown, minus 2 for an "
                "interception. PPR leagues also give 1 point per catch.",
    },
]
