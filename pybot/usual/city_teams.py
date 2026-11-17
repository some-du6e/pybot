"""Pro teams by metro area, for modules/sports_city_teams.py: "What teams are in Boston?", "I'm
moving to Denver, who should I root for?", "Does Seattle have an NBA team?".

A metro row lists its teams by league (nfl, mlb, nba, nhl, mls, plus wnba and cfl), each name
with its article as it reads in a sentence. Every row is complete for the five big leagues, since
"No, X doesn't have an NBA team" is read from it. "gone" holds a famous team that left (one
clause), "more" one optional extra sentence. Rows with "reply" (states and cities abroad) answer
as written. Names are normalized text: lower case, no punctuation ("st louis", "d c")."""

CITIES = [
    {"id": "boston", "names": ["boston", "greater boston", "beantown", "new england", "massachusetts"],
     "area": "the Boston area", "nfl": ["the Patriots"], "mlb": ["the Red Sox"], "nba": ["the Celtics"],
     "nhl": ["the Bruins"], "mls": ["the New England Revolution"],
     "more": "Fenway Park, the Red Sox's home since 1912, is the oldest ballpark in the majors."},
    {"id": "new_york", "names": ["new york", "new york city", "nyc", "ny", "the big apple", "manhattan", "brooklyn",
                                 "queens", "the bronx", "long island", "new jersey"],
     "area": "the New York area", "nfl": ["the Giants", "the Jets"], "mlb": ["the Yankees", "the Mets"],
     "nba": ["the Knicks", "the Nets"], "nhl": ["the Rangers", "the Islanders", "the Devils"],
     "mls": ["New York City FC", "the New York Red Bulls"], "wnba": ["the Liberty"],
     "more": "The Giants and Jets share MetLife Stadium in New Jersey."},
    {"id": "los_angeles", "names": ["los angeles", "l a", "socal", "southern california", "orange county", "anaheim",
                                    "hollywood"],
     "area": "the Los Angeles area", "nfl": ["the Rams", "the Chargers"], "mlb": ["the Dodgers", "the Angels"],
     "nba": ["the Lakers", "the Clippers"], "nhl": ["the Kings", "the Ducks"], "mls": ["LAFC", "the LA Galaxy"],
     "wnba": ["the Sparks"], "more": "The Rams and Chargers share SoFi Stadium in Inglewood."},
    {"id": "chicago", "names": ["chicago", "the windy city", "chi town", "chitown", "illinois"],
     "area": "Chicago", "nfl": ["the Bears"], "mlb": ["the Cubs", "the White Sox"], "nba": ["the Bulls"],
     "nhl": ["the Blackhawks"], "mls": ["the Chicago Fire"], "wnba": ["the Sky"],
     "more": "Wrigley Field, the Cubs' home since 1914, is the second-oldest ballpark in the majors."},
    {"id": "philadelphia", "names": ["philadelphia", "philly"],
     "area": "Philadelphia", "nfl": ["the Eagles"], "mlb": ["the Phillies"], "nba": ["the 76ers"],
     "nhl": ["the Flyers"], "mls": ["the Philadelphia Union"]},
    {"id": "dallas", "names": ["dallas", "fort worth", "dallas fort worth", "dfw", "north texas"],
     "area": "the Dallas-Fort Worth area", "nfl": ["the Cowboys"], "mlb": ["the Texas Rangers"],
     "nba": ["the Mavericks"], "nhl": ["the Stars"], "mls": ["FC Dallas"], "wnba": ["the Wings"],
     "more": "The Cowboys and Rangers both play in Arlington, between Dallas and Fort Worth."},
    {"id": "houston", "names": ["houston"],
     "area": "Houston", "nfl": ["the Texans"], "mlb": ["the Astros"], "nba": ["the Rockets"],
     "mls": ["the Houston Dynamo"]},
    {"id": "washington_dc", "names": ["washington", "washington d c", "d c", "dc", "the nation's capital",
                                      "northern virginia"],
     "area": "the Washington, D.C. area", "nfl": ["the Commanders"], "mlb": ["the Nationals"],
     "nba": ["the Wizards"], "nhl": ["the Capitals"], "mls": ["D.C. United"], "wnba": ["the Mystics"]},
    {"id": "miami", "names": ["miami", "south florida", "fort lauderdale"],
     "area": "the Miami area", "nfl": ["the Dolphins"], "mlb": ["the Marlins"], "nba": ["the Heat"],
     "nhl": ["the Florida Panthers"], "mls": ["Inter Miami"]},
    {"id": "atlanta", "names": ["atlanta", "the atl"],
     "area": "Atlanta", "nfl": ["the Falcons"], "mlb": ["the Braves"], "nba": ["the Hawks"],
     "mls": ["Atlanta United"], "wnba": ["the Dream"]},
    {"id": "seattle", "names": ["seattle", "washington state", "puget sound", "tacoma"],
     "area": "the Seattle area", "nfl": ["the Seahawks"], "mlb": ["the Mariners"], "nhl": ["the Kraken"],
     "mls": ["the Seattle Sounders"], "wnba": ["the Storm"],
     "gone": {"nba": "the SuperSonics moved to Oklahoma City in 2008"}},
    {"id": "bay_area", "names": ["san francisco", "sf", "the bay area", "bay area", "oakland", "san jose",
                                 "silicon valley", "northern california", "norcal"],
     "area": "the San Francisco Bay Area", "nfl": ["the 49ers"], "mlb": ["the Giants"], "nba": ["the Warriors"],
     "nhl": ["the Sharks"], "mls": ["the San Jose Earthquakes"], "wnba": ["the Valkyries"],
     "more": "The Athletics left Oakland after the 2024 season."},
    {"id": "denver", "names": ["denver", "colorado", "the mile high city"],
     "area": "Denver", "nfl": ["the Broncos"], "mlb": ["the Rockies"], "nba": ["the Nuggets"],
     "nhl": ["the Avalanche"], "mls": ["the Colorado Rapids"]},
    {"id": "phoenix", "names": ["phoenix", "arizona", "scottsdale", "tempe"],
     "area": "the Phoenix area", "nfl": ["the Arizona Cardinals"], "mlb": ["the Diamondbacks"],
     "nba": ["the Suns"], "wnba": ["the Mercury"],
     "gone": {"nhl": "the Coyotes' franchise left after the 2023-24 season"}},
    {"id": "twin_cities", "names": ["minneapolis", "st paul", "saint paul", "the twin cities", "twin cities",
                                    "minnesota"],
     "area": "the Twin Cities", "nfl": ["the Vikings"], "mlb": ["the Twins"], "nba": ["the Timberwolves"],
     "nhl": ["the Wild"], "mls": ["Minnesota United"], "wnba": ["the Lynx"]},
    {"id": "detroit", "names": ["detroit", "motor city", "the motor city", "michigan"],
     "area": "Detroit", "nfl": ["the Lions"], "mlb": ["the Tigers"], "nba": ["the Pistons"],
     "nhl": ["the Red Wings"]},
    {"id": "cleveland", "names": ["cleveland"],
     "area": "Cleveland", "nfl": ["the Browns"], "mlb": ["the Guardians"], "nba": ["the Cavaliers"]},
    {"id": "pittsburgh", "names": ["pittsburgh"],
     "area": "Pittsburgh", "nfl": ["the Steelers"], "mlb": ["the Pirates"], "nhl": ["the Penguins"]},
    {"id": "baltimore", "names": ["baltimore"],
     "area": "Baltimore", "nfl": ["the Ravens"], "mlb": ["the Orioles"]},
    {"id": "tampa", "names": ["tampa", "tampa bay", "st petersburg", "st pete"],
     "area": "the Tampa Bay area", "nfl": ["the Buccaneers"], "mlb": ["the Rays"], "nhl": ["the Lightning"]},
    {"id": "orlando", "names": ["orlando"],
     "area": "Orlando", "nba": ["the Magic"], "mls": ["Orlando City"]},
    {"id": "jacksonville", "names": ["jacksonville"],
     "area": "Jacksonville", "nfl": ["the Jaguars"]},
    {"id": "charlotte", "names": ["charlotte"],
     "area": "Charlotte", "nfl": ["the Carolina Panthers"], "nba": ["the Hornets"], "mls": ["Charlotte FC"]},
    {"id": "raleigh", "names": ["raleigh", "durham", "the research triangle", "the triangle"],
     "area": "the Raleigh area", "nhl": ["the Carolina Hurricanes"],
     "more": "Duke, North Carolina and NC State also make it a college basketball hotbed."},
    {"id": "nashville", "names": ["nashville"],
     "area": "Nashville", "nfl": ["the Titans"], "nhl": ["the Predators"], "mls": ["Nashville SC"]},
    {"id": "memphis", "names": ["memphis"],
     "area": "Memphis", "nba": ["the Grizzlies"]},
    {"id": "new_orleans", "names": ["new orleans", "nola"],
     "area": "New Orleans", "nfl": ["the Saints"], "nba": ["the Pelicans"]},
    {"id": "kansas_city", "names": ["kansas city", "kc"],
     "area": "Kansas City", "nfl": ["the Chiefs"], "mlb": ["the Royals"], "mls": ["Sporting Kansas City"]},
    {"id": "st_louis", "names": ["st louis", "saint louis"],
     "area": "St. Louis", "mlb": ["the Cardinals"], "nhl": ["the Blues"], "mls": ["St. Louis City SC"],
     "gone": {"nfl": "the Rams moved back to Los Angeles in 2016"}},
    {"id": "milwaukee", "names": ["milwaukee"],
     "area": "Milwaukee", "mlb": ["the Brewers"], "nba": ["the Bucks"],
     "more": "The Green Bay Packers play about two hours north."},
    {"id": "green_bay", "names": ["green bay"],
     "area": "Green Bay", "nfl": ["the Packers"],
     "more": "The Packers are owned by their fans, the only community-owned team in the major US leagues."},
    {"id": "cincinnati", "names": ["cincinnati", "cincy"],
     "area": "Cincinnati", "nfl": ["the Bengals"], "mlb": ["the Reds"], "mls": ["FC Cincinnati"]},
    {"id": "columbus", "names": ["columbus"],
     "area": "Columbus", "nhl": ["the Blue Jackets"], "mls": ["the Columbus Crew"],
     "more": "Ohio State football also fills a stadium of more than 100,000."},
    {"id": "indianapolis", "names": ["indianapolis", "indy", "indiana"],
     "area": "Indianapolis", "nfl": ["the Colts"], "nba": ["the Pacers"], "wnba": ["the Fever"]},
    {"id": "san_diego", "names": ["san diego"],
     "area": "San Diego", "mlb": ["the Padres"], "mls": ["San Diego FC"],
     "gone": {"nfl": "the Chargers moved to Los Angeles in 2017"}},
    {"id": "las_vegas", "names": ["las vegas", "vegas", "nevada"],
     "area": "Las Vegas", "nfl": ["the Raiders"], "nhl": ["the Golden Knights"], "wnba": ["the Aces"],
     "more": "MLB's Athletics plan to move there in 2028."},
    {"id": "salt_lake", "names": ["salt lake city", "salt lake", "utah"],
     "area": "Salt Lake City", "nba": ["the Utah Jazz"], "nhl": ["the Utah Mammoth"], "mls": ["Real Salt Lake"]},
    {"id": "portland", "names": ["portland", "oregon"],
     "area": "Portland", "nba": ["the Trail Blazers"], "mls": ["the Portland Timbers"], "wnba": ["the Portland Fire"]},
    {"id": "sacramento", "names": ["sacramento"],
     "area": "Sacramento", "nba": ["the Kings"],
     "more": "MLB's Athletics are playing in West Sacramento until their planned move to Las Vegas."},
    {"id": "san_antonio", "names": ["san antonio"],
     "area": "San Antonio", "nba": ["the Spurs"]},
    {"id": "austin", "names": ["austin"],
     "area": "Austin", "mls": ["Austin FC"],
     "more": "The Texas Longhorns are the other big draw, above all in college football."},
    {"id": "oklahoma_city", "names": ["oklahoma city", "okc", "oklahoma"],
     "area": "Oklahoma City", "nba": ["the Thunder"]},
    {"id": "buffalo", "names": ["buffalo"],
     "area": "Buffalo", "nfl": ["the Bills"], "nhl": ["the Sabres"]},
    {"id": "toronto", "names": ["toronto"],
     "area": "Toronto", "mlb": ["the Blue Jays"], "nba": ["the Raptors"], "nhl": ["the Maple Leafs"],
     "mls": ["Toronto FC"], "cfl": ["the Argonauts"], "wnba": ["the Tempo"]},
    {"id": "montreal", "names": ["montreal", "montr al"],
     "area": "Montreal", "nhl": ["the Canadiens"], "mls": ["CF Montreal"], "cfl": ["the Alouettes"],
     "gone": {"mlb": "the Expos moved to Washington in 2004"}},
    {"id": "vancouver", "names": ["vancouver"],
     "area": "Vancouver", "nhl": ["the Canucks"], "mls": ["the Vancouver Whitecaps"], "cfl": ["the BC Lions"],
     "gone": {"nba": "the Grizzlies moved to Memphis in 2001"}},
    {"id": "calgary", "names": ["calgary"],
     "area": "Calgary", "nhl": ["the Flames"], "cfl": ["the Stampeders"]},
    {"id": "edmonton", "names": ["edmonton"],
     "area": "Edmonton", "nhl": ["the Oilers"], "cfl": ["the Elks"]},
    {"id": "ottawa", "names": ["ottawa"],
     "area": "Ottawa", "nhl": ["the Senators"], "cfl": ["the Redblacks"]},
    {"id": "winnipeg", "names": ["winnipeg"],
     "area": "Winnipeg", "nhl": ["the Jets"], "cfl": ["the Blue Bombers"]},

    # ---- states with several metros ----
    {"id": "texas", "names": ["texas"],
     "reply": "Texas has the Dallas Cowboys and Houston Texans (football), the Texas Rangers and Houston Astros "
              "(baseball), the Dallas Mavericks, Houston Rockets and San Antonio Spurs (basketball) and the Dallas "
              "Stars (hockey), plus FC Dallas, the Houston Dynamo and Austin FC in MLS."},
    {"id": "florida", "names": ["florida"],
     "reply": "Florida has the Miami Dolphins, Tampa Bay Buccaneers and Jacksonville Jaguars (football), the Miami "
              "Marlins and Tampa Bay Rays (baseball), the Miami Heat and Orlando Magic (basketball) and the Florida "
              "Panthers and Tampa Bay Lightning (hockey), plus Inter Miami and Orlando City in MLS."},
    {"id": "california", "names": ["california"],
     "reply": "California has more pro teams than any other state: the 49ers, Rams and Chargers (football), the "
              "Dodgers, Angels, Giants and Padres (baseball), the Lakers, Clippers, Warriors and Kings (basketball) "
              "and the Kings, Ducks and Sharks (hockey), plus four MLS clubs, from LAFC to San Diego FC."},
    {"id": "ohio", "names": ["ohio"],
     "reply": "Ohio has the Cleveland Browns and Cincinnati Bengals (football), the Cleveland Guardians and "
              "Cincinnati Reds (baseball), the Cleveland Cavaliers (basketball) and the Columbus Blue Jackets "
              "(hockey), plus the Columbus Crew and FC Cincinnati in MLS."},
    {"id": "pennsylvania", "names": ["pennsylvania"],
     "reply": "Pennsylvania has the Philadelphia Eagles and Pittsburgh Steelers (football), the Phillies and Pirates "
              "(baseball), the 76ers (basketball) and the Flyers and Penguins (hockey), plus the Philadelphia Union "
              "in MLS."},
    {"id": "wisconsin", "names": ["wisconsin"],
     "reply": "Wisconsin has the Green Bay Packers (football) and, in Milwaukee, the Brewers (baseball) and the Bucks "
              "(basketball). The Packers are the only community-owned team in the major US leagues."},
    {"id": "north_carolina", "names": ["north carolina"],
     "reply": "North Carolina has the Carolina Panthers (football), the Charlotte Hornets (basketball) and Charlotte "
              "FC (MLS) in Charlotte, and the Carolina Hurricanes (hockey) in Raleigh. Duke, UNC and NC State make it "
              "a college basketball hotbed too."},

    # ---- cities abroad ----
    {"id": "london", "names": ["london"],
     "reply": "London's big football clubs are Arsenal, Chelsea, Tottenham Hotspur and West Ham, with Crystal Palace, "
              "Fulham and Brentford too. Harlequins and Saracens play rugby, and cricket is played at Lord's and the "
              "Oval."},
    {"id": "manchester", "names": ["manchester"],
     "reply": "Manchester has two of the world's biggest football clubs: Manchester United, at Old Trafford, and "
              "Manchester City, at the Etihad Stadium. Their derby is one of the fiercest in England."},
    {"id": "liverpool", "names": ["liverpool"],
     "reply": "Liverpool's two football clubs are Liverpool FC, who play at Anfield, and Everton, who moved to a new "
              "stadium at Bramley-Moore Dock in 2025. Their Merseyside derby is one of England's oldest rivalries."},
    {"id": "glasgow", "names": ["glasgow"],
     "reply": "Glasgow's big two are Celtic and Rangers, the Old Firm, Scottish football's fiercest rivalry, and the "
              "Glasgow Warriors play rugby."},
    {"id": "madrid", "names": ["madrid"],
     "reply": "Madrid's big football clubs are Real Madrid, at the Santiago Bernabeu, and Atletico Madrid, at the "
              "Metropolitano, with Rayo Vallecano and Getafe too. Real Madrid's basketball team is one of Europe's "
              "best."},
    {"id": "barcelona", "names": ["barcelona"],
     "reply": "Barcelona's big club is FC Barcelona, who play at the Camp Nou, and Espanyol is the city's second "
              "football club. Barca also has top basketball and handball teams."},
    {"id": "milan", "names": ["milan"],
     "reply": "Milan has two football giants, AC Milan and Inter Milan, who share the San Siro stadium. Their derby, "
              "the Derby della Madonnina, is one of Italy's biggest games."},
    {"id": "munich", "names": ["munich"],
     "reply": "Munich's big club is Bayern Munich, Germany's most successful team, at the Allianz Arena, and TSV 1860 "
              "Munich is the city's other historic football club."},
    {"id": "paris", "names": ["paris"],
     "reply": "Paris's big football club is Paris Saint-Germain, at the Parc des Princes, and Paris FC joined them in "
              "Ligue 1 in 2025. Stade Francais and Racing 92 play top-flight rugby."},
    {"id": "rome", "names": ["rome"],
     "reply": "Rome has two Serie A football clubs, AS Roma and Lazio, who share the Stadio Olimpico, and their derby "
              "is one of Italy's most heated."},
    {"id": "sydney", "names": ["sydney"],
     "reply": "Sydney has the Swans and the GWS Giants in Aussie rules (AFL), rugby league clubs such as the "
              "Roosters, Rabbitohs and Eels in the NRL, and Sydney FC and the Western Sydney Wanderers in soccer's "
              "A-League."},
    {"id": "melbourne", "names": ["melbourne"],
     "reply": "Melbourne is Australia's sports capital, with nine AFL clubs, including Collingwood, Carlton, Essendon "
              "and Richmond, plus the Melbourne Storm in rugby league and Melbourne Victory and Melbourne City in "
              "soccer's A-League."},
]
