"""Travel destinations: "I'm planning a trip to Japan. What souvenirs are popular?"

Finds a known place anywhere in the message and the aspect of the trip the ask is about
(attractions, best time, getting around, where to stay, souvenirs, food, culture...), then
answers from a place x aspect table. The tables live in pybot/knowledge/travel/places_*.py
as PLACES lists, imported in TABLES below (data only; add a place or a cell there):

    {"id": "kyoto", "names": ["kyoto"], "parent": "japan",
     "attractions": "...", "food": "...", "overview": "..."}

    names      aliases, matched as whole words after normalize() (accents become spaces)
    adj        adjectives ("japanese"): count only when the message has a trip word
    parent     place whose cells answer the aspects this place lacks (kyoto -> japan)
    ambiguous  True for names that are also people or things (Paris, Sydney, Safari), or a list of the names
               that are (Australia's "sydney" and "melbourne", not "australia"):
               they need a trip cue such as "trip", "visit" or "to paris"
    not        phrases that mean it is not the place ("new york times", "paris hilton")

Aspect keys are the names in ASPECTS below plus "overview" (used when the ask is generic:
"Any tips?", "Can you help me plan?", or a bare "I'm off to Bali next week!"). More cells live in
CELL_FILES as CELLS = {place id: {aspect: text}}: practical_*.py (tipping, plugs, water, driving,
dress, meals, money, timezone, seasonal sights...), trip_styles.py (kids, hidden gems, romantic,
theme parks, shopping), places_more.py (beaches, packing, flight times, transit), history_sites.py, city_breaks.py,
safety_cells.py, souvenir_cells.py, culture_cells.py, stay_cells.py, trip_cells.py (food, packing,
getting around) and etiquette_cells.py. A missing
aspect takes the nearest ancestor's cell (rome -> italy), then a FALLBACK neighbor that mentions
the topic (crafts -> souvenirs, car -> a getting-around cell about cars); otherwise the module
stands down. Two places in a time-zone ask get a computed difference (knowledge/travel/time_zones.py).

Fires only when the place is real travel context: the ask itself names the place, or the
message has a trip cue. Live and booking asks (flights, tickets, prices, tonight) are left
to other modules, and so are comparisons between two places.
"""

import re

from ..core.types import Candidate
from ..knowledge.travel import (city_breaks, city_cells, culture_cells, etiquette_cells, history_sites, places_africa_oceania,
                                places_americas, places_asia, places_europe, practical_africa_oceania,
                                practical_americas, practical_asia, practical_europe, places_more, planning, safety_cells, souvenir_cells,
                                stay_cells, time_zones, trip_cells, trip_styles)
from ..understanding.normalize import normalize

TABLES = (places_europe, places_asia, places_americas, places_africa_oceania)
# More cells as CELLS = {place id: {aspect: text}}, merged into the places above at load time:
# practical ones (tipping, plugs, tap water, driving, dress codes, meal times, seasonal sights...)
# trip styles (family, off the beaten path, romantic, theme parks) and gap fills (beaches, packing).
CELL_FILES = (practical_europe, practical_asia, practical_americas, practical_africa_oceania, trip_styles, places_more,
              planning, history_sites, city_breaks, safety_cells, souvenir_cells, culture_cells, stay_cells,
              trip_cells, etiquette_cells)

# Religious sites, for dress-code asks ("what should I wear to the temples?").
_SACRED = (r"(temples?|church(es)?|mosques?|shrines?|cathedrals?|basilicas?|monaster(y|ies)|religious (sites?|places"
           r"|buildings)|holy (sites?|places)|sacred (sites?|places)|(the )?vatican|wats?|pagodas?|gurdwaras?)")

