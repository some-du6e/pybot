"""Live event asks: what's on locally, concerts, films showing, theater, game schedules,
where a game or title is on TV or streaming, school events, adoption days, markets and
amusement parks."""

from ..understanding.live_sports import MATCHUP, PLAY_NEXT_TEAM

# Asks for the famous ones ("Do you know any popular ones?") want names: the examples module.
_FAMOUS = [r"popular ones", r"famous ones", r"best ones", r"big ones", r"biggest", r"most popular", r"well known",
           r"famous", r"best known"]
# Who won or is up for an award ("Who won best picture this year?") or a TV contest ("Who won The Voice
# last night?"): their own needs, never the sports-scores reply.
_AWARDS = [r"oscars?", r"academy awards?", r"grammys?", r"grammy awards?", r"emmys?", r"golden globes?", r"tony awards?",
           r"tonys", r"baftas?", r"nobel(?: prizes?)?", r"pulitzer(?: prizes?)?", r"booker(?: prizes?)?", r"palme d'or",
           r"vmas?", r"brit awards?", r"(?:billboard|american) music awards?", r"cma awards?", r"bet awards?",
           r"best (?:picture|film|movie|actor|actress|director|album|song|new artist|drama|comedy|supporting \w+)",
           r"(?:album|song|record|artist|player|book) of the year", r"awards?(?: show| shows| ceremony| ceremonies)?"]
_CONTESTS = [r"survivor", r"the voice", r"american idol", r"big brother", r"bake off", r"dancing with the stars",
             r"strictly(?: come dancing)?", r"the bachelor(?:ette)?", r"masterchef", r"love island", r"x factor",
             r"got talent", r"drag race", r"eurovision", r"the traitors", r"top chef", r"the amazing race",
             r"reality (?:show|tv|series)", r"(?:singing|cooking|baking|dance|talent) (?:show|competition|contest)"]

