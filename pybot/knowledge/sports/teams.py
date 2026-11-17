"""Famous teams: NFL, NBA, MLB, NHL and soccer clubs. Each bio covers history, titles, home
ground and legends, which answers most "tell me about the Yankees" or "how many Super Bowls have
the Cowboys won?" asks. Nicknames that are also ordinary words go in "weak" (they need a sport
word such as "fan", "team" or "game"). Format in pybot/modules/sports.py."""

TEAMS = [
    # ---- NFL ----
    {"id": "dallas_cowboys", "sport": "american_football", "names": ["dallas cowboys"], "weak": ["cowboys"],
     "bio": "The Dallas Cowboys, nicknamed America's Team, have won five Super Bowls (the 1971, 1977, 1992, 1993 and 1995 "
            "seasons) and play at AT&T Stadium in Arlington, Texas. Legends include Roger Staubach, Troy Aikman, Emmitt "
            "Smith and Michael Irvin, and Forbes rates them the world's most valuable sports team."},
    {"id": "new_england_patriots", "sport": "american_football", "names": ["new england patriots"], "weak": ["patriots"],
     "bio": "The New England Patriots won six Super Bowls between the 2001 and 2018 seasons with quarterback Tom Brady and "
            "coach Bill Belichick, the NFL's greatest dynasty. They play at Gillette Stadium in Foxborough, "
            "Massachusetts."},
    {"id": "green_bay_packers", "sport": "american_football", "names": ["green bay packers"], "weak": ["packers", "green bay"],
     "bio": "The Green Bay Packers have won 13 NFL championships, the most of any team, including the first two Super "
            "Bowls under Vince Lombardi. They're the only community-owned team in major US sports, play at Lambeau "
            "Field, and their great quarterbacks include Bart Starr, Brett Favre and Aaron Rodgers."},
    {"id": "pittsburgh_steelers", "sport": "american_football", "names": ["pittsburgh steelers", "steelers"],
     "bio": "The Pittsburgh Steelers have won six Super Bowls, four in the 1970s with the Steel Curtain defense and Terry "
            "Bradshaw, plus the 2005 and 2008 seasons with Ben Roethlisberger. Owned by the Rooney family since 1933, "
            "they play at Acrisure Stadium."},
    {"id": "san_francisco_49ers", "sport": "american_football", "names": ["san francisco 49ers", "49ers", "niners"],
     "bio": "The San Francisco 49ers won five Super Bowls in the 1980s and 90s with Joe Montana, Steve Young and Jerry "
            "Rice under coach Bill Walsh, whose West Coast offense changed the game. They play at Levi's Stadium in "
            "Santa Clara."},
    {"id": "kansas_city_chiefs", "sport": "american_football", "names": ["kansas city chiefs"], "weak": ["chiefs"],
     "bio": "The Kansas City Chiefs have won four Super Bowls: the 1969 season, then three with Patrick Mahomes, Travis "
            "Kelce and coach Andy Reid (the 2019, 2022 and 2023 seasons). Their home, Arrowhead Stadium, is famous for "
            "being one of the loudest in sports."},
    {"id": "chicago_bears", "sport": "american_football", "names": ["chicago bears"],
     "bio": "The Chicago Bears are a founding NFL franchise from 1920 with nine NFL championships, including Super Bowl "
            "XX after the 1985 season. Known as the Monsters of the Midway, they play at Soldier Field, and legends "
            "include Walter Payton and Dick Butkus."},
    {"id": "philadelphia_eagles", "sport": "american_football", "names": ["philadelphia eagles"],
     "bio": "The Philadelphia Eagles have won two Super Bowls, beating the Patriots after the 2017 season with backup "
            "quarterback Nick Foles and the Chiefs after the 2024 season. They play at Lincoln Financial Field and are "
            "known for famously passionate fans."},

    # ---- NBA ----
    {"id": "los_angeles_lakers", "sport": "basketball", "names": ["los angeles lakers", "la lakers", "lakers"],
     "bio": "The Los Angeles Lakers have won 17 NBA championships, one behind the Celtics, starting in Minneapolis before "
            "moving to LA in 1960. Their legends include Jerry West, Kareem Abdul-Jabbar, Magic Johnson's Showtime teams, "
            "Kobe Bryant and Shaquille O'Neal, and LeBron James, and they play at Crypto.com Arena."},
    {"id": "boston_celtics", "sport": "basketball", "names": ["boston celtics", "celtics"],
     "bio": "The Boston Celtics have won the most NBA championships, 18, including 11 in 13 seasons with Bill Russell "
            "from 1957 to 1969 and three with Larry Bird in the 1980s; their latest came in 2024. They play at TD "
            "Garden, and their rivalry with the Lakers is the NBA's biggest."},
    {"id": "chicago_bulls", "sport": "basketball", "names": ["chicago bulls"], "weak": ["bulls"],
     "bio": "The Chicago Bulls won six NBA championships in the 1990s, two three-peats led by Michael Jordan and Scottie "
            "Pippen under coach Phil Jackson, and their 72-10 season in 1995-96 is one of the best ever. They play at "
            "the United Center."},
    {"id": "golden_state_warriors", "sport": "basketball", "names": ["golden state warriors"], "weak": ["warriors"],
     "bio": "The Golden State Warriors have won seven NBA titles, four of them from 2015 to 2022 with Stephen Curry, Klay "
            "Thompson and Draymond Green, whose three-point shooting changed the league. They set the regular-season "
            "record of 73 wins in 2015-16 and play at Chase Center in San Francisco."},
    {"id": "miami_heat", "sport": "basketball", "names": ["miami heat"],
     "bio": "The Miami Heat have won three NBA championships, in 2006 with Dwyane Wade and Shaquille O'Neal and in 2012 "
            "and 2013 with the Big Three of LeBron James, Wade and Chris Bosh, built by team president Pat Riley."},
    {"id": "new_york_knicks", "sport": "basketball", "names": ["new york knicks", "knicks"],
     "bio": "The New York Knicks, founded in 1946, won NBA championships in 1970 and 1973 with Willis Reed and Walt "
            "Frazier, and play at Madison Square Garden. Patrick Ewing is their greatest star, and they're one of the "
            "most valuable teams in sports."},
    {"id": "san_antonio_spurs", "sport": "basketball", "names": ["san antonio spurs"],
     "bio": "The San Antonio Spurs won five NBA championships between 1999 and 2014 with Tim Duncan, Tony Parker and Manu "
            "Ginobili under coach Gregg Popovich, a model of team play, and they now build around Victor Wembanyama."},

    # ---- MLB ----
    {"id": "new_york_yankees", "sport": "baseball", "names": ["new york yankees", "yankees", "ny yankees"],
     "bio": "The New York Yankees are baseball's most successful team, with 27 World Series titles, far ahead of anyone "
            "else. Their legends include Babe Ruth, Lou Gehrig, Joe DiMaggio, Mickey Mantle, Derek Jeter and Aaron "
            "Judge, and they play at Yankee Stadium in the Bronx."},
    {"id": "boston_red_sox", "sport": "baseball", "names": ["boston red sox", "red sox"],
     "bio": "The Boston Red Sox have won nine World Series, and their 2004 title ended the 86-year Curse of the Bambino "
            "that began when they sold Babe Ruth to the Yankees. They play at Fenway Park, the oldest major league "
            "ballpark, opened in 1912 and famous for its Green Monster wall."},
    {"id": "los_angeles_dodgers", "sport": "baseball", "names": ["los angeles dodgers", "la dodgers", "dodgers"],
     "bio": "The Los Angeles Dodgers began in Brooklyn, where Jackie Robinson broke baseball's color barrier in 1947, and "
            "moved to LA in 1958. They have won several World Series, including 2020 and 2024, with stars from Sandy "
            "Koufax to Clayton Kershaw and Shohei Ohtani, and play at Dodger Stadium."},
    {"id": "chicago_cubs", "sport": "baseball", "names": ["chicago cubs"],
     "bio": "The Chicago Cubs won the 2016 World Series, ending a 108-year drought dating back to 1908, the longest in "
            "North American sports. They play at Wrigley Field, opened in 1914 and famous for its ivy-covered outfield "
            "walls."},
    {"id": "st_louis_cardinals", "sport": "baseball", "names": ["st louis cardinals", "saint louis cardinals"],
     "bio": "The St. Louis Cardinals have won 11 World Series, second only to the Yankees, with legends like Stan Musial, "
            "Bob Gibson, Ozzie Smith and Albert Pujols, and they play at Busch Stadium."},
    {"id": "san_francisco_giants", "sport": "baseball", "names": ["san francisco giants", "sf giants"],
     "bio": "The San Francisco Giants, who started in New York, have won eight World Series, including 2010, 2012 and "
            "2014 in San Francisco. Willie Mays and Barry Bonds starred for them, and they play at Oracle Park on San "
            "Francisco Bay."},

    # ---- NHL ----
    {"id": "montreal_canadiens", "sport": "hockey", "names": ["montreal canadiens", "canadiens", "habs"],
     "bio": "The Montreal Canadiens have won the most Stanley Cups, 24, including five in a row from 1956 to 1960, with "
            "legends like Maurice Richard, Jean Beliveau and Guy Lafleur. Their 1993 win is the last by a Canadian team, "
            "and they play at the Bell Centre."},
    {"id": "toronto_maple_leafs", "sport": "hockey", "names": ["toronto maple leafs", "maple leafs"],
     "bio": "The Toronto Maple Leafs, one of the NHL's Original Six, have won 13 Stanley Cups, but none since 1967, the "
            "league's longest drought. They play at Scotiabank Arena and are among the most valuable teams in hockey."},
    {"id": "detroit_red_wings", "sport": "hockey", "names": ["detroit red wings"],
     "bio": "The Detroit Red Wings have won 11 Stanley Cups, the most of any American team, with legends like Gordie Howe "
            "and Steve Yzerman, and their fans call Detroit Hockeytown. Their last Cup came in 2008."},
    {"id": "boston_bruins", "sport": "hockey", "names": ["boston bruins"], "weak": ["bruins"],
     "bio": "The Boston Bruins, the NHL's first American team (1924) and one of the Original Six, have won six Stanley "
            "Cups, most famously in 1970 and 1972 with Bobby Orr and most recently in 2011."},

    # ---- Soccer ----
    {"id": "real_madrid", "sport": "soccer", "names": ["real madrid"],
     "bio": "Real Madrid, founded in 1902, is the most successful club in soccer, with a record 15 European Cup and "
            "Champions League titles and more than 35 Spanish league titles. It plays at the Santiago Bernabeu, and its "
            "stars have included Alfredo Di Stefano, Zinedine Zidane, Cristiano Ronaldo and Kylian Mbappe."},
    {"id": "fc_barcelona", "sport": "soccer", "names": ["fc barcelona", "barca", "barça"], "weak": ["barcelona"],
     "bio": "FC Barcelona, founded in 1899 and owned by its members, has won five Champions Leagues and over 25 Spanish "
            "league titles. Its motto is 'More than a club', its La Masia academy produced Lionel Messi, Xavi and "
            "Iniesta, and Johan Cruyff shaped its passing style. Home is the Camp Nou."},
    {"id": "manchester_united", "sport": "soccer", "names": ["manchester united", "man united", "man utd",
                                                            "manchester utd"],
     "bio": "Manchester United has won 20 English league titles, level with Liverpool for the record, and three European "
            "Cups (1968, 1999 and 2008), 13 of the league titles under Sir Alex Ferguson from 1986 to 2013. It plays at "
            "Old Trafford, and legends include George Best, Bobby Charlton, Eric Cantona and Cristiano Ronaldo."},
    {"id": "liverpool_fc", "sport": "soccer", "names": ["liverpool fc"], "weak": ["liverpool"],
     "bio": "Liverpool FC has won 20 English league titles, level with Manchester United, and six European Cups, the "
            "most by an English club. It plays at Anfield, where fans sing 'You'll Never Walk Alone', and won its latest "
            "league title in 2025."},
    {"id": "bayern_munich", "sport": "soccer", "names": ["bayern munich", "fc bayern", "bayern munchen", "bayern"],
     "bio": "Bayern Munich is Germany's most successful club, with more than 30 Bundesliga titles and six European Cups, "
            "and it plays at the Allianz Arena. Franz Beckenbauer, Gerd Muller and Thomas Muller are among its "
            "legends."},
    {"id": "juventus", "sport": "soccer", "names": ["juventus", "juve"],
     "bio": "Juventus, from Turin, is Italy's most successful club, with a record 36 Serie A titles, including nine in a "
            "row from 2012 to 2020, plus two European Cups. It's nicknamed the Old Lady and plays in black and white "
            "stripes."},
    {"id": "ac_milan", "sport": "soccer", "names": ["ac milan"],
     "bio": "AC Milan has won seven European Cups, second only to Real Madrid, and 19 Italian titles, and shares the San "
            "Siro stadium with its rival Inter. Paolo Maldini, Franco Baresi and the Dutch trio of the late 1980s are "
            "among its legends."},
    {"id": "arsenal_fc", "sport": "soccer", "names": ["arsenal fc"], "weak": ["arsenal"],
     "bio": "Arsenal, from north London, has won 13 English league titles and a record 14 FA Cups, and under Arsene "
            "Wenger its 2003-04 Invincibles went the whole Premier League season unbeaten. It plays at the Emirates "
            "Stadium, and Thierry Henry is its record scorer."},
    {"id": "chelsea_fc", "sport": "soccer", "names": ["chelsea fc"], "weak": ["chelsea"],
     "bio": "Chelsea, from west London, has won six English league titles and two Champions Leagues (2012 and 2021), "
            "most of them after Roman Abramovich bought the club in 2003. It plays at Stamford Bridge."},
    {"id": "manchester_city", "sport": "soccer", "names": ["manchester city", "man city"],
     "bio": "Manchester City became England's dominant club under Pep Guardiola, winning a record four straight Premier "
            "League titles from 2021 to 2024 and the 2023 treble, including its first Champions League. It plays at the "
            "Etihad Stadium, and Erling Haaland and Kevin De Bruyne starred for it."},
    {"id": "paris_saint_germain", "sport": "soccer", "names": ["paris saint germain", "paris saint-germain", "psg"],
     "bio": "Paris Saint-Germain, founded in 1970 and owned by Qatar Sports Investments since 2011, is France's most "
            "successful club, with a record number of French league titles, and it won its first Champions League in "
            "2025. Messi, Neymar and Mbappe have all played for it."},
    {"id": "harlem_globetrotters", "sport": "basketball", "names": ["harlem globetrotters", "globetrotters"],
     "bio": "The Harlem Globetrotters are an exhibition basketball team founded in Chicago in 1926, famous for "
            "ball-handling tricks, comedy routines and their theme song, Sweet Georgia Brown. They have played in over "
            "120 countries and helped break racial barriers in basketball."},
]
