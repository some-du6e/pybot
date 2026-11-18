"""Is the user asking for live or local facts we can not know?

"When is the next bus?", "What's the weather like today?", "Any festivals near me?",
"What airlines fly from my city?", "Is the library open on Sundays?", "What's your return
policy?". References for these make facts up; an honest reply that says where to check
beats them, so modules should not invent an answer when is_live(turn) is true. The
answers themselves come from modules/live.py.

The test looks at the ask clause (turn.focus). When the ask is bare ("Do you have any
recommendations?") its subject comes from the context, so every sentence is checked, one
at a time (a cue never spans two sentences). Not live:
- time words alone: "I'm cooking for friends tonight, any tips?" is an ordinary request.
  They count only next to a live noun (weather, traffic, sales, concerts, shows...);
- climate asks: "What's the weather like in Paris in May?" (weather needs a now-cue or a
  bare ask);
- trend asks: "What's a popular show right now?" names a few popular things (trends);
  a schedule or place cue ("tonight", "in theaters", "near me") makes them live again;
- the user telling us the weather while asking something else: "It's snowing today. Any
  ideas?" (a message with no ask at all keeps the ask-for-details reply);
- "Do you have any tips for ...?": the ask has its own subject, so the context is ignored;
- general asks: usually, typically, in general, most stores, of all time, ever, longest-running,
  in the winter, in December, on Sundays, on weekends, on holidays ("Are banks usually open on
  Saturdays?") have a stable answer, unless a here-and-now cue is also there (today, this
  weekend, right now, near me, local, still, yet). live_shape(turn) reports them, so the live
  module can still answer, at a backstop score, an ask nothing else covers.
"""

import re

from .live_sports import PLAY_NEXT, matchup_ask, results_ask


def _rx(body):
    return re.compile(r"(?:^| )(?:" + body + r")(?= |$|\?)")


# "Nearest" and "closest" measure from the user ("Where's the nearest pharmacy?", "the closest Walmart
# to me"), but not when they measure from something else ("Which planet is closest to the sun?", "the
# closest airport to Yosemite", "the closest relative of the whale"), round a number ("to the nearest
# tenth") or rank people and matches ("my closest friend", "the closest thing to").
_NEAR_MOST = (r"(?:nearest|closest)(?!(?: \w+){0,3} (?:to|of) (?!(?:me|us|here|home|where|my|our)\b))"
              r"(?! (?:stars?|planets?|galaxy|galaxies|moons?|whole|tenths?|hundredths?|thousandths?|tens?|hundreds?"
              r"|thousands?|millions?|dollars?|cents?|integer|decimal|percent|degrees?|inch|inches|minutes?|hours?"
              r"|friends?|relatives?|family|cousins?|colleagues?|coworkers?|co workers?|ally|allies|companions?"
              r"|confidants?|thing|match|equivalent|guess|estimate|answer|substitute|alternative|neighbou?rs?)\b)")
# Places that only make sense relative to where the user is.
_HERE_BODY = (r"near me|nearby|" + _NEAR_MOST + r"|close to me|around me|around here|in town|downtown"
              r"|city cent(?:er|re)s?|town cent(?:er|re)|where i live|near where i live"
              r"|(?:near|close to) (?:my|our) (?:home|house|place|apartment|office|work|school|hotel)"
              r"|in (?:my|our|the) (?:area|city|town|neighbou?rhood|region|state|county|zip code)"
              r"|(?:my|our) (?:city|town|area|neighbou?rhood)"
              r"|close by|near here|within walking distance")
_HERE = _rx(_HERE_BODY + r"|local")
_LOCAL = _rx(_HERE_BODY +
             r"|public transport(?:ation)? options|being built|available on (?:regular )?(?:tv|netflix|streaming)"
             r"|what channel|on (?:tv|television) (?:tonight|today|this weekend)"
             r"|in theat(?:er|re)s|at the (?:cinema|movies)|on broadway")
# "local" is the user's locality unless the message is about a trip ("local crafts in Japan").
_LOCAL_WORD = _rx(r"local")
_TRAVEL = _rx(r"trip|travel\w*|visit\w*|vacation|holiday|abroad|souvenirs?|tourists?|japan|italy|france|spain|mexico|china|india")

# Apps and providers people ask "is X down?" about.
_SERVICES = (r"youtube|netflix|instagram|facebook|whatsapp|discord|gmail|google|tiktok|snapchat|spotify|twitter|reddit|amazon"
             r"|prime video|hulu|disney plus|xbox live|playstation network|psn|steam|fortnite|roblox|chatgpt|outlook|zoom|slack"
             r"|icloud|verizon|at t|t mobile|comcast|xfinity|spectrum|starlink|paypal|venmo|uber|lyft|doordash"
             r"|the (?:site|website|app|server|servers|game servers?)")
_GROCERY = r"(?:eggs|milk|bread|butter|coffee|beef|chicken|groceries|food|bananas|avocados|meat|cheese)"
# "Is it going to be foggy?", "Will it be mild on Saturday?", "Is it supposed to get colder this week?":
# bare, or with a time cue; "Is it hot in Dubai?" names a place, not a time, and stays a climate ask.
_WX_ADJ = (r"hot|hotter|cold|colder|warm|warmer|cool|cooler|chilly|humid|muggy|windy|breezy|gusty|sunny|sunnier|cloudy"
           r"|cloudier|overcast|nice|nicer|rainy|wet|dry|snowy|stormy|icy|foggy|misty|hazy|frosty|freezing|mild|clear"
           r"|scorching|boiling|gloomy")
