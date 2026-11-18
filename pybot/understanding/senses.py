"""Word senses: phrases in which a topic word means something else.

"How do I deal with a rude neighbor?" is not about shopping deals, "my toilet keeps running"
is not about the sport, and "the past tense of swim" is not about stress, yet each word alone
would pick that topic. Matchers that choose a topic from trigger words (modules/fallback.py,
modules/examples.py) match against View(text).text_for(topic_id): inside the phrases below the
word is blanked ("~deal") for the topic areas that use its usual sense, so it can not pick or
gate those topics. Other areas still see the word: work.customers keeps "deal with", and
home.plumbing keeps "running toilet". `not` lists still see the plain text.

SENSES rows are (forms, areas, contexts):
  forms     the word's forms, space separated
  areas     topic-id prefixes that use the usual sense ("fitness.", "travel.mountains"); () = all
  contexts  regex fragments on the normalized message (lowercase, "do not" for "don't",
            "-" as a space) in which "@" stands for one of the forms; whole words only

PREFIX_EXCEPTIONS: words a trigger "stem*" must not match because they only share letters
with it ("tent*" must not match "tenth", "tire*" must not match "tired"). Keys are exact stems.

Add a row when a trigger word fires on a message where it means something else, and add the
message to tests/test_fallback_senses.py.
"""

import re

_NOUN_STOP = r"(?! (?:weather|day|days|night|nights|morning|mornings|snap|front|spell|wind|air|climate|temperature|temperatures))"

# Devices that run fast or slow, and the software on them ("make the app run faster").
_GADGET = (r"(?:computers?|laptops?|pcs?|macs?|macbooks?|imacs?|desktops?|chromebooks?|tablets?|ipads?"
           r"|phones?|iphones?|smartphones?|cellphones?|cell phones?|androids?|samsung|pixel|dell|hp|lenovo"
           r"|asus|acer|thinkpad|surface|windows|linux|ubuntu|macos|mac os|operating system|browsers?|chrome"
           r"|firefox|safari|routers?|xbox|playstation|ps4|ps5|consoles?|devices?)"
           r"(?: (?:pro|air|mini|max|plus|ultra|one|series [xs]|\d+))?")
_SOFTWARE = r"(?:apps?|programs?|software|games?|code|scripts?|websites?|excel|spreadsheets?|emulators?)"

# Not followed by what to wear: "what style of clothes should I wear to class" stays fashion.
_NOT_WEAR = (r"(?! (?:of |for |in )?(?:my |your |the )?(?:clothes|clothing|outfits?|dress|dresses|shoes|jeans"
             r"|shirts?|pants|jackets?|hair|haircut|wear|to wear|should i wear|would you wear))")

