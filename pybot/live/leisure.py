"""Places to go near the user: fun venues (escape rooms, bowling, arcades, karaoke), live music
and nightlife, and places to play sport (courts, pools, golf, pickup games, adult leagues, races).

Each need names where to look the place up and one tip for that kind of place. Patterns are
longer than the broad ones in places.py ("bars", "parks", "classes", "groups"), so the more
specific need wins the tie-break.
"""

# An ask about opening hours goes to shop.hours, not to finding the place.
_HOURS = [r"open", r"opening", r"hours", r"closed", r"closing"]

# A "local" in the message makes it live, but an advice ask about the place ("What should I bring
# to my local shelter?", "Should I use a local groomer or do it myself?") wants the advice, which
# other modules give; these needs only answer where-is-one asks.
_ADVICE = [r"what should (?:i|we) (?:ask|bring|expect|consider|know|look for|wear|pack|say|check)",
           r"what (?:do|does|should) (?:i|we) need to (?:know|bring|ask)", r"should (?:i|we) (?:\w+ ){0,6}or",
           r"how (?:do|can|should) (?:i|we) (?:choose|pick|prepare|get ready|tell|know)", r"what are the rules",
           r"is it (?:safe|ok|okay|worth it|a good idea|normal)", r"what to (?:expect|bring|look for|ask)"]

