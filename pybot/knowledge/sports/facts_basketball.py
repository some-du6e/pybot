"""Basketball facts: one narrow fact per row, matched on the ask clause before the broad cells
(records, origin, teams) that would bury or miss it. Rows are (regexes, answer); the first row
that matches wins, so narrow rows go first. Format in pybot/modules/sports.py."""

SPORTS = [
    {"id": "basketball",
     "facts": [
         ([r"tallest"],
          "The tallest players in NBA history are Gheorghe Muresan and Manute Bol, both 7 feet 7 inches, and today's "
          "giants include Victor Wembanyama and Zach Edey at around 7 feet 4. The average NBA player is about 6 feet "
          "6."),
         ([r"shortest (\w+ ){0,2}(player|players|person|guy|man|nba|ever|of all time)"],
          "Muggsy Bogues, at 5 feet 3 inches, is the shortest player in NBA history, and he lasted 14 seasons as a "
          "quick, pesky point guard. Earl Boykins (5 feet 5) and Spud Webb (5 feet 7), who won the 1986 dunk "
          "contest, also thrived."),
         ([r"average (height|size)", r"how tall (is|are) (the |an |a )?(average|typical|most)"],
          "The average NBA player is about 6 feet 6 inches tall, and centers average close to 7 feet, while WNBA "
          "players average about 6 feet."),
         ([r"why (are|is|do) (\w+ ){0,3}(so tall|tall)", r"why (\w+ ){0,3}(height|tall) (matter|important|help)"],
          "Height is a huge edge in basketball: the rim is 10 feet up, so tall players shoot over defenders, block "
          "shots and grab rebounds more easily, and long arms help too. That's why the average NBA player is about 6 "
          "feet 6."),
         ([r"(grow|get|make (me|you|him|her|them|kids?|children) )taller", r"(increase|boost) (my |your )?height",
           r"help (\w+ ){0,2}grow"],
          "No, basketball won't make you taller: height is mostly set by your genes, and the game just attracts tall "
          "people. It does build strong bones, posture and fitness while you're growing, and good sleep and food "
          "help you reach your full height."),
         ([r"youngest (?!age)(\w+ ){0,2}(player|players|person|rookie|ever|athlete|draft pick|mvp|in the nba|of all time)"],
          "The youngest player ever in an NBA game was Andrew Bynum, at 18 years and 6 days in 2005. Since 2006 "
          "players have had to be 19 to enter the league, so that record should stand."),
         ([r"oldest (\w+ )?(player|players|person|man|guy|athlete)", r"oldest ever to play"],
          "The oldest player in NBA history is Nat Hickey, a coach who put himself into a 1948 game two days before "
          "turning 46. In the modern era Vince Carter played until 43, retiring in 2020 after 22 seasons."),
         ([r"most seasons", r"longest career", r"played the longest", r"played (the )?most years"],
          "Vince Carter played a record 22 NBA seasons, from 1998 to 2020, and LeBron James matched him in 2024-25 "
          "and passed him by starting a 23rd season in 2025-26."),
         ([r"oldest (nba |basketball )?(team|teams|franchise|franchises|club)"],
          "The Boston Celtics, New York Knicks and Golden State Warriors, who started out in Philadelphia, are the "
          "only teams left from the league's first season in 1946, and the Celtics and Knicks still play in their "
          "original cities."),
         ([r"(when|how) (was|did) (the )?(nba|league) (start|begin|form|founded|created|get started)",
           r"(nba|league) (was )?(founded|formed|created|started|began)"],
          "The NBA was founded on June 6, 1946, in New York as the Basketball Association of America, and took the "
          "name National Basketball Association in 1949 after merging with the rival NBL."),
         ([r"(won|win|winner of|champions? of) the (very )?first (nba |baa )?(championship|title|finals|final)",
           r"first (nba |baa )?(championship|title|champions?)"],
          "The Philadelphia Warriors won the first championship of the BAA, the league that became the NBA, in 1947, "
          "and the Minneapolis Lakers, led by George Mikan, won the first title under the NBA name in 1950."),
         ([r"first (african american|black)", r"(break|broke) the color (line|barrier)"],
          "Earl Lloyd became the first African American to play in an NBA game, on October 31, 1950, the same season "
          "Chuck Cooper became the first drafted and Nat Clifton the first to sign an NBA contract."),
         ([r"most (\w+ )?(mvps?|mvp awards|most valuable player awards)", r"(mvps?|mvp awards) (record|ever)"],
          "Kareem Abdul-Jabbar won a record six NBA MVP awards, with Michael Jordan and Bill Russell next on five. "
          "For Finals MVPs, Jordan holds the record with six, and LeBron James has four."),
         ([r"most (\w+ )?(rings|championships|titles) (as a player|by a player|of any player)",
           r"(player|who) (has|have|had|won) (won )?the most (\w+ )?(rings|championships|titles)",
           r"who (has|have) the most (\w+ )?(rings|championships)"],
          "Bill Russell won the most NBA championships as a player, 11 in 13 seasons with the Boston Celtics from "
          "1957 to 1969, and teammate Sam Jones won 10. As a team, the Celtics have won the most too."),
         ([r"most (career )?(three|3)s", r"most (career )?(three|3) (pointers|point shots|point field goals)",
           r"(three|3) point record", r"(threes|three pointers|3 pointers) record"],
          "Stephen Curry holds the NBA record for career three-pointers: he passed Ray Allen's 2,973 in 2021 and "
          "became the first to make 4,000 in 2025. He also set the single-season record, 402, in 2015-16."),
         ([r"most (career )?triple doubles", r"triple doubles? record"],
          "Russell Westbrook holds the NBA record for career triple-doubles, passing Oscar Robertson's 181 in 2021 and "
          "going on past 200, and Nikola Jokic is the modern master of them."),
         ([r"most all ?star (appearances|selections|games|nods)", r"all ?star (record|appearances record)"],
          "LeBron James holds the record for NBA All-Star selections, well past Kareem Abdul-Jabbar's 19, and he "
          "started his streak as a 21-year-old in 2005."),
         ([r"(highest|best) (career )?free throw (percentage|shooter|shooting)", r"best free throw shooter"],
          "Stephen Curry has the best career free throw percentage in NBA history, about 91%, just ahead of Steve "
          "Nash, and he also holds the career three-point record."),
         ([r"longest (championship |title )?drought", r"(gone|waited) the longest (without|for) a (championship|title)"],
          "The Sacramento Kings have the NBA's longest title drought: their only championship came in 1951, when they "
          "were the Rochester Royals."),
         ([r"most watched (nba |basketball )?(game|games|finals)", r"(biggest|largest) (tv )?audience"],
          "The most-watched NBA game in the US is Game 6 of the 1998 Finals, Michael Jordan's last title-winning shot "
          "with the Bulls, seen by about 36 million people."),
         ([r"(city|cities) (has|have|with) the most (nba |basketball )?teams"],
          "Los Angeles and New York each have two NBA teams, the Lakers and Clippers and the Knicks and Brooklyn Nets; "
          "every other NBA city has one."),
         ([r"most (career )?rebounds"],
          "Wilt Chamberlain holds the NBA rebounding records: 23,924 in his career and 55 in a single game, against "
          "Bill Russell's Celtics in 1960. Russell is second with 21,620."),
         ([r"most (career )?assists"],
          "John Stockton holds the NBA record for career assists, 15,806, along with the steals record, 3,265, from "
          "19 seasons with the Utah Jazz. Chris Paul is second in assists."),
         ([r"most (career )?steals"],
          "John Stockton holds the NBA record for career steals, 3,265, and for assists, 15,806."),
         ([r"most (career )?(blocks|blocked shots)"],
          "Hakeem Olajuwon holds the NBA record for career blocked shots, 3,830, and Elmore Smith shares the "
          "single-game record of 17."),
         ([r"(biggest|largest|greatest) comeback"],
          "The biggest comeback in NBA history is 36 points: the Utah Jazz rallied from 36 down to beat the Denver "
          "Nuggets in 1996. The most famous is Cleveland's rally from 3-1 down against the 73-win Warriors in the "
          "2016 Finals."),
         ([r"(longest|biggest|most) (\w+ )?(winning streak|win streak|consecutive wins|wins in a row)",
           r"best (regular )?season record", r"most wins in a (regular )?season", r"best record (ever|of all time)"],
          "The 1971-72 Los Angeles Lakers won a record 33 games in a row, and the 2015-16 Golden State Warriors set "
          "the best regular-season record, 73-9, one better than Michael Jordan's 1995-96 Bulls."),
         ([r"most famous (shot|shots|basket|play|moment|moments)", r"(greatest|best) (shot|shots|buzzer beaters?) "
           r"(ever|of all time|in history)"],
          "Michael Jordan has the two most famous shots: The Shot, his buzzer-beater over Craig Ehlo in the 1989 "
          "playoffs, and his title-winning jumper over Bryon Russell in the 1998 Finals. Ray Allen's corner three in "
          "the 2013 Finals is right up there."),
         ([r"most popular (nba |basketball )?(team|teams|franchise|franchises|club)", r"most fans",
           r"biggest (fan ?base|following)", r"(team|teams) (has|have|with) the (most|biggest) (fans|following)"],
          "The Los Angeles Lakers have the biggest following in the world, built on legends from Magic Johnson to "
          "Kobe Bryant and LeBron James, with the Golden State Warriors, Boston Celtics and Chicago Bulls close "
          "behind."),
         ([r"(best|strongest|top|most successful) (\w+ ){0,2}(country|countries|nation|nations|team|teams) in europe",
           r"europe(an)? (\w+ ){0,2}(powers?|powerhouses?|best|strongest|countries|nations)"],
          "Serbia, Spain, France, Lithuania, Greece and Germany are Europe's basketball powers: Spain has won "
          "EuroBasket four times since 2009, and Germany won the 2023 World Cup. Real Madrid and Barcelona lead the "
          "club game."),
         ([r"(which|what) (country|countries|nation|nations) (is|are|has|have) (the )?(best|strongest|most successful)",
           r"best (basketball )?(country|countries|nation|nations)", r"(country|countries|nation|nations) (are |is )?"
           r"(best|good|great|strongest) at"],
          "The United States is by far the strongest basketball nation, with 17 Olympic men's golds, including five "
          "in a row through Paris 2024. Serbia, Spain, France, Canada and Argentina come next, and Germany won the "
          "2023 World Cup."),
         ([r"most important position"],
          "Many coaches would say point guard: the point guard runs the offense, sets up teammates and acts as a "
          "coach on the floor. The center matters most on defense, protecting the rim and rebounding."),
         ([r"most important (skill|thing to learn|fundamental)"],
          "Shooting is usually called the most important skill in today's game, since threes and free throws decide "
          "so many games, but ball handling and defense come close: a player who can dribble with both hands and "
          "guard their man always finds minutes."),
         ([r"highest paid", r"(paid|earns?|makes?) the most( money)?", r"richest", r"net worth", r"biggest contract"],
          "Stephen Curry has been the NBA's top earner in recent seasons at well over $50 million a year, and "
          "Michael Jordan, worth about $3 billion thanks mostly to the Air Jordan brand, is by far the richest player "
          "ever."),
         ([r"timeouts?"],
          "Each NBA team gets seven timeouts a game, with no more than four in the fourth quarter and two in the last "
          "three minutes, plus two more in each overtime."),
         ([r"overtime", r"\bot\b"],
          "If an NBA game is tied after four quarters, the teams play five-minute overtime periods until one is ahead "
          "at the end of one; college and FIBA games also play five-minute overtimes."),
         ([r"playoffs? (work|format|system)", r"how (do|does) (the )?(nba )?playoffs", r"play ?in( tournament)?",
           r"how many teams (make|get into|go to|qualify for) the playoffs", r"(qualify|make it) (for|to|into) the playoffs"],
          "Sixteen NBA teams make the playoffs, eight from each conference: the top six seeds qualify directly and "
          "seeds 7 to 10 play the Play-In Tournament for the last two spots. Every round is best-of-seven, and the "
          "conference champions meet in the Finals in June."),
         ([r"why (is|are) (a |the )?(basketball|basketballs|ball|balls) orange", r"orange"],
          "Basketballs are orange so they're easy to see: early balls were brown and hard to follow, so in the late "
          "1950s Butler coach Tony Hinkle worked with Spalding on an orange ball that players and fans could track, "
          "and it caught on."),
         ([r"arm sleeves?", r"shooting sleeves?", r"compression sleeves?", r"(wear|wearing) (a |one |the |those )?sleeves?"],
          "Players wear arm sleeves mostly for comfort and habit: the compression keeps the shooting arm warm, may "
          "ease soreness and soaks up sweat, though proof that it improves shooting is thin. Allen Iverson made them "
          "popular after wearing one for an elbow injury in 2001."),
         ([r"ankle braces?", r"brace (my|your) ankles?", r"tape (my|your) ankles?"],
          "Yes, if you've sprained an ankle before: lace-up braces or tape cut the risk of another sprain by about "
          "half or more. With healthy ankles, balance and strength work, like single-leg stands and calf raises, "
          "protects them just as well."),
         ([r"clean (my |a |the |your )?(basketball|ball)", r"(basketball|ball) (is )?dirty", r"wash (my |a |the )?ball"],
          "Wipe it with a damp cloth and a drop of mild dish soap, rinse it with a clean damp cloth and let it air "
          "dry. Never soak it or use harsh cleaners, and keep a leather indoor ball off outdoor courts so it lasts."),
         ([r"(find|where (is|are|can|do|to)) (\w+ ){0,4}(courts?|a hoop|hoops|place to play|places to play|open gym)",
           r"(courts?|hoops) near me"],
          "Most parks and schoolyards have free outdoor courts, and Google Maps or apps like Courts of the World show "
          "the ones near you. For indoor play, try a YMCA, a recreation center or a gym with open-gym hours, usually "
          "for a small fee."),
     ]},
]
