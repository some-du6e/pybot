"""Who shows the biggest events, in the US and the UK, for modules/broadcasters.py. Rights deals
run for years, so these hold from one season to the next; "us" and "uk" are each one sentence,
and an event either side doesn't carry has no row for it."""

EVENTS = [
    {"id": "super_bowl", "names": [r"super ?bowls?", r"super bowl halftime show", r"halftime show"],
     "us": "In the US, the Super Bowl rotates each year among CBS, FOX and NBC, with ESPN and ABC joining the "
           "rotation from 2027, and it streams on that network's service, such as Paramount+ or Peacock.",
     "uk": "In the UK, Sky Sports shows it live, and DAZN streams it through NFL Game Pass."},
    {"id": "nfl_thanksgiving", "names": [r"thanksgiving (?:day )?(?:football|games?|nfl games?)", r"nfl (?:games? )?on thanksgiving"],
     "us": "The three NFL Thanksgiving games air on CBS, FOX and NBC, with the Detroit Lions and Dallas Cowboys "
           "hosting the afternoon games and NBC showing the night game."},
    {"id": "world_series", "names": [r"world series", r"mlb playoffs", r"baseball playoffs"],
     "us": "In the US, FOX has broadcast every World Series since 2000, with earlier playoff rounds spread across "
           "FOX, FS1 and other networks, and streaming through live-TV services that carry FOX."},
    {"id": "nba_finals", "names": [r"nba finals?"],
     "us": "In the US, the NBA Finals air on ABC, as they have every year since 2003, and stream through ESPN's "
           "app and live-TV services that carry ABC."},
    {"id": "stanley_cup", "names": [r"stanley cup(?: final| finals| playoffs)?", r"nhl playoffs"],
     "us": "In the US, the Stanley Cup Final alternates between ABC in even years and TNT in odd years, and in "
           "Canada it's on Sportsnet and CBC's Hockey Night in Canada."},
    {"id": "march_madness", "names": [r"march madness", r"final four", r"ncaa (?:men's |women's )?(?:basketball )?tournament"],
     "us": "In the US, March Madness games are split among CBS, TBS, TNT and truTV, with the Final Four and title "
           "game alternating between CBS and TBS each year, and the March Madness Live app streams every game."},
    {"id": "cfp", "names": [r"college football playoffs?", r"cfp", r"college football (?:national )?championship"],
     "us": "In the US, the College Football Playoff and the national championship game air on ESPN, with some "
           "early-round games on ABC and TNT."},
    {"id": "world_cup", "names": [r"(?:fifa )?world cup(?: final| games| matches)?"],
     "not": [r"women'?s world cup", r"womens world cup", r"rugby world cup", r"cricket world cup", r"t20 world cup",
             r"club world cup"],
     "us": "In the US, the men's FIFA World Cup airs on FOX and FS1 in English and on Telemundo and Universo in "
           "Spanish, with Spanish streaming on Peacock.",
     "uk": "In the UK, the BBC and ITV share the World Cup, so every match is free to watch on TV and on BBC "
           "iPlayer or ITVX."},
    {"id": "olympics", "names": [r"olympics?", r"olympic games", r"winter olympics", r"summer olympics"],
     "not": [r"special olympics", r"paralympics?"],
     "us": "In the US, NBC holds the Olympic rights, showing events on NBC and its cable channels, and Peacock "
           "streams every event live.",
     "uk": "In the UK, the BBC shows the Olympics free on TV and iPlayer, while Warner Bros. Discovery's pay "
           "services carry every event."},
    {"id": "wimbledon", "names": [r"wimbledon"],
     "us": "In the US, Wimbledon is on ESPN, with every court streaming on ESPN's app.",
     "uk": "In the UK, the BBC shows Wimbledon free on BBC One, BBC Two and iPlayer, with live coverage of every "
           "main court."},
    {"id": "premier_league", "names": [r"premier league", r"epl", r"english premier league"],
     "us": "In the US, Premier League games are on NBC, USA Network and the Peacock streaming service, which "
           "carries most matches.",
     "uk": "In the UK, live Premier League games are on Sky Sports and TNT Sports, and the BBC's Match of the Day "
           "shows highlights of every game."},
    {"id": "champions_league", "names": [r"champions league", r"ucl"],
     "us": "In the US, the Champions League is on CBS and Paramount+, which streams every match, with Spanish "
           "coverage on TUDN and ViX.",
     "uk": "In the UK, the Champions League is mostly on TNT Sports, with Amazon Prime Video showing one top match "
           "each Tuesday."},
    {"id": "masters", "names": [r"the masters(?: golf| tournament)?", r"masters (?:golf|tournament)", r"augusta masters"],
     "us": "In the US, the Masters is on ESPN for the first two rounds and CBS for the weekend, with every round "
           "streaming on Masters.com and the Masters app.",
     "uk": "In the UK, Sky Sports shows the Masters live, and the BBC shows highlights."},
    {"id": "kentucky_derby", "names": [r"kentucky derby"],
     "us": "In the US, the Kentucky Derby is on NBC, with streaming on Peacock, and the race itself goes off "
           "around 7 pm Eastern on the first Saturday in May."},
    {"id": "indy_500", "names": [r"indy ?500", r"indianapolis 500"],
     "us": "In the US, the Indianapolis 500 is on FOX, which took over IndyCar races from NBC, on the Sunday of "
           "Memorial Day weekend."},
    {"id": "daytona_500", "names": [r"daytona 500"],
     "us": "In the US, the Daytona 500 is on FOX, which shows the first part of every NASCAR Cup season."},
    {"id": "tour_de_france", "names": [r"tour de france"],
     "us": "In the US, the Tour de France is on NBC, with every stage streaming live on Peacock.",
     "uk": "In the UK, ITV4 shows every stage of the Tour de France free, and TNT Sports and discovery+ carry it "
           "too."},
    {"id": "six_nations", "names": [r"six nations", r"6 nations"],
     "us": "In the US, the Six Nations streams on Peacock.",
     "uk": "In the UK, the BBC and ITV share the Six Nations, so every match is free to watch."},
    {"id": "grand_national", "names": [r"grand national"],
     "uk": "In the UK, the Grand National is on ITV, free, with coverage of all three days of the Aintree "
           "festival."},
    {"id": "boat_race", "names": [r"(?:the )?boat race", r"oxford (?:and |v |vs )?cambridge boat race"],
     "uk": "In the UK, the BBC shows the Boat Race live and free on BBC One and iPlayer."},
    {"id": "oscars", "names": [r"oscars?", r"academy awards"],
     "us": "In the US, the Oscars air on ABC, as they have since 1976, and stream live on Hulu."},
    {"id": "grammys", "names": [r"grammys?", r"grammy awards"],
     "us": "In the US, the Grammys air on CBS and stream live on Paramount+."},
    {"id": "golden_globes", "names": [r"golden globes?(?: awards)?"],
     "us": "In the US, the Golden Globes air on CBS and stream on Paramount+."},
    {"id": "emmys", "names": [r"emmys?", r"emmy awards"],
     "us": "In the US, the Emmys rotate each year among ABC, CBS, FOX and NBC, and stream on that network's "
           "service."},
    {"id": "tonys", "names": [r"tony awards", r"tonys"],
     "us": "In the US, the Tony Awards air on CBS and stream on Paramount+."},
    {"id": "macys_parade", "names": [r"macy'?s (?:thanksgiving )?(?:day )?parade", r"thanksgiving (?:day )?parade"],
     "us": "The Macy's Thanksgiving Day Parade airs on NBC and streams on Peacock, from 8:30 am to noon in every "
           "US time zone."},
    {"id": "ball_drop", "names": [r"(?:new year'?s (?:eve )?)?ball drop", r"times square (?:ball|countdown)",
                                  r"new year'?s rockin'? eve", r"new year'?s eve countdown"],
     "us": "In the US, the Times Square ball drop is on ABC's Dick Clark's New Year's Rockin' Eve, and CNN, NBC "
           "and FOX run their own New Year's Eve shows too."},
    {"id": "eurovision", "names": [r"eurovision(?: song contest)?"],
     "us": "In the US, Eurovision streams on Peacock.",
     "uk": "In the UK, the BBC shows Eurovision live on BBC One and iPlayer, as it has for decades."},
]

# Where to check, after the answer.
CHECK = "The event's official website or app lists every broadcaster and stream."