SENSES = [
    # Coping, not shopping: "deal with stress", "a big deal", "what's the deal with".
    ("deal deals dealing dealt", ("shop.",), (
        r"(?<! a )(?<! good )(?<! great )(?<! best )(?<! better )(?<! any )(?<! special )(?<! package )"
        r"(?<! bundle )(?<! cheap )(?<! sweet )(?<! fair )(?<! new )(?<! raw )@ with",
        r"big @", r"@ breakers?", r"(?:great|good) @ of", r"@ (?:out )?(?:the )?cards",
    )),
    ("dealbreaker dealbreakers", ("shop.",), (r"@",)),
    # A method, not a pet trick: "the trick to potty training", "what's the best trick for falling asleep".
    # "Any tricks for my dog?" keeps the pet sense.
    ("trick tricks", ("pets.",), (r"(?:the|a|one|best|secret|main|real|only|biggest) @ (?:to|for|is|of)",)),

    # A machine left on, being late, a supply ending, a long series, an election, a fever,
    # a business: not the sport.
    ("running run runs ran", ("fitness.", "sports.", "fashion.", "music.", "pets."), (
        r"@ (?:late|behind|out|low|short|errands|away|amok|wild|rampant|smoothly|smooth|hot|warm"
        r"|rough|loud|loudly|noisy|lean|dry|empty|into|across|over budget|over time|overtime"
        r"|a (?:high )?(?:fever|temperature)|a fever of|for (?:office|president|mayor|governor|congress"
        r"|senate|the senate|city council|council|student council|class president|school board|reelection"
        r"|re election|election|a seat)|in (?:the|my|our|his|her|their) family|in families"
        r"|through (?:my|his|her|your) (?:head|mind)|on (?:empty|fumes|caffeine|coffee|little sleep"
        r"|no sleep|batteries|battery|gas|diesel|electricity|solar|windows|linux|android|ios))",
        r"@ (?:a|an|the|my|our|your|this|that|his|her|their) (?:own )?(?:small |family |successful |local |home )?"
        r"(?:business|company|shop|store|restaurant|cafe|bakery|household|house|team|department|meeting"
        r"|meetings|show|program|programme|scan|virus scan|test|tests|background check|check|bath"
        r"|dishwasher|washing machine|washer|dryer|tap|faucet|water|errand|errands|website|blog|server"
        r"|campaign|charity|nonprofit|non profit|daycare|airbnb|farm|hotel|bar|kitchen|class|workshop"
        r"|organization|office|book club|numbers|risk|ac|air conditioning|heater|fan|app|software|update"
        r"|fundraiser|bake sale|garage sale|yard sale|sale|raffle|auction|festival|fair|party|event|conference"
        r"|training program|training programme|training session|course|camp|clinic|seminar|webinar|podcast"
        r"|booth|stall|market|survey|study|giveaway|promotion|contest|club|group|support group|tour)",
        r"@ (?:\w+ ){1,2}on (?:my|your|a|an|the|our|his|her|their) (?:old |new |own |work )?(?:laptop|computer|pc"
        r"|mac|macbook|phone|iphone|android|tablet|ipad|chromebook|tv|server)",
        r"(?:toilet|toilets|tap|taps|faucet|faucets|water|shower|nose|noses|engine|motor|car|truck|fridge"
        r"|refrigerator|freezer|dishwasher|washer|washing machine|dryer|heater|furnace|boiler|fan|ac"
        r"|air conditioner|air conditioning|pump|sump pump|program|programs|app|apps|computer|laptop|pc"
        r"|mac|phone|server|software|windows|game|games|tv|meter|clock|business|store|shop|printer|router"
        r"|generator|machine|appliance|code|script|process|processes|update|scan|nose is|show|series)"
        r"(?: is| are| was| were| keeps| kept| still| that is| that keeps| always| constantly| is still"
        r"| is not| are not| was not| will not stop| does not stop| never stops| keeps on| has been"
        r"| have been| seems to be| seem to be| is always| will not| does not| do not| is constantly)? @",
        r"@ (?:water|nose|total|tally|joke|gag|commentary|mate|costs|cost|tab|theme|battle|order|stitch"
        r"|board|boards|sore|sores)",
        r"(?:longest|long time) @", r"(?:in|over|for) the long @", r"up and @",
        r"long @ (?:show|shows|series|joke|gag|feud|tradition|program|programs|programme|issue|problem|debate"
        r"|battle|argument|dispute|franchise|sitcom|soap|musical|play|game|games)",
        r"(?:test|trial|dry|chicken|school|milk|bank|supply|beer|grocery|ski|print|production) @",
        r"(?:feel|feeling|felt|am|is|are|look|looking|looks|so|very|really|a bit|a little|all) @ down",
        # "it's running slow" is a machine, but "I run slowly" and "is it OK to run slow" are the sport.
        r"(?<!^ )(?<! i )(?<! you )(?<! we )(?<! they )(?<! he )(?<! she )(?<! am )(?<! to )(?<! of )"
        r"(?<! do )(?<! does )@ (?:slow|slowly)",
    )),
    # A device or its software running fast or slow: "my iPad runs so slow", "how do I make
    # Windows 10 run faster?", "get my Xbox to run smoother", "my laptop is slow, how can I make it
    # run faster?". "I want to run faster" and "run faster in a 5k" stay the sport.
    ("running run runs ran", ("fitness.", "sports.", "fashion.", "music.", "pets."), (
        _GADGET + r"(?:'s)?(?: is| are| was| were| keeps| kept| still| always| has been| have been| is still"
        r"| is not| are not| will not| does not| do not| started| starts| seems to be)? @",
        r"(?:make|makes|making|made|get|gets|getting|got|help|helps|helping|keep|keeps|keeping|let) "
        r"(?:(?:my|our|your|his|her|their|the|this|that|these|those|an?|all) )?(?:\w+ ){0,2}?"
        r"(?:" + _GADGET + "|" + _SOFTWARE + r")(?:'s)?(?: to)? @",
        _GADGET + r" (?:.*? )?(?:make|get|keep|help) (?:it|them|this|this thing|things|everything)(?: to)? @",
        r"(?:make|get|keep|help) (?:it|them|this|this thing|things|everything)(?: to)? @ (?:.*? )?" + _GADGET,
        r"(?:it|everything|things|stuff|apps|programs|games) @ (?:so |really |very |super |way |much |a lot |a bit )?"
        r"(?:slow|slowly|slower|faster|quicker|smoother|smoothly|laggy)(?: \w+){0,3}? (?:on|in) "
        r"(?:my|our|the|this|an?|his|her|their) (?:\w+ )?" + _GADGET,
    )),
    ("runner runners", ("fitness.", "sports.", "fashion.", "music.", "pets."), (
        r"@ ups?", r"(?:front|table|blade|rug|carpet|hall|hallway|stair|drawer|scarlet) @",
        r"@ (?:beans?|rugs?)",
    )),

    # Word stress, a stress test, stress on a beam, "stress the importance": not feeling stressed.
    ("stress stressed stresses stressing", ("health.", "work.", "family.", "fitness.", "sleep."), (
        r"@ (?:syllable|syllables|vowel|vowels|test|tests|testing)",
        r"(?:syllable|syllables|vowel|vowels|word|words) (?:is |are |gets |get )?@",
        r"(?:which|what) (?:syllable|syllables|part|vowel) (?:is |are |gets |do you |does it )?@",
        r"(?:tensile|shear|compressive|mechanical|thermal|residual|structural|yield) @",
        r"@ (?:and|or|vs|versus) strain", r"strain (?:and|or|vs|versus) @",
        r"@ on (?:a |the )?(?:bridge|bridges|beam|beams|material|materials|metal|steel|structure|structures|column"
        r"|columns|cable|cables)",
        r"@ the (?:importance|need|point|fact)",
    )),

    # Grammar, not stress: "the past tense of swim", "which tense".
    ("tense", ("health.", "fitness.yoga"), (
        r"(?:past|present|future|perfect|continuous|progressive|simple|conditional|imperfect|preterite"
        r"|pluperfect|verb|verbs|grammatical|grammar|english|spanish|french|german|italian|japanese|latin"
        r"|which|what|wrong|right|correct|same|different) @",
        r"@ (?:of|forms?|ending|endings|conjugation|conjugations|rules?|markers?|agreement|shifts?|consistency)",
    )),
    ("tenses", ("health.", "fitness.yoga"), (r"@(?! up)",)),

    # A kitchen or bathroom sink: not things that sink or float.
    ("sink sinks", ("school.",), (
        r"(?:kitchen|bathroom|stainless steel|stainless|steel|porcelain|ceramic|granite|composite|farmhouse"
        r"|double|utility|laundry|bar|vanity|undermount|pedestal|clogged|leaky|leaking|smelly|dirty|my|the"
        r"|your|our|this|that|new|old) @",
        r"@ (?:drain|drains|faucet|faucets|tap|taps|is clogged|is draining|drains slowly|is leaking|smells"
        r"|stinks|trap|stopper|disposal|garbage disposal|cabinet|cabinets|basin|sprayer|strainer|plug|pipe"
        r"|pipes)",
    )),

    # Putting in a swimming pool: not swimming for exercise.
    ("swimming", ("fitness.", "sports.swimming"), (
        r"@ pools? (?:installation|install|installed|cost|costs|price|prices|maintenance|cleaning|filter"
        r"|filters|pump|pumps|chemicals|chemical|cover|covers|heater|heaters|liner|liners|ladder|deck|fence"
        r"|alarm|worth|in my backyard|in the backyard|in our backyard|safety)",
        r"(?:put|putting|install|installing|build|building|get|getting|add|adding|clean|cleaning|maintain"
        r"|maintaining|heat|heating|open|opening|close|closing|winterize|winterizing|drain|draining|fill"
        r"|filling|own|owning|buy|buying) (?:in )?(?:a |the |our |my |an )?(?:new |above ground |inground"
        r" |in ground |backyard |small |big )?@ pools?",
    )),

    # A stainless steel sink, fridge or bottle: not stainless steel pans.
    ("stainless steel", ("cooking.cookware",), (
        r"@ @ (?:sink|sinks|fridge|fridges|refrigerator|refrigerators|appliance|appliances|dishwasher|oven"
        r"|range|microwave|watch|watches|water bottle|water bottles|bottle|bottles|tumbler|tumblers|jewelry"
        r"|ring|rings|necklace|earrings|countertop|countertops|counter|backsplash|grill|shower|tub|straws)",
    )),

    # The size of a tent, a TV or a portion: not clothing sizes.
    ("size sizes sizing", ("fashion.",), (
        r"@ (?:tent|tents|bed|beds|mattress|mattresses|tv|tvs|television|room|rooms|rug|rugs|house|houses"
        r"|apartment|crate|dog crate|cage|tank|fish tank|aquarium|bike|bikes|frame|suitcase|suitcases|luggage"
        r"|carry on|backpack|backpacks|pot|pots|pan|pans|turkey|portion|portions|font|file|files|photo|photos"
        r"|image|images|screen|monitor|generator|air conditioner|ac|furnace|water heater|grill|cooler|kayak"
        r"|surfboard|snowboard|skis|helmet|car seat|stroller|battery|engine|drill bit|tire|tires|wheel|wheels"
        r"|cake pan|baking dish|crib|desk|table|couch|sofa|bookshelf|kitchen|garage|yard|lot|pool|hot tub"
        r"|class|classes|team|dog|puppy|cat|litter box|kennel|fridge|refrigerator|freezer|dishwasher|oven"
        r"|microwave|laptop|tablet|phone|ring light|planter|pots for)",
        r"(?:portion|serving|font|file|screen|room|house|family|class|group|team|batch|sample|bed|mattress"
        r"|lot|tank|engine|pool|tire|wheel|frame|crate|bike|breed|litter|pot|serving) @",
    )),

    # Hair or teeth falling out: not a family falling-out.
    ("fall falls falling fell fallen", ("family.",), (
        r"(?:hair|hairs|tooth|teeth|filling|fillings|eyelashes|eyebrows|stuffing|screw|screws|lens|feathers"
        r"|fur|clumps)(?: is| are| keeps| kept| started| starts| has been| have been| has| have| that is"
        r"| that keeps| just| still)? @ out",
        r"@ out (?:in|of) (?:clumps|the shower|my head|his head|her head)",
    )),

    # Cooling a hot drink, too hot to drink: not hot drinks to try.
    ("hot", ("food.drinks",), (
        r"(?:cool|cooling|cooled) (?:down |off )?(?:a |my |the |your |this |that )?@", r"too @ to (?:drink|eat|hold|touch)",
    )),

    # A TV or sports season, a holiday or flu season, seasoning food, Vivaldi or the hotel:
    # not Earth's seasons.
    ("season seasons", ("school.", "weather."), (
        r"how many @", r"@ (?:of|in) (?:the |this |that )?(?:show|series)",
        r"(?:next|last|latest|final|first|second|third|fourth|fifth|sixth|seventh|eighth|1st|2nd|3rd|4th"
        r"|5th|upcoming|previous|every|each|all the|all) @ of",
        r"@ (?:finale|finales|premiere|premieres|pass|passes|ticket|tickets|opener|one|two|three|four|five|six"
        r"|seven|eight|nine|ten|[0-9]+)",
        r"(?:football|basketball|baseball|hockey|soccer|nfl|nba|mlb|nhl|mls|rugby|cricket|tennis|golf|f1"
        r"|racing|regular|off|playoff|playoffs|holiday|festive|christmas|tax|flu|allergy|cold|wedding|prom"
        r"|graduation|hurricane|tornado|monsoon|typhoon|cyclone|wildfire|fire|tourist|tourism|peak|busy|slow"
        r"|shopping|exam|exams|mating|breeding|hunting|fishing|growing|planting|camping|hiking|ski|skiing"
        r"|snowboarding|award|awards|oscar|oscars|cookie|apple|strawberry|pumpkin|harvest|grilling|bbq"
        r"|barbecue|rainy|dry|wet|storm|bug|mosquito|tick|pollen|travel|vacation|school|sports|swim"
        r"|swimming|beach|party|high|low|shoulder|the off|cough|virus|sick|cold and flu) @",
        r"@ (?:the |my |your |a |with |it |them )?(?:chicken|steak|steaks|meat|beef|pork|lamb|fish|salmon"
        r"|shrimp|vegetables|veggies|food|pan|skillet|cast iron|wok|grill|turkey|soup|rice|potatoes|eggs"
        r"|tofu|it|them|with salt|with pepper|properly|to taste)",
        r"(?:the )?four @ (?:hotel|hotels|resort|resorts|by vivaldi)", r"vivaldi (?:the )?four @",
        r"(?:composed|wrote|written|compose|composer of|play|played|playing|hear|heard|listen to|listening to"
        r"|listened to|stay at|stayed at|staying at|book|booked|booking) the four @",
    )),

    # A sales pitch, pitching a tent, a soccer pitch, a baseball pitch, pitching in: not sound.
    ("pitch pitches pitching pitched", ("school.", "sci."), (
        r"(?:sales|elevator|business|startup|investor|marketing|job) @",
        r"@ (?:an?|my|our|the|your|this) (?:new )?(?:idea|ideas|product|products|business|startup|project"
        r"|proposal|story|book|show|plan|app|company|service|services|tent|tents|deck|team)",
        r"@ (?:to|deck|decks|meeting|meetings|black|dark)", r"@ in(?! (?:music|singing|tune))",
        r"(?:soccer|football|rugby|cricket|hockey|grass|astroturf|camping|camp|tent|roof) @",
        r"(?:baseball|softball|fast|curve|curveball|first|wild|knuckleball|slider|underhand|overhand) @",
        r"@ (?:a|the) (?:ball|baseball|softball|strike|game|perfect game|no hitter)",
        r"@ (?:for|in) (?:baseball|softball|cricket|little league)", r"@ of (?:a|the|my) roof",
    )),

    # A computer drive, a food drive, drive me crazy, inner drive: not driving a car.
    ("drive drives driving drove driven", ("transport.", "travel.", "music."), (
        r"(?:hard|usb|flash|thumb|external|solid state|ssd|disk|disc|google|cloud|shared|network|optical|dvd"
        r"|cd|backup|portable|pen|c|d|team) @",
        r"(?:food|toy|toys|blood|canned food|coat|book|clothing|clothes|charity|fundraising|fundraiser"
        r"|membership|donation|recruitment|school supply|supply) @",
        r"@ (?:me|him|her|us|them|you|everyone|people|my (?:wife|husband|partner|mom|dad|mother|father|parents"
        r"|kids|children|son|daughter|boss|family|neighbors|neighbours|roommate|dog|cat|sister|brother))"
        r" (?:crazy|nuts|insane|mad|bananas|up the wall|up a wall|batty|wild|away)",
        r"(?:lack of|no|lost my|losing my|lose my|sex|sexual|competitive|inner|motivation and|ambition and) @",
        r"@ to (?:succeed|win|achieve|improve|keep going|learn|do better|excel)",
        r"what @ (?:you|people|him|her|them|success|motivation|me|us|innovation|prices|inflation)",
        r"@ thru", r"@ through (?:window|windows|lane|restaurant|restaurants|coffee|order|orders|line|menu)",
        r"@ in (?:movie|movies|theater|theaters|theatre|theatres|cinema|cinemas|restaurant)",
        r"@ (?:more )?(?:traffic|sales|growth|results|engagement|innovation|revenue|conversions|leads"
        r"|performance)",
        r"@ (?:force|forces|factor|factors)", r"@ (?:a|the) (?:point|nail|nails|screw|screws|stake|stakes) (?:home|in|into)",
    )),

    # Cooling a room, a drink or a temper: not a workout cool-down.
    ("cool cooling", ("fitness.",), (
        r"@ (?:down|off) (?:a |my |the |your |our |this |that |his |her )?(?:hot |stuffy |warm |small |big"
        r" |little |upstairs |sunny |new |old )?(?:room|rooms|house|home|apartment"
        r"|flat|bedroom|bedrooms|office|car|garage|attic|basement|place|space|kitchen|tent|pool|drink|drinks"
        r"|soup|food|baby|babies|dog|dogs|cat|cats|pet|pets|engine|laptop|computer|phone|pc|cpu|console"
        r"|greenhouse|patio|porch|living room|dorm|dorm room|upstairs|downstairs|top floor|loft|camper|rv"
        r"|van|cake|cookies|pie|coffee|tea|bath|water|oven|grill|pan|temper|anger|head)",
        r"@ (?:down|off) (?:in|during|on) (?:a |the |this |hot |summer )?(?:heat|heatwave|heat wave|summer"
        r"|hot day|hot days|hot weather|hot night|hot nights)",
        r"@ (?:down|off) (?:after|when|if) (?:an? )?(?:argument|fight|fighting|arguing|angry|mad|upset"
        r"|i am angry|i get angry|i am mad|i get mad|getting angry|i am upset|i get upset)",
    )),

    # Wooden planks: not the exercise.
    ("plank planks", ("fitness.",), (
        r"(?:wood|wooden|timber|pine|oak|cedar|floor|deck|decking|scaffold|scaffolding|walk the|walking the"
        r"|vinyl|laminate|bamboo|reclaimed|barn wood|barnwood|composite) @",
        r"@ (?:of wood|of timber|flooring|floors|floor|walls?|shelf|shelves|bridge|road|ceiling|fence)",
    )),

    # An illness: not computer security.
    ("virus viruses", ("tech.", "technology."), (
        r"(?:caught|catch|catching|picked up|fighting|fighting off|fight off|recovering from|recover from"
        r"|getting over|got over|get over|coming down with|came down with|sick with|ill with)"
        r" (?:a |the |this |that |some |some kind of |some sort of )?(?:nasty |bad |stomach |tummy |viral"
        r" |respiratory |winter |summer |cold |flu )?@",
        r"(?:stomach|tummy|flu|cold|respiratory|viral|norovirus|rotavirus|corona|covid|common|zika|ebola"
        r"|hiv|herpes|polio|measles|rsv) @",
        r"@ (?:is |are )?going around",
        r"@ (?:symptoms|infection|infections|and bacteria|or bacteria|vs bacteria|or bacterial|vaccine|vaccines)",
        r"(?:bacteria|bacterium|germs|bacterial infection) (?:and|or|vs|versus) (?:a )?@",
        r"(?:kid|kids|son|daughter|baby|toddler|child|children|he|she|husband|wife|partner|mom|dad|grandma"
        r"|grandpa|whole family) (?:has|had|have|got|caught|picked up) (?:a |the |this |some )?@",
    )),

    # A cold brew, cold feet, a cold call, a cold sore: neither the weather nor the illness.
    ("cold", ("weather.", "school.", "fashion.", "ideas.", "travel.", "earth.", "health."), (
        r"@ (?:sore|sores|shoulder|feet|turkey|call|calls|calling|case|cases|brew|brews|cuts|plunge|plunges"
        r"|shower|showers|press|pressed|storage|war|email|emails|emailing|open|opening|blooded|hearted"
        r"|sweat|sweats|sweating|fish|reading|start|starts|drink|drinks|beer|beers|soda|sodas|pizza"
        r"|leftovers|coffee|milk|compress|compresses|pack|packs|noodles|salad|salads|dish|dishes|treat|treats"
        r"|smoothie|smoothies|lunch|lunches|food|foods|tea)",
    )),
    # Cold weather: not the illness ("a cold day" is not "a cold").
    ("cold", ("health.",), (
        r"@ (?:weather|day|days|night|nights|morning|mornings|evening|evenings|snap|snaps|spell|spells|front"
        r"|fronts|climate|climates|air|wind|winds|temperatures|temperature|outside|out|winter|winters"
        r"|season|seasons|months|room|rooms|house|houses|places|place|water|rain|hands|toes|ears)",
    )),
    # A cold sore, a sore throat, sore eyes: not muscles sore after a workout.
    ("sore sores", ("fitness.",), (
        r"(?:cold|canker|mouth|bed|pressure|saddle|eye) @",
        r"@ (?:throat|throats|eyes|eye|loser|losers|spot|subject|point|gums|gum|tooth|teeth|mouth|nipples"
        r"|breasts|lip|lips|tongue|ear|ears|nose|from coughing)",
    )),
    # The illness: not cold weather.
    ("cold colds", ("weather.", "school.", "fashion.", "ideas.", "travel.", "earth."), (
        r"@ (?:medicine|medicines|remedy|remedies|symptoms|symptom|virus|chills|tablets|meds|pills|cough"
        r"|and cough|and flu|or flu|or the flu|and the flu|vs flu|vs the flu|or allergies|or allergy"
        r"|and allergies|or covid|or a sinus|or sinus)",
        r"(?:have|has|had|got|getting|caught|catch|catching|fighting|fight off|fighting off|getting over"
        r"|get over|got over|recovering from|recover from|coming down with|came down with|nursing|still have)"
        r" (?:a |the |this |my |his |her |another )?(?:bad |nasty |head |chest |summer |common |terrible"
        r" |awful |horrible |little )?@(?! (?:drink|drinks|beer|beers|one|ones|day|days|night|nights|weather"
        r"|winter|morning|mornings|snap|front|spell|wind|water|room|house|place|climate|country|countries"
        r"|bath|pack|compress|brew|feet|hands|shower|plunge|start|call|calls|case|cases|war))",
        r"(?:common|head|chest|summer|nasty) @" + _NOUN_STOP,
        r"(?:cure|cures|remedies|remedy|treat|treatment|treatments|medicine|medicines|symptoms|signs)"
        r" (?:for |of )?(?:a |the )?(?:common )?@(?! (?:weather|days|nights))",
    )),

    # Falling asleep, falling behind, a fall at home, prices falling, waterfalls: not autumn.
    # Only school.seasons uses "fall" for autumn; forces, daylight saving and rain need the verb.
    ("fall falls falling fell fallen",
     ("fashion.", "ideas.", "travel.", "weather.", "school.seasons", "home.garden", "ent.", "hobbies."), (
        r"@ (?:asleep|apart|behind|off|down|over|for|out|in love|ill|sick|short|through|back|into|prey"
        r"|victim|silent|flat|pregnant|in line|into place|under|outside|within|to pieces|to bits"
        r"|in the shower|in the bathroom|on the ice|on ice|on the stairs)",
        r"(?:had|took|take|takes|has|have|after|from|prevent|preventing|prevents|risk of|bad|nasty|hard"
        r"|serious|minor|another|slip and|trip and|trips and|slips and|might|may|could|will|afraid to"
        r"|scared to|worried about|keeps|keep|kept|always|often|elderly) (?:a )?@(?! (?:wedding|weddings"
        r"|trip|trips|vacation|vacations|break|semester|term|season|colors|colours|foliage|leaves|fashion"
        r"|outfit|outfits|trends|clothes|clothing|wardrobe|weather|festival|festivals|activities|activity"
        r"|getaway|getaways|destination|destinations|garden|gardening|planting|menu|recipes|recipe|decor"
        r"|decorations|color|colour|bucket list|sale|sales|look|looks|style|styles|break))",
        r"(?:niagara|victoria|iguazu|angel|yosemite|multnomah|horseshoe|havasu|snoqualmie|rainbow) @",
        r"(?:price|prices|stock|stocks|market|markets|rates|interest rates|temperatures|temperature|grades"
        r"|sales|numbers|rise and|free) (?:will |to |might |could |may |would |keep |keeps |continue to"
        r" |start to |begin to )?@",
        r"@ (?:prevention|risk|risks|detection|hazard|hazards|injury|injuries|alarm|alarms|alert|alerts"
        r"|protection)",
    )),

    # Hot springs, mattress springs, spring rolls, spring cleaning: not the season.
    ("spring springs", ("fashion.", "ideas.", "travel."), (
        r"@ (?:rolls?|onion|onions|water|waters|loaded|mattress|mattresses|cleaning|clean|for|up|into action"
        r"|forward|ahead|to mind|to life|chicken|form)",
        r"(?:hot|thermal|natural|mineral|geothermal|box|mattress|bed|coil|coils|car|door|garage door"
        r"|trampoline|sofa|couch|seat|leaf|suspension|valve|clock) @",
    )),

    # Ironing clothes, golf irons, cast iron: not the nutrient.
    ("iron irons ironing ironed", ("health.", "food."), (
        r"@ (?:a|my|the|this|these|those|out|clothes|shirts|shirt|dress|dresses|pants|trousers|sheets|curtains"
        r"|linen|linens|tablecloth|creases|wrinkles|wrinkle|collar|collars|uniform|uniforms|blouse|blouses"
        r"|skirt|skirts|suit|suits|jeans|without|on)",
        r"(?:steam|travel|clothes|clothing|curling|flat|hair|cast|wrought|waffle|soldering|branding|tire|golf"
        r"|three|four|five|six|seven|eight|nine|[3-9]|pitching|long|short|mid|hybrid|electric|cordless|old"
        r"|steam generator) @",
        r"@ (?:board|boards|setting|settings|plate|plates|soleplate|leaves|left|scorched|burned|burnt|leaks"
        r"|spits|marks|man|age|curtain|maiden|fist|will|chef|horse|gate|gates|fence|fences|railing|railings"
        r"|skillet|pan|pans|pot|pots|dutch oven|works|cross)",
        r"pumping @",
        r"(?:an|my|the|this|our|new) @ (?:keeps|will not|does not|leaves|left|started|stopped|broke"
        r"|is leaking|is spitting|is sticking)",
    )),

    # A tie game, tying shoelaces or the knot, family ties: not a necktie.
    ("tie ties tied tying", ("fashion.",), (
        r"@ (?:the|a) knot",
        r"@ (?:my |your |his |her |their |our |the |a |these |those )?(?:shoe|shoes|shoelace|shoelaces|laces"
        r"|lace|boots|sneakers|hair|ponytail|apron|rope|ropes|knot|knots|bag|bags|balloon|balloons|string"
        r"|strings|dog|boat|tomato|tomatoes|plants|curtains|bandana)",
        r"@ (?:game|games|score|scores|breaker|breakers|dye|dyed|in|up|down|back|together|line|lines|rod|rods"
        r"|wrap|wraps|beam)",
        r"(?:ended in|end in|ends in|ended up in|ending in|result in|results in|resulted in|finish in"
        r"|finished in|finishes in) a @",
        r"(?:game|games|match|matches|score|vote|votes|race) (?:is |was |ended |ends |end )?(?:in )?(?:a )?@",
        r"(?:zip|cable|twist|family|close|strong|social|emotional|cultural|economic|political|blood) @",
        r"@ (?:with|to|between) (?:my|our|his|her|their|the) (?:family|parents|friends|community|hometown|ex)",
    )),

    # A bathroom scale, fish scales, "on a scale of 1 to 10", scaling back: not musical scales.
    ("scale scales", ("music.", "school.", "sci."), (
        r"(?:bathroom|kitchen|digital|weighing|food|luggage|body fat|smart|baby|postal|weight|gym|doctors) @",
        r"@ (?:at home|weigh|weighs|weighed|weighing|says|said|shows|showed|reading|readings|is wrong|is off"
        r"|inaccurate|accurate)",
        r"on (?:a|the) @ (?:of|from)", r"@ of (?:1|one|0|zero) to", r"@ (?:back|down|up)",
        r"(?:large|small|full|grand|pay|sliding|richter|fahrenheit|celsius|kelvin|temperature|economies of"
        r"|economy of|map|model) @",
        r"(?:fish|snake|reptile|dragon|lizard|iguana) @",
        r"@ (?:model|models|drawing|drawings|factor|insect|insects|buildup|build up|remover|removal)",
    )),

    # A world record, medical records, recording a call: not music records.
    ("record records recording recorded", ("music.",), (
        r"(?:world|personal|guinness|olympic|national|state|school|track|criminal|medical|health|dental"
        r"|vaccination|vaccine|vet|veterinary|tax|financial|bank|employment|driving|police|public|court"
        r"|academic|attendance|service|maintenance|immunization|birth|marriage|death|military|arrest|credit"
        r"|family|census|all time) @",
        r"@ (?:holder|holders|breaking|breaker|breakers|time|times|high|highs|low|lows|temperature|temperatures"
        r"|heat|cold|rainfall|snowfall|year|number|amount|levels|keeping|keeper|keepers)",
        r"(?:set|sets|setting|broke|break|breaking|beat|beats|beating|hold|holds|holding|smash|smashed"
        r"|shatter|shattered|tied|tying|own|owns) (?:a |the |my |his |her |their )?(?:new |world |personal"
        r" |olympic |all time |school |national )?@",
        r"@ (?:my|a|the|your|this|our) (?:screen|video|videos|meeting|meetings|call|calls|zoom|lecture"
        r"|lectures|class|classes|show|tv show|shows|game|games|gameplay|podcast|podcasts|voicemail"
        r"|phone call|conversation|conversations|webinar|presentation|expenses|spending|symptoms|food|meals"
        r"|workouts|progress|weight|sleep|dreams|thoughts|mileage|data|temperature|baby)",
        r"off the @", r"on @", r"for the @",
    )),

    # Calendar dates, the fruit, play dates: not dating.
    ("date dates", ("ideas.", "ent.", "cooking."), (
        r"(?:due|expiration|expiry|best before|sell by|use by|release|start|end|court|delivery|return|closing"
        r"|deadline|birth|exam|test|departure|arrival|target|launch|ship|shipping|cutoff|cut off|move in"
        r"|move out|moving|exact|specific|calendar|todays|play) @",
        r"(?:up to|out of|so far to|ever to) @", r"save the @", r"what @ (?:is|was|does|did|will|should)",
        r"which @",
        r"@ (?:of birth|and time|format|formats|range|ranges|stamp|stamps|line|palm|palms|syrup|paste|sugar"
        r"|bars|balls|shake|shakes|smoothie|smoothies|loaf|bread|squares|cookies|cake|nut|nuts|fruit)",
        r"(?:medjool|dried|fresh|pitted|chopped|stuffed|deglet|bacon wrapped) @",
        r"@ (?:and|or|with) (?:figs|nuts|walnuts|almonds|raisins|prunes|apricots|cheese|bacon|peanut butter"
        r"|tahini|oats)",
        r"(?:figs|nuts|raisins|prunes|apricots) (?:and|or) @",
    )),
    ("dates", ("ideas.", "ent.", "cooking."), (
        r"@ for (?:a|the|my|our|your) (?:\w+ )?(?:wedding|party|trip|vacation|event|meeting|conference|move"
        r"|surgery|appointment|exam|holiday)",
        r"@ (?:in|of|on) (?:the |this |next )?(?:calendar|year|month|week|summer|winter|spring|fall|autumn"
        r"|january|february|march|april|may|june|july|august|september|october|november|december)",
        r"(?:important|key|exam|test|school|holiday|travel|release|tour|concert|available|free|open"
        r"|possible|peak|off peak|blackout) @",
    )),

    # A restaurant, a party, a shed or furniture: not starting a garden.
    ("garden gardens", ("home.garden",), (
        r"olive @",
        r"(?:madison square|covent|botanical|botanic|zen|japanese|beer|rooftop|sculpture|kew|butchart"
        r"|keukenhof|busch|tea|secret|zoo and|zoos and) @",
        r"@ (?:shed|sheds|party|parties|furniture|wedding|weddings|gnome|gnomes|state|salad|salads|hose"
        r"|hoses|ornament|ornaments|bench|benches|decor|lights|tour|tours|centre|center|centres|centers"
        r"|snake|snakes|variety)",
    )),

    # Working out a plan or a problem, things working out: not exercise.
    ("work works working worked", ("fitness.",), (
        r"@ out (?:how|what|why|when|where|whether|if|which|who|whose|the details|the kinks|the logistics"
        r"|the math|the cost|the costs|the price|the numbers|the answer|the problem|the problems|the issue"
        r"|the issues|a budget|my budget|our budget|the budget|a schedule|my schedule|our schedule"
        r"|the schedule|a plan|the plan|a deal|a payment plan|an agreement|a compromise|an arrangement"
        r"|a solution|a way|a system|our differences|their differences|things|a timetable|custody"
        r"|childcare|a routine for)",
        r"(?:it|things|that|this|relationship|relationships|marriage|plan|plans|job|deal|everything|anything"
        r"|nothing|something|arrangement|situation|move|dating) (?:will |would |did not |does not |did"
        r" |never |always |eventually |might |may |should |could |is going to |are going to )?@ out",
        r"(?:to|will|would|could|can) @ things out",
    )),

    # Walk me through, walk-in closets and clinics, walking out on someone: not walking.
    ("walk walks walking walked", ("pets.", "fitness.", "health.", "transport.", "travel.", "hobbies."), (
        r"@ (?:me|us|you|him|her|them|someone|my (?:son|daughter|kids|team|mom|dad|wife|husband)) through",
        r"@ in (?:closet|closets|shower|showers|clinic|clinics|freezer|freezers|cooler|coolers|tub|tubs"
        r"|bathtub|bathtubs|wardrobe|wardrobes|pantry|pantries|interview|interviews|appointment|appointments"
        r"|haircut|haircuts|customer|customers)",
        r"@ (?:out|away) (?:on|from) (?:my|a|the|her|his|their|our|your|him|them|me|it|this|that)",
        r"@ (?:all )?over (?:me|you|him|her|them|us|people)", r"@ of (?:shame|life|fame)", r"@ the talk",
        r"(?:cake|sky|board|moon|space|cat|fire) @", r"@ into (?:a|the) room",
    )),

    # Heating food or a house, a dog in heat, heat damage to hair: not hot weather.
    ("heat heats heating heated", ("weather.",), (
        r"(?:in|into|going into|goes into|went into|comes into|come into|came into|coming into)"
        r" @(?! (?:wave|waves|of|this|and))",
        r"(?:medium|high|low|medium high|medium low|direct|indirect|residual|gentle|moderate|moist|even"
        r"|oven|stove|stovetop|burner|grill|central|electric|gas|radiant|floor|underfloor|baseboard|solar"
        r"|oil|wood|pellet|house) @",
        r"@ (?:up|the oil|the pan|the milk|the water|the oven|the grill|leftovers|leftover|it up|them up|rash"
        r"|rashes|pump|pumps|press|gun|guns|lamp|lamps|pad|pads|pack|packs|setting|settings|resistant|proof"
        r"|protectant|protectants|protection|treatment|damage|damaged|styling|tools|tool|tolerance|transfer"
        r"|source|sources|sink|shield|shields|mat|mats|of the moment|of battle|cycle|cycles|bill|bills)",
        r"@ (?:my|the|your|our|a) (?:house|home|apartment|room|rooms|garage|pool|water|bath|tub|car|basement"
        r"|attic|greenhouse|tent|bedroom|place|office|food|soup|milk|oil|pan|oven|leftovers|pizza|tortillas"
        r"|bread|rice|baby bottle|bottle|formula|breast milk)",
        r"(?:turn|turned|turning|crank|cranked|cranking) (?:up|down|on|off) the @",
        r"(?:lower|reduce|raise|increase|adjust) the @",
        r"the @ (?:is not working|does not work|stopped working|will not turn on|is broken|went out"
        r"|keeps turning off|is off|is on|bill|bills)",
    )),

    # A hot laptop, a hot curry, a hot forehead: not hot weather.
    ("hot", ("weather.",), (
        r"(?:laptop|laptops|computer|computers|phone|phones|pc|mac|tablet|ipad|iphone|engine|tv|console|ps5"
        r"|xbox|charger|battery|cpu|gpu|fridge|oven|dryer|router|stove|iron|motor|radiator|tires|brakes"
        r"|sauce|pepper|peppers|chili|chilli|chilis|chilies|curry|wings|salsa|jalapeno|jalapenos|habanero"
        r"|food|dish|soup|tea|coffee|drink|bath|shower|plate|pan|grill|forehead|skin|face|baby|ear|ears"
        r"|head|body|neck|chest|cheeks|hands|feet|knee|joint|wound|cut)"
        r"(?: is| are| was| keeps| kept| gets| got| feels| felt| seems| runs| running| getting| really| so"
        r"| very| too| super| quite| always| constantly| a bit| a little| kind of| sort of| way| much)* @",
    )),

    # A crash diet or course, a sugar crash, crashing on a couch: not a computer or car crash.
    ("crash crashes crashing crashed", ("tech.", "technology.", "transport."), (
        r"(?:sugar|energy|caffeine|afternoon|blood sugar|post lunch|carb|carbs|stock|stock market|market"
        r"|housing|housing market|crypto|emotional|mental|adrenaline|dopamine) @",
        r"@ (?:diet|diets|dieting|course|courses|pad|pads|landing|landings|helmet|cymbal|cymbals|out"
        r"|and burn)",
        r"@ (?:at|on) (?:a|my|your|his|her|their|the|our) (?:friend|friends|buddy|place|couch|sofa|floor|house)",
        r"@ (?:after|in the) (?:eating|lunch|sugar|coffee|caffeine|carbs|meals|a meal|a big meal|working out"
        r"|a workout|school|work|the afternoon|afternoon)",
        r"@ (?:a|the|their|his|her) (?:party|wedding)",
    )),

    # A dating match, matches to light a fire, a tennis match: not matching colors.
    ("match matches matched matching", ("fashion.",), (
        r"(?:dating|tinder|bumble|hinge|okcupid) (?:app |apps |site |sites |profile )?@",
        r"@ with (?:someone|somebody|a guy|a girl|a woman|a man|this guy|this girl|people|him|her|them)",
        r"@ (?:to|for) (?:light|start|a fire|the fire|a candle|candles|the grill|the stove|a campfire|campfire)",
        r"(?:box|book|pack) of @", r"(?:light|strike|lit|struck) a @", r"@ com",
        r"(?:tennis|soccer|football|chess|boxing|wrestling|cricket|rugby|squash|badminton|ping pong"
        r"|table tennis|golf|first|big|next|home|away|final|semifinal|quarterfinal|practice|grudge|title"
        r"|test|hockey|volleyball|basketball|baseball|softball) @",
    )),

    # A power plant, plant-based food: not plants that grow.
    ("plant plants", ("home.", "school.", "pets.", "earth.", "life."), (
        r"(?:power|nuclear|coal|chemical|manufacturing|processing|water treatment|sewage|treatment|car|auto"
        r"|assembly|steel|bottling|recycling|packing|meat packing|meatpacking|industrial|desalination|gas"
        r"|energy|production|cement|paper|textile) @",
        r"@ (?:manager|managers|worker|workers|floor|operator|operators|closure|closing|shutdown|shift"
        r"|based|protein|proteins|milk|milks|butter|meat|meats|burger|burgers|diet|diets|eating|eater"
        r"|eaters|forward)",
        r"@ (?:a|the) (?:idea|kiss|bug|flag|camera|evidence)",
    )),

    # School or exercise resuming: not a resume (CV).
    ("resume resumes", ("work.",), (
        r"(?:will|would|does|did|can|could|should|to|classes|class|lessons|practice|play|service|services"
        r"|flights|trains|operations|construction) @",
        r"(?:will|would|does|do|did|when|once|until) (?:school|schools|classes|class|lessons|practice|the season"
        r"|games|play|work|services|flights|trains) @",
        r"@ (?:normal|exercise|exercising|training|running|working out|playing|eating|my normal|normal"
        r"|activities|driving|classes|my studies|studying|lifting|sports|school after|school on|school in)",
    )),
    # Forcing yourself, the air force, a task force: not physical forces.
    ("force forces forced forcing", ("school.",), (
        r"@ (?:myself|yourself|himself|herself|themselves|ourselves|me|him|her|them|us|my|our|your|their"
        r"|someone|people|it|kids|children|a smile|the issue|the conversation|the door|open)",
        r"(?:air|police|work|task|labor|labour|sales|armed|special|security|driving|life|creative|naval"
        r"|military|join) @", r"@ (?:of habit|of nature|to be reckoned with|field|feed|feeding|quit|quitting)",
        r"(?:be|was|were|been|am|is|are|feel|felt|get|got) @ (?:to|into|out)", r"in @", r"the @ is strong",
    )),
    # A flight of stairs, fight or flight: not air travel.
    ("flight flights", ("travel.", "transport."), (
        r"@ of (?:stairs|steps|fancy|ideas)", r"(?:fight|freeze) or @", r"@ (?:risk|response|mode|instinct)",
    )),
    # A circuit breaker, a circuit workout: not school electricity.
    ("circuit circuits", ("school.",), (
        r"@ (?:breaker|breakers|training|workout|workouts|class|classes|board|boards)",
        r"(?:racing|race|f1|comedy|lecture|speaking|festival|tour|tourist|gym|weights|weight|exercise) @",
    )),
    # Tripping a breaker, tripping over: not a trip. "a road trip and ..." is still a trip.
    ("trip trips tripped tripping", ("travel.", "transport."), (
        r"(?<!road )(?<!day )(?<!field )(?<!business )(?<!camping )(?<!fishing )(?<!school )(?<!ski )(?<!weekend )"
        r"(?<!family )(?<!class )(?<!work )(?<!a )(?<!my )(?<!our )(?<!the )(?<!this )(?<!that )(?<!your )"
        r"@ (?:and|over|on|up)(?! (?:to|for|from|with|at|in|abroad|planning|plans|plan|ideas|itinerary"
        r"|budget|the coast|the beach|the mountains|the lake|a road|my|our|your|his|her|their|a|an|the))",
        r"(?:breaker|breakers|circuit|circuits|gfci|fuse|outlet) (?:keeps |kept |that keeps |is |has )?@",
        r"@ (?:the|a|my) (?:breaker|circuit|fuse|gfci|alarm)", r"(?:power|ego|guilt|acid|bad) @",
    )),
    # The elements of a story or a design, the element of surprise: not chemical elements.
    ("element elements", ("school.",), (
        r"@ of (?:a|an|my|your|good|great|effective|successful|strong|the perfect|every|design|style|art"
        r"|music|surprise|fashion|storytelling|fiction|poetry|composition|photography|landscaping|interior"
        r"|nature|the story|the plot|a story|a poem|a good|a great|an essay|a speech|the design)",
        r"(?:design|story|plot|style|decorative|surprise|fun|natural|outdoor|garden|rustic|vintage|modern"
        r"|heating|water heater|oven|stove|dryer|kettle) @", r"in (?:my|his|her|your|their|our) @",
    )),
    # Storing things at home: not a shop.
    ("store stores storing stored", ("shop.",), (
        r"@ (?:my|the|your|our|this|these|those|it|them|leftover|leftovers|food|fresh|cooked|raw|homemade"
        r"|extra|chicken|bread|cheese|coffee|wine|fruit|fruits|vegetables|veggies|herbs|potatoes|onions"
        r"|batteries|photos|pictures|files|data|paint|clothes|shoes|toys|books|bikes|bike|tools|breast milk"
        r"|milk|eggs|meat|fish|rice|soup|stock|broth|sauce|cookies|cake|seeds|bulbs|winter|summer|seasonal"
        r"|christmas|holiday|decorations|things|stuff|everything|important|documents|passwords|jewelry)",
        r"(?:how|where|best way|ways|way|place|places) to @", r"(?:how|where|when) (?:do|should|can|would|could) (?:i|you|we) @",
        r"@ (?:in|at) (?:the|a|an|my|your|our) (?:fridge|freezer|pantry|cupboard|cabinet|container|jar|bag"
        r"|closet|garage|basement|attic|cloud|shed)", r"(?:be|is|are|been|were|was|get|gets|keep|kept) @",
    )),
    # A plane's cabin, cabin fever: not a mountain cabin.
    ("cabin cabins", ("travel.mountains",), (
        r"@ (?:crew|crews|bag|bags|baggage|luggage|pressure|fever|class|attendant|attendants|air|filter|lights)",
        r"(?:airplane|plane|aircraft|economy|business|first class|premium|main) @",
    )),
    # Buying in bulk, bulk purchases, bulk bins: shopping, not bulking up.
    ("bulk", ("fitness.",), (
        r"(?:in|buy|buying|bought|buys|purchase|purchased|purchasing|order|ordering|ordered|shop|shopping|stock up on"
        r"|stocking up on|costco|sams club|sam s club|warehouse|wholesale) @",
        r"@ (?:purchases?|buying|buys|items?|foods?|groceries|grocery|goods|bins?|packs?|packages?|orders?|shopping"
        r"|discounts?|deals?|stores?|section|aisle|meat|rice|flour|beans|grains|nuts|spices|pasta|toilet paper"
        r"|paper towels|supplies|products?|quantities|quantity|sizes?|prices?|pricing|trash|waste|pickup|mail"
        r"|emails?|texts?|messages?|savings)",
    )),
    # Our planet, saving the planet, the hottest place on the planet: the Earth, not the solar system.
    ("planet", ("school.solar_system",), (
        r"(?:our|this) @",
        r"(?:save|saves|saving|saved|help|helps|helping|protect|protects|protecting|heal|healing|clean up|cleaning up"
        r"|cool|cooling|warm|warming|warms|heat|heating|heats|hurt|hurts|hurting|harm|harms|harming|damage"
        r"|damages|damaging|destroy|destroying|pollute|polluting|share|sharing) (?:the|our) @",
        r"(?:good|better|bad|worse|best|worst|healthier|healthy|kinder|safer|harmful|important) (?:for|to) (?:the|our) @",
        r"(?:on|across|around|all over) (?:the|our) @",
        r"(?:a|the) (?:healthy|healthier|greener|cleaner|livable|liveable|sustainable|warming|warmer|hotter|changing"
        r"|dying) @",
    )),
    # Relaxed fit, a relaxed cut: how clothes fit, not stress.
    ("relaxed", ("health.", "sleep.", "work.", "family."), (
        r"@ (?:fit|fits|fitting|cut|cuts|silhouette|silhouettes|leg|legs|jeans|pants|trousers|chinos|shorts|shirts?"
        r"|tees?|t shirts?|blazers?|suits?|sweaters?|hoodies?|dress code|tailoring)",
        r"@ (?:and|or|vs|versus) (?:regular|slim|skinny|straight|tapered|loose|classic|athletic|standard|modern"
        r"|tailored) (?:fit|fits|cut|cuts)",
    )),
    # Photo, stage and aquarium lighting, light for sleep, lighting a fire: not a room's lights.
    ("lighting", ("home.",), (
        r"underwater @",
        r"(?:photo|photos|photography|photographer|portrait|portraits|studio|selfie|selfies|video|videos|filming"
        r"|stage|concert|theater|theatre|aquarium|tank|reef|grow|camera|flash) @",
        r"@ (?:for|in|on) (?:my |your |a |an |the |our )?(?:photos?|photography|pictures?|portraits?|selfies?|videos?"
        r"|filming|youtube|streams?|streaming|zoom|video calls?|vlogs?|tiktok|instagram|photo shoots?|shoots?"
        r"|aquariums?|fish tanks?|tanks?|seedlings?|stage|concerts?)",
        r"@ (?:\w+ ){0,3}(?:sleep|sleeping|bedtime|melatonin|insomnia)",
        r"@ (?:a |the |my |your |our )?(?:fire|fires|candles?|grill|bbq|barbecue|charcoal|matches|fireworks?|stove"
        r"|pilot light|fireplace|campfire|wood stove|lanterns?|torch)",
    )),
    # In shape, out of shape, what gives a plant its shape: fitness or form, not geometry.
    ("shape", ("school.shapes",), (
        r"(?:in|into|out of|back in|back into|bad|good|great|poor|better|best|worse|top|peak|rough|decent) @",
        r"(?:its|their|his|her|my|your|our) @",
        r"(?:give|gives|giving|gave|hold|holds|holding|keep|keeps|keeping|kept|lose|loses|losing|lost|retain"
        r"|retains|retaining|maintain|maintains|maintaining|support|supports|change|changes|changing)"
        r" (?:it |them |its |their |the |your |my )?@",
        r"@ up",
    )),
    # Hitting a plateau in weight loss, training or learning: progress stalling, not a landform.
    ("plateau plateaus", ("school.landforms",), (
        r"(?:hit|hits|hitting|reach|reached|reaching|break|breaking|broke|bust|busting|push past|get past|got past"
        r"|getting past|overcome|beat|beating|past the|past a|through the|through a|stuck on a|stuck at a|stuck in a"
        r"|stalled at a|weight loss|weight|fitness|training|progress|strength|learning|performance|workout)"
        r" (?:a |the |that |this |another |my |your )?(?:big |real |weight loss |fitness |training )?@",
        r"@ (?:in|with) (?:my |your |our |his |her |the )?(?:weight|weight loss|progress|training|workouts?|lifting"
        r"|running|learning|studies|studying|practice|career|sales|growth|results|fitness|diet|gains)",
    )),
    ("plateaued plateauing", ("school.landforms",), (r"@",)),
    # Show as a verb: "show my family I'm listening", "show him some respect", "show up", "studies show":
    # not a TV show. "The show my kids watch" keeps the noun.
    ("show shows showed showing", ("ent.",), (
        r"(?<!the )(?<!a )(?<!this )(?<!that )(?<!tv )(?<!new )(?<!favorite )(?<!favourite )(?<!good )(?<!great )"
        r"(?<!any )(?<!one )(?<!what )(?<!which )(?<!netflix )(?<!kids )@ (?:my|your|his|her|their|our|them|him"
        r"|me|us|you|that|how|appreciation|gratitude|thanks|respect|love|interest|support|kindness|empathy"
        r"|compassion|affection|care|confidence|leadership|initiative|enthusiasm|someone|somebody|people|others"
        r"|i am|i|signs|symptoms|up|off|improvement|progress|results)",
        r"(?:studies|research|data|evidence|results|tests|polls|surveys|scans|x rays) @",
    )),
    # A sports team: "get my team to keep possession", "my soccer team", "team tryouts": not a team at work.
    ("team teams teamwork", ("work.",), (
        r"(?:soccer|football|basketball|baseball|softball|volleyball|hockey|rugby|cricket|lacrosse|tennis|swim"
        r"|swimming|track|netball|water polo|little league|youth|varsity|jv|junior varsity|rec|sports|sport|club"
        r"|national|olympic|relay|cheer|cheerleading|dance|debate|robotics|chess|trivia|bowling|golf|wrestling"
        r"|cross country|esports|fantasy|rowing|gymnastics|kids|son s|daughter s) @",
        r"@ (?:\w+ ){0,6}(?:the ball|possession|formation|formations|defense|defence|offense|offence|a goal"
        r"|goalkeeper|goalie|scoring|tryouts|try outs|league|leagues|matches|playoffs|championship|championships"
        r"|tournament|tournaments|halftime|half time|drills|scrimmage|scrimmages|dribbling|tackling|playbook"
        r"|innings|touchdowns?|free kicks?|corners|penalt(?:y|ies)|referee|ref|opponents?|the other team)",
        r"(?:\w+ ){0,3}(?:4 3 3|4 4 2|3 5 2|4 2 3 1|3 4 3|5 3 2|formation|possession|the ball)(?: \w+){0,8} @",
    )),
    # Plant and animal breeding in genetics talk ("breeders use this", "breeding new varieties"): not
    # choosing a pet or a dog breeder.
    ("breeder breeders breeding breed breeds bred", ("pets.",), (
        r"(?:plant|plants|crop|crops|animal|animals|cattle|livestock|selective|selectively|farmers|farmer"
        r"|scientists|plant and animal|animal and plant) @",
        r"@ (?:\w+ ){0,3}(?:new )?(?:species|varieties|crops|plants|traits|genes|cattle|livestock|hybrids|hybrid"
        r"|cows|corn|wheat|rice)",
    )),
    # Kid-friendly malls, hotels, hikes and restaurants: not family dinner recipes.
    ("friendly", ("cooking.family_dinner",), (
        r"(?:kid|kids|child|children|family|toddler|baby) @(?! (?:\w+ ){0,3}(?:meal|meals|dinner|dinners|recipe"
        r"|recipes|food|foods|lunch|lunches|dish|dishes|breakfast|breakfasts|snack|snacks|cooking|menu|menus"
        r"|casserole|casseroles|soup|soups|pasta|chicken|vegetables|veggies))",
    )),
    # A denim wash is its color: "dark wash jeans", "are light washes in style", "acid wash denim".
    ("wash washes washed", ("fashion.care.",), (
        r"(?:light|dark|medium|mid|acid|stone|black|grey|gray|raw|vintage|faded|indigo|rinse|bleach|bleached"
        r"|enzyme|sand|snow|ice|mid blue|light blue|dark blue) @(?! (?:cycle|cycles|setting|settings|them|it))",
    )),
    # Styles of art or of a band named earlier in the message ("my digital art... popular styles?",
    # "my band can't agree on a style"): not clothes, unless the ask turns to what to wear.
    ("style styles", ("fashion.",), (
        r"(?:art|artwork|digital art|drawing|drawings|painting|paintings|illustration|illustrations|sketching"
        r"|sketches|comics|anime|manga|animation|calligraphy|lettering)(?: (?!wear\b|wearing\b|outfits?\b"
        r"|clothes\b|clothing\b|dress\b|dressed\b|gallery\b|opening\b|show\b|exhibit)[a-z]+){0,12} @" + _NOT_WEAR,
        r"(?:my|our) (?:band|group|duo|choir)(?: (?!wear\b|wearing\b|outfits?\b|clothes\b|clothing\b|dress\b"
        r"|dressed\b|gig\b|concert\b|show\b|photo)[a-z]+){0,10} @" + _NOT_WEAR,
    )),
    # Airport and venue security, job or financial security, a security deposit: not computer security.
    ("security", ("tech.", "technology."), (
        r"(?:airport|airports|tsa|airline|airlines|terminal|terminals|border|customs|stadium|arena|concert|venue"
        r"|festival|museum|courthouse|cruise|port) @",
        r"@ (?:line|lines|queue|queues|checkpoint|checkpoints|check|checks|screening|screenings|wait|waits"
        r"|waiting|lane|lanes|scanner|scanners|officer|officers|guard|guards|staff|agent|agents|area|bin|bins"
        r"|tray|trays|pat down|pat downs|deposit|deposits|clearance|clearances|blanket)",
        r"(?:through|thru|past|clear|clears|clearing|cleared|at|after|before) (?:the |airport )?@",
        r"@ (?:usually |normally |typically |generally |really |still )?(?:take|takes|took|taking)",
        r"(?:job|financial|food|social|national|homeland|emotional|economic|income) @",
    )),
    # Tapping into something, tap dance, tap to pay: not a water tap.
    ("tap taps tapping tapped", ("home.",), (
        r"@ (?:into|dance|dancing|dancer|dancers|shoes|to pay|and pay|out|the screen|the button|your card|my card"
        r"|card|class|classes|my phone|the phone|my foot|my feet|my fingers)",
        r"(?:screen|card|double|triple|phone) @",
    )),
    # Freezing up with nerves, a frozen laptop, a credit freeze: not freezing food.
    ("freeze freezes freezing froze frozen", ("food.", "weather."), (
        r"@ up", r"brain @",
        r"(?:i|we|he|she|they|you|my mind|my brain|my body)(?: always| just| totally| completely| kind of"
        r"| sort of| tend to| usually| often)? @(?= (?:when|whenever|during|in|on|at|every|before|if|and|up|$))",
        r"(?:computer|laptop|phone|screen|app|apps|game|games|pc|mac|tablet|ipad|iphone|tv|browser|chrome|zoom"
        r"|program|software|windows|xbox|ps5|console|mouse|keyboard|video|stream)(?: keeps| kept| is| was"
        r"| always| just| that keeps| constantly| randomly| keeps on| has been| will)? @",
        r"@ (?:my|our|your|his|her) (?:account|accounts|card|credit|credit card|eggs)",
        r"(?:hiring|pay|price|wage|rent|credit) @",
    )),
    # A smoke detector's or a watch's battery: not phone battery life.
    ("battery batteries", ("tech.",), (
        r"(?:smoke detector|smoke alarm|carbon monoxide|detector|alarm|remote|tv remote|watch|clock|toy|toys"
        r"|flashlight|torch|doorbell|thermostat|scale|hearing aid|pacemaker|garage door|key fob|car key|keyfob"
        r"|lawn mower|mower|golf cart|boat|motorcycle|ebike|e bike|scooter|wheelchair|drill|power tool"
        r"|power tools|aa|aaa|9 volt|9v|alkaline|button|coin) @",
        r"@ (?:[a-z]+ ){0,2}(?:my|the|a|our|your) (?:smoke detector|smoke alarm|detector|remote|watch|clock|toy|toys"
        r"|flashlight|doorbell|thermostat|scale|hearing aid|garage door opener|key fob|car key|drill)",
    )),
    # Feeling fried, a fried laptop or fried hair: not frying food.
    ("fried", ("cooking.",), (
        r"(?:i am|i feel|i felt|i was|we are|totally|completely|so|really|feeling|feel|brain|my brain is"
        r"|mentally|absolutely|my hair is|hair is|nerves are)(?: totally| completely| so| really| just)? @"
        r"(?! (?:food|foods|chicken|rice|eggs|egg|fish|potatoes|foods|dishes|snacks|stuff))",
        r"@ (?:my|the|a|our|his|her) (?:laptop|computer|phone|motherboard|circuit|circuits|tv|charger|hair"
        r"|brain|nerves)",
    )),
    # Major surgery, C major, a major problem: not a college major.
    ("major", ("edu.",), (
        r"@ (?:surgery|operation|problem|problems|issue|issues|concern|concerns|change|changes|life change"
        r"|decision|decisions|event|events|holiday|holidays|city|cities|league|leagues|depression|depressive"
        r"|key|scale|chord|chords|award|awards|brand|brands|role|factor|factors|risk|risks|reason|reasons"
        r"|difference|differences|purchase|purchases|repair|repairs|accident|injury|illness|storm|storms"
        r"|earthquake|disaster|disasters|news|upgrade|sale|sales|airline|airlines|airport|airports|retailer"
        r"|retailers|milestone|milestones|landmark|landmarks|attraction|attractions|sights|cause|causes"
        r"|deal|step|steps|part|parts|source|sources)",
        r"(?:[b-g]|[a-g] flat|[a-g] sharp) @",
    )),
    # A dress code, a promo code, a zip code: not programming.
    ("code codes", ("tech.",), (
        r"(?:dress|promo|promotion|promotional|discount|coupon|zip|postal|area|country|bar|qr|tax|building"
        r"|fire|health|penal|morse|secret|access|door|gate|alarm|garage|lock|honor|moral|color|colour|cheat"
        r"|referral|gift|voucher|confirmation|booking|tracking|error|airport|iata|ethics|conduct) @",
        r"@ (?:of conduct|of ethics|of honor|red|blue|brown|word|words|name|names)",
    )),
    # A pet peeve, a pet project: not an animal.
    ("pet pets", ("pets.",), (r"@ (?:peeve|peeves|project|projects|name|names|theory|cause|hate|hates)",)),
    # A writing, parenting or learning style: not clothes.
    ("style styles", ("fashion.",), (
        r"(?:writing|parenting|learning|teaching|leadership|management|communication|coaching|cooking"
        r"|fighting|swimming|dance|dancing|music|musical|art|painting|drawing|architectural|architecture"
        r"|design|decorating|decor|interior|garden|play|playing|living|attachment|conflict|work|working"
        r"|citation|essay|apa|mla|chicago|font|speaking|presentation|singing|negotiation|thinking|study"
        r"|studying|investment|investing|driving|beer|wine|pizza|cuisine|love|sleeping|breathing) @",
        r"@ of (?:writing|parenting|learning|teaching|leadership|management|communication|play|music|art"
        r"|cooking|dance|government|architecture|decorating|beer|wine|yoga|swimming|martial arts|karate)",
        r"@ guide",
    )),
    # Summer camp, boot camp: not tent camping.
    ("camp camps", ("travel.",), (
        r"(?:summer|day|sleepaway|sleep away|overnight|boot|band|music|art|science|sports|soccer|basketball"
        r"|football|baseball|tennis|swim|horse|riding|theater|theatre|drama|space|coding|computer|math|church"
        r"|bible|weight loss|training|spring training|fitness|refugee|concentration|dance|cheer|cheerleading"
        r"|surf|scout|scouts|youth|kids|kid|language|stem|robotics|chess|golf|hockey|volleyball|lacrosse) @",
        r"@ (?:counselor|counselors|counsellor|counsellors|director|nurse|fees|registration|forms|form)",
    )),
    # What to bring to a party, an interview or a doctor's visit: not packing for a trip.
    ("bring take", ("travel.",), (
        r"@ (?:to|for|on) (?:a |an |the |my |our |her |his |their |your |this |that )?(?:[a-z]+ )?"
        r"(?:party|parties|potluck|potlucks|shower|showers|wedding|weddings|funeral|funerals|wake|dinner"
        r"|dinners|barbecue|bbq|cookout|game|games|meeting|meetings|interview|interviews|doctor|doctors"
        r"|appointment|appointments|class|classes|exam|exams|housewarming|birthday|play date|playdate|sleepover"
        r"|sleepovers|office|work|school|first day|church|recital|tailgate|graduation|reunion|book club"
        r"|hospital|visit|visits|date|dentist|vet|therapy|session|daycare|preschool|kindergarten|orientation)",
    )),
    # A ski slope: not the slope of a line.
    ("slope slopes", ("school.",), (
        r"(?:ski|skiing|snowboard|snowboarding|beginner|bunny|steep|icy|grassy|slippery|black diamond|blue"
        r"|green|red|easy|gentle) @", r"(?:hit|hitting) the @", r"@ (?:at|in) (?:the|a) (?:resort|mountain|mountains)",
    )),
    # A life coach, coach class, a coach bag: not a sports coach.
    ("coach coaches coaching", ("sports.",), (
        r"(?:life|career|business|executive|health|wellness|dating|relationship|parenting|sleep|leadership"
        r"|nutrition|voice|vocal|writing|financial|money|success|mindset|performance|birth|study|academic"
        r"|interview|speaking|public speaking) @",
        r"@ (?:class|seat|seats|ticket|tickets|bus|buses|trip|tour|tours|travel|fare|fares|bag|bags|purse|purses"
        r"|handbag|handbags|wallet|outlet|section|or business|or first class|or premium|vs business|versus business)",
        r"(?:economy|business|first class|premium economy) (?:or|vs|versus) @",
        r"(?:by|take|taking|took|ride|riding|fly|flying|flew|book|booked|in) (?:a |the )?@(?! (?:my|our|his|her|a|the|kids|team))",
    )),
    # The World Series, a series of classes: not a TV series.
    ("series", ("ent.",), (
        r"(?:world|little league world|lecture|concert|speaker|workshop|webinar|race|playoff|test) @",
        r"@ of (?:workshops|classes|lectures|events|tests|steps|questions|exercises|injections|shots"
        r"|treatments|seminars|lessons|games|races)",
    )),
    # An eye exam, a physical exam, a vet exam: not studying for a test.
    ("exam exams examination", ("edu.",), (
        r"(?:eye|physical|medical|dental|vision|annual|wellness|breast|pelvic|skin|vet|veterinary|hearing"
        r"|prostate|rectal|driving|road|health|home inspection) @", r"@ (?:room|table|gloves)",
    )),
    # A gear shift, a shift in mindset: not a work shift.
    ("shift shifts shifting shifted", ("work.",), (
        r"(?:gear|stick|manual|paradigm|mood|mindset|tectonic|red|blue|culture|cultural|power|attitude"
        r"|sleep) @",
        r"@ (?:gears|gear|key|knob|lever|stick|dress|dresses|in mood|in attitude|in perspective|in focus)",
        r"@ (?:my|the|your|our) (?:focus|mindset|attention|thinking|perspective|weight|furniture|blame)",
    )),
    # A store promotion or promo code: not a job promotion.
    ("promotion promotions promo promos", ("work.",), (
        r"(?:a|any|the) @ (?:going on|on|at|for)",
        r"@ (?:code|codes|offer|offers|deal|deals|price|prices|sale|sales|email|emails|going on)",
        r"(?:sales|store|holiday|special|limited time|seasonal|black friday|marketing|social media|product"
        r"|brand|event|cross|retail) @",
        r"@ (?:at|on|from) (?:target|walmart|amazon|costco|best buy|the store|the mall|the grocery store"
        r"|starbucks|mcdonalds|ikea|macys|sephora|ulta)",
    )),
    # The post office, a doctor's office, the box office: not the workplace.
    ("office offices", ("work.",), (
        r"(?:post|doctor|doctors|dentist|dentists|box|ticket|front|registrar|admissions|principal"
        r"|principals|tourist|tourism|tourist information|lost and found|passport|dmv|government|vet|vets"
        r"|veterinary|county|city|oval|leasing|rental|insurance|pediatrician|pediatricians|eye doctor) @",
        r"(?:run|running|ran|runs) for @",
    )),
    # Drawing blood, a bath or the line: not drawing pictures.
    ("draw draws drawing drew drawn", ("hobbies.",), (
        r"@ (?:blood|a bath|the line|a line|attention|the curtains|curtains|a crowd|crowds|conclusions"
        r"|a conclusion|names|straws|a card|cards|the winner|a winner|interest|on my experience"
        r"|on your experience|from experience|up a plan|up plans|up a contract|up a budget|money|a salary"
        r"|a pension|water|breath|a breath|closer|near|to a close|the short straw|a blank)",
        r"(?:luck of the|prize|raffle|lottery|quick) @",
    )),
    # A turn signal, mixed signals, hand signals: not phone or wifi signal.
    ("signal signals", ("tech.",), (
        r"(?:turn|traffic|hand|smoke|distress|mixed|warning|danger|social|body|nonverbal|non verbal|buying"
        r"|hunger|bat|stop) @",
        r"@ (?:light|lights|lever|stalk|fluid|to (?:my|the|your|our|him|her|them|someone|people))",
    )),
    # A baby or bridal shower, a meteor shower, rain showers: not the bathroom.
    ("shower showers", ("home.",), (
        r"(?:baby|bridal|wedding|couples|couple|gender reveal|meteor|rain|april|scattered|thunder|snow|sun"
        r"|golden|gift|sprinkle) @",
        r"@ (?:gift|gifts|games|game|invitations|invites|invitation|favors|favours|decorations|themes"
        r"|cake|cakes|registry|hostess|host|for (?:my|a|the|our|her|his) (?:sister|friend|cousin|coworker"
        r"|daughter|niece|best friend|baby|bride|friends))",
    )),
    # "relative to", relative humidity: not family.
    ("relative", ("family.",), (
        r"@ (?:to|humidity|pronoun|pronouns|clause|clauses|velocity|motion|density|terms|size|position"
        r"|frequency|strength|risk|value|importance|merits|ease|safety|poverty|cost|costs|advantage"
        r"|advantages)",
    )),

    # Reflecting on something: not light.
    ("reflect reflects reflecting reflected reflection reflections", ("school.", "sci."), (
        r"@ (?:on|upon)", r"self @",
        r"(?:time|moment|moments|chance) (?:to|for|of) @",
        r"(?:personal|quiet|deep|honest|careful|daily|spiritual) @",
    )),

    # Browser cookies: not baking.
    ("cookie cookies", ("cooking.", "food.", "ideas."), (
        r"(?:accept|accepting|allow|allowing|block|blocking|clear|clearing|delete|deleting|disable|disabling"
        r"|enable|enabling|third party|browser|tracking|website|web|http|session|internet) @",
        r"@ (?:settings|policy|policies|banner|banners|consent|tracking)",
        r"@ on (?:my|a|the|your) (?:browser|computer|phone|website|site|laptop)",
    )),

    # Idioms and food: "I'm dog tired", "sick as a dog", "grilling hot dogs". Not a pet. Not
    # "my dogs tired" (the pets are tired) or "top dog food brands".
    ("dog dogs", ("pets.",), (
        r"(?<!my )(?<!our )(?<!the )(?<!your )(?<!his )(?<!her )(?<!a )@(?<!dogs) tired", r"sick as a @",
        r"(?:hot|corn|chili|chilli) @", r"@ eat dog", r"@ days of summer", r"raining cats and @", r"@ eared",
    )),
    # A CAT scan, a Cat 6 cable, cat-eye glasses, the cat-cow pose, a catnap, idioms: not a pet.
    ("cat cats", ("pets.",), (
        r"@ (?:5e?|6a?|7|8|five|six|seven|eight)(?! (?:years?|months?|weeks?|days?|lbs?|pounds?|kg|kilos?|kittens?))",
        r"@ scans?", r"@ eye (?:liner|eyeliner|makeup|glasses|sunglasses|frames?|looks?|flicks?|wings?|styles?|nails?)",
        r"@ cow", r"@ naps?", r"@ napping", r"@ burglars?", r"@ and mouse", r"curiosity killed the @",
        r"let the @ out", r"@ got your tongue", r"raining @ and",
    )),
    # Rabbit on the plate or down a rabbit hole: not a pet.
    ("rabbit rabbits", ("pets.",), (
        r"(?:cook|cooking|cooked|roast|roasting|roasted|braise|braised|braising|stew|stewed|fry|fried|grill|grilled"
        r"|marinate|marinated|hunt|hunting|skin|skinning|butcher|butchering) (?:a |the |some |wild |whole )?@",
        r"@ (?:stew|meat|recipes?|dish|dishes|ragu|pie|loin|legs?|sauce|curry|terrine|pate|ragout|confit)",
        r"@ holes?",
    )),

    # Rainwater, a pension, data, garbage day, a parcel or the kids: not a hobby collection.
    ("collect collects collecting collected collection collections", ("hobbies.",), (
        r"@ (?:the |my |some |our |your )?(?:rain|rainwater|rain water|water|dew|data|information|info|feedback"
        r"|evidence|taxes|tax|rent|payment|payments|debt|debts|unemployment|benefits|social security|pension"
        r"|pensions|my thoughts|myself|signatures|donations|dust|eggs|honey|sap|seeds|samples|leaves|firewood"
        r"|trash|garbage|rubbish|recycling|insurance|compensation|damages|refund|winnings|prize|award)",
        r"(?:garbage|trash|rubbish|waste|refuse|bin|recycling|data|tax|debt|fare|toll|rent|bill|blood|sample) @",
        r"@ (?:the |my |a |our )?(?:kids|children|son|daughter|parcel|package|order|prescription|car|luggage"
        r"|bags?|keys|mail)",
        r"@ call",
    )),

    # A snack, records and evidence: "trail mix", "a paper trail". Not a hiking trail.
    ("trail trails", ("hobbies.", "travel.", "fitness."), (
        r"@ mix", r"(?:paper|audit|email|digital|money|breadcrumb|cookie|evidence|campaign) @",
        r"@ of (?:evidence|crumbs|smoke|blood|tears|destruction|clues)",
    )),

    # The films: "Jurassic Park", "Jurassic World". Not the geologic period.
    ("jurassic", ("school.", "sci."), (r"@ (?:park|world)",)),

    # Camera film and the plastic kind: "get my film developed", "cling film", "window film". Not the movies.
    ("film films", ("ent.", "media."), (
        r"@ (?:developed|developing|development|processed|processing|camera|cameras|photography|photographer|photos"
        r"|roll|rolls|stock|negatives?|scanner|scanning|lab|labs|speed|iso)",
        r"(?:develop|developing|developed|process|processing|plastic|cling|window|protective|protector|screen|tint"
        r"|tinted|35mm|35 mm|120|medium format|instant|polaroid|disposable|expired|shoot on|shooting on|shot on) @",
        r"(?:roll|rolls|reel of camera|canister) of @",
        r"@ (?:on|off) (?:my|the|your|our) (?:windows?|phone|screen|car|glass|tv)",
    )),

    # Prices going up: "a rent hike", "hike prices". Not hiking.
    ("hike hikes hiked hiking", ("hobbies.", "fitness.", "travel."), (
        r"(?:price|prices|rent|rate|rates|tax|taxes|fee|fees|fare|fares|wage|wages|pay|salary|toll|tariff"
        r"|tuition|premium|insurance|interest rate) @",
        r"@ (?:the |their |its |our |my |up )?(?:price|prices|rent|rates?|taxes|tax|fees?|fares?|wages?"
        r"|tariffs?|tuition|premiums?|costs?|interest)",
    )),
    # "Does it matter", "grades matter", "no matter what": the verb, not physical matter.
    ("matter matters mattered", ("school.",), (
        r"(?:does|do|did|will|would|should|could|might|really|still|even|it|that|this|they|not|no|grades|scores"
        r"|gpa|size|age|subject|which) @",
        r"@ (?:more|most|less|much|to me|to you|to them|for|if|which|what|how|whether|anymore|at all|either)",
        r"a @ of",
    )),
    # A dream school or dream job is a goal, not sleep: "I got waitlisted at my dream school".
    ("dream dreams", ("sleep.",), (
        r"@ (?:school|schools|college|colleges|university|universities|job|jobs|career|careers|home|house"
        r"|car|wedding|vacation|trip|destination|team|role|program|programs|internship|company|life)",
    )),
    # A substitute teacher is a job, not a food or recipe swap.
    ("substitute substitutes", ("food.", "cooking."), (
        r"@ (?:teacher|teachers|teaching|teach|para|paraprofessional|nurse|nurses|position|job|jobs|plan|plans)",
    )),
    # Motor racing and baby milk, not maths: "I'm getting into Formula 1", "switching my baby to a new formula".
    ("formula formulas", ("edu.math",), (
        r"@ (?:1|one|e|2|3)",
        r"(?:baby|babies|infant|infants|newborn|newborns|toddler|toddlers)(?: \w+){0,4} @",
        r"(?:powdered|liquid|soy|organic|hypoallergenic|bottle of|scoops? of|ounces of|oz of|ml of) @",
        r"@ (?:fed|feeding|milk|bottle|bottles|brand|brands|for (?:my |a |the |our )?(?:baby|newborn|infant|toddler))",
    )),
    # Body language, a love language, swearing or code is not a language someone is learning to speak.
    ("language languages", ("education.languages.", "school.language.how_long", "edu.languages"), (
        r"(?:body|love|sign|programming|coding|computer|bad|foul|strong|offensive|crude|vulgar|legal|query"
        r"|markup|scripting) @",
    )),
    # No resistance, not a sibling fight: "get them to try new dinners without a fight".
    ("fight fights fighting argument arguing", ("family.siblings.",), (
        r"without (?:a |an |any |the )?@",
    )),
    # Making money or food go further, not a muscle stretch: "stretch my grocery budget", "stretch a meal".
    ("stretch stretches stretching stretched", ("fitness.", "health."), (
        r"@ (?:(?:the|my|our|your|that|this|a|every|each|their|his|her|grocery|food|weekly|monthly|tight|small"
        r"|limited|little|household|family) ){0,3}(?:money|budget|budgets|dollars?|paychecks?|pay|cash|savings|income"
        r"|funds|groceries|grocery bill|leftovers|meals?|food|pennies)",
    )),
]