_WX_BE = (r"(?:is|will) it (?:be |going to be |gonna be |(?:supposed|expected|meant|likely|forecast) to be |get |getting "
          r"|going to get |(?:supposed|expected) to get |stay |turn )?(?:" + _WX_ADJ + r")")
_WX_TIME = (r"today|tonight|tomorrow|later|outside|out|out there|right now|now|this (?:morning|afternoon|evening|weekend|week)"
            r"|next week|(?:on |this |next )?(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)"
            r"|(?:for |over )?the weekend|in the (?:morning|afternoon|evening)")

# Facts that change by the hour, or are only known to a business or to the user's own accounts.
_ALWAYS = _rx(
    # weather data
    r"forecast\w*|current weather|current temperature|temperature (?:outside|today|tonight|tomorrow|right now)"
    r"|outside today|is it going to (?:rain|snow|storm|hail|be sunny|be hot|be cold|be windy)|will it (?:rain|snow|be)"
    r"|is (?:a|the) storm coming|storm coming|any (?:storm|weather|severe weather|tornado|flood) (?:warnings?|alerts?|watch\w*)"
    r"|(?:storm|thunderstorm|tornado|flood|hurricane|weather|heat|winter storm|wind|frost) (?:warnings?|watch(?:es)?|alerts?|advisor(?:y|ies))"
    r"|how (?:hot|cold|warm|windy|humid|chilly) (?:is it|will it be|is it going to (?:be|get)) (?:outside|out|today|tonight|tomorrow|now|right now|this \w+)"
    r"|how (?:hot|cold|warm|windy|humid|chilly) (?:is it|will it be|is it going to (?:be|get))(?= \?|$)"
    r"|(?:need|bring|take|wear) (?:an |a |my )?(?:umbrella|raincoat|rain jacket|jacket|coat) (?:today|tonight|tomorrow|this \w+)"
    r"|what (?:should|do) i wear (?:outside |out )?(?:today|tomorrow|this (?:morning|afternoon|weekend))(?= \?|$)"
    r"|uv index|pollen count|air quality (?:today|now|right now|like|index)|out today"
    r"|is it (?:going to be )?(?:hot|cold|warm|chilly|humid|windy|sunny|cloudy|nice|raining|snowing) (?:today|tonight|tomorrow|outside|out|this weekend)"
    r"|when will (?:the )?(?:rain|snow|storm|heat|wind)\w*|umbrella (?:today|tonight|tomorrow)|jacket (?:today|tonight|tomorrow)"
    r"|(?:weather|forecast|rain|snow)(?: \w+){0,2} (?:for |over |on )?(?:the weekend|next week|saturday|sunday|monday|tuesday|wednesday|thursday|friday)"
    r"|what time (?:is|does) (?:the )?(?:sunset|sunrise|sun set|sun rise|sun go down|sun come up)"
    r"|what is the (?:water|sea|ocean|lake) temperature|(?:water|sea|ocean) temperature (?:today|now|right now|this \w+)"
    r"|fishing report|surf report|snow report|ski report|snow conditions|how is the surf|surf (?:like|looking)"
    r"|waves (?:like|looking|today)|tide times?|when is (?:high|low) tide"
    # traffic and transit
    r"|traffic (?:like|today|right now|now|this morning|report)|current traffic|traffic situation|any traffic"
    r"|(?:is|will) there (?:be )?(?:any |a lot of |much |heavy |bad |a )?traffic|how (?:is|bad is) (?:the )?traffic"
    r"|traffic (?:be|going to be) (?:bad|heavy|light)"
    r"|is there (?:a|an|any) (?:bus|train|shuttle|tram|subway|ferry|metro)(?:es|s)? (?:that goes|that runs|going)"
    r"|(?:is|are) (?:it|the (?:bus|buses|train|trains|subway|metro|tram|ferry|line|lines)) (?:still )?running"
    # statement order ("wondering if the trains are running on time"), closing times, a stop near a
    # place, transit or a bike path to it, and what the user's city has
    r"|(?:bus|buses|train|trains|subway|metro|tram|trams|ferry|ferries) (?:is|are) (?:still )?(?:running|operating)"
    r"(?: late| on time| behind| today| tonight| tomorrow| now| right now| this \w+| on (?:sundays?|saturdays?|weekends|holidays))"
    r"|(?:what time|when) does (?:the )?(?:last )?(?:bus|train|subway|metro|tram|ferry|light rail|tube|underground)"
    r"(?: \w+){0,2} (?:stop|stops|finish|end)(?: running)?|how late (?:does|do) (?:the )?(?:bus|buses|train|trains|subway|metro|tram|ferry) run"
    r"|is there (?:a|an|any) (?:\w+ )?(?:bus|train|shuttle|tram|subway|ferry|metro|light rail)(?:es|s)?"
    r" (?:that (?:goes|runs|stops|will take)|stopping|near|to (?:the|my|our)|from (?:the|my|our))"
    r"|(?:is|are) there (?:any )?(?:public transport\w*|public transit|transit)(?: options)? (?:to|from|that goes|near|around)"
    r"|(?:does|do) (?:my|this|the|our) (?:city|town|area|neighbou?rhood|airport) have (?:a|an|any) (?:\w+ )?(?:train|subway|metro"
    r"|bus|tram|light rail|shuttle|bike share|bike sharing|ferry)"
    r"|is there (?:a|an|any) (?:bike|cycle|bicycle|cycling) (?:path|lane|trail|route)s? (?:that goes|that runs|going|to|from|near|in)"
    r"|construction on (?:the |my )?(?:highway|road|roads|freeway|interstate|bridge|route|way)"
    r"|road closures?|is the (?:road|highway|bridge|airport|station) (?:closed|open)"
    r"|(?:are|is) the (?:roads?|highways?|streets?) (?:going to be )?(?:icy|slippery|clear|closed|flooded|open|bad|safe|snowy)"
    r"|which (?:bus|train|tram|subway|line) (?:goes|should i take|do i take)|what (?:bus|train) (?:goes|should i take|do i take)"
    r"|bus fare|train fare|fares?|admission|ticket prices?|tickets? cost|price of (?:the )?tickets?"
    r"|how much (?:are|is|do|does)(?: the)? (?:tickets?|admission|entry|entrance)"
    r"|showtimes?|opening hours|opening times?|closing time|business hours|store hours|hours of operation|open today|still open"
    r"|open late|open yet|still available|closes? on (?:sundays?|saturdays?|holidays?|weekends)|visiting hours"
    r"|(?:is|are) (?:the |my |our )?\w+(?: \w+)? (?:closed|open) (?:today|tonight|tomorrow|right now|now|this \w+|next \w+|on \w+)"
    r"|open (?:on )?(?:mondays?|tuesdays?|wednesdays?|thursdays?|fridays?|sundays?|saturdays?|holidays?|weekends|christmas"
    r"|easter|thanksgiving|new year's day|new year's eve|labor day|memorial day|independence day|july 4th"
    r"|right now|late tonight)"
    r"|what time does (?:the )?(?!sun )\w+(?: \w+){0,5} (?:open|close|leave|arrive|depart|start)"
    r"|when does (?:the )?(?!sun )\w+(?: \w+){0,3} (?:open|close)"
    r"|next (?:bus|train|show|flight|tram|ferry|episode|subway|metro)|when is the next|when does the next"
    # a team's next game; the user's own ("before my next game") is _OWN_NEXT
    r"|(?<!my )(?<!our )next (?:home |away |big )?(?:game|match|fight|bout)"
    # who leads the league; how much snow is on the slopes
    r"|who is (?:leading|top of|on top of|first in) (?:the )?(?:\w+ )?(?:league|division|conference|table|standings|group)"
    r"|(?:who is|which team is) in first place"
    r"|how much (?:new |fresh )?snow (?:is|is there|has|have|did)(?: \w+){0,3} (?:on|at) the (?:slopes?|mountains?|resorts?|runs?|hill|pistes?)"
    r"|(?:snow|conditions) (?:on|at) the (?:slopes|mountain|resort|runs|pistes)"
    r"|last (?:bus|train|tram|ferry|subway|metro)|(?:bus|train|tram|ferry|subway|metro) (?:schedule|timetable|times)"
    r"|(?:bus|train|tram|ferry|subway|metro|flight|plane)s? (?:running (?:late|on time)|delayed|late|on time|cancel\w*)"
    r"|(?:is|are) (?:the |my |our )?(?:bus|buses|train|trains|tram|ferry|subway|metro|flight|line)s? (?:running|delayed)"
    r"|(?:subway|trains?|bus|buses|metro|ferry|line|service|flights?) (?:running|operating|on time|delayed|cancelled|canceled)"
    r"|any (?:delays|cancellations)|delays on"
    r"|(?:is|are) (?:my|our|the) (?:flight|train|bus|ferry)s?(?: \w+){0,3} (?:delayed|late|on time|cancel\w*)"
    # prices that move daily
    r"|how much (?:is|are|does|do|would|will) (?:a |an |the )?(?:flights?|plane tickets?|airfare|train tickets?|uber|lyft|taxi|cab|ride)(?= |$|\?)"
    r"|flight prices?|gas prices?|price of gas|petrol prices?|exchange rate|stock price|share price|price of bitcoin|bitcoin price"
    r"|stock market (?:today|doing)|news today|today's news|latest news|in the news"
    r"|out yet|release date|on tv tonight|what is on tv|lineup|who is performing|who is playing at"
    r"|when (?:does|is|will) (?:the |her |his |their |its )?(?:new|next|latest) \w+(?: \w+){0,5} (?:come out|coming out|be out|out|released?|premiere\w*|drop)"
    r"|who (?:won|is winning) (?:the |last night's |tonight's |today's |yesterday's |this week's |last week's )?(?:\w+ )?(?:game|match|race|fight|bout)"
    r"|who (?:won|is winning)(?: \w+){0,4} (?:last night|yesterday|today|tonight|this weekend)"
    r"|final score|what (?:is|was) the (?:final |latest |current )?score(?= \?|$| of (?:the|tonight's|today's|last night's) (?:\w+ )?(?:game|match)| in the (?:game|match))"
    # who a team plays next; how a team did is results_ask in _live_clause
    r"|score of the (?:\w+ )?(?:game|match)|standings|" + PLAY_NEXT +
    r"|who (?:got|was|were|is getting|will get|is going to get) (?:voted off|eliminated|sent home|kicked off)"
    r"|what time is the (?:game|show|concert|parade|fireworks|match|event)"
    r"|how busy (?:is|are|will) (?:the|it)|how long is the (?:wait|line|queue)|wait times?|how long (?:are|is) the (?:lines?|waits?|queues?)"
    r"|what is the wait|wait (?:time|times) at|on tour"
    # "touring" a band does; "touring an apartment" or a campus does not.
    r"|touring(?! (?:an? |the |my |our |some |new |potential |prospective )?(?:apartments?|houses?|homes?|flats?|condos?"
    r"|rentals?|propert(?:y|ies)|places?|schools?|colleges?|campus(?:es)?|universit(?:y|ies)|daycares?|open houses?))"
    # "track my steps / progress / calories" is not a delivery
    r"|where is my (?:order|package|parcel|delivery|refund)|status of my|when will my"
    r"|track (?:my|an|the|a) (?:order|orders|package|packages|parcel|parcels|delivery|deliveries|refund|shipment|purchase)"
    r"|tracking (?:number|numbers|info|information|link|code|details|status)"
    r"|check my (?:order|account|balance|booking|reservation)"
    r"|my (?:order|package|parcel|delivery|flight|booking|reservation|refund|payment) (?:status|arrive|arriving|be delivered|ship|shipped|go through|confirmed|delayed|on time)"
    # one business's stock, policy or booking
    r"|in stock|out of stock|back in stock|(?:have|got|carry|stock) (?:this|these|that|it|them|one|any)(?: \w+){0,2} in (?:a |an |my )?(?:size|small|medium|large|xl|xs|extra|petite)"
    r"|(?:your|their|the store's|the shop's) (?:return|returns|refund|exchange|shipping|delivery|price match\w*) polic\w*"
    r"|return policy|returns policy|refund policy|exchange policy"
    r"|(?:still )?(?:get|buy|find) tickets? (?:for|to)|tickets? (?:still )?(?:available|left|on sale|sold out)|any tickets?"
    r"|do you have any (?:available|tickets?|left|in stock)|sold out"
    r"|do you (?:offer|sell|carry|ship|deliver|provide|accept|stock|price match)"
    # "What sizes do you have?" asks a shop; "What age do you have to be...?" is a rule.
    r"|what (?!i |we |you )\w+(?: \w+)? do you (?:have(?! to )|offer|sell|carry|provide)"
    r"|when is (?:the |my |our |his |her |their )?(?:\w+'s )?(?:\w+ )?(?:play|concert|recital|parade|fair|performance|graduation|open house)"
    r"|(?:is|are) (?!there )\w+(?: \w+){0,5} (?:on|streaming on) (?:netflix|hulu|disney plus|disney|prime video|amazon prime|max|hbo max|hbo|peacock|paramount plus)"
    r"|where can i (?:watch|stream)"
    r"|(?:can|could|would|will) you (?:please )?(?:help me )?(?:book|reserve|make (?:a |me a )?(?:reservation|booking|appointment)"
    r"|schedule (?:a|an|me a|my)|order (?:me |us )?(?:a|an|some)|buy (?:me |us )?(?:a|an|some|tickets?))"
    r"|(?:is|are) (?:the |it |this |that |they )?(?:\w+ ){0,3}(?:on|showing on|broadcast on) (?:regular |free |live |cable |network )?(?:tv|television)"
    # more weather: the day's high, humidity, heat waves and frost, snow totals, dark, sky, aurora
    r"|" + _WX_BE + r"(?= \?|$)|" + _WX_BE + r"(?: \w+){0,4} (?:" + _WX_TIME + r")"
    r"|(?:the|today's|tonight's|tomorrow's) (?:high|low)s?(?: temperature| temp)?(?: (?:for )?(?:today|tonight|tomorrow))?(?= \?|$)"
    r"|(?:today's|tonight's|tomorrow's) (?:high|low)s?"
    r"|(?:heat ?waves?|cold snaps?|cold fronts?|cold spells?|warm spells?|blizzards?|snow ?storms?|rain ?storms?|tropical storms?"
    r"|frosts?|freezes?|hard freeze) (?:coming|on the way|on its way|expected|forecast\w*|predicted|tonight|tomorrow|this week"
    r"|this weekend|next week)"
    r"|(?:is|will) there (?:be |going to be )?(?:a |any )?(?:frost|heat ?wave|cold snap|cold spell)"
    r"|how much (?:snow|rain) (?:are we|will we|we are|we will|is (?:it|there) (?:going|supposed|expected)"
    r"|are they (?:saying|predicting|forecasting|calling for)|is (?:forecast|expected|predicted|coming))"
    r"|(?:are we|will we|we are|we will) (?:supposed to |expected to |going to )?(?:get|getting|have|see) (?:any |some |much |more |a lot of )?"
    r"(?:snow|rain|storms?|sun|sunshine|frost|hail)(?= |$|\?)"
    r"|is it (?:supposed|expected|meant|likely) to (?:rain|snow|storm|hail|warm up|cool down|freeze"
    r"|(?:be|get) (?:hot|hotter|cold|colder|warm|warmer|cool|cooler|nice|sunny|cloudy|windy|rainy|snowy|stormy|chilly"
    r"|humid|freezing|mild|clear|dry|wet))"
    r"|(?:what time|when) (?:does|will|is) it (?:get|getting|going to get) (?:dark|light)"
    r"|(?:need|bring|take|carry|pack) (?:an |a |my )?umbrella(?: (?:to|for) (?:work|school|class|the office|my walk|my run"
    r"|my commute|the game))?(?= \?|$)"
    r"|(?:will|is) the (?:sky|skies) (?:be |going to be )?(?:clear|cloudy|overcast)|clear skies? (?:tonight|today|tomorrow)"
    r"|cloud cover (?:tonight|today|tomorrow)"
    r"|(?:see|catch|spot) the (?:northern|southern) lights (?:tonight|from here|this week)|(?:northern|southern) lights (?:tonight|forecast)"
    r"|aurora (?:forecast|tonight|alerts?)"
    r"|(?:how|what) is the humidity(?: like)?(?: (?:today|right now|now|outside|tonight|tomorrow|here))?(?= \?|$)"
    r"|humidity (?:today|right now|now|tonight|tomorrow)"
    # strikes, trip time right now, bridges and tunnels, rooms for tonight
    r"|(?:train|rail|railway|bus|transit|subway|tube|metro|tram|airport|airline|transport|transportation) strikes?"
    r"|(?:is|are) there (?:a |any )?strikes? (?:today|tomorrow|this week|on)"
    r"|(?:bus|train|tube|subway|metro|tram|rail|railway|transit|airline|airport) (?:\w+ ){0,2}(?:on|going on) strike"
    r"|how long (?:will|would|does|is) it (?:take|going to take)(?: me| us)?(?: to)? (?:get|drive|walk|bike|cycle|ride|commute|go)"
    r"(?: \w+){0,5} (?:right now|now|today|tonight|this morning|this evening|this afternoon|in (?:this|current|today's) traffic"
    r"|at rush hour)"
    r"|(?:is|are) (?:the )?(?:\w+ ){0,2}(?:bridge|tunnel|bridges|tunnels) (?:open|closed)"
    r"|(?:hotel|motel|hostel) rooms? (?:for )?tonight|(?:a|any) rooms? for tonight"
    r"|(?:hotels?|rooms?|motels?|campsites?|hostels?) (?:are |is )?(?:still )?(?:available|free|vacant|left)(?: \w+){0,4}"
    r" (?:tonight|today|tomorrow|this weekend|right now|now)|(?:hotel )?vacanc(?:y|ies) (?:tonight|this weekend)"
    # outages: power, internet, apps
    r"|(?:is|are) there (?:a |an |any )?(?:power |internet |cable |phone |cell |network |service |electricity )?outages?"
    r"|(?:is|are) (?:the )?(?:power|electricity|internet|wifi|wi fi|cable|cell service|phone service|network) (?:out|down)"
    r"|(?:is|are) (?:" + _SERVICES + r") down"
    # roads, listings, closures, power coming back, repairs today
    r"|how (?:are|is) the (?:roads?|highways?|freeways?|streets?|driving conditions?)(?: looking| today| right now| now| this morning)?(?= \?|$)"
    r"|what is (?:playing|showing|on) (?:at|in) (?:the |my |our )?(?:local )?(?:theat(?:er|re)s?|cinemas?|movies|multiplex)"
    r"|(?:will|are|is) (?:the )?schools? (?:be |going to be )?(?:closed|closing|cancel\w*|delayed|shut)"
    r"|(?:power|electricity|lights|internet|wifi|wi fi) (?:just |has |have |keeps? |kept )?(?:went|gone|go|going|goes|cut|cuts"
    r"|cutting) (?:out|off|down)"
    r"|when will (?:the |my |our )?(?:power|electricity|lights|internet|wifi|wi fi|service|it) (?:be |come )?(?:back|restored|fixed)"
    r"|(?:get|have) (?:it|them|this|my \w+(?: \w+)?) (?:fixed|repaired|serviced) (?:today|tonight|tomorrow|right now|now|this week)"
    # moon phases, eclipses and meteor showers
    r"|(?:next|upcoming) (?:full moon|new moon|(?:solar |lunar |total )?eclipse|meteor shower|supermoon|blood moon|blue moon)"
    r"|(?:full moon|new moon|eclipse|meteor shower|supermoon) (?:tonight|today|tomorrow|this (?:week|weekend|month))"
    r"|(?:what|which) (?:phase|moon phase) is (?:the moon|it)|(?:moon phase|phase of the moon) (?:tonight|today)"
    r"|(?<!often )is (?:there|it) (?:a )?(?:full|new) moon"
    r"|(?:has|have|is|are|was|were) (?:the |tonight's |today's |this )?(?:\w+ ){0,2}(?:been |got |gotten )?(?:cancel\w*|postponed"
    r"|rescheduled|called off|rained out)"
    # school closings and snow days
    r"|(?:is|are) there (?:any )?(?:school|classes) (?:today|tomorrow)|snow day (?:today|tomorrow)"
    r"|(?:will|is) (?:there be |it be |tomorrow be |it going to be )a snow day"
    r"|school (?:closings?|closures?|delays?) (?:today|tomorrow|this morning|tonight)"
    r"|(?:are there|is there|any) (?:any )?school (?:closings?|closures?|delays?)"
    # grocery prices that move week to week
    r"|price of (?:a |an )?(?:dozen )?" + _GROCERY + r"(?: \w+){0,2} (?:right now|today|now|currently|at the moment|these days)"
    r"|(?:egg|milk|bread|grocery|food|coffee|beef|meat|butter) prices? (?:right now|today|now|currently|at the moment|these days)")