# Aspect detectors, run on the normalized ask clause (then the whole message when the ask
# is generic). The aspect whose match starts first wins; ties go to the earlier entry.
ASPECTS = [
    ("flight_time", [r"how long (is|does|will|would) (the|a|my|our)? ?(flight|flights|plane ride)",
                     r"how long (does it take |will it take |is it )?to fly", r"flight (duration|time|length)",
                     r"how many hours (is the flight|to fly|of flying|on the plane)", r"long haul flight"]),
    ("duration", [r"how many (days|nights|weeks)", r"how long (should|do|would|can) (i|we) (stay|spend|need|be|go)",
                  r"how much time (should|do|would) (i|we) (spend|need|allow)", r"itinerar\w*",
                  r"is (a week|one week|two weeks|\w+ days) enough", r"(days|nights) (is|are) enough",
                  r"is (a (long )?weekend|\w+ nights?|a few days|\w+ hours) enough",
                  r"enough time (for|in|to (see|do|explore|visit))",
                  r"how many (islands|cities|towns|places|countries|stops|parks) (can|should|could|do) (i|we) "
                  r"(see|visit|do|fit|cover)",
                  # "How do we divide our days between Rome and Florence?"
                  r"(split|divide|spread|balance|allocate|share|break up) (up )?(our|my|the) (time|days|nights|week|weeks)",
                  r"how (many days|many nights|long) (in|at|for) each", r"(days|nights|time) (in|at) each",
                  # "Can you suggest a day-by-day plan?", "the best way to spend 48 hours in Amsterdam"
                  r"day by day", r"(how|best way to) (should |would |could |can |do )?(i |we )?spend (my |our |the |a "
                  r"|\d+ |one |two |three |four |five |six |seven )?(\w+ )?(days?|hours|nights?|weekend|week)\b",
                  r"plan (my|our|the) (\w+ )?(days?|week|weekend)\b"]),
    ("budget", [r"on a budget", r"budget", r"cheap\w*", r"inexpensive", r"affordable", r"expensive", r"pricey",
                r"save money", r"how much (does|will|would|is) (it|a trip|the trip|a week|a holiday|a vacation)( \w+){0,3} cost",
                r"what (does|will|would) (a|an|the) (trip|week|holiday|vacation|\w+ day trip)( \w+){0,3} cost",
                r"how much (money|cash) (should|do|will) (i|we)", r"costs? of"]),
    # Practical asks. Each has its own cells (knowledge/travel/practical_*.py); a place without
    # one stands down unless a FALLBACK neighbor cell mentions the topic.
    ("meals", [r"(what time|when) (do|does|is|are|should|will) (\w+ )?(people |locals |they |families |restaurants |we |i |you )?"
               r"(usually |normally |typically |generally |traditionally |commonly )?(eat|have|serve|start serving|open for"
               r"|go (out )?for) (dinner|lunch|breakfast|supper|meals?)",
               r"meal ?times?", r"(dinner|lunch|supper) ?(time|times|hours?)", r"(eat|have|serve|serving|eating) (dinner|lunch)"
               r" (so |really |very )?(late|early)", r"late (dinners?|lunch(es)?|eaters?)",
               r"what time (is|are) (dinner|lunch|breakfast|meals?)",
               r"(restaurants?|kitchens?) (usually |typically |normally )?(open|close|start serving)( for dinner)?"]),
    ("timezone", [r"time ?zones?", r"time difference", r"(on|in) the same time( zone)? as", r"(how many )?hours? (ahead|behind)(?! (of time|should|do|to|for|i|we)\b)", r"what time is it (in|there)",
                  r"how far (ahead|behind)", r"(ahead|behind) (of )?(new york|the us|us|london|california|the east coast"
                  r"|the west coast|home|my time)"]),
    ("tipping", [r"tipping", r"tips? (are |is )?(expected|customary|required|necessary|included|mandatory|appreciated|normal"
                 r"|common|the norm)",
                 r"(do|should|must|will|would|are|can) (i|we|you|people|tourists|visitors|travell?ers|americans|locals|one)"
                 r" (still |really |usually |normally |generally |actually |also )?(need to |have to |be expected to |expected to"
                 r" |supposed to |meant to )?tip",
                 r"how much (should|do|to|would|can|must|does) (i |we |you |one |people |tourists |visitors )?(\w+ )?tip",
                 r"(need|have|expected|supposed|customary|necessary|polite|rude|normal|usual|common|okay|ok|meant) (not )?to tip",
                 r"tip (the |my |our |a |your )?(waiters?|waitress(es)?|servers?|staff|drivers?|guides?|taxis?|cab drivers?"
                 r"|porters?|bartenders?|housekeep\w*|hotel staff|restaurants?)",
                 r"tip (in|at) (a |the )?(restaurants?|cafes?|bars?|hotels?|taxis?)", r"leave (a )?tips?",
                 r"gratuit(y|ies)", r"service charges?"]),
    ("plugs", [r"plugs?(?! in\b)", r"(power|plug|travel|electrical|universal|outlet|voltage) (adapters?|adaptors?|converters?)",
               r"adapters?", r"adaptors?", r"voltages?", r"volts?", r"(electrical|electric|power|wall) (outlets?|sockets?|points?)",
               r"sockets?", r"(?<!currency )converters?", r"electricity",
               r"(chargers?|hair ?dryers?|blow ?dryers?|straighteners?|curling irons?|shavers?|razors?|electronics"
               r"|appliances?) (\w+ )?(work|be (ok|okay|fine|safe))"]),
    ("water", [r"tap water", r"drink(ing)? (the |tap |local )?water", r"(drinking|bottled) water",
               r"water (is |be )?(safe|ok|okay|fine|clean|drinkable|potable) (to drink|for drinking)", r"safe to drink",
               r"drink (from )?the tap", r"water from the tap", r"drinkable", r"potable",
               r"(is|are) (the |local )?water (safe|ok|okay|fine|clean|good)(?! (for|to) (?!drink))"
               r"(?!.*\b(swim\w*|beach\w*|sea|ocean|snorkel\w*|surf\w*|div(e|ing)|pools?|rivers?|lakes?)\b)"]),
    ("driving", [r"side of the road", r"(drive|driving|drives) on the (left|right)", r"(left|right) hand (drive|traffic)",
                 r"(drive|driving) (rules|laws|regulations|age)", r"driv(ing|er's|ers|er) (licen[cs]es?|permits?)",
                 r"international (driving |drivers? )?(permit|licen[cs]e)", r"idp",
                 r"(you s|us|american|foreign|uk|british|canadian|home|own) (driving |driver's |drivers )?licen[cs]e",
                 r"(safe|easy|hard|difficult|scary|stressful|tricky|dangerous) to drive",
                 r"driving (there |in \w+ )?(is |be )?(safe|easy|hard|difficult|scary|stressful|tricky|dangerous|like)",
                 r"speed limits?", r"toll roads?", r"roundabouts?", r"vignettes?"]),
    ("dress", [r"dress codes?", r"(cover|covering) (up )?(my |your |our |the |their |his |her )?(shoulders|knees|heads?|hair|legs|arms)",
               r"dress(ed)? (modestly|conservatively|appropriately|respectfully)",
               r"modest(ly)? (clothing|clothes|dress\w*|attire|outfits?)", r"head ?scar(f|ves)", r"hijabs?", r"abayas?",
               r"(wear|dress|attire|clothing|clothes)( \w+){0,5} " + _SACRED,
               _SACRED + r"( \w+){0,4} (wear|dress\w*|cover\w*|attire|clothing|clothes)",
               r"(wear|wearing) (shorts|tank tops?|sleeveless|short skirts?|revealing)"]),
    ("safety", [r"\bsafe\b", r"safety", r"dangerous", r"danger", r"scams?", r"crime", r"pickpocket\w*", r"risky"]),
    ("money", [r"currency", r"\bcash\b", r"credit cards?", r"\batms?\b", r"exchange (rate|money|currency)",
               r"pay (with|by) card", r"what money"]),
    ("photo", [r"photo\w*", r"camera\w*", r"lens(es)?", r"pictures?", r"\bpics\b", r"instagram\w*", r"videos?", r"selfies?",
               r"\bdrone\w*"]),
    ("crafts", [r"crafts?", r"handicrafts?", r"handmade", r"artisan\w*", r"pottery", r"ceramics?",
                r"porcelain", r"lacquer ?(ware)?", r"textiles?", r"(hand )?woven", r"weav(ing|ers?)",
                r"embroider(y|ed)", r"(rugs?|carpets?|kilims?) (shop\w*|to buy|worth buying)",
                r"(buy|buying|bought|shop for|shopping for) (an? |some |the )?(\w+ ){0,2}(rugs?|carpets?|kilims?"
                r"|leather goods|leather bags?|leather jackets?|blown glass|glassware|lace|woodcarvings?)"]),
    # Where to shop (streets, malls, markets); what to bring home is souvenirs.
    ("shopping", [r"shopping", r"(go|going|went) shop\w*", r"(where|best places?|good places?|best areas?|best streets?)"
                  r" (to|for) (shop|go shopping|buy clothes)", r"(department|designer|luxury|vintage|thrift) (stores?"
                  r"|shops|boutiques)", r"malls?", r"boutiques", r"flea markets?", r"bazaars?", r"souks?",
                  r"outlets? (malls?|stores?|shopping|villages?)"]),
    ("souvenirs", [r"souvenirs?", r"keepsakes?", r"mementos?", r"bring (back|home)", r"take (back|home)",
                   r"what (to|should i|can i|should we|can we) buy", r"things to buy",
                   r"gifts? (to bring|from|for (my )?(family|friends|coworkers|colleagues|people) back)"]),
    ("car", [r"rent(ing)? a car", r"car rentals?", r"rental cars?", r"hire a car", r"car hire", r"need a car",
             r"(types|kinds) of cars?", r"cars? (are )?available", r"\bdriv(e|ing)\b", r"road trip"]),
    ("transit", [r"(main|biggest|busiest|largest|oldest|longest|deepest) (subway|metro|train|rail|transit|underground"
                 r"|tube|bus)( (system|station|line|network))?", r"(subway|metro|underground|tube|transit|rail) "
                 r"(system|network) (called|named)", r"how many (subway |metro |tube |train |mrt |u bahn |l |bart )?(stations|lines)",
                 r"what is the (name of the )?(subway|metro|underground|tube)( system)?",
                 r"what (subway|metro|transit|rail) (system|network)", r"(biggest|busiest|largest) (\w+ )?stations?"]),
    ("transport", [r"get(ting)? around", r"get(ting)? from", r"travel(l?ing)? (around|between)", r"move around",
                   r"transport\w*", r"transit", r"\bmetro\b", r"subway", r"underground", r"the tube",
                   r"rail pass", r"train pass", r"\bjr pass", r"eurail", r"interrail", r"\btrains?\b",
                   r"bullet train", r"shinkansen", r"\bbus(es)?\b", r"\btaxis?\b", r"\bubers?\b", r"ferr(y|ies)",
                   r"tuk tuks?", r"scooters?", r"how (do|can|should|would) (i|we) get (to|there|from|between)",
                   r"from the airport", r"airport to"]),
    ("hotels", [r"hotels?"]),
    ("stay", [r"where (should|can|do|would|could) (i|we) stay", r"where to stay", r"places? to stay",
              r"somewhere to stay", r"accommodations?", r"lodging", r"hostels?", r"ryokans?",
              r"airbnbs?", r"resorts?", r"guest ?houses?", r"homestays?", r"neighbou?rhoods?",
              r"(area|areas|part|parts|district|districts) (to|should i|should we|of the city to) stay",
              r"(which|what) (area|part|district|neighbou?rhood)", r"base (myself|ourselves)",
              # "Which area is the best base?", "Is it better to stay in Midtown or Brooklyn?"
              r"(which|what) (\w+ )?(areas?|parts?|districts?|neighbou?rhoods?|locations?|sides?)( \w+){0,5}? "
              r"(base|stay|hotels?|accommodations?|airbnbs?)\b",
              r"(best|good|ideal|great|central|convenient|cheap|cheaper|safe|safest|nice) (\w+ )?base\b",
              r"(better|best|good|smarter|cheaper|safer|nicer|easier) (idea |option |choice )?to stay",
              r"should (i|we) stay (in|at|near|around|by|close|on|outside)\b",
              r"stay (in|at) (a|an|the) (\w+ )?(hotel|hostel|inn|ryokan|resort|villa)",
              r"(rent|renting|book|booking|find|get) (an? |the )?(\w+ )?(apartment|flat|villa|condo|vacation rental"
              r"|holiday rental)", r"apartments?", r"vacation rentals?", r"holiday rentals?", r"villas?",
              r"bed and breakfasts?", r"b ?& ?bs?", r"b and bs?"]),
    # Trip styles: they take over from a plainer aspect named in the same ask (see STYLES).
    ("kids", [r"(with|for|bring\w*|tak\w*) (my |our |the |young |small |little |two |three )?(kids|children|toddlers?"
              r"|teens|teenagers|little ones|babies|baby|grandkids|grandchildren)",
              r"(family|kid|child|children) ?friendly", r"for (the )?famil(y|ies)", r"famil(y|ies) with (kids|children)",
              r"kids (would|will|might) (like|love|enjoy)", r"family (activities|fun|attractions|things|day out|outings?)"]),
    ("hidden", [r"hidden gems?", r"off the beaten (path|track)", r"(lesser|less) known", r"underrated",
                r"(less|non|not so|not too) touristy", r"away from the (tourist )?crowds", r"without the crowds",
                r"secret (spots|places|gems)", r"where (do |would )?(the )?locals (go|hang out)", r"local (secrets|favou?rites|haunts)",
                r"undiscovered", r"overlooked", r"(quiet|quieter) (spots|places|areas|corners|towns|villages|islands|beaches)"]),
    # "a city break in Europe": the region's best cities for a few days, not its first-trip route.
    ("city_break", [r"city (breaks?|trips?|getaways?|vacations?|holidays?|weekends?|escapes?)",
                    r"urban (getaways?|trips?|breaks?|vacations?|escapes?)"]),
    ("romantic", [r"romantic\w*", r"romance", r"honeymoon\w*", r"(for|as) (a )?couples?", r"anniversary", r"date night"]),
    ("theme_parks", [r"theme parks?", r"amusement parks?", r"water ?parks?", r"disneyland", r"disneysea",
                     r"universal studios", r"roller ?coasters?"]),
    ("food", [r"\bfoods?\b", r"\bdish(es)?\b", r"\beat\b", r"eating", r"cuisine", r"restaurants?", r"snacks?",
              r"street food", r"delicac(y|ies)", r"specialt(y|ies)", r"specialit(y|ies)", r"must try",
              r"what (should|can|to) (i|we )?try", r"desserts?", r"\bdrinks? should", r"local drinks?"]),
    ("etiquette", [r"etiquette", r"customs?\b", r"manners", r"\brude\b", r"offend\w*", r"respectful",
                   r"disrespectful", r"dos and don'?t\w*", r"do and do not", r"taboos?", r"cultural norms?",
                   # "What should I know about visiting temples?", "Any tips for entering a mosque?"
                   r"(know|remember|keep in mind|be aware of|tips?|advice|rules) (about |for |before |when )"
                   r"(visiting|going to|going into|entering|touring|i visit|we visit|you visit) (a |the |any |some )?"
                   r"(\w+ )?" + _SACRED]),
    # Historic sights: "What castles should I see in Scotland?", "historical sites in Rome", "educational
    # travel". Named anywhere in the message it also takes over a plain attractions ask (see STYLES).
    # Not other histories (natural history museums, art history, family or credit history), nor the
    # sight's own story ("Who built Edinburgh Castle?", see _HISTORY_FACT).
    ("history", [r"(?<!family )(?<!art )(?<!natural )(?<!credit )(?<!medical )(?<!search )(?<!browsing )"
                 r"(?<!browser )(?<!travel )(?<!booking )(?<!order )(?<!flight )histor(y|ic|ical|ically)"
                 r"(?! (hotels?|inns?|restaurants?|cafes?|bars?|pubs?|b ?& ?bs?)\b)",
                 r"educational", r"heritage", r"castles?(?! hotels?)", r"ruins(?! (my|our|the|it|your|every))",
                 r"ancient", r"medieval", r"archaeolog\w*", r"(?<!caesars )(?<!crystal )palaces?", r"battlefields?",
                 r"forts", r"fortress(es)?", r"citadels?", r"world war (i|ii|one|two|1|2)", r"wwii", r"ww2"]),
    ("culture", [r"cultur\w*(?! shock)", r"immers\w*", r"like a local", r"live like", r"authentic", r"traditions?",
                 r"traditional (experiences?|activities|things)", r"local life", r"festivals?", r"meet locals"]),
    ("language", [r"languages?", r"phrases?",
                  r"(do|does|will) (they|people|locals|everyone|most people|the locals)( \w+){0,3} speak",
                  r"(need|have|want) to speak (the )?(local language|english|french|spanish|italian|german|portuguese"
                  r"|japanese|chinese|mandarin|korean|thai|arabic|greek|dutch|turkish|vietnamese|\w+ language)",
                  r"what (do|does) (they|people|locals|the locals|\w+ people) speak", r"speak english",
                  r"learn (some|a few|basic) \w+", r"(do not|can not|cannot) speak", r"language barrier", r"communicat\w*",
                  r"words? (in|of) (japanese|french|italian|spanish|thai|greek|german|portuguese|korean|chinese|mandarin"
                  r"|arabic|turkish|vietnamese|dutch|hindi|swahili|icelandic|croatian|czech|irish)",
                  r"(is|will|does) english (\w+ )?(spoken|work|enough|common|understood)", r"english (widely )?spoken",
                  r"get by (in|with|speaking|on) english", r"(basic|useful|common|key|essential|handy|simple|polite) (words"
                  r"|expressions|greetings|sayings)",
                  r"how (do|to|would|can) (i |you |we )?say (hello|thank you|thanks|please|goodbye|good morning|cheers"
                  r"|excuse me|sorry)"]),
    ("packing", [r"\bpack\b", r"packing", r"\bwear\b", r"\bclothes\b", r"clothing", r"outfits?",
                 r"what (to|should i|should we|do i need to) bring(?! back| home)", r"bring with", r"luggage", r"suitcase"]),
    ("islands", [r"(which|what) (\w+ )?islands? (should|to|would|is|are|do)", r"best (\w+ )?islands?\b(?! to)",
                 r"islands? (is|are) (the )?best"]),
    ("beaches", [r"beach(es)?", r"snorkel\w*", r"islands? to (visit|go)"]),
    ("daytrips", [r"day trips?", r"excursions?", r"side trips?", r"nearby (towns|places|cities|attractions|spots)",
                  r"(trips|places) outside (of )?the city",
                  # starts where the attractions ask "where can I go" does, and is longer, so it wins the tie
                  r"(where|which places) (should|can|could) (i|we) (go|visit) (on|for) (a |some )?"
                  r"(day trips?|excursions?)"]),
    # Seasonal sights. One named in a when/best-time ask takes over from best_time (see SEASONAL).
    ("aurora", [r"northern lights", r"auroras?( borealis| australis)?", r"southern lights"]),
    ("blossoms", [r"cherry blossoms?", r"(cherry|plum) (trees?|blooms?|flowers?)", r"sakura", r"hanami",
                  r"blossom (season|time|festival|viewing)"]),
    ("foliage", [r"(fall|autumn) (foliage|leaves|colou?rs)", r"foliage", r"leaf peeping", r"leaves (change|turn)\w*",
                 r"(maple|red|autumn) leaves", r"koyo", r"momiji"]),
    ("monsoon", [r"monsoons?", r"(rainy|wet|green|typhoon|hurricane|cyclone|storm|stormy) seasons?", r"hurricanes?",
                 r"typhoons?", r"cyclones?"]),
    ("best_time", [r"(best|good|ideal|right|nicest|cheapest) (time|times|season|seasons|month|months)( of (the )?year)?"
                   r"( (to|for) (visit|go|travel|see|be there|head|plan|take|book|explore|hike|experience|catch|spot"
                   r"|watch|enjoy|a trip|visiting|traveling|travelling|a visit|vacation|wildlife|safari|photograph"
                   r"|whale|surf|ski|snorkel|div)\w*| \?|$)",
                   r"when (should|can|do|would|is it best to) (i|we )?(go|visit|travel|plan|book|head|take)",
                   r"when to (go|visit|travel|book)", r"(what|which) (month|months|season|time of year)",
                   r"time of (the )?year", r"(dry|peak|off|shoulder|tourist|high|low) season",
                   r"\bweather\b", r"\bclimate\b", r"avoid (the )?crowds",
                   r"(least|less|fewest|fewer|most|too|very|really|so|super|insanely) (crowded|busy|packed|touristy)"
                   r"|(fewest|fewer|smallest|biggest|worst) crowds",
                   r"(crowded|busy|packed|touristy|crowds?|tourists) (in|during|around|over|at) (the )?(\w+ )?"
                   r"(january|february|march|april|may|june|july|august|september|october|november|december"
                   r"|summer|winter|spring|fall|autumn|christmas|easter|new year\w*|the holidays|holidays"
                   r"|school holidays|peak season|high season)"]),
    ("attractions", [r"attractions?", r"\bsights?\b", r"sightseeing", r"landmarks?", r"must (see|do|visit)",
                     r"things to (do|see)", r"what to (do|see)", r"to (do|see) (there|while)", r"see and do",
                     r"(recommend|suggest)(ed)? (doing|seeing|visiting|exploring|checking out)\b",
                     r"what (should|can|could|would|do) (i|we|you) (do|see|visit)\b(?! about| with| if)",
                     r"(places|spots|sites|cities|towns|villages|parks|areas|regions) (to|i should|we should|worth) (visit|see|go|explor\w*|check out)", r"worth (visiting|seeing|a visit)",
                     r"tourist (spots|places|sites)", r"top spots", r"highlights", r"activities",
                     r"(where|which places) (should|can|could) (i|we) (go|visit)", r"what is there to (do|see)",
                     r"where to (go|visit|head|explore)\b(?! for| to)",
                     r"(which|what) (\w+ )?(cities|city|places|parks|towns|areas|regions|countries) (should|to|would|can|are worth)",
                     r"(which|what) (\w+ )?(country|countries|city|cities|place|places|park|parks|region|regions"
                     r"|town|towns|area|areas) (is|are) (the )?(best|nicest|most beautiful|worth\w*)",
                     r"(should|must) (i |we )?not miss", r"can not miss", r"fun things", r"museums?",
                     # "Which temple should I prioritize?"
                     r"(which|what) (\w+ ){0,2}(should|do|would|could) (i|we) prioriti[sz]e",
                     r"(which|what) (temples?|shrines?|castles?|palaces?|churches|cathedrals?|neighbou?rhoods?"
                     r"|landmarks?|ruins|markets?) (should|to|would|do|are|is)\b",
                     r"(best|good) way to see"]),
]