PREFIX_EXCEPTIONS = {
    "author": "authority authorities authorize authorized authorizing authorization authorise authorised"
              " authorisation authoritarian authoritative",
    "bread": "breadth breadwinner breadwinners",
    "cardio": "cardiologist cardiologists cardiology cardiogram cardiograms",
    "chop": "chopstick chopsticks",
    "custom": "customer customers customize customized customizing customization customise customised"
              " customising customisation customizable",
    "drum": "drumstick drumsticks",
    "feed": "feedback",
    "flood": "floodlight floodlights",
    "frost": "frostbite frostbitten",
    "inventor": "inventory inventories inventoried",
    "novel": "novelty novelties",
    "pest": "pesto pester pesters pestered pestering pestle",
    "plank": "plankton",
    "pose": "posed",
    "puzzle": "puzzled",
    "relative": "relatively",
    "respect": "respective respectively",
    "resume": "resumed",
    "scam": "scampi scamper scampered",
    "sketch": "sketchy",
    "skip": "skipper skippers",
    "snor": "snorkel snorkels snorkeling snorkelling snorkeled snorkelled snorkeler snorkelers",
    "spoil": "spoiler spoilers",
    "stain": "stainless",
    "taxi": "taxing taxidermy taxidermist taxidermists",
    "tent": "tenth tenths tentative tentatively tentacle tentacles",
    "thrill": "thriller thrillers",
    "tire": "tired tiredness tiresome tireless tirelessly",
    "trail": "trailer trailers trailblazer trailblazers trailblazing",
    "tram": "trampoline trampolines trample trampled trampling tramp tramps",
    "walk": "walkway walkways walkout walkouts walkie",
}