# "When is my next game?" asks for a schedule; "How do I calm my nerves before my next game?" does not.
_OWN_NEXT = _rx(r"(?:my|our) next (?:home |away |big )?(?:game|match|fight|bout)")
_WEEKDAY = r"(?:this|next|coming) (?:monday|tuesday|wednesday|thursday|friday|saturday|sunday)"
_NOW = _rx(r"upcoming|coming up|happening|" + _WEEKDAY +
           r"|this (?:weekend|week|evening|afternoon|morning|month|summer|winter|spring|fall|autumn|year|season|term|semester)"
           r"|tonight|today|tomorrow|later today|right now|currently|at the moment|now|soon|last night|yesterday")
# Times that point at a schedule rather than at what is in fashion.
_SCHEDULE = _rx(_WEEKDAY + r"|upcoming|coming up|happening|tonight|today|tomorrow|this (?:weekend|week|evening|afternoon|morning|month)")
# Data that is always live; and nouns that are live next to a schedule word but can be trends.
_HARD_NOUN = _rx(r"weather|forecast\w*|rain|raining|rainy|rainfall|snow|snowing|snowfall|snowy|storms?|temperature|wind|windy"
                 r"|sunny|traffic|(?:any|big|good|best|clearance|holiday) sales?|sales? (?:on|at|going on)|on sale|deals?"
                 r"|discounts?|tickets?|delays?|delayed|cancel\w*|open|thunderstorms?|bitcoin|crypto\w*|stock market|stocks|dow|nasdaq"
                 r"|score|scores|results?|won|winners?|nominees?|nominated|nominations?|lineup|crowded|surf|waves|tides?"
                 r"|humidity|humid|heat ?waves?|frost|cold snap|cloudy|cloud cover|clear skies?|aurora\w*"
                 r"|northern lights|southern lights|outages?|power cuts?|blackouts?|closings?|closures?")