# Destination list asks that name no aspect of their own: "What are some popular destinations in
# Italy?", "Any vacation spots you'd recommend?", "What are the tourist hotspots?". They get the
# attractions cell (a country's cities and regions, a city's sights), but only when the ask names
# no other aspect, so "good spots for snorkeling" stays a beach ask. The strong nouns mean a trip
# by themselves; the plain ones need a trip cue or an appeal word ("What are the biggest cities
# in Italy?" is geography).
_DEST_STRONG = re.compile(r"\b(?:destinations?(?! wedding)|(?<!wifi )(?<!wi fi )(?<!mobile )(?<!personal )hot ?spots?"
                          r"|(?:vacation|holiday|tourist|touristy|travel|getaway|sightseeing|visitor) "
                          r"(?:spots?|places?|areas?|regions?|towns?|cities))\b")
_DEST_WEAK = re.compile(r"\b(?:spots|places|cities|regions|areas|parts of)\b")
_ADVICE_FOR = re.compile(r"\b(?:tips?|advice|recommendations?|suggestions?|ideas|recommend|suggest)\b(?: \w+){0,3}?"
                         r" (?:for|in|about|on|regarding|around|when visiting) ")
_DEST_APPEAL = re.compile(r"\b(?:popular|best|top|good|great|famous|must|recommend\w*|nicest|beautiful|prettiest"
                          r"|interesting|cool|coolest|fun|worth\w*|romantic|scenic|favou?rites?|iconic|charming"
                          r"|picturesque|amazing|lovely|suggest\w*)\b")
