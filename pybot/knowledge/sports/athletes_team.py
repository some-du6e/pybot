"""Famous athletes in team sports: basketball, soccer, American football, baseball, hockey,
cricket and rugby. Format in pybot/modules/sports.py. Names are full names or surnames nobody
else is known by; a surname that is also a common word ("curry") needs the full name."""

ATHLETES = [
    # ---- Basketball ----
    {"id": "michael_jordan", "sport": "basketball", "names": ["michael jordan", "mj"],
     "bio": "Michael Jordan is the Chicago Bulls legend most people name as basketball's best ever. He led the Bulls "
            "to two three-peats of NBA titles (1991 to 1993 and 1996 to 1998), was Finals MVP every time, and added five "
            "MVP awards and ten scoring titles, famous for his leaping, clutch shots and will to win."},
    {"id": "lebron_james", "sport": "basketball", "names": ["lebron james", "lebron"],
     "bio": "LeBron James is one of the greatest basketball players ever and the NBA's all-time leading scorer, the "
            "first to pass 40,000 points. He has won four NBA titles, with Miami, Cleveland and the Lakers, four MVP "
            "awards and four Finals MVPs, over more than 20 seasons."},
    {"id": "kobe_bryant", "sport": "basketball", "names": ["kobe bryant", "kobe"],
     "not": ["kobe beef", "kobe japan", "in kobe", "to kobe"],
     "bio": "Kobe Bryant was a Los Angeles Lakers legend who played all 20 of his seasons with the team, winning five "
            "NBA titles, two Finals MVPs and the 2008 MVP. Known for his 'Mamba mentality', he scored 81 points in one "
            "game in 2006, and he died in a helicopter crash in January 2020."},
    {"id": "stephen_curry", "sport": "basketball", "names": ["stephen curry", "steph curry"],
     "bio": "Stephen Curry is the greatest shooter in basketball history and the NBA's all-time leader in three-pointers "
            "made. He has led the Golden State Warriors to four NBA titles (2015, 2017, 2018 and 2022) and won two MVPs, "
            "including the first unanimous one, and his deep shooting changed how the game is played."},
    {"id": "kareem_abdul_jabbar", "sport": "basketball", "names": ["kareem abdul jabbar", "kareem abdul-jabbar", "kareem"],
     "bio": "Kareem Abdul-Jabbar won six NBA titles and a record six MVP awards with the Bucks and Lakers, and his "
            "unstoppable skyhook made him the league's all-time leading scorer with 38,387 points until LeBron James "
            "passed him in 2023. He also won three NCAA titles at UCLA."},
    {"id": "magic_johnson", "sport": "basketball", "names": ["magic johnson", "earvin johnson"],
     "bio": "Magic Johnson was a 6-foot-9 point guard who led the Los Angeles Lakers' Showtime teams to five NBA titles "
            "in the 1980s, winning three MVPs and three Finals MVPs. His rivalry with Larry Bird revived the NBA, and "
            "his 1991 announcement that he had HIV changed public attitudes to the virus."},
    {"id": "larry_bird", "sport": "basketball", "names": ["larry bird"],
     "bio": "Larry Bird was a Boston Celtics forward who won three NBA titles in the 1980s and three straight MVP awards "
            "(1984 to 1986). A great shooter and passer, his rivalry with Magic Johnson, which began in the 1979 NCAA "
            "final, helped make the NBA hugely popular."},
    {"id": "wilt_chamberlain", "sport": "basketball", "names": ["wilt chamberlain", "wilt"],
     "not": ["plant", "plants", "flower", "flowers", "leaf", "leaves", "seedling", "seedlings", "lettuce", "spinach",
             "greens", "basil", "herbs", "vegetables", "tomato", "tomatoes", "roses", "tulips", "garden", "salad",
             "wilting", "wilted", "wilts"],
     "bio": "Wilt Chamberlain was a dominant 7-foot-1 center who holds some of the NBA's most famous records: 100 points "
            "in a single game in 1962 and an average of 50.4 points a game that season. He won two NBA titles and four "
            "MVPs."},
    {"id": "bill_russell", "sport": "basketball", "names": ["bill russell"],
     "bio": "Bill Russell won 11 NBA championships with the Boston Celtics in 13 seasons, the most of any player, and "
            "five MVP awards. A defensive genius and the NBA's first Black head coach, he has the Finals MVP award named "
            "after him."},
    {"id": "shaquille_oneal", "sport": "basketball", "names": ["shaquille o'neal", "shaquille oneal", "shaq"],
     "bio": "Shaquille O'Neal, Shaq, was a 7-foot-1, 325-pound center and one of the most dominant players ever. He won "
            "four NBA titles, three with the Lakers alongside Kobe Bryant and one with Miami, plus the 2000 MVP and three "
            "Finals MVPs, and he's now a popular TV analyst."},
    {"id": "tim_duncan", "sport": "basketball", "names": ["tim duncan"],
     "bio": "Tim Duncan, The Big Fundamental, played 19 seasons for the San Antonio Spurs and won five NBA titles, three "
            "Finals MVPs and two MVPs. He's widely considered the greatest power forward ever."},
    {"id": "kevin_durant", "sport": "basketball", "names": ["kevin durant"],
     "bio": "Kevin Durant is one of the best scorers in NBA history, a 6-foot-11 forward who won two titles and two "
            "Finals MVPs with the Golden State Warriors, the 2014 MVP and four scoring titles. He has also won a record "
            "four Olympic gold medals in men's basketball."},
    {"id": "giannis_antetokounmpo", "sport": "basketball", "names": ["giannis antetokounmpo", "giannis"],
     "bio": "Giannis Antetokounmpo, the Greek Freak, is a Greek-Nigerian forward who rose from selling goods on the "
            "streets of Athens to NBA stardom. He won two MVPs and led the Milwaukee Bucks to the 2021 title, scoring 50 "
            "points in the deciding game."},
    {"id": "nikola_jokic", "sport": "basketball", "names": ["nikola jokic", "nikola jokić", "jokic", "jokić"],
     "bio": "Nikola Jokic is a Serbian center for the Denver Nuggets and one of the best passing big men ever. A 41st "
            "pick in the 2014 draft, he has won three MVP awards (2021, 2022 and 2024) and led Denver to its first NBA "
            "title in 2023."},
    {"id": "caitlin_clark", "sport": "basketball", "names": ["caitlin clark"],
     "bio": "Caitlin Clark is the all-time leading scorer in NCAA Division I basketball, men's or women's, from her years "
            "at Iowa, famous for her deep three-pointers. She joined the Indiana Fever as the top pick in 2024, won Rookie "
            "of the Year and brought record crowds and TV audiences to the WNBA."},

    # ---- Soccer ----
    {"id": "lionel_messi", "sport": "soccer", "names": ["lionel messi", "leo messi", "messi"],
     "bio": "Lionel Messi is an Argentine forward widely regarded as one of the greatest soccer players ever. He won a "
            "record eight Ballon d'Or awards, four Champions Leagues with Barcelona, where he is the all-time top scorer, "
            "and captained Argentina to the 2022 World Cup; he now plays for Inter Miami."},
    {"id": "cristiano_ronaldo", "sport": "soccer", "names": ["cristiano ronaldo", "cristiano", "cr7", "ronaldo"],
     "bio": "Cristiano Ronaldo is a Portuguese forward and one of the greatest goalscorers in history, the all-time top "
            "scorer in men's international soccer. He has won five Ballon d'Or awards and five Champions Leagues with "
            "Manchester United and Real Madrid, plus Euro 2016 with Portugal, and now plays for Al Nassr."},
    {"id": "ronaldo_nazario", "sport": "soccer", "names": ["ronaldo nazario", "ronaldo nazário", "r9",
                                                           "brazilian ronaldo", "ronaldo luis nazario"],
     "bio": "Ronaldo Nazario, the original Ronaldo, was a Brazilian striker known as O Fenomeno for his speed and "
            "dribbling. He won two World Cups (1994 and 2002, scoring twice in the 2002 final), two Ballon d'Or awards "
            "and scored 15 World Cup goals."},
    {"id": "pele", "sport": "soccer", "names": ["pele", "pelé", "edson arantes do nascimento"],
     "bio": "Pele was a Brazilian forward and one of the greatest soccer players of all time, the only player to win "
            "three World Cups (1958, 1962 and 1970), the first at just 17. He scored over 1,000 goals in his career, "
            "mostly for Santos, and died in December 2022."},
    {"id": "diego_maradona", "sport": "soccer", "names": ["diego maradona", "maradona"],
     "bio": "Diego Maradona was an Argentine playmaker who led Argentina to the 1986 World Cup, scoring both the 'Hand of "
            "God' goal and the 'Goal of the Century' against England in the quarterfinal. He also won Napoli its first "
            "two Italian titles, and he died in November 2020."},
    {"id": "johan_cruyff", "sport": "soccer", "names": ["johan cruyff", "cruyff"],
     "bio": "Johan Cruyff was a Dutch forward and the face of Total Football, winning three Ballon d'Or awards and three "
            "European Cups with Ajax and leading the Netherlands to the 1974 World Cup final. As Barcelona's coach he "
            "shaped the club's passing style, and the Cruyff turn is named after him."},
    {"id": "zinedine_zidane", "sport": "soccer", "names": ["zinedine zidane", "zidane", "zizou"],
     "bio": "Zinedine Zidane was an elegant French midfielder who scored twice in the 1998 World Cup final and won the "
            "Ballon d'Or that year, plus Euro 2000; his playing career ended with a headbutt red card in the 2006 final. "
            "As Real Madrid coach he won three straight Champions Leagues (2016 to 2018)."},
    {"id": "kylian_mbappe", "sport": "soccer", "names": ["kylian mbappe", "kylian mbappé", "mbappe", "mbappé"],
     "bio": "Kylian Mbappe is a French forward famous for his speed and finishing. He won the 2018 World Cup at 19 and "
            "scored a hat trick in the 2022 final, which France lost to Argentina on penalties, and he moved from Paris "
            "Saint-Germain to Real Madrid in 2024."},
    {"id": "erling_haaland", "sport": "soccer", "names": ["erling haaland", "haaland"],
     "bio": "Erling Haaland is a Norwegian striker for Manchester City and one of the most prolific scorers of his era. "
            "In his first season, 2022-23, he set the Premier League record with 36 goals and helped City win the "
            "treble of the league, FA Cup and Champions League."},
    {"id": "neymar", "sport": "soccer", "names": ["neymar", "neymar jr"],
     "bio": "Neymar is a Brazilian forward known for his dribbling and flair, and Brazil's all-time top scorer, having "
            "passed Pele's tally in 2023. He won the Champions League with Barcelona in 2015, Olympic gold in 2016, and "
            "his 2017 move to Paris Saint-Germain for 222 million euros is the most expensive transfer ever."},
    {"id": "david_beckham", "sport": "soccer", "names": ["david beckham", "beckham"],
     "bio": "David Beckham is a former England captain famous for his crossing and curling free kicks. He won six "
            "Premier League titles and the 1999 treble with Manchester United, then played for Real Madrid, LA Galaxy, "
            "AC Milan and PSG, and he co-owns Inter Miami."},
    {"id": "mohamed_salah", "sport": "soccer", "names": ["mohamed salah", "mo salah"],
     "bio": "Mohamed Salah is an Egyptian winger and Liverpool's star, one of the best goalscorers in Premier League "
            "history. He has won the Champions League (2019) and two Premier League titles (2020 and 2025) with Liverpool "
            "and several Golden Boots."},
    {"id": "mia_hamm", "sport": "soccer", "names": ["mia hamm"],
     "bio": "Mia Hamm is an American soccer legend who helped the US win the 1991 and 1999 Women's World Cups and "
            "Olympic gold in 1996 and 2004. Her 158 international goals were a world record at the time, and she made "
            "women's soccer hugely popular in the US."},
    {"id": "megan_rapinoe", "sport": "soccer", "names": ["megan rapinoe", "rapinoe"],
     "bio": "Megan Rapinoe is an American winger who won the 2015 and 2019 Women's World Cups, taking the Golden Ball and "
            "Golden Boot in 2019, and Olympic gold in 2012. She was also an outspoken advocate for equal pay and LGBTQ "
            "rights, and she retired in 2023."},
    {"id": "wayne_rooney", "sport": "soccer", "names": ["wayne rooney"],
     "bio": "Wayne Rooney is Manchester United's all-time top scorer with 253 goals, and he was England's record scorer "
            "until Harry Kane passed him. He won five Premier League titles and the 2008 Champions League with United."},
    {"id": "harry_kane", "sport": "soccer", "names": ["harry kane"],
     "bio": "Harry Kane is England's all-time top scorer and captain, a striker who scored over 200 Premier League goals "
            "for Tottenham before joining Bayern Munich in 2023, where he won his first major trophy, the 2025 "
            "Bundesliga title."},

    # ---- American football ----
    {"id": "tom_brady", "sport": "american_football", "names": ["tom brady"],
     "bio": "Tom Brady is widely seen as the greatest quarterback in NFL history. Over 23 seasons he won seven Super "
            "Bowls, six with the New England Patriots and one with Tampa Bay, more than any team, plus five Super Bowl "
            "MVPs and the career records for passing yards and touchdowns."},
    {"id": "patrick_mahomes", "sport": "american_football", "names": ["patrick mahomes", "mahomes"],
     "bio": "Patrick Mahomes is the Kansas City Chiefs quarterback known for his arm strength and no-look and sidearm "
            "throws. He has led the Chiefs to three Super Bowl titles (the 2019, 2022 and 2023 seasons), winning Super "
            "Bowl MVP each time, and two league MVP awards."},
    {"id": "peyton_manning", "sport": "american_football", "names": ["peyton manning"],
     "bio": "Peyton Manning was one of the smartest quarterbacks ever, famous for calling plays at the line. He won a "
            "record five MVP awards and two Super Bowls, with the Indianapolis Colts in 2007 and the Denver Broncos in "
            "2016, and set the single-season record of 55 touchdown passes in 2013."},
    {"id": "joe_montana", "sport": "american_football", "names": ["joe montana"],
     "bio": "Joe Montana, Joe Cool, led the San Francisco 49ers to four Super Bowl wins in the 1980s without throwing an "
            "interception in any of them, and he was Super Bowl MVP three times. He's remembered for 'The Catch' and "
            "his calm in the clutch."},
    {"id": "jerry_rice", "sport": "american_football", "names": ["jerry rice"],
     "bio": "Jerry Rice is considered the greatest wide receiver ever. Mostly with the San Francisco 49ers, he set NFL "
            "career records for catches (1,549), receiving yards (22,895) and touchdowns (208), and won three Super "
            "Bowls."},
    {"id": "jim_brown", "sport": "american_football", "names": ["jim brown"],
     "bio": "Jim Brown was a Cleveland Browns running back often called the greatest football player ever. He led the "
            "league in rushing in eight of his nine seasons, averaged 5.2 yards a carry, won the 1964 NFL title and "
            "retired at 29 to act in films."},
    {"id": "walter_payton", "sport": "american_football", "names": ["walter payton"],
     "bio": "Walter Payton, Sweetness, was a Chicago Bears running back who retired in 1987 as the NFL's career rushing "
            "leader with 16,726 yards and won Super Bowl XX. The NFL's Man of the Year award is named after him."},
    {"id": "travis_kelce", "sport": "american_football", "names": ["travis kelce", "kelce"],
     "bio": "Travis Kelce is the Kansas City Chiefs tight end and one of the best ever at his position, with three Super "
            "Bowl wins alongside Patrick Mahomes and the most playoff catches in NFL history. He's also known for his "
            "podcast with his brother Jason and his engagement to Taylor Swift."},

    # ---- Baseball ----
    {"id": "babe_ruth", "sport": "baseball", "names": ["babe ruth", "the bambino", "george herman ruth"],
     "bio": "Babe Ruth is often called the greatest baseball player ever. He began as a star pitcher with the Boston Red "
            "Sox, then became the game's great slugger with the New York Yankees, hitting 714 home runs, including 60 "
            "in 1927, and winning seven World Series."},
    {"id": "hank_aaron", "sport": "baseball", "names": ["hank aaron"],
     "bio": "Hank Aaron broke Babe Ruth's career home run record in 1974, despite racist threats, and finished with 755, "
            "the record for 33 years. Mostly with the Braves, he still holds the career records for RBIs (2,297) and "
            "total bases."},
    {"id": "willie_mays", "sport": "baseball", "names": ["willie mays", "say hey kid"],
     "bio": "Willie Mays, the Say Hey Kid, was a Giants center fielder considered one of the most complete players ever, "
            "with 660 home runs, 12 Gold Gloves and a famous over-the-shoulder catch in the 1954 World Series. He died "
            "in 2024 at 93."},
    {"id": "jackie_robinson", "sport": "baseball", "names": ["jackie robinson"],
     "bio": "Jackie Robinson broke Major League Baseball's color barrier in 1947 with the Brooklyn Dodgers, becoming the "
            "first Black player in the modern majors. He won Rookie of the Year and the 1949 MVP, and every MLB team has "
            "retired his number 42, worn by all players on Jackie Robinson Day each April 15."},
    {"id": "lou_gehrig", "sport": "baseball", "names": ["lou gehrig"],
     "bio": "Lou Gehrig was a New York Yankees first baseman who played 2,130 consecutive games, a record that stood "
            "for 56 years, and won six World Series. ALS forced him to retire in 1939, when he gave his famous "
            "'luckiest man on the face of the earth' speech, and the disease is often called by his name."},
    {"id": "derek_jeter", "sport": "baseball", "names": ["derek jeter", "jeter"],
     "bio": "Derek Jeter was the New York Yankees' shortstop and captain for 20 seasons, winning five World Series and "
            "collecting 3,465 hits, sixth on the all-time list. He was elected to the Hall of Fame in 2020 with all but "
            "one vote."},
    {"id": "shohei_ohtani", "sport": "baseball", "names": ["shohei ohtani", "ohtani"],
     "bio": "Shohei Ohtani is a Japanese two-way star who both pitches and hits at an elite level, something not seen "
            "since Babe Ruth. He has won multiple MVP awards, became the first player with 50 home runs and 50 steals "
            "in one season in 2024, and won the World Series with the Los Angeles Dodgers."},
    {"id": "aaron_judge", "sport": "baseball", "names": ["aaron judge"],
     "bio": "Aaron Judge is the New York Yankees' 6-foot-7 slugger and captain. He hit 62 home runs in 2022, the American "
            "League record, and has won multiple MVP awards."},
    {"id": "barry_bonds", "sport": "baseball", "names": ["barry bonds"],
     "bio": "Barry Bonds holds MLB's career home run record (762) and the single-season record (73, in 2001), and he won "
            "a record seven MVP awards. His achievements are clouded by steroid allegations, which have kept him out of "
            "the Hall of Fame."},
    {"id": "ted_williams", "sport": "baseball", "names": ["ted williams"],
     "bio": "Ted Williams was a Boston Red Sox outfielder often called the greatest pure hitter ever. He's the last "
            "player to hit over .400 in a season (.406 in 1941), and he hit 521 home runs despite losing nearly five "
            "seasons to military service."},
    {"id": "pete_rose", "sport": "baseball", "names": ["pete rose"],
     "bio": "Pete Rose, Charlie Hustle, holds MLB's career record for hits with 4,256, mostly with the Cincinnati Reds. "
            "He was banned from baseball in 1989 for betting on games, which kept him out of the Hall of Fame during "
            "his lifetime, and he died in 2024."},
    {"id": "mickey_mantle", "sport": "baseball", "names": ["mickey mantle"],
     "bio": "Mickey Mantle was a switch-hitting New York Yankees center fielder who won seven World Series and three MVPs "
            "and hit 536 home runs, including a record 18 in the World Series. His 1952 Topps card is one of the most "
            "valuable sports cards ever."},
    {"id": "nolan_ryan", "sport": "baseball", "names": ["nolan ryan"],
     "bio": "Nolan Ryan was a hard-throwing pitcher who holds MLB's career records for strikeouts (5,714) and no-hitters "
            "(seven) over 27 seasons, still throwing 100 mph fastballs into his 40s."},

    # ---- Hockey ----
    {"id": "wayne_gretzky", "sport": "hockey", "names": ["wayne gretzky", "gretzky", "the great one"],
     "bio": "Wayne Gretzky, The Great One, is widely considered the greatest hockey player ever. He holds NHL records "
            "for career points (2,857) and assists (1,963), won four Stanley Cups with the Edmonton Oilers and nine MVP "
            "awards, and his 894 goals were the record until Alex Ovechkin passed him in 2025."},
    {"id": "alex_ovechkin", "sport": "hockey", "names": ["alex ovechkin", "alexander ovechkin", "ovechkin", "ovi"],
     "bio": "Alex Ovechkin is a Russian winger for the Washington Capitals and the NHL's all-time leading goalscorer: in "
            "April 2025 he broke Wayne Gretzky's record of 894 goals. Famous for his one-timer, he led Washington to the "
            "2018 Stanley Cup."},
    {"id": "sidney_crosby", "sport": "hockey", "names": ["sidney crosby"],
     "bio": "Sidney Crosby, Sid the Kid, is the Pittsburgh Penguins captain and one of the best players of his "
            "generation. He has won three Stanley Cups and two MVP awards, plus Olympic gold with Canada in 2010, when "
            "he scored the golden goal in overtime, and in 2014."},
    {"id": "mario_lemieux", "sport": "hockey", "names": ["mario lemieux", "lemieux"],
     "bio": "Mario Lemieux was a Pittsburgh Penguins center who won two Stanley Cups and three MVP awards, scoring 1.88 "
            "points a game, second only to Gretzky. He beat Hodgkin's lymphoma during his career, and later saved the "
            "Penguins as their owner."},
    {"id": "connor_mcdavid", "sport": "hockey", "names": ["connor mcdavid", "mcdavid"],
     "bio": "Connor McDavid is the Edmonton Oilers captain, widely seen as the best and fastest hockey player of his "
            "generation, with multiple MVP awards and scoring titles. He reached 100 points in a season several times "
            "and won the Conn Smythe Trophy in 2024 despite losing the Final."},
    {"id": "bobby_orr", "sport": "hockey", "names": ["bobby orr"],
     "bio": "Bobby Orr revolutionized hockey as an attacking defenseman with the Boston Bruins, the only defenseman to "
            "win the scoring title (twice). He won eight straight Norris Trophies and two Stanley Cups, scoring the "
            "famous flying Cup-winning goal in 1970."},

    # ---- More legends ----
    {"id": "joe_dimaggio", "sport": "baseball", "names": ["joe dimaggio", "dimaggio"],
     "bio": "Joe DiMaggio, Joltin' Joe, was a graceful New York Yankees center fielder who won nine World Series and "
            "three MVP awards. His 56-game hitting streak in 1941 is one of the most unbreakable records in sports."},
    {"id": "roberto_clemente", "sport": "baseball", "names": ["roberto clemente"],
     "bio": "Roberto Clemente was a Puerto Rican right fielder for the Pittsburgh Pirates with 3,000 hits, 12 Gold Gloves "
            "and a legendary throwing arm. He died in a 1972 plane crash delivering aid to Nicaragua, and MLB's award "
            "for community service is named after him."},
    {"id": "cal_ripken", "sport": "baseball", "names": ["cal ripken", "cal ripken jr"],
     "bio": "Cal Ripken Jr., the Iron Man, played shortstop and third base for the Baltimore Orioles and broke Lou "
            "Gehrig's record by playing 2,632 consecutive games from 1982 to 1998. He won two MVP awards and the 1983 "
            "World Series."},
    {"id": "dirk_nowitzki", "sport": "basketball", "names": ["dirk nowitzki", "nowitzki"],
     "bio": "Dirk Nowitzki is a German 7-footer who spent all 21 seasons with the Dallas Mavericks, won the 2007 MVP and "
            "led Dallas to the 2011 title. His one-legged fadeaway made him one of the best-shooting big men ever."},
    {"id": "hakeem_olajuwon", "sport": "basketball", "names": ["hakeem olajuwon", "olajuwon", "hakeem"],
     "bio": "Hakeem Olajuwon, The Dream, was a Nigerian-born center who led the Houston Rockets to back-to-back NBA "
            "titles in 1994 and 1995 and is the league's all-time leader in blocked shots. His footwork, the Dream "
            "Shake, is still studied."},
    {"id": "allen_iverson", "sport": "basketball", "names": ["allen iverson"],
     "bio": "Allen Iverson, The Answer, was a 6-foot guard for the Philadelphia 76ers who won four scoring titles and "
            "the 2001 MVP, famous for his crossover and fearless drives. He also changed NBA fashion and culture."},
    {"id": "scottie_pippen", "sport": "basketball", "names": ["scottie pippen", "pippen"],
     "bio": "Scottie Pippen was Michael Jordan's Hall of Fame sidekick on the Chicago Bulls, winning six NBA titles in "
            "the 1990s, and one of the best defensive forwards ever. He also won two Olympic golds."},
    {"id": "charles_barkley", "sport": "basketball", "names": ["charles barkley"],
     "bio": "Charles Barkley, Sir Charles, was a powerful forward who won the 1993 MVP with the Phoenix Suns and two "
            "Olympic golds, though never an NBA title. He's now known as an outspoken TV analyst."},
    {"id": "dennis_rodman", "sport": "basketball", "names": ["dennis rodman"],
     "bio": "Dennis Rodman was a rebounding and defensive specialist who led the NBA in rebounds seven straight years and "
            "won five titles, two with the Detroit Pistons and three with the Bulls, famous also for his dyed hair."},
    {"id": "sue_bird", "sport": "basketball", "names": ["sue bird"],
     "bio": "Sue Bird is a point guard who played her whole WNBA career with the Seattle Storm, winning four titles and "
            "five Olympic golds, and retired in 2022 as the league's all-time assists leader."},
    {"id": "diana_taurasi", "sport": "basketball", "names": ["diana taurasi", "taurasi"],
     "bio": "Diana Taurasi is the WNBA's all-time leading scorer, a Phoenix Mercury guard who won three WNBA titles, a "
            "record six Olympic golds and three NCAA titles at UConn."},
    {"id": "dan_marino", "sport": "american_football", "names": ["dan marino"],
     "bio": "Dan Marino was the Miami Dolphins quarterback famous for his quick release, who set many passing records, "
            "including 5,084 yards and 48 touchdowns in 1984, but never won a Super Bowl."},
    {"id": "john_elway", "sport": "american_football", "names": ["john elway"],
     "bio": "John Elway was the Denver Broncos quarterback known for late comebacks like The Drive, who won back-to-back "
            "Super Bowls in his last two seasons (1997 and 1998), the second as Super Bowl MVP."},
    {"id": "brett_favre", "sport": "american_football", "names": ["brett favre"],
     "bio": "Brett Favre was a gunslinging Green Bay Packers quarterback who won three straight MVP awards (1995 to 1997) "
            "and Super Bowl XXXI, and started a record 297 straight regular-season games."},
    {"id": "aaron_rodgers", "sport": "american_football", "names": ["aaron rodgers"],
     "bio": "Aaron Rodgers is a quarterback famous for his accuracy and low interception rate, who won Super Bowl XLV with "
            "the Green Bay Packers and four MVP awards before moving to the Jets and later the Steelers."},
    {"id": "barry_sanders", "sport": "american_football", "names": ["barry sanders"],
     "bio": "Barry Sanders was a Detroit Lions running back famous for his elusive cutbacks, who ran for 2,053 yards in "
            "1997 and retired suddenly in 1999, within reach of the career rushing record."},
    {"id": "lawrence_taylor", "sport": "american_football", "names": ["lawrence taylor"],
     "bio": "Lawrence Taylor, LT, was a New York Giants linebacker often called the greatest defensive player ever, who "
            "changed how teams protect the quarterback and won the 1986 MVP and two Super Bowls."},
    {"id": "franz_beckenbauer", "sport": "soccer", "names": ["franz beckenbauer", "beckenbauer"],
     "bio": "Franz Beckenbauer, Der Kaiser, was a German defender who invented the modern attacking sweeper role. He "
            "captained West Germany to the 1974 World Cup, coached them to the 1990 title, and won three European Cups "
            "with Bayern Munich."},
    {"id": "thierry_henry", "sport": "soccer", "names": ["thierry henry"],
     "bio": "Thierry Henry is Arsenal's all-time top scorer and a French striker who won the 1998 World Cup and Euro 2000, "
            "two Premier League titles including the unbeaten 2003-04 season, and the 2009 Champions League with "
            "Barcelona."},
    {"id": "ronaldinho", "sport": "soccer", "names": ["ronaldinho"],
     "bio": "Ronaldinho was a Brazilian playmaker famous for his joyful flair and tricks, who won the 2002 World Cup, the "
            "2005 Ballon d'Or and the 2006 Champions League with Barcelona."},
    {"id": "zlatan_ibrahimovic", "sport": "soccer", "names": ["zlatan ibrahimovic", "zlatan"],
     "bio": "Zlatan Ibrahimovic is a Swedish striker known for spectacular goals and huge confidence, who won league "
            "titles in the Netherlands, Italy, Spain and France and is Sweden's all-time top scorer."},
    {"id": "robert_lewandowski", "sport": "soccer", "names": ["robert lewandowski", "lewandowski"],
     "bio": "Robert Lewandowski is a Polish striker, one of the great goalscorers of his era: he scored 41 Bundesliga goals "
            "in 2020-21, breaking Gerd Muller's record, and won the 2020 Champions League with Bayern Munich before "
            "joining Barcelona."},
    {"id": "luka_modric", "sport": "soccer", "names": ["luka modric", "luka modrić", "modric", "modrić"],
     "bio": "Luka Modric is a Croatian midfielder who won the 2018 Ballon d'Or after leading Croatia to the World Cup "
            "final, and six Champions Leagues with Real Madrid."},
    {"id": "george_best", "sport": "soccer", "names": ["george best"],
     "bio": "George Best was a Northern Irish winger for Manchester United, one of the most gifted dribblers ever, who won "
            "the 1968 European Cup and Ballon d'Or before his career faded in his twenties."},
    {"id": "gianluigi_buffon", "sport": "soccer", "names": ["gianluigi buffon", "buffon"],
     "bio": "Gianluigi Buffon is an Italian goalkeeper considered one of the greatest ever, who won the 2006 World Cup and "
            "ten Serie A titles with Juventus in a career that lasted until he was 45."},
    # ---- Cricket and rugby ----
    {"id": "sachin_tendulkar", "sport": "cricket", "names": ["sachin tendulkar", "tendulkar", "sachin"],
     "bio": "Sachin Tendulkar is India's greatest batsman, the Little Master, who played 24 years of international "
            "cricket from age 16. He holds the records for most Test runs (15,921), most international runs (34,357) "
            "and 100 international centuries, and won the 2011 World Cup."},
    {"id": "virat_kohli", "sport": "cricket", "names": ["virat kohli", "kohli"],
     "bio": "Virat Kohli is an Indian batsman and former captain, one of the best of the modern era, with more one-day "
            "international centuries than anyone. He won the 2011 World Cup, the 2024 T20 World Cup, and the IPL with "
            "Royal Challengers Bengaluru in 2025."},
    {"id": "don_bradman", "sport": "cricket", "names": ["don bradman", "bradman", "the don"],
     "bio": "Sir Don Bradman of Australia is the greatest batsman in cricket history. His Test batting average of 99.94, "
            "from 1928 to 1948, is far above anyone else's, around 60, and he needed just four runs in his last innings "
            "to average 100."},
    {"id": "ms_dhoni", "sport": "cricket", "names": ["ms dhoni", "mahendra singh dhoni", "dhoni"],
     "bio": "MS Dhoni is India's most successful captain, the only one to win all three ICC trophies: the 2007 T20 World "
            "Cup, the 2011 World Cup, which he sealed with a six, and the 2013 Champions Trophy. He's famous for his "
            "calm finishing and lightning stumping."},
    {"id": "shane_warne", "sport": "cricket", "names": ["shane warne"],
     "bio": "Shane Warne was an Australian leg-spinner who took 708 Test wickets and is often called the greatest spin "
            "bowler ever. His 'ball of the century' to Mike Gatting in 1993 made him famous, and he died in 2022."},
    {"id": "brian_lara", "sport": "cricket", "names": ["brian lara"],
     "bio": "Brian Lara was a West Indian batsman famous for huge scores: he holds the records for the highest Test "
            "innings, 400 not out in 2004, and the highest first-class score, 501 not out in 1994."},
    {"id": "jonah_lomu", "sport": "rugby", "names": ["jonah lomu"],
     "bio": "Jonah Lomu was a New Zealand winger who became rugby's first global superstar at the 1995 World Cup, "
            "running over England's defense at 6 foot 5 and nearly 120 kg. His 15 World Cup tries are a record "
            "he shares with Bryan Habana, and he died in 2015 at 40."},
    {"id": "richie_mccaw", "sport": "rugby", "names": ["richie mccaw"],
     "bio": "Richie McCaw is a New Zealand flanker often called the greatest rugby player ever. He captained the All "
            "Blacks to World Cup wins in 2011 and 2015, won 148 caps and was World Rugby Player of the Year three "
            "times."},
]