_SOFT_NOUN = _rx(r"events?|festivals?|concerts?|gigs?|shows?|playing|showing|games?|match(?:es)?|musicals?|performances?"
                 r"|productions?|exhibitions?|exhibits?|fairs?|parades?|fireworks|screenings?|premieres?"
                 r"|(?:school|the|a|class) play|(?:farmers?|flea|night|christmas) markets?|adoption (?:events?|days?|drives?|fairs?)"
                 r"|tryouts?|auditions?|sign ups?|signups?|registration")
# More things to go to, live next to a schedule word like the soft nouns above, but not when the
# event is the user's own ("my 5k tomorrow", "hosting a trivia night"), and museums and zoos not
# on a trip ("Which museum should I visit today in Rome?"), where travel modules answer.
_OUTING_BODY = (r"workshops?|camps?|story ?times?|fun runs?|5ks?|10ks?|half marathons?|marathons?|triathlons?"
                r"|running races?|road races?|comedy (?:shows?|nights?)|stand up(?: comedy| shows?)?|comedians?|improv shows?"
                r"|open mics?|open mic nights?|trivia(?: nights?)?|quiz nights?|pub quiz(?:zes)?|karaoke(?: nights?)?"
                r"|networking events?|mixers?")
_OUTING = _rx(_OUTING_BODY)
_SIGHT = _rx(r"museums?|art galler(?:y|ies)|exhibits?|exhibitions?|zoos?|aquariums?|planetariums?")
_OWN_EVENT = _rx(r"(?:my|our|his|her|their|hosting|organi[sz]ing|running|planning|throwing|having|doing) (?:\w+ ){0,2}(?:"
                 + _OUTING_BODY + r")")