NEEDS = [
    {"id": "places.escape_room",
     "any": [r"escape rooms?", r"escape games?"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Google Maps, Yelp or TripAdvisor show the escape rooms near you with ratings, and each venue's site lists "
         "its rooms with difficulty, group size and price. Book a slot online, since weekends fill up, and pick a "
         "room rated for beginners if it's your first time.",
     ]},
    {"id": "places.bowling",
     "any": [r"bowling(?: alleys?| lanes?| centers?)?", r"places? to bowl", r"(?:go|went) bowling"],
     # "What's the score of a perfect game in bowling?" is a fact, and a league wants places.leagues.
     "not": _ADVICE + _HOURS + [r"score", r"leagues?", r"perfect game"],
     "answers": [
         "Google Maps shows bowling alleys near you with prices and reviews, and most let you reserve a lane online, "
         "which is worth doing on Friday and Saturday nights. Many run cheaper weekday or late-night specials like "
         "unlimited bowling, and shoe rental is usually extra.",
     ]},
    {"id": "places.fun",
     "any": [r"arcades?", r"mini ?golf", r"miniature golf", r"putt putt", r"crazy golf", r"laser tag", r"go ?karts?",
             r"go ?karting", r"trampoline parks?", r"(?:roller|ice|skating) rinks?", r"(?:roller|ice) skating",
             r"axe throwing", r"paintball", r"batting cages?", r"board game (?:cafes?|bars?)", r"climbing gyms?",
             r"bouldering(?: gyms?)?", r"rock climbing(?: gyms?)?", r"indoor play (?:areas?|centers?|places?)",
             r"family (?:fun|entertainment) cent(?:er|re)s?", r"(?:vr|virtual reality) arcades?"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Google Maps or Yelp shows the ones near you with ratings, photos and prices, and each venue's own site "
         "lists its hours, deals and booking. Weekday afternoons are usually the quietest and cheapest, and many "
         "places sell cheaper tickets or combo passes online.",
     ]},
    {"id": "places.karaoke",
     "any": [r"karaoke(?: bars?| rooms?| places?| spots?| nights?| clubs?| lounges?)?"],
     "not": _ADVICE + _HOURS + [r"machines?", r"apps?", r"songs?", r"at home"],
     "answers": [
         "Google Maps or Yelp lists karaoke bars and private karaoke rooms near you, and bars usually post their "
         "karaoke nights on their website or Instagram. Private rooms are booked by the hour, so going with a "
         "group splits the cost, and weeknights are easier to get into.",
     ]},
    {"id": "places.live_music",
     "any": [r"jazz (?:bars?|clubs?|lounges?|spots?|places?|venues?|nights?)", r"blues (?:bars?|clubs?)",
             r"piano bars?", r"live music (?:venues?|bars?|spots?|places?|tonight|nights?)", r"music venues?",
             r"bars? with live music", r"places? (?:with|to (?:hear|see|listen to)) live music",
             r"places? to (?:hear|see|listen to) (?:jazz|blues|a band|bands|live bands?)"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Songkick, Bandsintown and the venue's own website or Instagram list who's playing near you each night, "
         "and a Google Maps search for 'live music' or 'jazz club' shows the spots with reviews. Many jazz clubs "
         "charge a cover or a drink minimum, and the early set is easier to get into.",
     ]},
    {"id": "places.nightlife",
     "any": [r"pubs?", r"breweries", r"brewery", r"brewpubs?", r"taprooms?", r"beer gardens?", r"wine bars?",
             r"cocktail bars?", r"rooftop bars?", r"dive bars?", r"speakeas(?:y|ies)", r"nightclubs?",
             r"night clubs?", r"dance clubs?", r"clubs to go dancing", r"places? to go dancing", r"gay bars?",
             r"bars?", r"nightlife", r"places? (?:to|for) (?:a )?drinks?", r"places? to go out", r"happy hours?"],
     "not": _ADVICE + _HOURS + [r"sports bars?", r"(?:watch|see|catch|show|showing) the (?:game|match|fight|race)",
                      r"bar exam", r"granola bars?", r"protein bars?", r"salad bars?", r"bars? of soap",
                      r"chocolate bars?", r"pull up bars?", r"monkey bars?", r"handlebars?"],
     "answers": [
         "Google Maps or Yelp shows the bars near you with ratings, photos and price levels, and recent reviews "
         "tell you about the crowd, the music and how busy it gets. Many post happy hours, trivia and live music "
         "nights on their website or Instagram, so check before you go.",
     ]},
    {"id": "places.courts",
     "any": [r"(?:tennis|basketball|pickleball|volleyball|badminton|squash|racquetball|handball|netball) courts?",
             r"courts? (?:to|where i can|where we can) play", r"(?:soccer|football|baseball|softball|rugby|cricket) (?:fields?|pitch(?:es)?|grounds?)",
             r"skate ?parks?", r"(?:running|athletics) tracks?",
             r"(?:play|practice|shoot) (?:some )?(?:tennis|pickleball|basketball|hoops|volleyball|soccer|football|badminton|squash"
             r"|frisbee|disc golf)"],
     "not": _ADVICE + _HOURS,
     "answers": [
         "Your city's parks and recreation website lists its public courts and fields, most of them free and "
         "first come, first served, and Google Maps shows the ones near you. Many cities let you book tennis or "
         "pickleball courts online, and early mornings and weekday afternoons are the quietest.",
     ]},
    {"id": "places.pickup",
     "any": [r"pick ?up (?:games?|basketball|soccer|football|volleyball|hockey|ultimate)",
             r"(?:play|join|find) (?:a |some )?(?:pick ?up|casual|drop in) (?:games?|basketball|soccer|volleyball|hockey)",
             r"drop in (?:basketball|soccer|volleyball|hockey|games?)", r"people to play (?:basketball|soccer|tennis|pickleball|volleyball|football) with"],
     "not": _ADVICE,
     "answers": [
         "Busy public courts and fields usually have regular pickup games in the early evening and on weekend "
         "mornings, so showing up then is the easiest way in. Meetup, local Facebook groups and apps like "
         "OpenSports list drop-in games, and community centers and the Y run cheap drop-in sessions.",
     ]},
    {"id": "places.pool",
     "any": [r"swimming pools?", r"(?:public|community|outdoor|indoor|local|city|heated) pools?", r"pools?",
             r"lap swim(?:ming)?", r"open swim", r"aquatic(?:s)? cent(?:er|re)s?", r"swimming baths",
             r"places? to (?:go )?swim(?:ming)?", r"(?:somewhere|where) (?:to|i can|can i|we can|can we) (?:go )?swim(?:ming)?"],
     "not": _ADVICE + _HOURS + [r"pool (?:table|tables|hall|halls|cue|cues)", r"car ?pool\w*", r"swim lessons?", r"swimming lessons?",
                      r"pool (?:cleaning|cleaner|service|chemicals?|chlorine)"],
     "answers": [
         "Your city's parks and recreation website lists its public pools with lap swim and open swim times, and "
         "the Y and many gyms have pools you can use with a day pass. Outdoor pools are often open only in summer, "
         "so check the season dates and times before you go.",
     ]},
    {"id": "places.golf",
     "any": [r"golf courses?", r"driving ranges?", r"golf (?:ranges?|simulators?)", r"places? to (?:play|practice) golf",
             r"tee times?", r"(?:play|playing) (?:a round of )?golf", r"topgolf"],
     "not": _ADVICE + _HOURS + [r"mini ?golf", r"miniature golf", r"crazy golf", r"putt putt"],
     "answers": [
         "GolfNow and each course's own website show public courses near you with tee times and green fees, and "
         "booking online is often cheaper, especially for twilight rounds late in the day. A driving range is the "
         "cheapest place to warm up or learn first.",
     ]},
    {"id": "places.leagues",
     "any": [r"(?:adult|rec|recreational|intramural|social|coed|co ed|amateur|community|city|local) (?:\w+ )?(?:sports? )?leagues?",
             r"(?:soccer|softball|kickball|volleyball|basketball|hockey|flag football|ultimate frisbee|ultimate|pickleball"
             r"|tennis|dodgeball|baseball|rugby|cricket|netball|darts|pool) (?:leagues?|teams? to join|clubs?)",
             r"sports? leagues?", r"teams? (?:i|we) (?:can|could) join", r"join (?:a|an) (?:\w+ )?team"],
     "not": _ADVICE + [r"little league", r"youth", r"kids'?", r"children'?s?", r"high school", r"premier league",
             r"champions league", r"major league", r"nfl", r"nba", r"mlb", r"nhl", r"fantasy"],
     "answers": [
         "Your city's parks and recreation department runs cheap adult leagues each season, and social sports "
         "groups like Volo or ZogSports organize coed leagues in many cities. Most let you sign up alone as a free "
         "agent and put you on a team, so you don't need a group.",
     ]},
    {"id": "events.races",
     "any": [r"(?:5|10|15)k(?: races?| runs?| walks?)?", r"fun runs?", r"road races?", r"running races?", r"running events?",
             r"half marathons?", r"marathons?", r"triathlons?", r"duathlons?", r"color runs?", r"turkey trots?",
             r"charity (?:walks?|runs?|rides?|races?)", r"obstacle (?:races?|courses? races?)", r"mud runs?",
             r"(?:bike|cycling) (?:races?|events?)", r"races? (?:to (?:run|enter|sign up for)|i can (?:run|enter))"],
     "not": _ADVICE + [r"f1", r"formula (?:1|one)", r"nascar", r"grand prix", r"horse", r"derby", r"motogp", r"indycar",
             r"tour de france", r"train\w* plan", r"how (?:do|should|can) i (?:train|prepare)", r"\d+k (?:steps|followers)"],
     "answers": [
         "RunSignup, Active.com and Running in the USA list upcoming races near you by date and distance, and local "
         "running stores and clubs know the small ones. Sign up early, since prices usually go up closer to race "
         "day, and pick a flat course for your first one.",
     ]},
]