# What the attractions cell does not answer: the opposite of the classics, places to avoid,
# activities with no cell of their own, "spots for ramen", and yes/no verdicts ("Is Italy a good
# destination for kids?").
_DEST_VETO = re.compile(r"\b(?:avoid\w*|beaten (?:path|track)|hidden gems?|underrated|lesser known|less (?:touristy|crowded"
                        r"|known|visited)|non touristy|fewer tourists|undiscovered|secret|unusual|quiet\w*|crowd\w*"
                        r"|shop|shops|shopping|surf\w*|ski|skiing|snowboard\w*|dive|diving|scuba|golf\w*|fishing"
                        r"|nightlife|party|partying|clubs?|clubbing|bars?|pubs?|wine\w*|vineyards?|retire\w*|live"
                        r"|living|work|study|park|parking|propos\w*|weddings?|wi ?fi|internet)\b"
                        r"|\b(?:spots|places|areas) (?:for|to) (?!visit|see|go\b|explor|check|tour|first|famil|coupl"
                        r"|kids|children|sightsee|honeymoon|travel|visitors)"
                        r"|^(?:is|are|was|were|would|will|should|does|do) (?!there|you|any)")

# When no place up the parent chain has a cell for the aspect, a neighbor cell may answer, but only
# when it really answers the ask: its text must match the pattern (None: the neighbor always does).
# A souvenir list names the crafts; where-to-stay cells name the areas and kinds of hotel. The
# others answer only when they mention the topic: Iceland's getting-around cell is about renting a
# car, Thailand's etiquette cell covers temple dress, Japan's best-time cell dates the blossoms.
# Anything else stands down: a confident cell about another aspect loses to an honest generic reply.
_DRESS_WORDS = r"\b(cover\w*|dress\w*|shoulders|knees|sarongs?|scarf|scarves|modest\w*)\b"
_DRIVE_WORDS = r"\b(driv\w*|traffic|parking|roads?)\b"
_PARK_WORDS = (r"\b(theme parks?|amusement parks?|water ?parks?|eco-parks|disney\w*|universal|legoland|waterbom"
               r"|gardaland|portaventura|magic kingdom|epcot)\b")
FALLBACK = {
    "crafts": [("souvenirs", None)],
    "hotels": [("stay", None)],
    "car": [("transport", r"\b(cars?|driv\w*|rent\w*|hire)\b"), ("driving", None)],
    "driving": [("car", _DRIVE_WORDS), ("transport", _DRIVE_WORDS)],
    "islands": [("attractions", r"\bislands?\b")],
    "etiquette": [("culture", r"\b(cover\w*|shoes|greet\w*|queue\w*|polite\w*|rude|modest\w*|respect\w*|tip\w*"
                              r"|right hand)\b")],
    "tipping": [("money", r"\btip\w*")],
    "dress": [("etiquette", _DRESS_WORDS), ("culture", _DRESS_WORDS), ("packing", r"\b(temples?|church\w*|mosques?)\b")],
    "aurora": [("best_time", r"\b(northern lights|auroras?)\b")],
    "blossoms": [("best_time", r"\bblossoms?\b")],
    "foliage": [("best_time", r"\b(foliage|(autumn|fall|maple|red) leaves|(autumn|fall) colou?rs)\b")],
    "monsoon": [("best_time", r"\b(monsoons?|rain\w*|wet season|green season|hurricanes?|typhoons?|cyclones?)\b")],
    "kids": [("attractions", None)],
    "shopping": [("souvenirs", r"\b(markets?|shops?|stores?|malls?|bazaars?|souks?|streets?|districts?)\b")],
    "romantic": [("attractions", None)],
    "theme_parks": [("kids", _PARK_WORDS), ("attractions", _PARK_WORDS)],
    "history": [("attractions", None)],
    "city_break": [("attractions", None)],
}
_FALLBACK_RX = {a: [(b, re.compile(rx, re.I) if rx else None) for b, rx in pairs] for a, pairs in FALLBACK.items()}

# Seasonal sights: one named in a when or best-time ask is what the ask is about ("When can I see the
# northern lights in Iceland?"), so its cell answers rather than the general best-time cell.
SEASONAL = ("aurora", "blossoms", "foliage", "monsoon")
# Trip styles named anywhere in the ask win over the plainer aspect they come with: "What are some
# family-friendly attractions?" wants the kids cell, "any hidden gems worth seeing?" the off-the-
# beaten-path one. Without a kids cell the attractions cell still answers (FALLBACK).
STYLES = (("theme_parks", ("attractions", "culture", "kids")), ("shopping", ("attractions",)),
          ("hidden", ("attractions", "beaches", "daytrips", "culture", "history")),
          ("kids", ("attractions", "culture", "history")), ("romantic", ("attractions", "culture")),
          ("history", ("attractions",)), ("city_break", ("attractions",)))