# "What's a popular show right now?" is a trend ask unless a schedule or place cue says otherwise.
_TREND = _rx(r"popular|trending|hot|in style|in fashion|best|top|biggest|famous|cool|latest|new|good")
# A weather ask with nothing after it ("What's the weather like?") is about here and now;
# "What's the weather like in Paris in May?" is about climate.
_BARE_WEATHER = re.compile(r"^(?:so |and |hey |hi )?(?:what is|how is|what will|how will|what does|how does) the weather"
                           r"(?: going to be| gonna be| be| look| looking| doing)?(?: like)?"
                           r"(?: (?:here|outside|out there|out|where i am|where you are|right now|now|today|tonight|tomorrow"
                           r"|this \w+|for (?:today|tonight|tomorrow|this \w+)))? ?\??$")
# The same ask about one part of the weather: "What is the wind like today?", "How's the rain looking
# tonight?". It needs a time or here word, since "What is the wind like?" can be a general ask.
_BARE_WX_PART = re.compile(r"^(?:so |and |hey |hi )?(?:what is|how is|what will|how will|what does|how does) the "
                           r"(?:wind|winds|rain|snow|temperature|temp|humidity|sky|skies|surf|sea|waves|visibility)"
                           r"(?: going to be| gonna be| be| look| looking| doing)?(?: like)?"
                           r" (?:here|outside|out there|out|where i am|right now|now|today|tonight|tomorrow"
                           r"|this \w+|for (?:today|tonight|tomorrow|this \w+)) ?\??$")
