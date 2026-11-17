"""Fan culture and sports trivia: rivalries, upsets, superstitions, trophies, mascots, quotes, books,
halls of fame, the greatest coaches, jerseys and memorabilia, tailgating, betting and the word
"soccer". Card values and authentication are the `collectibles` row in more_activities.py."""

_CARD = ["card", "cards", "sports cards", "baseball cards", "trading cards", "pokemon cards", "rookie card*"]

ENTRIES = [
    {"id": "sports.rivalries",
     "any": ["rivalr*"],
     "not": ["sibling*", "brother*", "sister*", "coworker*", "co workers", "colleague*", "friend*"],
     "answers": ["Some of the biggest rivalries are Real Madrid vs Barcelona, known as El Clasico, India vs Pakistan in "
                 "cricket, the Yankees vs the Red Sox, the Celtics vs the Lakers, Boca Juniors vs River Plate in Buenos "
                 "Aires and Ohio State vs Michigan in college football, along with duels like Federer vs Nadal and Ali "
                 "vs Frazier."]},
    {"id": "sports.upsets",
     "any": ["greatest upset*", "biggest upset*", "famous upset*", "sports upset*", "upsets in sport*", "upsets of all time",
             "underdog stor*", "underdog win*", "biggest underdog*", "greatest underdog*"],
     "answers": ["Famous upsets include the 1980 Miracle on Ice, when US college players beat the Soviet Union in Olympic "
                 "hockey, Buster Douglas knocking out Mike Tyson in 1990, 5,000-to-1 outsiders Leicester City winning "
                 "the 2016 Premier League, the Jets winning Super Bowl III in 1969, and Japan beating South Africa at the "
                 "2015 Rugby World Cup."]},
    {"id": "sports.superstitions",
     "any": ["superstition*", "superstitious", "lucky charm*", "good luck ritual*", "pregame ritual*", "pre game ritual*"],
     "also": [["sport", "sports", "athlete", "athletes", "player", "players", "game", "games", "team", "teams", "fans",
               "baseball", "hockey", "soccer", "basketball", "football", "tennis", "golf"]],
     "answers": ["Famous sports superstitions include Michael Jordan wearing his North Carolina shorts under his Bulls "
                 "uniform, Wade Boggs eating chicken before every game, Serena Williams wearing the same socks through a "
                 "tournament, NHL players growing playoff beards, and baseball players never mentioning a no-hitter in "
                 "progress or stepping on the foul line."]},
    {"id": "sports.trophies",
     "any": ["trophy", "trophies"],
     "also": [["famous", "most famous", "best known", "iconic", "biggest", "most prestigious", "coolest", "oldest",
               "greatest", "favorite", "best"]],
     "not": ["participation", "my son", "my daughter", "case", "shelf", "display"],
     "answers": ["The Stanley Cup is often called the most famous trophy in sport: it dates from 1893, has the winners' "
                 "names engraved on it, and every player on the winning team gets a day with it. Other icons are the "
                 "FIFA World Cup trophy, the NFL's Lombardi Trophy, golf's Claret Jug and Masters green jacket, and the "
                 "Wimbledon trophies."]},
    {"id": "sports.mascots",
     "any": ["mascot*"],
     "not": ["costume*", "school mascot ideas", "design"],
     "answers": ["Famous mascots include the Phillie Phanatic of the Phillies, Gritty of the Philadelphia Flyers, the San "
                 "Diego Chicken, Mr. Met, Benny the Bull of the Chicago Bulls and the Stanford Tree, plus live animal "
                 "mascots like Uga, the Georgia Bulldogs' bulldog."]},
    {"id": "sports.quotes",
     "any": ["sports quote*", "sport quote*", "quotes from athletes", "athlete quote*", "quotes from famous athletes",
             "quote from a famous athlete", "quotes about sport*", "quote about sport*", "motivational sports quote*",
             "inspirational sports quote*", "famous sports saying*"],
     "answers": ["A few favorites: \"You miss 100% of the shots you don't take\" (Wayne Gretzky), \"Float like a "
                 "butterfly, sting like a bee\" (Muhammad Ali), \"It ain't over till it's over\" (Yogi Berra) and \"I've "
                 "failed over and over and over again in my life, and that is why I succeed\" (Michael Jordan)."]},
    {"id": "sports.books",
     "any": ["sports book*", "book about sport*", "books about sport*", "book about baseball", "books about baseball",
             "book about football", "books about football", "book about basketball", "books about basketball",
             "book about soccer", "books about soccer", "book about golf", "book about tennis", "book about running",
             "books about running", "sports biograph*", "athlete biograph*", "sports memoir*", "baseball book*",
             "football book*", "basketball book*", "golf book*", "running book*"],
     "weight": 0.15,   # over the general book list (0.62), which named no sports books
     "answers": ["Great sports books include Moneyball by Michael Lewis, about the Oakland A's, The Boys of Summer by "
                 "Roger Kahn and Ball Four by Jim Bouton for baseball, Friday Night Lights by H. G. Bissinger, Open by "
                 "Andre Agassi, Born to Run by Christopher McDougall and The Boys in the Boat by Daniel James Brown."]},
    {"id": "sports.hall_of_fame",
     "any": ["hall of fame", "halls of fame"],
     "not": ["rock and roll", "rock n roll", "music", "songwriter*", "country music", "inventor*"],
     "answers": ["The Baseball Hall of Fame is in Cooperstown, New York, and the Pro Football Hall of Fame in Canton, Ohio. "
                 "Basketball's Naismith Hall of Fame is in Springfield, Massachusetts, where the game was invented, and "
                 "the Hockey Hall of Fame is in Toronto; each inducts new members every year."]},
    {"id": "sports.greatest_coach",
     "any": ["coach", "coaches", "manager", "managers"],
     "also": [["greatest", "best ever", "of all time", "most successful", "legendary", "most famous", "famous", "most titles",
               "most wins", "winningest", "best in history"]],
     "not": ["near me", "find a", "hire", "for my", "life coach", "career coach", "my coach", "become", "being a",
             "how to be", "how do i", "how can i", "tips", "should i", "bus", "coach bag", "project manager", "office",
             "store manager", "my manager"],
     "answers": ["John Wooden, who won 10 NCAA titles in 12 years at UCLA, is often called the greatest coach ever, along "
                 "with Vince Lombardi, Bill Belichick with six Super Bowls, Phil Jackson with 11 NBA titles, Red "
                 "Auerbach, Pat Summitt and, in soccer, Sir Alex Ferguson, who won 13 Premier League titles at "
                 "Manchester United."]},
    {"id": "sports.authentic_jersey",
     "any": ["authentic jersey*", "official jersey*", "real jersey*", "buy a jersey", "buy jerseys", "buying a jersey",
             "get a jersey", "jersey of my favorite", "replica jersey*", "fake jersey*", "team jersey*", "jersey for my"],
     "answers": ["For an authentic jersey, buy from the league's official store (the NBA Store, NFL Shop or MLB Shop, run by "
                 "Fanatics), the team's own shop, or the maker, like Nike or Adidas. Check for stitched numbers and "
                 "official tags, and be wary of prices far below retail on marketplaces, where fakes are common."]},
    {"id": "sports.card_collecting_start",
     "any": ["collecting sports cards", "collect sports cards", "card collecting", "collecting cards", "collecting baseball cards",
             "collect baseball cards", "collecting trading cards", "start collecting", "collecting football cards",
             "collecting basketball cards", "into card collecting"],
     "also": [_CARD + ["collecting"]],
     "not": ["stamp*", "coin*", "pokemon", "magic the gathering", "valuable", "worth", "value", "sell"],
     "answers": ["Pick a sport or a few favorite players, then start with affordable current packs or single cards from a "
                 "local card shop, eBay or apps like COMC. Learn what makes cards valuable (rookie cards, low print runs "
                 "and condition), keep them in penny sleeves and top loaders, and check recent sold prices on eBay "
                 "before buying anything expensive."]},
    {"id": "sports.memorabilia_value",
     "any": ["worth", "value", "valued", "appraise*", "appraisal", "how much can i sell", "how much would i get",
             "sell for"],
     "also": [["signed", "autograph*", "memorabilia", "jersey", "jerseys", "game worn", "game used", "signed ball"]],
     "not": ["card", "cards", "worth it", "worth watching", "worth the", "worth going", "worth buying", "worth getting",
             "worth trying", "car", "house"],
     "answers": ["It depends on who signed it, whether it was game-worn, its condition and above all authentication by PSA/DNA, "
                 "JSA or Beckett. Signed jerseys of current stars often sell for a few hundred dollars, legends like "
                 "Michael Jordan for thousands, and game-worn pieces for far more; check recent sold prices on eBay or "
                 "at auction houses like Heritage and Goldin."]},
    {"id": "sports.tailgating",
     "any": ["tailgat*"],
     "answers": ["Get to the lot when it opens for a good spot, and bring a canopy, folding chairs, a cooler and a portable "
                 "grill with easy food like burgers, brats and wings. Add games like cornhole, team colors and a speaker, "
                 "check the stadium's rules on grills and glass, and pack trash bags so you leave your spot clean."]},
    {"id": "sports.betting",
     "any": ["sports betting", "sports bet", "sports bets", "sports bettor*", "betting on sports", "bet on sports", "sportsbook*", "betting on games",
             "bet on games", "betting on football", "bet on football", "betting on the super bowl", "bet on the super bowl",
             "betting odds", "point spread", "moneyline"],
     "answers": ["Sports betting is legal in many places but not everywhere: in the US each state decides since a 2018 "
                 "Supreme Court ruling, and more than 35 states now allow it, mostly through licensed apps, while the UK "
                 "and much of Europe license it. You usually need to be 21 in the US or 18 in the UK, and it's wise to "
                 "treat it as paid entertainment with a strict budget."]},
    {"id": "sports.soccer_name",
     "any": ["called football", "called soccer", "why soccer", "word soccer", "name soccer", "soccer called",
             "call it soccer", "call it football", "say soccer"],
     "answers": ["\"Soccer\" comes from \"association football\": in 1860s England the game was called that to tell it apart "
                 "from rugby football, and students shortened \"association\" to \"soccer\". The word stuck in the US, "
                 "Canada and Australia, where other sports already used the name football, while most of the world kept "
                 "calling it football."]},
]