NEEDS = [
    {"id": "events.general",
     "any": [r"events?", r"festivals?", r"things to do", r"what is (?:going on|happening|on)", r"anything (?:fun|going on|happening)",
             r"somewhere (?:fun|to go|nice to go)", r"(?:fun|family|kid|kids|child) (?:friendly )?(?:places?|things|activities|outings?|ideas)",
             r"(?:take|bring) (?:the |my |our )?(?:kids|children|family|son|daughter|toddler|grandkids)",
             # bare "what can i do" also ends worries ("noise near my house. What can I do?"), so it needs a when or where
             r"(?:fun|something) to do", r"what can i do (?:this|today|tonight|tomorrow|in|around|near|nearby|for fun)",
             r"happening", r"activities"],
     "not": _FAMOUS,
     "answers": [
         "I can't see local listings, but Eventbrite, Facebook Events and your city's tourism or community calendar "
         "show what's on near you and when. The library and local news sites list free events too, and popular "
         "festivals are much less crowded early in the day.",
     ]},
    {"id": "events.parade",
     "any": [r"parades?", r"fireworks(?: shows?| displays?)?"],
     "answers": [
         "Your city's website, parks department or local news posts the time and route for parades and fireworks, "
         "plus road closures and parking. Arrive early with a chair or blanket, since the best viewing spots fill up "
         "an hour or more ahead.",
     ]},
    {"id": "events.job_fairs",
     "any": [r"job fairs?", r"career fairs?", r"hiring events?", r"recruiting events?"],
     "answers": [
         "Your local job center, nearby colleges and Eventbrite list job and career fairs near you, and LinkedIn and "
         "Indeed post hiring events too. Bring copies of your résumé and a 30-second introduction about the work "
         "you're looking for.",
     ]},
    {"id": "events.signups",
     "any": [r"tryouts?", r"try outs?", r"auditions?", r"sign ups?", r"signups?", r"registration", r"enroll\w*"],
     "answers": [
         "The club's, league's or school's website and social media post dates for tryouts and sign-ups, and the coach "
         "or front office can tell you what to bring. Spots often fill early, so ask to join their email list.",
     ]},
    {"id": "events.concerts",
     "any": [r"concerts?", r"gigs?", r"live music", r"tour dates?", r"touring", r"on tour",
             r"(?:who is|what bands are|which bands are) playing"],
     "not": _FAMOUS + [r"virtual", r"online", r"livestream\w*", r"streamed", r"tickets?", r"world series", r"finals",
                       r"playoffs?", r"championship", r"nba", r"nfl", r"mlb", r"nhl", r"world cup", r"league"],
     "answers": [
         "I can't see current tour dates, but Songkick, Bandsintown or Ticketmaster list concerts near you, and they'll "
         "alert you when artists you like announce a show. Venue websites often post smaller local gigs that the big "
         "sites miss.",
     ]},
    {"id": "events.virtual",
     "any": [r"virtual (?:concerts?|shows?|events?|festivals?)", r"online (?:concerts?|shows?|events?)",
             r"livestream\w* (?:concerts?|shows?)", r"(?:concerts?|shows?) (?:online|streamed|livestreamed)"],
     "answers": [
         "Virtual concerts are mostly streamed on YouTube, Twitch, Instagram Live or ticketed sites like Veeps, and "
         "artists announce them on their social media. Following your favorite artists on Bandsintown or Songkick is "
         "the easiest way to hear about the next one.",
     ]},
    {"id": "events.movies",
     "any": [r"movies?", r"films?", r"showtimes?", r"cinema", r"(?:in|at the) theat(?:er|re)s?", r"what is (?:playing|showing)"],
     # "What popular movies are in theaters?" wants a few names: the trends module has them.
     "not": _FAMOUS + [r"popular", r"trending", r"best", r"top", r"hits?", r"good", r"recommend\w*",
                       r"netflix", r"hulu", r"disney", r"prime video", r"streaming", r"stream", r"on tv", r"festivals?",
                       r"radio", r"come out", r"coming out", r"release date", r"out yet",
                       r"(?:a|the) play", r"plays", r"musicals?", r"broadway"],
     "answers": [
         "I can't see today's listings, but your cinema's website or app, Fandango, or a 'movies near me' search shows "
         "what's playing and the showtimes. Matinees and discount days are usually the cheapest way to see a new "
         "release.",
     ]},
    {"id": "events.theater",
     "any": [r"musicals?", r"plays", r"(?:a|the) play", r"theat(?:er|re) (?:shows?|productions?)", r"productions?", r"broadway",
             r"west end", r"ballet", r"opera"],
     "not": [r"school", r"learn\w*", r"lessons?", r"class(?:es)?", r"studios?"],
     "answers": [
         "I can't see current listings, but your local theater's website and your city's arts calendar show what's "
         "playing, and TodayTix covers big cities like New York and London. Matinees, rush tickets and day-of "
         "lotteries are the cheapest way in.",
     ]},
    {"id": "events.sports",
     "any": [r"next (?:(?:home|away|big|playoff|league|road|title) )?(?:game|match|fixture|race|fight|bout)", r"when (?:do|does|is|are) (?:the |they |their )?\w+(?: \w+)? (?:play|playing|game|match)",
             r"(?:game|match|fixture)s? (?:schedule|times?|tonight|today|this weekend)", r"who is playing tonight",
             r"(?:what time|when) is (?:the |their )?(?:game|match|kickoff|kick off)", r"their next game",
             r"(?:team|season|league)'?s? schedule", PLAY_NEXT_TEAM],
     # the score of today's match is a scores ask
     "not": [r"tv", r"channel", r"stream\w*", r"watch", r"school", r"bus", r"train", r"sleep", r"work schedule",
             r"scores?", r"who won", r"results?", r"standings"],
     "answers": [
         "I can't see live schedules, but the team's website or app, or the league's site, has the next game time, "
         "the TV channel and tickets. Searching the team's name on Google shows the next game at the top, and team "
         "apps can remind you before kickoff.",
     ]},
    {"id": "events.fight_schedule",
     "any": [r"next (?:big )?(?:ufc |boxing |mma |title )?(?:fight|bout|card|event)", r"when is the (?:big )?(?:fight|bout)",
             r"what time (?:is|does) the (?:big )?(?:fight|bout|main event|main card)", r"fight night",
             r"(?:fight|bout|card)s? (?:schedule|tonight|this weekend|this week)"],
     "also": [[r"boxing", r"boxers?", r"fights?", r"bouts?", r"ufc", r"mma", r"wrestling", r"wwe"]],
     "not": [r"tv", r"channel", r"stream\w*", r"watch", r"pay per view", r"ppv"],
     "answers": [
         "Fight dates are set by the promoter, so the UFC's or the boxing promoter's website and ESPN's fight schedule "
         "list upcoming cards with start times and where they'll be shown. On a big night the main event often starts "
         "three or four hours after the first preliminary bout.",
     ]},
    {"id": "events.tv_fight",
     "any": [r"tv", r"channel", r"television", r"stream\w*", r"pay per view", r"ppv", r"watch"],
     "also": [[r"boxing", r"fight", r"bout", r"ufc", r"mma", r"wrestling"]],
     "answers": [
         "Big boxing and fight nights are usually on pay-per-view or a streaming service rather than regular TV, and "
         "the event's official website or the promoter's social media lists the official broadcaster in your country. "
         "Order or sign up a day early so you're not stuck at the start.",
     ]},
    {"id": "events.tv_game",
     "any": [r"what channel", r"on (?:tv|television)", r"(?:watch|stream) the (?:game|match|race)", r"televised",
             r"broadcast", r"where can i watch"],
     "also": [[r"games?", r"match(?:es)?", r"races?", r"super bowl", r"world cup", r"olympics", r"final", r"finals",
               r"playoffs?", r"grand prix", r"series", r"tournaments?", r"championships?", r"grand slams?", r"majors?",
               r"wimbledon", r"us open", r"french open", r"australian open", r"masters", r"fights?", r"bouts?", r"meets?"]],
     # "a sports bar to watch the game" wants the bar (places.bar)
     "not": [r"netflix", r"hulu", r"disney", r"prime video", r"bars?", r"pubs?", r"places? to watch"],
     "answers": [
         "TV rights vary by country and season, so the league's or event's official website lists the channel and "
         "streaming service, and searching the game on Google usually shows where it's on. Without cable, the "
         "broadcaster's app or a sports bar is often the easiest way to watch.",
     ]},
    {"id": "events.scores",
     "any": [r"who (?:won|is winning)", r"final score", r"scores?", r"results?", r"standings", r"league table",
             r"how(?: did| are| were|'re) the \w+(?: \w+)? (?:do|doing|doin)",
             r"who is (?:leading|top of|on top of|first in) (?:the )?(?:\w+ )?(?:league|division|conference|table|standings|group)",
             r"in first place", r"top of the (?:league|table|standings|division|conference)"],
     # "How soon will I see results?" after a few weeks of running or Pilates is about progress, not scores.
     "not": [r"credit score", r"test", r"exam", r"sat", r"blood", r"election", r"radio",
             r"(?:see|seeing|notice|noticing|get|getting|show|showing|expect|any|real|visible|quick|quicker|faster"
             r"|lasting) results"] + _AWARDS + _CONTESTS,
     "answers": [
         "I can't see live scores, but ESPN, BBC Sport or the league's own app has live scores, results and "
         "standings, and searching the team's name on Google shows the latest result at the top. Turn on alerts "
         "in the app to get your team's scores as they happen.",
     ]},
    {"id": "events.awards",
     "any": [r"who (?:won|wins|will win|is going to win|is nominated|got nominated|was nominated|took home)",
             r"winners?", r"won", r"nominees?", r"nominated", r"nominations?", r"results?"],
     "also": [_AWARDS],
     "answers": [
         "I can't see the latest results, but the award's official website and the ceremony's Wikipedia page list "
         "the winner in every category as soon as it's announced, and a quick search shows the big ones at the top. "
         "Nominees are usually announced a month or two before the ceremony.",
     ]},
    {"id": "events.tv_contest",
     "any": [r"who (?:won|wins|will win|is going to win|is winning|went home|was eliminated|got eliminated|got voted off"
             r"|was voted off|is still in|made it to the final)", r"winners?", r"won", r"eliminated", r"voted off",
             r"finale", r"results?"],
     "also": [_CONTESTS],
     "answers": [
         "I can't see the latest episodes, but the show's official website and social media post the result right "
         "after it airs, and searching the show and season shows it at the top. If you haven't watched yet, stay off "
         "social media until you do, since spoilers spread fast.",
     ]},
    {"id": "events.matchup",
     # who is playing in or made the final (understanding/live_sports.py)
     "any": [MATCHUP],
     "not": [r"halftime", r"half time", r"sing\w*", r"perform\w*", r"anthem"],
     "answers": [
         "I can't see this season's results, but the league's or tournament's official site or app, ESPN or BBC Sport show the "
         "bracket and who has made it through, and searching the event's name on Google shows the matchup, date and "
         "TV channel at the top.",
     ]},
    {"id": "events.release",
     "any": [r"come out", r"comes out", r"coming out", r"release date", r"released", r"out yet", r"next season",
             r"new season", r"when (?:is|does) (?:the |her |his |their |its )?(?:new|next) \w+(?: \w+){0,3} (?:come|coming|out|release|premiere\w*)"],
     "answers": [
         "Release dates often shift, so the studio's, publisher's or artist's official site and social media are the "
         "most reliable source, and Google shows the latest date at the top of a search. For shows and films, the "
         "'Remind Me' button in your streaming app tells you the day it arrives.",
     ]},
    {"id": "events.lineup",
     "any": [r"lineup", r"line up", r"who is (?:performing|playing|headlining)", r"headlin\w+", r"set times?"],
     "answers": [
         "The festival's or venue's official website and app post the lineup and, closer to the date, the set times, "
         "and Songkick or Bandsintown show where each artist is playing. Following the festival on social media gets "
         "you changes and late additions first.",
     ]},
    {"id": "events.tv_listings",
     "any": [r"what is on (?:tv|television)", r"on (?:tv|television) tonight", r"tv (?:guide|listings?|schedule)",
             r"what is on tonight"],
     "answers": [
         "Your TV provider's guide, the TV Guide app or a quick 'what's on TV tonight' search shows tonight's "
         "listings for your channels, and JustWatch shows what's new on each streaming service.",
     ]},
    {"id": "events.streaming",
     "any": [r"(?:on|streaming on) (?:netflix|hulu|disney plus|disney|prime video|amazon prime|max|hbo max|hbo|peacock|paramount plus|apple tv)",
             r"where can i (?:watch|stream)", r"streaming (?:anywhere|now|yet)", r"available to stream"],
     # esports stream free on Twitch and YouTube (the sports module's esports watch cell); what to watch on a
     # service is its own originals (pybot/knowledge/entertainment/qualified.py), whether a title is there is live
     "not": [r"e ?sports?", r"competitive gaming", r"what (?:should|to|can) (?:i |we )?watch",
             r"(?:good|best|popular|great|top) (?:new )?(?:shows?|movies?|films?|series|originals|ones|things to watch)",
             r"anything good", r"worth watching", r"watch first", r"start with"],
     "answers": [
         "Streaming catalogs change by country and month, so JustWatch or Reelgood will tell you where a title is "
         "streaming right now, or whether it's only to rent or buy. New movies usually reach streaming a few weeks "
         "to a few months after they leave theaters.",
     ]},
    {"id": "events.school",
     "any": [r"school (?:play|musical|concert|show|event|events|fair|trip|calendar|performance)", r"parent teacher",
             r"open house", r"school's (?:play|musical|concert|show|event)"],
     "answers": [
         "I don't have your school's calendar, so I can't tell you the date or time, but the school office, newsletter, "
         "website or parent app will list them with any ticket details. Arrive early for a good seat, since school "
         "shows fill up fast with families.",
     ]},
    {"id": "events.adoption",
     "any": [r"adoption (?:events?|days?|fairs?)", r"adopt\w*"],
     "also": [[r"pets?", r"dogs?", r"cats?", r"puppy", r"puppies", r"kittens?", r"animals?", r"shelters?", r"rescue"]],
     "answers": [
         "Local shelters and rescue groups post adoption events on their websites and social media, and Petfinder or "
         "Adopt-a-Pet lets you search adoptable pets near you anytime. You can also visit a shelter on a regular day, "
         "where staff can tell you each pet's energy level and history.",
     ]},
    {"id": "events.markets",
     "any": [r"farmers? markets?", r"farmer's markets?", r"flea markets?", r"night markets?", r"christmas markets?",
             r"craft fairs?"],
     "answers": [
         "Your city's website or a 'farmers market near me' search lists local markets with their days and hours, and "
         "many post vendor lists on social media. Go early for the best selection or near closing for deals, and bring "
         "cash and a few bags.",
     ]},
    {"id": "events.amusement",
     "any": [r"amusement parks?", r"theme parks?", r"water parks?", r"fun parks?"],
     "not": [r"admission", r"tickets?", r"price", r"prices", r"cost", r"how much"],
     "answers": [
         "Searching 'amusement park' or 'theme park' in Google Maps shows the ones within driving distance, with "
         "ratings, hours and ticket links. Buy tickets online ahead and arrive at opening to ride the big attractions "
         "before the lines build.",
     ]},
]