# "Will the weather be nice?" (picnic on Saturday) but not "...nice in Lisbon in October?"
_WEATHER_BE = re.compile(r"^(?:will|is) the weather (?:be|going to be|supposed to be)(?: \w+){0,2} ?\??$")
# The user telling us the weather is not asking for it: "It's a beautiful sunny day today."
_STATED = re.compile(r"^(?:it is|it was|it has been|it will be|it looks like|it feels like|it is going to be|we are having|we have)\b")
# ...nor is a story about what already happened, question or not: "We had a big storm last night
# and my cat hid all night."
_PAST_STORY = re.compile(r"^(?:we|i) (?:had|got|have had)\b|^there (?:was|were)\b|^it (?:rained|snowed|stormed|poured|hailed|was|had been)\b"
                         r"|^(?:last night|yesterday)\b")

# Habitual, seasonal and record asks have a stable answer even when they name a live thing:
# "Are banks usually open on Saturdays?", "What time does the sun set in the winter?", "What
# channel is the Super Bowl usually on?", "What's the longest-running show on Broadway?". They
# are general unless a here-and-now cue is also there ("...open on Sundays near me?",
# "...still open?", "this winter"): modules/usual_hours.py and the knowledge files answer them.
_DAYS = r"mondays|tuesdays|wednesdays|thursdays|fridays|saturdays|sundays"
_MONTHS = r"january|february|march|april|may|june|july|august|september|october|november|december"
_GENERAL = _rx(r"usually|typically|normally|generally|in general|on average|as a rule|tends? to"
               r"|most (?:\w+ )?(?:stores|shops|restaurants|museums|banks|post offices|libraries|places|businesses"
               r"|malls|supermarkets|grocery stores|pharmacies|bars|pubs|cafes|gyms|offices|theaters|theatres|cinemas)"
               r"|of all time|ever|longest running|longest runs?"
               r"|(?:in|during|over) (?:the )?(?:winter|summer|spring|fall|autumn)(?:time| months)?"
               r"|(?:in|during) (?:" + _MONTHS + r")"
               r"|(?:on|over|during) (?:the )?(?:" + _DAYS + r"|weekends|weekdays"
               r"|(?:public |bank |federal |national |the )?holidays)|at (?:the )?weekends|during the week"
               r"|on (?:a|any) (?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|weekend|weekday|holiday)")