# Kids count anywhere in the message ("We're taking the kids to Hawaii. What should we do?"), and a
# bare ask ("Any tips?") with kids in it gets the kids cell. A bare ask otherwise takes its aspect from
# the rest of the message without the styles, so "...the kids love the beach. Which ones?" is beaches.
# History counts anywhere too: "I love history. What should I see in Rome?" wants the historic sights.
_STYLE_ANYWHERE = frozenset(("kids", "romantic", "history", "city_break"))
# A history ask must be about going to see things, not the place's past as a school topic ("Tell me
# about the history of Rome"), and not a fact about one sight ("When was Edinburgh Castle built?").
_HISTORY_SEE = re.compile(r"\b(visit\w*|see|seeing|sights?|sites?|places|spots|landmarks?|castles?|ruins|palaces?"
                          r"|museums?|forts|battlefields?|tours?|explor\w*|go|going|travel\w*|trip|trips|vacation"
                          r"|holiday|tourists?|educational|recommend\w*|suggest\w*|must)\b")
_HISTORY_FACT = re.compile(r"\b(oldest|first|who (built|founded|ruled|lived|designed)|when (was|were|did)|how old"
                           r"|what year|built in|founded in|why (was|were|did)|how (was|were|did) .+ (built|made))\b")

# Asks that only ever mean a trip, so the place may sit anywhere in the message.
TRIP_ASPECTS = frozenset(("best_time", "stay", "souvenirs", "crafts", "daytrips", "islands", "flight_time", "plugs",
                          "aurora", "blossoms", "foliage"))
# Practical asks state a fact about the place itself (which side they drive on, whether to tip), true
# whatever the reason for asking, so they need no trip cue; for an ambiguous name, "in Paris" or
# "for Sydney" is enough to mean the place.
PRACTICAL_ASPECTS = frozenset(("tipping", "plugs", "water", "driving", "dress", "meals", "language", "aurora",
                               "blossoms", "foliage", "monsoon", "timezone", "money"))
_IN_PLACE = re.compile(r"\b(in|for|to|around|across|throughout|between|and|from|than)$")

# US places: as a flight's origin ("from New York") they leave the US-based flight times valid.
US_PLACES = frozenset(("nyc", "grand_canyon", "hawaii", "maui", "oahu", "kauai", "big_island", "las_vegas",
                       "disney_world", "san_francisco", "los_angeles", "washington_dc", "chicago", "new_orleans",
                       "yellowstone", "yosemite", "alaska", "miami"))

# Words that make the trip real when they appear anywhere in the message.
TRIP_WORDS = frozenset((
    "trip", "trips", "travel", "traveling", "travelling", "traveled", "travelled", "vacation", "vacations",
    "vacationing", "holiday", "holidays", "honeymoon", "getaway", "tour", "touring", "tourist", "tourists",
    "sightseeing", "itinerary", "backpacking", "backpack", "cruise", "abroad", "visiting", "visit", "visited",
    "flying", "explore", "exploring", "spending", "staying", "stopover", "layover", "tourism"))
_TRIP_PHRASE = re.compile(r"\b(on (a )?safari|on (a )?cruise|road trip|day trip|going away|time off"
                          r"|(planning|plan|book|booking|take|taking|doing) (a |an |my |our )?safari"
                          r"|city (break|breaks|trip|trips|getaway|getaways|vacation|holiday|weekend|escape))\b")
_TO_PLACE = re.compile(r"(?:^| )(?:to|visit|visiting|visited|around|exploring|explore|touring|tour|see|seeing|am in|are in"
                       r"|back from|home from"
                       r"|thinking about|thinking of|considering|dreaming of|planning|plan"
                       r"|be in|(?:day|days|night|nights|week|weeks|weekend|time|honeymoon|holiday|vacation) in"
                       r"|(?:go|see|do|visit|stay|eat|explore|sightsee|spend|places|spots|destinations) in)"
                       r"(?: the)? $")

# "Greek island", "Hawaiian beaches": an adjective before these means the place itself.
_PLACE_NOUNS = frozenset(("island", "islands", "beach", "beaches", "city", "cities", "town", "towns", "village",
                          "villages", "destination", "destinations", "coast", "countryside", "resort", "resorts"))

_SAFE = re.compile(r"\b(safe|unsafe|dangerous)\b")

# Asks that need live data or a booking system: not ours.
_LIVE = re.compile(r"\b(book|booking|flights?|airlines?|tickets?|reservations?|reserve|prices?|deals?|near me"
                   r"|right now|today|tonight|tomorrow|this (weekend|week|evening|morning)|open now|schedules?"
                   r"|timetables?|forecast|find me|events? (happening|on)|happening)\b")
# "We're moving to Chicago", "I'm moving from Florida to Chicago this fall": home, not a trip.
_RESIDENT = re.compile(r"\b(i|we) (live|lived|grew up) in\b|\b(i|we) (am|are) from\b"
                       r"|\bmov(e|es|ed|ing) (from (\w+ ){1,3})?to\b"
                       r"|\brelocat\w*|\bliving in\b|\bmy hometown\b")
_HOME = re.compile(r"\b(i|we) (live|lived|grew up|am based|are based|moved|am moving|are moving|relocated"
                   r"|am relocating|are relocating) (in|to)$|\b(i am|we are|i come|we come) from$|\bhome (in|to)$")
_PERSON = re.compile(r"\b(my|her|his|our|their) (friend|daughter|son|sister|brother|cousin|niece|nephew|aunt"
                     r"|uncle|girlfriend|boyfriend|wife|husband|kid|child|baby|dog|cat|puppy|kitten|neighbou?r"
                     r"|coworker|colleague|classmate|teacher|boss)$|\b(named|called|name is|miss|mrs|mr|ms)$")

# What a generic ask is made of: "any tips?", "can you help me plan my trip?"
GENERIC = frozenset((
    "a", "an", "the", "some", "any", "my", "our", "me", "us", "i", "we", "you", "it", "this", "that", "there",
    "to", "for", "of", "in", "on", "at", "with", "about", "and", "or", "from", "into", "be", "is", "are",
    "tips", "tip", "advice", "ideas", "idea", "suggestions", "suggestion", "recommendations", "recommendation",
    "recommend", "options", "things", "thing", "info", "information", "help", "plan", "planning", "know",
    "need", "should", "first", "time", "before", "go", "going", "get", "make", "most", "best", "good", "great",
    "trip", "travel", "traveling", "travelling", "vacation", "holiday", "visit", "visiting", "journey",
    "next", "week", "month", "year", "soon", "summer", "winter", "spring", "fall", "autumn", "weekend",
    "family", "friends", "wife", "husband", "partner", "kids", "honeymoon", "anniversary", "solo", "alone",
    "excited", "nervous", "really", "so", "just", "finally", "booked", "planned", "days", "day", "two",
    "three", "four", "five", "ten", "weeks", "while", "when", "what", "how", "where", "do", "can", "could",
    "would", "will", "have", "has", "had", "am", "was", "were", "been", "please", "general", "basic",
    "essential", "important", "useful", "wondering", "thinking", "looking", "forward", "heading", "off",
    "flying", "fly", "hoping", "want", "wanted", "like", "love", "head", "out", "up", "too", "also", "january",
    "february", "march", "april", "may", "june", "july", "august", "september", "october", "november",
    "december", "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday", "tomorrow",
    "suggest", "ideas", "options", "anything", "something", "others", "other", "else", "are", "my", "your",
    "?", "which", "who", "why", "tell", "give", "share", "let", "think", "hear", "say", "us", "please",
    "problem", "issue", "okay", "ok", "fine", "hard", "difficult", "easy", "possible", "worth"))

# A list ask that points back at a noun in an earlier clause: "We'd like to bring gifts home for
# the family. Which ones do people like?", "...see the temples. Which are the best?". These words
# do not name an aspect, so such an ask takes its aspect from the rest of the message.
_LIST_WORDS = frozenset((
    "ones", "one", "popular", "famous", "recommended", "top", "favorite", "favourite", "favorites", "favourites",
    "nice", "nicest", "cool", "coolest", "fun", "must", "choices", "choice", "kinds", "kind", "types", "type",
    "list", "examples", "common", "typical", "iconic", "classic", "known", "well", "unique", "special",
    "interesting", "worthwhile", "beautiful", "prettiest", "biggest", "underrated", "recommendations",
    # A souvenir context with an ask about useful items to pick up: "Any small gifts we could bring?"
    "practical", "useful", "things", "thing", "items", "item", "stuff", "get", "buy", "bring", "pick", "gifts",
    "gift", "presents", "present", "affordable", "cheap", "inexpensive", "small", "lightweight"))