def prefix_exceptions(stem):
    """Words a trigger "stem*" must not match, as a list (empty for most stems)."""
    words = PREFIX_EXCEPTIONS.get(stem)
    return words.split() if words else []


def _compile():
    rows = []
    for forms, areas, contexts in SENSES:
        words = forms.split()
        alt = "|".join(re.escape(w) for w in sorted(words, key=len, reverse=True))
        body = "|".join(c.replace("@", "(?:" + alt + ")") for c in contexts)
        rows.append((tuple(words), tuple(areas),
                     re.compile(r"(?<= )(?:" + body + r")(?= |\?)"),
                     re.compile(r"(?<= )(?:" + alt + r")(?= |\?)")))
    return rows


_ROWS = _compile()

# A word talked about as a word is not what the message is about: "the past tense of swim",
# "how do you spell restaurant", "the opposite of hot". The next word is blanked for every topic.
_MENTION = re.compile(
    r"(?<= )(?:(?:(?:past|present|future) tense|past participle|plural|singular|opposite|antonym|synonym"
    r"|spelling|pronunciation)(?: form)? (?:of|for) (?:the (?:word|verb|noun|adjective) |the |a |an )?"
    r"|how (?:do|would|should|can) (?:you|i|we|one) (?:spell|pronounce) (?:the word )?"
    r"|how to (?:spell|pronounce) (?:the word )?|(?:rhymes?|rhyming) with (?:the word )?"
    r"|(?:another|a different|a better|a fancier|a nicer|a simpler) word for )(?=[a-z])")
