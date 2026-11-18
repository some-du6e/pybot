"""Local place asks: restaurants and bars near me, parks and trails, gyms and classes,
groups and clubs, volunteering, doctors and vets, shops, local services and school teams."""

# An ask about opening hours goes to shop.hours, not to finding the place.
_HOURS = [r"open", r"opening", r"hours", r"closed", r"closing"]

_BAR = [
    "I can't see where you are, but searching 'sports bar' in Google Maps or Yelp shows the ones near you with "
    "ratings and photos. For a big game, call ahead to check they'll have it on with sound, and book a table, "
    "since they fill up early.",
]

NEEDS = [
    {"id": "places.food",
     "any": [r"restaurants?", r"places to eat", r"(?:pizza|burger|sushi|taco|ramen|brunch|breakfast|lunch|dinner) (?:places?|spots?|joints?)",
             r"pizzerias?", r"diners?", r"cafes?", r"coffee shops?", r"bakery", r"bakeries", r"food trucks?",
             r"takeout", r"take away", r"takeaway", r"somewhere to eat", r"where to eat", r"good food",
             r"(?:get|grab|have|eat|find) (?:some |a good |good )?(?:brunch|breakfast|lunch|dinner|food|a bite|something to eat)",
             r"brunch", r"bistros?", r"steakhouses?", r"buffets?", r"food courts?", r"delis?", r"delicatessens?", r"gastropubs?",
             r"tapas(?: bars?| places?)?", r"noodle (?:shops?|bars?|places?)", r"sushi bars?", r"food halls?", r"tea ?houses?", r"tea rooms?",
             r"juice bars?", r"smoothie (?:shops?|bars?|places?)", r"ice cream (?:shops?|parlou?rs?|places?)", r"gelato(?: shops?)?",
             r"dessert (?:places?|shops?|spots?|bars?)", r"(?:donut|doughnut|bagel|crepe|dumpling|taco|noodle|ramen|pho|curry|kebab|falafel"
             r"|bbq|barbecue|seafood|wing|chicken|fish and chip|soul food) (?:shops?|places?|spots?|joints?|houses?|stands?|trucks?)",
             r"creperies?", r"patisseries?", r"taquerias?", r"trattorias?", r"brasseries?", r"eateries", r"eatery",
             r"(?:casual|fine|family|outdoor|al fresco) dining(?: spots?| places?| restaurants?| options?)?", r"fast food(?: places?)?",
             r"drive ?thrus?", r"places? (?:for|to get) (?:dinner|lunch|breakfast|brunch|dessert|coffee|a drink|date night)",
             r"(?:vegan|vegetarian|gluten free|halal|kosher|thai|indian|chinese|mexican|italian|japanese|korean|vietnamese|greek|french"
             r"|mediterranean|middle eastern|lebanese|turkish|spanish|ethiopian|caribbean|cuban|peruvian|brazilian|german|cajun) "
             r"(?:food|places?|spots?|options?|cuisine|joints?)"],
     "not": _HOURS,
     "answers": [
         "I can't see where you are, but Google Maps or Yelp will show places near you sorted by rating, with menus, "
         "photos and recent reviews. Recent reviews with photos of the food tell you more than the star rating alone, "
         "and booking ahead helps on weekend evenings.",
     ]},
    # Other bars, pubs and nightlife are in leisure.py (places.nightlife); a bar for the game is this one.
    {"id": "places.bar",
     "any": [r"sports bars?", r"places? to watch the (?:game|match|fight)"],
     "not": _HOURS,
     "answers": _BAR},
    {"id": "places.bar_game",
     "any": [r"bars?", r"pubs?", r"breweries", r"brewery"],
     "also": [[r"games?", r"match(?:es)?", r"fights?", r"super bowl", r"world cup", r"playoffs?", r"finals?", r"sports?",
               r"watch the", r"football", r"soccer", r"basketball", r"hockey", r"baseball", r"rugby", r"ufc", r"boxing"]],
     "not": _HOURS + [r"sports bars?", r"trivia", r"quiz", r"karaoke", r"live music", r"jazz", r"board games?"],
     "answers": _BAR},
    {"id": "places.outdoors",
     "any": [r"parks?", r"hik\w*", r"trails?", r"walking routes?", r"nature reserves?", r"campgrounds?", r"camping spots?",
             r"beaches", r"beach", r"lakes?", r"playgrounds?", r"picnic (?:spots?|areas?|places?|sites?|tables?|grounds?)",
             r"scenic (?:spots?|places?|views?|drives?|overlooks?|routes?|walks?)", r"waterfalls?", r"botanical gardens?",
             r"viewpoints?", r"lookouts?", r"nature (?:walks?|trails?|cent(?:er|re)s?|spots?|areas?)", r"bird ?watching(?: spots?)?",
             r"(?:places?|spots?|somewhere) to (?:go for a walk|walk|hike|bike|run|picnic|relax|see nature|watch the sunset)"],
     "not": _HOURS + [r"amusement", r"theme parks?", r"water parks?", r"parking", r"park (?:my|the) car", r"car park",
                      r"park (?:and|n) rides?", r"park ride", r"rain(?:ing|y)?", r"weather", r"forecast\w*",
                      r"will it (?:rain|snow|be)", r"no (?:parks?|trails?|green ?spaces?|nature)(?: nearby| near)?",
                      r"(?:lunch|coffee|work|short|quick) breaks?", r"(?:during|on) (?:my|a|the|our) breaks?"],
     "answers": [
         "AllTrails and your local or state park websites list parks and trails near you, with distance, difficulty "
         "and recent reviews from hikers. For a first outing, pick a well-rated loop under about 5 miles, and check "
         "recent reviews for mud or closures.",
     ]},
    {"id": "places.fitness",
     "any": [r"gyms?", r"fitness (?:classes|class|centers?|studios?)", r"yoga (?:classes|class|studios?)", r"classes",
             r"pilates", r"spin classes", r"martial arts", r"dance classes"],
     "not": _HOURS + [r"cooking", r"art classes", r"painting", r"language", r"online classes", r"college", r"school",
                      r"pottery", r"dance", r"ballet", r"music", r"piano", r"guitar", r"singing", r"swim lessons"],
     "answers": [
         "Most gyms and studios run yoga, Pilates, spin, HIIT, strength and dance classes like Zumba, and Google Maps or "
         "ClassPass shows the ones near you with timetables and reviews. Community centers and the Y are often the "
         "cheapest, and most places give you a free or cheap first class.",
     ]},
    {"id": "places.classes",
     "any": [r"(?:pottery|art|painting|drawing|dance|ballet|music|piano|guitar|violin|singing|voice|cooking|baking|language"
             r"|spanish|french|swim|swimming|sewing|knitting|photography|acting|drama|coding|ceramics) (?:class(?:es)?|lessons?"
             r"|teachers?|tutors?|instructors?|studios?|schools?|courses?|workshops?)", r"tutors?", r"music teachers?", r"studios?",
             r"workshops?"],
     "not": _HOURS + [r"online"],
     "answers": [
         "Google Maps and Yelp show studios and teachers near you with reviews, and community centers, libraries and "
         "local colleges often run cheaper classes. Ask about a trial lesson before you sign up for a whole term.",
     ]},
    {"id": "places.vaccine",
     "any": [r"flu shots?", r"flu jabs?", r"vaccines?", r"vaccinations?", r"covid (?:shots?|tests?|boosters?)", r"boosters?"],
     "answers": [
         "Most pharmacies, your doctor's office and many clinics give flu shots, often without an appointment, and "
         "vaccines.gov lists places near you in the US. Bring your insurance card, since most plans cover the flu shot "
         "for free.",
     ]},
    {"id": "places.er_wait",
     "any": [r"wait", r"waits", r"wait times?", r"how busy", r"how long"],
     "also": [[r"emergency rooms?", r"er", r"urgent care", r"emergency department", r"hospitals?"]],
     "answers": [
         "Many hospitals post live emergency room wait times on their website, and urgent care clinics often let you "
         "check in online and wait at home. For anything serious, go to the ER or call 911 rather than waiting.",
     ]},
    {"id": "places.groups",
     "any": [r"groups?", r"clubs?", r"meetups?", r"(?:running|walking|hiking|book|chess|knitting|cycling) (?:groups?|clubs?)",
             r"people to (?:play|run|walk|hike) with", r"leagues?", r"meet (?:new )?(?:people|friends|locals|others)",
             r"make (?:new )?friends"],
     "not": _HOURS + [r"support groups?", r"group chats?", r"blood groups?", r"age groups?", r"food groups?"],
     "answers": [
         "Meetup, local Facebook groups, your library and the community center are the best places to find groups "
         "near you, and most are free and welcome newcomers. If nothing fits, a post on Nextdoor often turns up "
         "neighbors who'd like to start one.",
     ]},
    {"id": "places.volunteer",
     "any": [r"volunteer\w*", r"charit(?:y|ies) (?:near|in)", r"food banks?"],
     "answers": [
         "VolunteerMatch, Idealist and your city's volunteer center list opportunities near you, from food banks to "
         "animal shelters. Many places offer one-off shifts, so you can try a few before you commit to a regular slot.",
     ]},
    {"id": "places.doctor",
     "any": [r"doctors?", r"dentists?", r"gps?", r"physicians?", r"pediatricians?", r"therapists?", r"clinics?",
             r"dermatologists?", r"optometrists?", r"eye doctors?", r"chiropractors?"],
     "not": _HOURS + [r"vets?", r"veterinar\w*"],
     "answers": [
         "Your insurer's online directory lists in-network providers near you, so you avoid surprise bills, and Zocdoc "
         "or Google reviews help you choose. Ask whether they're taking new patients when you call, since many good "
         "practices have a waitlist.",
     ]},
    {"id": "places.vet",
     "any": [r"vets?", r"veterinar\w*", r"animal hospitals?"],
     "answers": [
         "Ask neighbors or a local pet group for recommendations, then check Google reviews and whether the clinic "
         "offers after-hours or emergency care. A quick visit before you need them lets you see how the staff "
         "handle animals.",
     ]},
    {"id": "places.general",
     "any": [r"(?:grocery|hardware|pet|book|thrift|furniture|clothing|shoe|toy|craft|bike|music|electronics|liquor) (?:stores?|shops?)",
             r"bookstores?", r"bookshops?", r"florists?", r"flower shops?", r"garden cent(?:er|re)s?", r"plant nurser(?:y|ies)",
             r"supermarkets?", r"pharmac(?:y|ies)", r"drugstores?", r"malls?", r"shopping (?:centers?|districts?|malls?)",
             r"where (?:can|could) i (?:buy|find|get)", r"stores?", r"shops?"],
     # "Where can I find local events?" wants events.general, not the nearest shops.
     "not": [r"online", r"app stores?", r"open", r"hours", r"close", r"closing", r"events?", r"festivals?",
             r"things to do", r"activities"],
     "answers": [
         "Google Maps or Apple Maps shows the nearest ones with today's hours, ratings and directions, and many store "
         "apps tell you whether an item is in stock at your local branch before you make the trip.",
     ]},
    {"id": "places.busy_park",
     "any": [r"how busy", r"wait", r"waits", r"lines?", r"queues?", r"crowded", r"crowds"],
     "also": [[r"rides?", r"disney\w*", r"universal", r"theme parks?", r"amusement parks?", r"roller coasters?",
               r"space mountain", r"six flags"]],
     "answers": [
         "The park's official app shows live wait times for every ride, updated through the day. Lines are usually "
         "shortest right at opening, during parades and in the last hour before closing.",
     ]},
    {"id": "places.busy",
     # The whole busy clause, so it outweighs the place named inside it ("how busy is the post office");
     # alternatives match first come, first served, so the long ones go first.
     "any": [r"how (?:busy|crowded|packed) (?:is|are|will|does|do|gets?)(?: \w+){0,5}",
             r"(?:is|are) (?:the |it )?(?:\w+ ){0,3}(?:busy|crowded|packed) (?:right now|now|today|tonight|at the moment|this \w+)",
             r"how busy", r"how long is the (?:wait|line|queue)", r"wait times?", r"how long (?:are|is) the (?:lines?|waits?|queues?)",
             r"crowded", r"busy right now"],
     "not": [r"passport", r"visa", r"processing", r"shipping", r"delivery"],
     "answers": [
         "Wait times change through the day, so check the place's website or app, and Google Maps shows 'popular "
         "times' with a live busyness estimate for most places. Early mornings and midweek are usually the quietest.",
     ]},
    {"id": "places.recycling",
     "any": [r"recycl\w*", r"trash (?:pickup|collection|day)", r"garbage (?:pickup|collection|day)", r"bin (?:day|collection)",
             r"compost\w*", r"hazardous waste", r"dispose of", r"get rid of old"],
     "answers": [
         "Your city or county's recycling page lists what goes in which bin and the pickup days, and many have a 'what "
         "goes where' search. Rinse containers and keep plastic bags out of curbside bins, since they jam the sorting "
         "machines.",
     ]},
    {"id": "places.trades",
     "any": [r"plumbers?", r"electricians?", r"handym(?:a|e)n", r"contractors?", r"roofers?", r"mechanics?",
             r"cleaners", r"cleaning services?", r"movers", r"moving compan(?:y|ies)", r"locksmiths?", r"landscapers?",
             r"professional organi[sz]ers?", r"organi[sz]ing services?", r"house ?cleaners?", r"maids?", r"maid services?",
             r"pest control", r"exterminators?", r"painters?", r"carpet cleaners?", r"window cleaners?", r"gutter (?:cleaners?|cleaning)",
             r"pool (?:cleaners?|cleaning|service)", r"lawn (?:care|services?|mowing|mowers?)", r"landscaping(?: services?| compan(?:y|ies))?",
             r"gardeners?", r"tree (?:services?|trimm\w*|removal|surgeons?)", r"hvac(?: techs?| technicians?| compan(?:y|ies)| services?| repair)?",
             r"appliance repair\w*", r"junk removal", r"home inspectors?", r"interior designers?", r"snow (?:removal|plowing)",
             r"chimney sweeps?", r"roofing compan(?:y|ies)", r"handyman services?"],
     "answers": [
         "Ask neighbors or Nextdoor for recommendations, then get two or three quotes, check reviews on Google or Angi, "
         "and make sure whoever you pick is licensed and insured.",
     ]},
    {"id": "places.school_teams",
     "any": [r"high school (?:teams?|sports|football|basketball|games?)", r"school teams?", r"school sports",
             r"youth (?:\w+ )?(?:teams?|leagues?|sports)", r"little league"],
     "answers": [
         "Your school district's website lists each school and its teams, and MaxPreps has schedules, scores and "
         "rosters for US high school sports. Local news sites often cover the biggest games each week.",
     ]},
]