_LIST_CUE = re.compile(r"\b(ones?|popular|famous|best|top|which|recommend\w*|favou?rites?|worth|must|suggest\w*"
                       r"|options|choices|iconic|nicest|prettiest|most beautiful|things|items|stuff|gifts?|presents?)\b")
# Nouns that name an aspect only when such an ask points back at them.
_CONTEXT_NOUNS = [
    ("islands", re.compile(r"\bislands?\b")),
    ("attractions", re.compile(r"\b(waterfalls?|temples?|shrines?|castles?|cathedrals?|churches|monuments?|ruins"
                               r"|palaces?|galleries|national parks?|gardens?|hikes|hiking trails?|trails"
                               r"|volcano(es)?|glaciers?|hot springs?|viewpoints?|tours?|broadway shows?)\b")),
    ("souvenirs", re.compile(r"\b(gifts?|presents?)\b")),
]

# Comparisons and asks we should not answer from the table.
# Duty-free prices and rental cleaning fees have their own answers (knowledge/travel/trip_aspects.py).
_AIRPORTS = r"(jfk|laguardia|lga|newark|ewr|charles de gaulle|cdg|orly|heathrow|gatwick|stansted|luton)"
_SKIP_FOCUS = re.compile(r"\b(visa|visas|passport|vaccin\w*|insurance|jet lag|jetlag|duty free|cleaning fees?)\b"
                         # getting in from a named airport (knowledge/travel/trip_logistics.py)
                         r"|\b(from|leave|leaving|out of) (the )?" + _AIRPORTS + r"\b|\b" + _AIRPORTS + r" (airport )?(to|into)\b")
# "What is a ryokan?", "What's the significance of cherry blossoms?", "What do cherry blossoms
# symbolize?", "Why are cows sacred in India?", "What's the story behind the Trevi Fountain?" ask
# what a thing is or means: the glossary's ask, not a trip cell.
# "What's a good souvenir?" and "What's a cheap day trip?" ask for a pick, not a definition.
_DEFINE_FOCUS = re.compile(r"^what (?:is|are) (?:a|an) (?!(?:good|great|nice|fun|cheap|popular|easy|quick|cool|safe"
                           r"|affordable|decent|lovely|beautiful|famous|unique|romantic|relaxing|typical|common"
                           r"|recommended|reasonable|top|must|budget|family|kid|kids)\b)(?:\w+ ){0,2}\w+(?: \?)?$"
                           r"|^what (?:is|are) the (?:significance|meaning|symbolism|importance|origins?|history|story)"
                           r" (?:of|behind) "
                           r"|^what (?:does|do|did) .+ (?:symboli[sz]e|represent|signify)\b"
                           r"|^what (?:is|are) .+ (?:a )?symbols? of\b"
                           r"|^why (?:is|are|was|were) (?!it |that |this )(?:\w+ ){1,5}?(?:so |such |really |very "
                           r"|considered |seen as )?(?:important|significant|special|sacred|symbolic|meaningful"
                           r"|revered|celebrated)\b")
# "Why is the weather in London so rainy?", "How does climate change affect Venice?": the best-time
# cell says when to go, not why the weather is what it is. A "why" that names the trip itself
# ("Why is spring the best time to visit Japan?") is still a best-time ask.
# "What do I wear to a nightclub in Miami?": dressing for a night out or an event, which fashion's
# occasion rows answer; the place's packing cell lists what to pack for the trip.
_EVENT_WEAR = re.compile(r"\b(?:wear|wearing|outfits?|dress|clothes) (?:to|for) (?:a |an |the |my |our |his |her |their )?"
                         r"(?:\w+ ){0,2}(?:night ?clubs?|clubs?|clubbing|bars?|weddings?|funerals?|interviews?|galas?"
                         r"|concerts?|casinos?|party|parties|prom)\b")
_CAUSE_FOCUS = re.compile(r"^(?:why|how come)\b|\bwhat causes?\b|\bcaus(?:e|es|ed|ing)\b|\b(?:affect|affects|affected"
                          r"|affecting|impact|impacts|impacted)\b|\bclimate change\b|\bglobal warming\b")
_TRIP_IN_ASK = re.compile(r"\b(?:visit\w*|go|going|travel\w*|trip|trips|vacation|holiday|tourists?|book)\b")

_PLACES = None
_BY_ID = None
_NAMES = None
_MAXN = 1


def _load():
    global _PLACES, _BY_ID, _NAMES, _MAXN
    if _PLACES is not None:
        return
    places = []
    for mod in TABLES:
        places.extend(mod.PLACES)
    by_id, names, maxn = {}, {}, 1
    for p in places:
        p = dict(p)
        p["_not"] = [" %s " % normalize(n) for n in p.get("not", ())]
        by_id[p["id"]] = p
        for n in p.get("names", ()):
            key = normalize(n)
            names[key] = (p["id"], False)
            maxn = max(maxn, len(key.split()))
        for n in p.get("adj", ()):
            names.setdefault(normalize(n), (p["id"], True))
    for mod in CELL_FILES:
        for pid, cells in mod.CELLS.items():
            if pid in by_id:
                for aspect, text in cells.items():
                    by_id[pid].setdefault(aspect, text)
    _BY_ID, _NAMES, _MAXN = by_id, names, maxn
    _PLACES = list(by_id.values())


def _keywords():
    """Route on one word of every place name (all its words must appear for a match anyway)."""
    _load()
    out = set()
    for name in list(_NAMES) + list(time_zones.ZONES):
        out.add(max(name.split(), key=len))
    return frozenset(out)


_COMPILED = [(name, [re.compile(r"\b(?:%s)(?![a-z0-9])" % rx) for rx in rxs]) for name, rxs in ASPECTS]
_PLAIN = tuple(name for name, _ in ASPECTS if name not in ("kids", "hidden", "romantic"))


def find_aspect(text, only=None):
    """The aspect whose first match starts earliest in `text` (among `only`, if given), or None."""
    best = None
    for order, (name, rxs) in enumerate(_COMPILED):
        if only is not None and name not in only:
            continue
        for rx in rxs:
            m = rx.search(text)
            if m and (best is None or (m.start(), -(m.end() - m.start()), order) < best[0]):
                best = ((m.start(), -(m.end() - m.start()), order), name)
    return best[1] if best else None