# ...and what makes them about here and now after all.
_STILL = _rx(r"still|yet|anymore|(?:next|this|on this) (?:week|weekend|month|monday|tuesday|wednesday|thursday"
             r"|friday|saturday|sunday)")


def general(s):
    """A habitual, seasonal or record ask with no here-and-now cue: not a live ask."""
    return bool(_GENERAL.search(s)) and not (_NOW.search(s) or _HERE.search(s) or _STILL.search(s))


def near_user(s):
    """A place cue tied to where the user is: near me, nearby, in my city, local, downtown."""
    return bool(_HERE.search(s))


def here_and_now(s):
    """A time cue that ties the ask to one moment: today, tonight, right now, this weekend,
    still, yet, next Monday. Place cues (near me, local) do not count."""
    return bool(_NOW.search(s) or _STILL.search(s))


# Asks about how a thing works or what it is: "How do weather forecasts work?", "What is an
# exchange rate?", "Why does it rain?".
_CONCEPT = re.compile(r"^(?:how (?:do|does|is|are|can|could) (?:\w+ ){0,5}(?:work|made|measured|calculated|predicted|determined|formed|form"
                      r"|decide|set|price|chosen|named|change|vary)\b"
                      r"|why (?:do|does|is|are|did|do we|does it) |what (?:causes|determines|affects|makes) "
                      r"|what (?:does|do) (?:\w+ ){1,4}mean\b|what (?:is|are) (?:a|an) \w+(?: \w+)? \??$)")

# Asks about how forecasts, alerts and weather readings work, not for today's (task #198): "How accurate
# are weather forecasts?", "How do forecasters predict the weather?", "What's the difference between a
# tornado watch and a warning?", "What is a winter storm watch?", "Is a UV index of 8 bad?", "What AQI is
# unhealthy?". "Is there a tornado warning?" and "What's the UV index today?" stay live.
_ALERT = r"(?:watch|watches|warning|warnings|advisory|advisories|alert|alerts)"
_READING = r"(?:uv index|uv|uvi|aqi|air quality index|air quality|heat index|pollen count|dew point|wind chill)"
_WX_CONCEPT = re.compile(
    r"^(?:how (?:accurate|reliable|trustworthy|precise|dependable)\b"
    r"|how (?:far|long|many days) (?:ahead|out|in advance)\b"
    r"|how (?:do|does|did|can|could|are|is|would) (?:the )?(?:weather ?(?:men|man|people|forecasters?|services?"
    r"|satellites?|radars?|balloons?|models?)|forecasters?|meteorologists?|scientists?|computers?|forecasting)\b"
    r"|how (?:do|does|did|can|could|would) (?:they|you|people|experts) (?:\w+ ){0,2}(?:figure out|work out|calculate"
    r"|measure|count|determine|predict|forecast|rate|name|track|issue|decide)\b"
    r"|what (?:is|are) the differences? between\b"
    r"|(?:can|could|should) (?:you|we|i|people|one) (?:really |ever |always )?(?:trust|rely on|believe|count on)\b"
    r"|why (?:are|is|do|does|did) (?:the |weather )*(?:forecasts?|forecasters?|weather ?(?:men|man|apps?|reports?)"
    r"|meteorologists?)\b"
    r"|(?:is|are) (?:the |weather )*(?:forecasts?|weather reports?|weather apps?) (?:ever |usually |often |always "
    r"|really )?(?:accurate|reliable|right|wrong|trustworthy)\b"
    r"|what (?:is|are) (?:a |an )?(?:\w+ ){0,3}" + _ALERT + r" \??$"
    r"|what (?:do|does) (?:a |an |the )?(?:\w+ ){0,3}" + _ALERT + r" (?:mean|means|stand for)\b"
    r"|what (?:do|does) (?:a |an |the )?(?:high |low )?" + _READING + r"s? (?:\w+ )?(?:mean|means|measure|measures"
    r"|tell|tells|show|shows|stand for|stands for)\b)"
    r"|(?:^| )" + _READING + r"(?: \w+){0,2} (?:of |at |is |was |reading |reads )?\d+(?= |$)"
    r"|(?:^| )(?:what|which) " + _READING + r" (?:is|are|level|reading|number|counts? as|can|should|do|does|would"
    r"|means?|makes?)\b"
    r"|(?:^| )(?:a|an) (?:high|low|good|bad|safe|dangerous|unhealthy|normal|comfortable|moderate) " + _READING + r"\b")

# "Are there any big ones?", "Do you know any?": an availability ask about something named earlier.
_EXISTS = re.compile(r"^(?:are there|is there|do you know|do you have any|know of|where can i|any (?:good|big|popular) ones"
                     r"|any (?:details|info|information|updates|recommendations|suggestions)\b)")
