"""City transit: public transport in general, buses, school buses, subways and metros, trams."""

_TRANSIT_ETIQUETTE = (
    "Let passengers off before you board, then move inside instead of blocking the doors. Take your backpack "
    "off in crowds, keep bags off the seats, offer priority seats to older, pregnant or disabled riders, and keep "
    "calls short and music in headphones. Strong-smelling food is frowned on almost everywhere.")

_RIDE_TIME = (
    "Use the ride for things that don't need a desk: plan your day, clear email or read, listen to podcasts or "
    "audiobooks, or learn a language with an app. Download everything before you board in case the signal drops, and "
    "noise-canceling headphones make it far easier to focus.")

MODES = [
    {"id": "transit",
     "incentives": "Yes, there usually are: in the US, employers can offer pre-tax commuter benefits for transit passes and "
                   "vanpools, most agencies give seniors, students and riders with disabilities discounted fares, and many "
                   "cities now have low-income fare programs. Ask your employer's HR team and check your transit agency's "
                   "reduced-fare page.",
     "accessibility": "Most public transit is far more accessible than it used to be: buses kneel and have ramps, newer "
                      "stations have elevators, and transit apps show step-free routes and elevator outages. If regular "
                      "service doesn't work for you, ask your transit agency about paratransit, a door-to-door service for "
                      "riders with disabilities, and about reduced fares.",
     "tickets": "Most cities let you pay by tapping a contactless bank card or phone at the gate or on the bus, or with a "
                "rechargeable transit card or an app ticket; cash on buses often needs exact change. If you'll ride a "
                "lot, a day or week pass, or a system with fare capping, keeps the cost down.",
     "productive": _RIDE_TIME,
     "keywords": ["public", "transit", "transport", "transportation"],
     "names": [r"public (transport|transportation|transit)", r"mass transit", r"(the|local|city) transit( system)?",
               r"transit (system|systems|pass|passes|card|cards|app|apps|agency|network|options)"],
     "not": [r"in transit", r"transit visas?", r"transit (time|times)"],
     "safety": "Public transport is one of the safest ways to get around, far safer per mile than driving. Keep your bag "
               "zipped and in front of you in crowds, hold your phone firmly near the doors where snatch thefts happen, "
               "and late at night wait in well-lit areas and sit near the driver or in a busy car.",
     "first_time": "Plan the trip in Google Maps, Citymapper or the local transit app, which show routes, transfers and "
                   "live times. Check how to pay before you go: many cities let you tap a contactless card or phone, "
                   "others need a transit card or a ticket from a machine. Note the last stop of your line so you board "
                   "in the right direction.",
     "tips": "Use a transit app for live times, get a pass or rely on fare capping if you ride often, and travel just "
             "outside rush hour for a seat. Have your fare ready before you board, keep your bag in front of you, and "
             "save an offline map in case you lose signal underground.",
     "worth": "For most commutes into a city, yes: a monthly pass usually costs far less than gas, parking and wear on a "
              "car, and you can read or rest instead of sitting in traffic. It works best when a stop is within about a "
              "10-minute walk and the trip needs one transfer or none, so try it for a week before you decide.",
     "benefits": "Public transit is usually much cheaper than driving once you count gas, parking and wear, it lets you "
                 "read, work or rest on the way, and it skips traffic stress and the hunt for parking. Per passenger it "
                 "also produces far less CO2, and the walks to and from stops add easy daily exercise.",
     "downsides": "The main downsides are flexibility and time: you work around the timetable, walks and transfers add "
                  "minutes, and service thins out late at night and on weekends. Rush-hour crowding and the odd delay are "
                  "the other common gripes, so it works best on routes with frequent service.",
     "etiquette": _TRANSIT_ETIQUETTE,
     "cost": "A single ride on city transit usually costs the equivalent of about $1.50 to $3.50, and day, weekly or "
             "monthly passes or automatic fare caps make regular riding much cheaper. Kids, students and seniors often "
             "pay reduced fares, and many employers offer pre-tax transit benefits.",
     "eco": "Public transport is one of the greenest ways to travel: a busy bus or train emits a fraction of the CO2 per "
            "passenger of a car with one person in it, and one full bus takes dozens of cars off the road. Electric "
            "metros, trams and buses running on clean power cut emissions even further.",
     "kids": "Young kids usually ride free or cheaply: many systems let young children ride free with a paying adult "
             "(London's under-11s, for example), and older kids and students pay reduced fares. With a stroller, use "
             "elevators, avoid rush hour, and fold it if the bus or train gets crowded.",
     "pets": "It depends on the city: service animals can ride everywhere, many systems allow small pets in a closed "
             "carrier, and some, like London's buses and Tube, let dogs on a leash ride too. Avoid rush hour and keep "
             "your pet close and calm.",
     "luggage": "You can usually bring suitcases on buses and trains, but avoid rush hour, use elevators where stations "
                "have them, and keep bags out of the aisle and off seats. Many systems allow bikes outside peak hours "
                "and folding bikes at any time."},

    {"id": "bus",
     "food": "On most city buses a drink with a lid or a small snack is fine, but many agencies ban full meals and open "
             "drinks, and smelly food is frowned on everywhere. On long-distance buses, bring your own snacks and water, "
             "since stops can be far apart.",
     "missed": "If you miss your stop, press the button for the next one and walk back or catch a bus going the other way; "
               "transfers are often free within an hour or two. If you miss the bus itself, check your transit app for the "
               "next one, since most city routes run every 10 to 30 minutes.",
     "incentives": "Most transit agencies offer reduced bus fares: seniors and riders with disabilities often pay about "
                   "half, students and young people get discounted passes, and many cities have low-income fare programs. "
                   "In the US, employers can also offer pre-tax commuter benefits that cover bus passes.",
     "accessibility": "Most city buses are wheelchair accessible: they kneel or lower a ramp at the front door and have a "
                      "priority area with securements near the front. Signal the driver so they deploy the ramp, and if "
                      "regular buses don't work for you, ask your transit agency about paratransit, a door-to-door service "
                      "for riders with disabilities.",
     "tickets": "On most city buses you pay as you board at the front: tap a contactless card, phone or transit card on "
                "the reader, show your pass, or pay cash, often exact change only. Many cities also sell tickets in an "
                "app, and transfers to another bus or train are often free within an hour or two.",
     "benefits": "Taking the bus is cheap (usually a couple of dollars a ride, less with a pass), saves you parking and "
                 "car costs, and lets you read or relax instead of driving. A full bus takes dozens of cars off the road, "
                 "and bus lanes in many cities let it skip the worst traffic.",
     "productive": _RIDE_TIME,
     "keywords": ["bus", "buses", "busses"],
     "names": [r"bus(es|ses)?"],
     "not": [r"(become|becoming|be) an? (school )?bus driver", r"bus driver (job|jobs|salary|career|position|positions|license|licence)",
             r"bus ?boys?", r"(usb|data|serial|pci|system) bus", r"magic school bus", r"school bus(es)?",
             r"(party|tour|sleeper|double decker) bus(es)?"],
     "carried": False,
     "safety": "Buses are one of the safest ways to travel, with a far lower injury rate per mile than cars. Hold a rail "
               "while standing and stay seated until the bus stops, keep your bag on your lap rather than the seat, and "
               "at night wait at a well-lit stop and sit near the driver.",
     "first_time": "Look up your route and stop in Google Maps or the local transit app, which shows live arrival times. "
                   "Have your fare ready (exact change, a pass, or a contactless card where accepted), board at the front, "
                   "and press the stop button or pull the cord about a block before your stop.",
     "tips": "Track the bus live in a transit app so you're not left waiting at the stop, have your fare or pass ready "
             "before you board, and sit near the front if you're unsure where to get off. A monthly pass pays off if you "
             "ride most days, and leaving a little before rush hour gets you a seat.",
     "etiquette": "Let people off first, then move toward the back so others can board. Keep your bag on your lap or the "
                  "floor rather than a seat, give priority seats to older, pregnant or disabled riders, keep music in "
                  "headphones and calls short, and a quick thank-you to the driver is always nice.",
     "cost": "City bus fares in the US usually run about $1.50 to $3 a ride, transfers are often free within an hour or "
             "two, and monthly passes typically cost $50 to $100. Seniors, students and kids usually ride at a discount, "
             "and intercity buses booked early can cost just a few dollars.",
     "downsides": "Buses can be slow in traffic, especially where there are no bus lanes, and some routes come only every "
                  "20 to 30 minutes or stop early at night and on weekends. They also get crowded at rush hour, and you "
                  "may need a transfer or a walk to reach your exact destination.",
     "kids": "Most city buses let young children ride free with a paying adult (often under 5 or 6), and older kids and "
             "students pay reduced fares. You can usually keep a stroller open in the wheelchair area if it's free, but "
             "fold it when the bus is crowded. Many parents let kids ride alone around 10 to 12, once they know the route.",
     "pets": "Service animals can always ride. Many city buses allow small pets in a closed carrier on your lap, and some, "
             "like London's, let well-behaved dogs on a leash ride at the driver's discretion. Check your transit "
             "agency's rules and avoid rush hour.",
     "luggage": "A suitcase or a couple of bags are usually fine on a city bus as long as they stay out of the aisle, so "
                "ride outside rush hour if you can. Many US buses have a front bike rack for two or three bikes: load it "
                "from the curb side and tell the driver before you get off. Folding bikes can usually come on board.",
     "eco": "A full bus is one of the greenest ways to get around: it can replace dozens of cars, so the CO2 per passenger "
            "is a fraction of driving alone. More and more cities are switching to electric and hybrid buses, which cut "
            "emissions and noise even further.",
     "motion_sickness": "Sit near the front facing forward, where the ride is smoothest, and look out at the road ahead "
                        "rather than at your phone or a book. Open a window or aim the air vent at your face, skip a heavy "
                        "meal before the ride, and take a motion sickness tablet like Dramamine about an hour before a "
                        "long trip."},

    {"id": "school_bus",
     "keywords": ["school"],
     "names": [r"school bus(es)?"],
     "not": [r"magic school bus", r"(become|becoming|be) an? school bus driver", r"school bus driver (job|jobs|salary)"],
     "safety": "School buses are the safest way for kids to get to school: in the US, students are about 70 times more "
               "likely to arrive safely by school bus than by car, thanks to the bus's size, high-backed seats and "
               "trained drivers. Teach your child to wait well back from the curb and to cross in front of the bus where "
               "the driver can see them.",
     "first_time": "Walk to the stop together a few times before the first day, arrive about five minutes early, and "
                   "teach your child the bus number and the driver's name. Remind them to stay seated, listen to the "
                   "driver, and wait for the driver's signal before crossing in front of the bus.",
     "etiquette": "Kids should stay seated facing forward, keep their voices down so the driver can concentrate, keep "
                  "hands, feet and bags out of the aisle, and never throw things or lean out of windows. Treat the "
                  "driver with respect, and tell the driver or the school about any bullying.",
     "cost": "In the US, school buses are free for public school students who live beyond a set distance from school, "
             "often 1 to 2 miles. Private schools and some districts charge for bus service, so ask the school office."},

    {"id": "subway",
     "food": "In most cities a drink or a quick snack on the subway is fine, but full meals and smelly food are frowned on, "
             "and a few systems ban eating and drinking outright, including Singapore's MRT and Washington's Metro, with "
             "fines in Singapore. Take your trash with you.",
     "missed": "If you miss your stop, get off at the next station and take a train back the other way; you usually don't "
               "pay again as long as you stay inside the gates.",
     "accessibility": "It varies a lot by city: newer metros are fully step-free, while older systems like New York's and "
                      "London's have elevators at only some stations. Check the map for accessible stations and the "
                      "agency's app for live elevator outages before you go, and allow extra time for transfers.",
     "tickets": "Most metros let you pay by tapping a contactless bank card or phone at the gate (New York's subway and "
                "London's Tube both work this way), or with a rechargeable transit card or a ticket from the station "
                "machines. Keep your card or ticket until you exit, since many systems check it on the way out.",
     "benefits": "Subways skip street traffic entirely, so they're usually the fastest way across a big city, with trains "
                 "every few minutes at busy times. They're cheap compared with driving and parking, run on electricity, "
                 "and let you read or relax on the way.",
     "productive": _RIDE_TIME,
     "keywords": ["subway", "subways", "metro", "metros", "underground", "tube"],
     "names": [r"subways?", r"metros?", r"(the|london) underground", r"underground (train|trains|station|stations|line|lines|system)",
               r"(on|ride|riding|take|taking|took|use|using|catch|catching) the tube",
               r"tube (station|stations|line|lines|map|strike|train|trains|stop|stops)"],
     "not": [r"subway (sandwich\w*|footlong\w*|sub|subs|menu|restaurant\w*|cookies?)", r"(eat|eating|ate|lunch|dinner|order|ordering) (at|from) subway",
             r"footlongs?|sandwich(es)?|meatball subs?|sub of the day|meal deal",
             r"underground railroad", r"metro (area|areas|region)", r"(inner|bike|tire|tyre) tubes?"],
     "safety": "Subways are very safe, statistically much safer than driving; the main risks are pickpockets and the "
               "platform edge. Stand behind the yellow line, keep your bag zipped and in front of you, hold your phone "
               "firmly near the doors, and late at night ride in a busy car or the one with the conductor.",
     "first_time": "Check your route in Google Maps, Citymapper or the local metro app: lines go by color or number, and "
                   "the direction is shown by the last station on the line. Buy a ticket or card at the machine, or tap a "
                   "contactless card or phone at the gate where it's accepted. Let riders off first, then move inside "
                   "the car.",
     "tips": "Use a metro app for routes and live times, ride just outside rush hour for a seat, and wait near the middle "
             "of the platform, where the cars are often less crowded. Keep your ticket until you exit, since many systems "
             "check it at the gates, and save an offline map in case you lose signal underground.",
     "etiquette": "Let people off before you board, then move into the car instead of crowding the doors. Take your "
                  "backpack off, don't hog the pole, give priority seats to those who need them, keep music in headphones, "
                  "and stand to one side on escalators so others can walk past (the right in most cities, the left in "
                  "Tokyo).",
     "cost": "A single subway ride costs about $1.50 to $3.50 in most cities, and day passes, weekly or monthly passes and "
             "fare caps make frequent riding much cheaper. Tapping a contactless card or phone often gets you the best "
             "fare automatically.",
     "kids": "Many subways let young kids ride free with a paying adult (in New York, children under 44 inches; in London, "
             "under-11s), and older kids and students pay less. With a stroller, use the elevators and avoid rush hour. "
             "Many parents let kids ride alone around 11 or 12, once they know the route and what to do if they get lost.",
     "pets": "It depends on the city: London lets dogs ride the Tube (you carry them on escalators), while New York and many "
             "other systems allow pets only in a closed carrier or bag. Service animals can ride everywhere. Avoid rush "
             "hour so your pet isn't squeezed.",
     "luggage": "Big suitcases are fine on most subways, but avoid rush hour, use elevators or hold the bag on escalators, "
                "and keep it clear of the doors. Many systems allow full-size bikes outside peak hours and folding bikes "
                "at any time, though some ban e-scooters (London's Tube does).",
     "eco": "Subways are among the greenest ways to travel: they run on electricity, and one full train carries over a "
            "thousand people, so the emissions per rider are a small fraction of driving. They also take traffic and "
            "exhaust off the streets above.",
     "downsides": "Subways can be packed and hot at rush hour, coverage thins out in the suburbs, and stairs make some "
                  "older stations hard with luggage, a stroller or a wheelchair. Delays and weekend line closures happen, "
                  "and phone signal can drop out underground.",
     "speed": "Most subway trains reach 50 to 80 km/h (30 to 50 mph), but with stops every kilometer or so the average is "
              "closer to 30 km/h (20 mph), which still beats driving across a busy city. Express lines that skip stops "
              "are noticeably faster.",
     "records": {
         "oldest": "The oldest subway in the world is the London Underground, which opened in 1863 between Paddington and "
                   "Farringdon with steam trains. Budapest's Line 1 (1896) is the oldest on mainland Europe, and Boston "
                   "opened the first US subway in 1897.",
         "biggest": "New York City's subway has the most stations of any metro, 472, and runs 24 hours a day. By length, "
                    "Shanghai and Beijing have the biggest networks, each with over 800 km (500 miles) of lines.",
         "longest": "The longest metro networks are Shanghai's and Beijing's, each with over 800 km (500 miles) of lines, "
                    "well ahead of London (about 400 km) and New York (about 400 km of routes).",
         "busiest": "The busiest metros are in Asia: Shanghai, Beijing and Guangzhou each carry around 3 billion rides a "
                    "year, with Tokyo and Moscow close behind. Tokyo's Shinjuku is the world's busiest station, with about "
                    "3.5 million passengers a day.",
         "deepest": "The deepest metro station is Arsenalna in Kyiv, Ukraine, about 105 m (346 ft) underground; its "
                    "escalators take several minutes to ride. Moscow's Park Pobedy, at 84 m, is one of the deepest too."}},

    {"id": "tram",
     "etiquette": "Let people off first, then move inside rather than standing by the doors, hold on since trams brake "
                  "suddenly, and offer priority seats to those who need them. Keep bags off seats and music in headphones, "
                  "and validate your ticket as soon as you board.",
     "tickets": "Buy a ticket at the stop's machine or in the transit app, or tap a contactless card where it's accepted. "
                "If you have a paper ticket, stamp it in the validator on board, since inspectors in much of Europe fine "
                "riders with unvalidated tickets.",
     "keywords": ["tram", "trams", "tramway", "streetcar", "streetcars", "light", "trolley", "trolleys", "trolleybus"],
     "names": [r"trams?", r"tramways?", r"streetcars?", r"street cars?", r"light rail", r"trolley ?bus(es)?", r"trolleys?"],
     "not": [r"(shopping|supermarket|luggage|airport|drinks|food|serving|tea) trolleys?", r"trolley problem"],
     "safety": "Trams are very safe to ride; the bigger risk is for people around them, because trams are quiet, can't "
               "swerve and take a long time to stop. Cross only at marked crossings and look both ways, and on a bike "
               "cross the rails at a sharp angle so your wheel doesn't get caught.",
     "first_time": "Check the route in the local transit app and buy a ticket at the stop's machine, in the app, or by "
                   "tapping a contactless card. If you have a paper ticket, validate it in the machine on board, since "
                   "inspectors fine unstamped tickets in much of Europe, and press the stop button before your stop.",
     "benefits": "Trams and light rail are smooth, quiet and electric, carry far more people than buses, and usually have "
                 "step-free boarding that's easy with a stroller, luggage or a wheelchair. Because they run along the "
                 "street, you see the city as you go.",
     "eco": "Trams and light rail run on electricity with no exhaust at street level, and one tram carries as many people "
            "as several buses or more than a hundred cars, so they're one of the cleanest ways to get around a city.",
     "records": {
         "biggest": "Melbourne has the world's largest tram network, about 250 km (155 miles) of double track, and trams "
                    "in its city center are free to ride.",
         "longest": "Melbourne has the world's longest tram network, about 250 km (155 miles) of double track, and trams "
                    "in its city center are free to ride."}},
]