def find_places(turn):
    """[(word index, place id, is_adjective)] for every place mentioned, longest names first."""
    _load()
    words = turn.words
    found, i = [], 0
    while i < len(words):
        hit = None
        for n in range(min(_MAXN, len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            if key in _NAMES:
                hit = (n, key)
                break
        if hit:
            pid, adj = _NAMES[hit[1]]
            found.append((i, pid, adj, hit[1]))
            i += hit[0]
        else:
            i += 1
    return found


def _place_ok(turn, idx, pid, adj, name, trip, practical=False):
    p = _BY_ID[pid]
    if any(n in turn.padded for n in p["_not"]):
        return False
    before = " ".join(turn.words[max(0, idx - 3):idx])
    if _PERSON.search(before):
        return False
    if adj:
        after = turn.words[idx + len(name.split()):idx + len(name.split()) + 1]
        return trip or bool(after and after[0] in _PLACE_NOUNS)
    amb = p.get("ambiguous")
    if amb is True or (amb and name in amb):
        return trip or bool(_TO_PLACE.search(" " + before + " ")) or (practical and bool(_IN_PLACE.search(before)))
    return True


def _cell(pid, aspect):
    """(text, depth, direct): the aspect's own cell on this place or its nearest ancestor (depth =
    how many parents up), so Rome's dress-code ask gets Italy's dress cell before Rome's culture
    cell. Failing that, the nearest FALLBACK neighbor cell that passes its check (direct False)."""
    chain, seen = [], set()
    while pid and pid not in seen and pid in _BY_ID:
        seen.add(pid)
        chain.append(_BY_ID[pid])
        pid = _BY_ID[pid].get("parent")
    for depth, p in enumerate(chain):
        if p.get(aspect):
            return p[aspect], depth, True
    for depth, p in enumerate(chain):
        for other, rx in _FALLBACK_RX.get(aspect, ()):
            text = p.get(other)
            if text and (rx is None or rx.search(text)):
                return text, depth, False
    return None, 0, False


def _live(focus):
    """True when the ask needs live data or a booking system. "Which area should I book a hotel in?"
    asks where to stay: a where or which-area ask whose only live word is "book" is the stay cell's."""
    hits = [m.group(1) for m in _LIVE.finditer(focus)]
    if not hits:
        return False
    return not (all(h in ("book", "booking") for h in hits) and find_aspect(focus) in ("stay", "hotels")
                and _WHERE_STAY.search(focus))


_WHERE_STAY = re.compile(r"\b(where|which|what (area|part|neighbou?rhood|district|side))\b")


def _dest_ask(focus, trip):
    """True when `focus` asks for destinations in the place and names nothing the attractions
    cell does not answer: "what are some popular destinations ?", "any vacation spots ?"."""
    if _DEST_VETO.search(focus):
        return False
    if _DEST_STRONG.search(focus):
        return True
    return bool(_DEST_WEAK.search(focus)) and (trip or bool(_DEST_APPEAL.search(focus)))


def _bare(text, place_words):
    """True when `text` says nothing beyond the trip itself: "any tips ?", "trip to paris"."""
    return not [w for w in text.split() if w not in GENERIC and w not in place_words and w not in TRIP_WORDS]


class TravelDestinations(object):
    name = "travel_destinations"
    priority = 3

    def __init__(self):
        self.keywords = _keywords()

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        focus = turn.focus or turn.text
        flight_time = find_aspect(focus) == "flight_time"
        if (_live(focus) and not flight_time) or _SKIP_FOCUS.search(focus) or _DEFINE_FOCUS.search(focus):
            return []
        trip = bool(TRIP_WORDS & turn.wordset) or bool(_TRIP_PHRASE.search(turn.text)) \
            or bool(_DEST_STRONG.search(turn.text))
        places = find_places(turn)
        if not places and find_aspect(focus) == "timezone":
            zones = _zones(turn)
            if len(zones) > 1:
                (na, ra), (nb, rb) = zones[0], zones[1]
                return [Candidate(_pair_text(_display(na), ra, _display(nb), rb), 0.8, self.name, "zones.timezone_pair")]
            return []
        # Practical asks are about the place whatever brings you there, home included.
        practical = (find_aspect(focus) in PRACTICAL_ASPECTS) or bool(find_aspect(focus, SEASONAL))
        # "I live in London" / "we're moving to Spain": that place is home, not a trip.
        if not practical:
            places = [x for x in places if not _HOME.search(" ".join(turn.words[max(0, x[0] - 3):x[0]]))]
        if not places or (_RESIDENT.search(turn.text) and not trip and not practical):
            return []
        trip = trip or any(_before_is_trip(turn, i) for i, _, adj, _ in places if not adj)
        places = [x for x in places if _place_ok(turn, x[0], x[1], x[2], x[3], trip, practical)]
        if not places:
            return []
        ranked = _ranked(turn, places)
        if len(ranked) > 1 and turn.qtype == "comparison" and find_aspect(focus) != "timezone":
            return []
        place_words = set()
        for _, _, _, name in places:
            place_words.update(name.split())
        in_focus = any((" " + name + " ") in (" " + focus + " ") for _, _, _, name in places)
        aspect = find_aspect(focus)
        # "When can I see the northern lights?" asks about the lights, not the best time in general.
        if aspect == "best_time":
            aspect = find_aspect(focus, SEASONAL) or aspect
        # "Is street food safe in Thailand?" asks about safety, whatever it names first; the water
        # and driving cells say themselves whether drinking the water or driving is safe.
        if turn.qtype == "yesno" and _SAFE.search(focus) and aspect not in ("water", "driving"):
            aspect = "safety"
        # "What are some popular destinations?" names no aspect but means the place's highlights;
        # a destination noun is a trip cue of its own.
        if aspect is None and _dest_ask(focus, trip):
            aspect, trip = "attractions", True
        # A bare ask ("What are my options?") takes its aspect from the rest of the message, and so
        # does a list ask that points back at an earlier noun ("Which ones are worth it?").
        bare = _bare(focus, place_words)
        if aspect is None:
            list_bare = bool(_LIST_CUE.search(focus)) and _bare(focus, place_words | _LIST_WORDS)
            if bare or list_bare:
                aspect = find_aspect(turn.text, _PLAIN)
            if aspect is None and list_bare:
                aspect = next((name for name, rx in _CONTEXT_NOUNS if rx.search(turn.text)), None)
        history_ok = (trip or bool(_HISTORY_SEE.search(focus))) and not _HISTORY_FACT.search(focus)
        for style, plain in STYLES:
            anywhere = style in _STYLE_ANYWHERE
            if style == "history" and not history_ok:
                continue
            if (aspect in plain or (aspect is None and bare and anywhere)) \
                    and find_aspect(turn.text if anywhere else focus, (style,)):
                aspect = style
                break
        # A city break in a city ("a city break in Rome") wants that city's sights, not its country's
        # list of cities.
        if aspect == "city_break" and _BY_ID[ranked[0]].get("parent"):
            aspect = "attractions"
        # "Where can I go shopping for crafts?" names what to buy: the crafts or souvenir cell answers.
        if aspect == "shopping":
            aspect = find_aspect(focus, ("crafts", "souvenirs")) or aspect
        if aspect is not None:
            if not (trip or in_focus or aspect in TRIP_ASPECTS or aspect in PRACTICAL_ASPECTS):
                return []
            if aspect == "history" and not history_ok:
                return []
            if aspect == "packing" and _EVENT_WEAR.search(focus):
                return []
            if (aspect == "best_time" or aspect in SEASONAL) and _CAUSE_FOCUS.search(focus) \
                    and not _TRIP_IN_ASK.search(focus):
                return []
            # Flight times are written for flights from the US: "from London" means another origin.
            # A US city as the origin ("from New York") is fine; it just isn't the destination.
            origins = set(pid for i, pid, _, _ in places if " ".join(turn.words[max(0, i - 1):i]) == "from")
            if aspect == "flight_time" and origins:
                if origins - US_PLACES:
                    return []
                ranked = [pid for pid in ranked if pid not in origins]
            # "What's the time difference between Tokyo and Paris?" compares the two places' clocks.
            roots = []
            for pid in ranked:
                root = _BY_ID[pid].get("parent") or pid
                if root not in [r for r, _ in roots]:
                    roots.append((root, pid))
            if aspect == "timezone" and len(roots) > 1:
                text = time_difference(places, roots[0][1], roots[1][1])
                return [Candidate(text, 0.8, self.name, "%s.timezone_pair" % roots[0][1])] if text else []
            # One place and a state, coast or zone: "I'm in California. What's the time difference with
            # New York?" compares the two clocks too.
            if aspect == "timezone" and len(roots) == 1:
                own = []
                for _, p, adj, n in places:
                    if not adj and n not in [x for x, _ in own]:
                        rule_n = time_zones.NAME_OFFSETS.get(n) or time_zones.ZONES.get(n) or time_zones.OFFSETS.get(p)
                        if rule_n:
                            own.append((n, rule_n))
                if len(own) > 1 and own[0][1] != own[1][1]:
                    (na, ra), (nb, rb) = own[0], own[1]
                    text = _pair_text(_display(na), ra, _display(nb), rb, roots[0][1] in _NA_PLACES)
                    return [Candidate(text, 0.8, self.name, "%s.timezone_pair" % roots[0][1])]
            if aspect == "timezone":
                zones = _zones(turn, skip=place_words)
                pid = roots[0][1] if roots else None
                name = next((n for _, p, adj, n in places if p == pid and not adj), None)
                rule = (time_zones.NAME_OFFSETS.get(name) or time_zones.OFFSETS.get(pid)) if pid else None
                if zones and rule:
                    zn, zr = zones[0]
                    sides = [(_display(zn), zr), (_display(name), rule)]
                    # The side the message names first leads: "Is Hawaii behind California?"
                    padded = " " + turn.text + " "
                    if padded.find(" " + name + " ") < padded.find(" " + zn + " "):
                        sides.reverse()
                    (da, ra), (db, rb) = sides
                    text = _pair_text(da, ra, db, rb, pid in _NA_PLACES)
                    return [Candidate(text, 0.8, self.name, "%s.timezone_pair" % pid)]
            for rank, pid in enumerate(ranked):
                city, text = city_cell(places, pid, aspect)
                if text:
                    return [Candidate(text, 0.8 - 0.04 * min(rank, 1), self.name,
                                      "%s.%s" % (city.replace(" ", "_"), aspect))]
                text, depth, direct = _cell(pid, aspect)
                if text:
                    score = 0.8 - 0.06 * depth - (0.0 if direct else 0.04) - 0.04 * min(rank, 1)
                    return [Candidate(text, score, self.name, "%s.%s" % (pid, aspect))]
            return []
        # "Any recommendations for Japan?": a request for suggestions that names the place is a trip ask.
        trip = trip or (in_focus and bool(_ADVICE_FOR.search(focus)))
        if not trip or not bare or not _bare(turn.subject, place_words):
            return []
        for pid in ranked:
            text, depth, _ = _cell(pid, "overview")
            if not text:
                text, depth, _ = _cell(pid, "attractions")
            if text:
                score = (0.6 if turn.qtype != "statement" else 0.5) - 0.05 * depth
                return [Candidate(text, score, self.name, "%s.overview" % pid)]
        return []


def _utc(pid, name, july):
    """UTC offset of the place in January or July, or None when the table has no entry."""
    rule = time_zones.NAME_OFFSETS.get(name) or time_zones.OFFSETS.get(pid)
    if rule is None:
        return None
    std, dst = rule
    return std + (1 if (dst == "north" and july) or (dst == "south" and not july) else 0)


def _hours(n):
    n = abs(n)
    text = ("%d" % n) if n == int(n) else ("%.1f" % n)
    return text + (" hour" if n == 1 else " hours")


def _clock(t):
    """'8 pm the next day' for a time t in hours after midnight (any range)."""
    day = " the next day" if t >= 24 else (" the day before" if t < 0 else "")
    t %= 24
    h, half = int(t), t != int(t)
    if h == 0 and not half:
        return "midnight" + day
    if h == 12 and not half:
        return "noon" + day
    return "%d%s %s%s" % (h % 12 or 12, ":30" if half else "", "am" if h < 12 else "pm", day)


def _display(name):
    return time_zones.DISPLAY.get(name) or name.title()


def _zones(turn, skip=()):
    """[(name, (std, dst))] for the state, coast and zone names in the message, in message order."""
    text = " " + turn.text + " "
    found = []
    for name, rule in time_zones.ZONES.items():
        at = text.find(" " + name + " ")
        if at >= 0 and not set(name.split()) & set(skip):
            found.append((at, -len(name), name, rule))
    found.sort()
    out = []
    for at, _, name, rule in found:
        if not any(name in other for other, _ in out):
            out.append((name, rule))
    return out


def _pair_text(da, rule_a, db, rule_b, both=True):
    """'California is 3 hours behind New York...' from two (standard offset, daylight rule) pairs; `both`
    says whether both sides are US or Canadian clocks, which get their zone names."""
    def utc(rule, july):
        std, dst = rule
        return std + (1 if (dst == "north" and july) or (dst == "south" and not july) else 0)
    labels = (_zone_label(rule_a[0], both), _zone_label(rule_b[0], both))
    return _difference_text(da, db, utc(rule_a, False), utc(rule_b, False), utc(rule_a, True), utc(rule_b, True),
                            labels)


def time_difference(places, a, b):
    """'Tokyo is 8 hours ahead of Paris in January and 7 in July...' for places a and b, or None."""
    names = {}
    for _, pid, adj, name in places:
        if not adj:
            names.setdefault(pid, name)
    na, nb = names.get(a) or _BY_ID[a]["names"][0], names.get(b) or _BY_ID[b]["names"][0]
    jan_a, jan_b, jul_a, jul_b = _utc(a, na, False), _utc(b, nb, False), _utc(a, na, True), _utc(b, nb, True)
    if None in (jan_a, jan_b, jul_a, jul_b):
        return None
    both = a in _NA_PLACES and b in _NA_PLACES and na not in time_zones.NAME_OFFSETS and nb not in time_zones.NAME_OFFSETS
    std_a = (time_zones.NAME_OFFSETS.get(na) or time_zones.OFFSETS.get(a))[0]
    std_b = (time_zones.NAME_OFFSETS.get(nb) or time_zones.OFFSETS.get(b))[0]
    labels = (_zone_label(std_a, both), _zone_label(std_b, both))
    return _difference_text(_display(na), _display(nb), jan_a, jan_b, jul_a, jul_b, labels)


# US and Canadian zones by standard UTC offset, named when both sides of a pair are in them.
_NA_ZONES = {-4: "Atlantic Time", -5: "Eastern Time", -6: "Central Time", -7: "Mountain Time", -8: "Pacific Time",
             -9: "Alaska Time", -10: "Hawaii Time"}
_NA_PLACES = US_PLACES | frozenset(("canada", "banff"))


def _zone_label(std, north_american):
    """' (Pacific Time)' for a US or Canadian clock, else ''."""
    return " (%s)" % _NA_ZONES[std] if north_american and std in _NA_ZONES else ""


def _at(name):
    """'in Texas', 'on the West Coast'."""
    return ("on " if name.endswith("Coast") else "in ") + name


def _difference_text(da, db, jan_a, jan_b, jul_a, jul_b, labels=("", "")):
    jan, jul = jan_a - jan_b, jul_a - jul_b
    # A zone's own name needs no label: "Central Time is 1 hour behind Eastern Time".
    first_a = (da + labels[0]) if not da.endswith(" Time") else da
    first_b = (db + labels[1]) if not db.endswith(" Time") else db
    first_a = first_a[0].upper() + first_a[1:]
    if jan == jul == 0:
        return "%s and %s are on the same time all year." % (first_a, db)

    def side(n):
        return "%s %s" % (_hours(n), "ahead of" if n > 0 else "behind")
    if jan == jul:
        first = "%s is %s %s." % (first_a, side(jan), first_b)
        # The same gap all year: no month needed.
        return first + " When it's noon %s, it's %s %s." % (_at(db), _clock(12 + jan), _at(da))
    if jan and jul and (jan > 0) == (jul > 0):
        first = "%s is %s %s in January and %s in July, since their daylight saving times differ." % (
            first_a, side(jan), first_b, _hours(jul))
    else:
        parts = ["%s %s" % (side(n), first_b if i == 0 else db) if n else
                 "on the same time as %s" % (first_b if i == 0 else db) for i, n in enumerate((jan, jul))]
        first = "%s is %s in January and %s in July." % (first_a, parts[0], parts[1])
    return first + " When it's noon %s in January, it's %s %s." % (_at(db), _clock(12 + jan), _at(da))


def city_cell(places, pid, aspect):
    """(city, text): the cell of the one city name the message uses for `pid`, when that city has
    its own cell for the aspect (knowledge/travel/city_cells.py): "Lisbon" for Portugal. (None, None)
    when the message names the place some other way too ("Lisbon and Porto", "Portugal ... Lisbon"),
    since a city cell answers for that city alone."""
    names = set(n for _, p, adj, n in places if p == pid and not adj)
    if len(names) != 1:
        return None, None
    name = city_cells.ALIASES.get(next(iter(names)), next(iter(names)))
    text = city_cells.CELLS.get(name, {}).get(aspect)
    return (name, text) if text else (None, None)


def _before_is_trip(turn, i):
    return bool(_TO_PLACE.search(" " + " ".join(turn.words[max(0, i - 3):i]) + " "))


def _ranked(turn, places):
    """Place ids to answer about, best first. Places sharing a parent collapse to it ("Tokyo and
    Kyoto" -> Japan). Otherwise a place the trip goes to ("to Rome", "visiting Rome") beats one
    named in the ask, which beats the rest; ties keep message order."""
    ids = []
    for _, pid, _, _ in places:
        if pid not in ids:
            ids.append(pid)
    if len(ids) > 1:
        roots = set(_BY_ID[i].get("parent") or i for i in ids)
        if len(roots) == 1:
            root = roots.pop()
            if root in _BY_ID:
                return [root] + [i for i in ids if i != root]
    focus = " " + (turn.focus or "") + " "
    scored = {}
    for order, (i, pid, _, name) in enumerate(places):
        rank = (2 if _before_is_trip(turn, i) else 0) + \
               (1 if (" " + name + " ") in focus else 0)
        if pid not in scored or rank > scored[pid][0]:
            scored[pid] = (rank, -order)
    return sorted(scored, key=lambda pid: scored[pid], reverse=True)


MODULE = TravelDestinations()