_MENTION_CUES = ("tense", "participle", "plural", "singular", "opposite", "antonym", "synonym",
                 "spell", "pronounc", "rhym", "word for")


def find(text):
    """[(areas, position), ...]: where a word in `text` is used in another sense."""
    found = []
    padded = None
    for words, areas, context, word in _ROWS:
        if not any(w in text for w in words):
            continue
        if padded is None:
            padded = " " + text + " "
        for m in context.finditer(padded):
            for w in word.finditer(padded, m.start(), m.end() + 1):
                found.append((areas, w.start() - 1))
    if any(c in text for c in _MENTION_CUES):
        for m in _MENTION.finditer(" " + text + " "):
            found.append(((), m.end() - 1))
    return found


class View(object):
    """A message as one topic sees it: words used in another sense are blanked ("~deal") for
    the topics in that sense's areas. text_for(topic_id) is the text to match triggers on."""

    __slots__ = ("text", "found", "_cache")

    def __init__(self, text):
        self.text = text
        self.found = find(text)
        self._cache = {}

    def pair_for(self, topic_id):
        """(text, " " + text + " ") as `topic_id` sees it, or None when nothing is blanked for it."""
        seen = self.text_for(topic_id)
        return None if seen is self.text else (seen, " " + seen + " ")

    def text_for(self, topic_id):
        if not self.found:
            return self.text
        spots = tuple(sorted(set(pos for areas, pos in self.found if not areas or topic_id.startswith(areas))))
        if not spots:
            return self.text
        out = self._cache.get(spots)
        if out is None:
            out = self.text
            for pos in reversed(spots):
                out = out[:pos] + "~" + out[pos:]
            self._cache[spots] = out
        return out


def mask(text, topic_id):
    """`text` as the topic `topic_id` sees it."""
    return View(text).text_for(topic_id)