# ...but "Do you have any tips for ...?" carries its own subject.
_OWN_ASK = _rx(r"tips?|advice|strateg\w*|techniques?|tricks?|hacks?|how to|ideas? (?:for|on) \w+ing")


# Asks for advice or explanations are answerable anywhere, even about tonight's storm or
# tomorrow's game, so a time word next to a live noun does not make them live.
_GENERAL_ASKS = frozenset(("advice", "howto", "opinion", "request", "explain", "why", "definition", "used_for"))


def scope(turn):
    """The text the ask is about: the ask clause, or the whole message for a bare ask or an
    availability ask that points back at the context."""
    focus = turn.focus or turn.text
    if _OWN_ASK.search(focus):
        return focus
    if (turn.subject and turn.subject == turn.topic and not _names(focus, turn.subject)) or _EXISTS.match(focus):
        return turn.text
    return focus


def _names(focus, subject):
    """Whether the ask clause states its subject itself: "I'm going to a hockey game tonight.
    How long is a hockey game?" asks about hockey games, not about tonight's."""
    return (" " + subject + " ") in (" " + focus + " ")


def _clauses(turn):
    """The ask clause alone, or every sentence when the scope is the whole message."""
    s = scope(turn)
    if s == turn.focus or len(turn.sentences) < 2:
        return (s,)
    return turn.sentences


# Asks about how local things are started, run or what they usually hold: "How can I start a community
# garden in my neighborhood?", "How do local parades get organized?", "What kinds of events do local
# libraries host?". The place cue says where it happens, not that the user wants listings, so only a
# here-and-now cue or a search near the user ("near me", "nearby") keeps them live (#847); live_shape
# still reports them, so the pointer stays a backstop.
_MAKE_VERB = (r"(?:start\w*|organi[sz]\w*|run|runs|plan\w*|host\w*|set up|creat\w*|form\w*|get involved|work\w*"
              r"|happen\w*|fund\w*|paid for|pay for|decid\w*|chos\w*|elect\w*|celebrat\w*|promot\w*|advertis\w*"
              r"|improv\w*|support\w*|throw\w*|put on|build\w*|begin\w*|began|begun|held|hold\w*|manag\w*|in charge)")
_MAKE_ASK = re.compile(r"^(?:how (?:do|does|can|could|should|would|is|are|did) (?:\w+ ){0,5}?" + _MAKE_VERB + r"\b"
                       r"|who (?:\w+ ){0,2}?" + _MAKE_VERB + r"\b|why (?:do|does|is|are|should|would) "
                       r"|what (?:kinds?|types?|sorts?) of )")
# ...and tips for running one: "Any tips for organizing a garage sale in my neighborhood?"
_MAKE_TIP = _rx(r"(?:tips?|advice|ideas?|suggestions?|ways?|how to|best way to) (?:\w+ ){0,3}?" + _MAKE_VERB
                + r"|spread\w* the word|get(?:ting)? the word out")
_HARD_HERE = _rx(r"near me|nearby|" + _NEAR_MOST + r"|close to me|around me|around here|close by|near here"
                 r"|within walking distance|near where i live|(?:near|close to) (?:my|our) (?:home|house|place|apartment"
                 r"|office|work|school|hotel)")


def _live_clause(s, text, own, strict, raw):
    if _CONCEPT.match(s) or _WX_CONCEPT.search(s) or (strict and general(s)):
        return False
    if strict and (_MAKE_ASK.match(s) or (own and _MAKE_TIP.search(s))) \
            and not (_HARD_HERE.search(s) or here_and_now(s) or _ALWAYS.search(s)):
        return False
    if (_ALWAYS.search(s) or _LOCAL.search(s) or _BARE_WEATHER.match(s) or _BARE_WX_PART.match(s)
            or _WEATHER_BE.match(s)
            or results_ask(s, text, raw) or matchup_ask(s) or (_OWN_NEXT.search(s) and not own)):
        return True
    if _LOCAL_WORD.search(s) and not _TRAVEL.search(text):
        return True
    # A now word next to a live noun ("weather today", "concerts this weekend"), but not in a
    # tips ask, which is general advice even with a date in it ("tips for my game tomorrow").
    if own or not _NOW.search(s):
        return False
    if _HARD_NOUN.search(s):
        return True
    if _SOFT_NOUN.search(s):
        return not _TREND.search(s) or bool(_SCHEDULE.search(s))
    if (_OUTING.search(s) and not _OWN_EVENT.search(s)) or (_SIGHT.search(s) and not _TRAVEL.search(text)):
        return not _TREND.search(s) or bool(_SCHEDULE.search(s))
    return False


def _live(turn, strict):
    focus = turn.focus or turn.text
    own = bool(_OWN_ASK.search(focus)) or (turn.qtype in _GENERAL_ASKS and not _EXISTS.match(focus))
    asks = "?" in turn.text
    for s in _clauses(turn):
        # "It's snowing today. Any ideas?" asks about the user's day, not for the weather.
        if "?" not in s and ((asks and _STATED.match(s)) or _PAST_STORY.match(s)):
            continue
        if _live_clause(s, turn.text, own, strict, turn.raw):
            return True
    return False


def is_live(turn):
    return _live(turn, True)


def live_shape(turn):
    """Live, or live but for a habitual, seasonal or record cue ("Are banks usually open on
    Saturdays?"); for the latter the live pointer is only a backstop nothing else beats."""
    return _live(turn, False)
