"""Theme parks and water parks. Rides, express passes, food rules and Disney days already have
knowledge entries (pybot/knowledge/entertainment/outings.py), so there are no cells for them here."""

VENUES = [
    {"id": "theme_park",
     "names": [r"amusement parks?", r"theme parks?", r"disneyland( paris| resort)?", r"(walt )?disney world",
               r"disney parks?", r"magic kingdom", r"epcot", r"universal studios( hollywood| orlando| japan)?",
               r"universal orlando", r"islands of adventure", r"six flags", r"cedar point", r"legoland",
               r"busch gardens", r"seaworld", r"knott's berry farm", r"dollywood", r"kings island", r"europa park",
               r"port ?aventura", r"alton towers", r"thorpe park", r"roller ?coasters?", r"thrill rides?",
               r"fun ?fairs?",
               # "going to Disney", "a day at Universal": the parks, not the films, songs or Disney+
               r"(?<=to )disney(?! (plus|channel|movies?|films?|songs?|princess\w*|characters?|music|shows?|cruise\w*))",
               r"(?<=at )disney(?! (plus|channel|movies?|films?|songs?|princess\w*|characters?|music|shows?|cruise\w*))",
               r"(?<=to )universal(?! (remote|credit|basic income|healthcare|translator))", r"(?<=at )universal(?! (remote"
               r"|credit|basic income|healthcare|translator))", r"disney (trip|vacation|holiday|visit)s?"],
     "keywords": ["amusement", "theme", "disneyland", "disney", "epcot", "universal", "flags", "cedar", "legoland",
                  "busch", "seaworld", "knott's", "dollywood", "kings", "europa", "portaventura", "port", "alton",
                  "thorpe", "roller", "rollercoaster", "rollercoasters", "coaster", "coasters", "thrill", "funfair",
                  "funfairs", "fun", "magic"],
     "elsewhere": ["dress"],
     # Roller coaster heights, Disney trip lengths, rides for kids and bringing your own food have their own entries.
     "defer": {"height": r"roller ?coasters?|coasters?|rollercoasters?",
               "length": r"disneyland|disney world|disney parks?",
               "rides": r"kids?|children|child|toddlers?|little ones|my (son|daughter)|\d+ year old|scared|afraid|nervous",
               "food": r"bring|own (food|snacks|drinks)|outside (food|drinks)|pack\w*|coolers?|picnic"},
     "cells": {
        "merch": "Favorite theme park souvenirs are Mickey ears, Harry Potter wands, plush characters, ride photos, "
                 "trading pins and a park T-shirt or hoodie. Shop near the end of the day, since many parks hold "
                 "purchases for pickup at the exit or send them to your hotel, and set a budget, because gift-shop "
                 "prices are high.",
        "photos": "Yes, you can take photos almost everywhere in the park, but phones and cameras must be zipped away "
                  "on most rides, since they can fly loose, and some coasters ban loose items completely. Ride cameras "
                  "snap you on the big drops, and photo packages like Disney's Memory Maker give you every shot for one "
                  "price.",
        "leave_early": "Leaving 30 to 60 minutes before closing, or as the fireworks start, beats the rush to the parking "
                       "lot and trams; otherwise wait about 30 minutes after closing for the traffic to clear. The last hour "
                       "before closing is also great for short ride lines, so it's worth staying if you can.",
         "bring": "Pack light: sunscreen, a refillable water bottle (counter-service spots give free ice water), a "
                  "portable charger, since the park app drains your battery, a poncho, and snacks if the park allows "
                  "them. Wear broken-in sneakers, and keep your phone and keys in a zip pocket or a small bag you can "
                  "stash in a locker for the big rides.",
         "crowds": "Get there 30 to 60 minutes before opening and ride the most popular attractions first, since lines "
                   "are shortest in the first and last hours of the day. Check live wait times in the park's app, use "
                   "single-rider lines on big coasters, and ride headliners during parades, fireworks or lunch, when "
                   "lines dip.",
         "best_time": "Weekdays from Tuesday to Thursday outside school holidays are the quietest, and on a weekend "
                      "Sunday is usually less crowded than Saturday. Mid-January to early March, late April to May and "
                      "September to early November beat summer, while the weeks around Christmas, Easter and "
                      "Thanksgiving are the busiest.",
         "speed": "Most big roller coasters reach 50 to 80 mph, family coasters run about 20 to 35 mph, and the fastest "
                  "launch coasters top 120 mph; Formula Rossa at Ferrari World in Abu Dhabi holds the record at 149 mph.",
         "business": "Parks make most of their money from tickets and season passes, then from food, drinks and souvenirs, "
                     "which can be close to half of what guests spend, plus parking, paid skip-the-line passes, hotels and "
                     "sponsors. Disney's parks and resorts earn more profit than its film studios.",
         "hours": "Most theme parks open at 9 or 10 a.m. and close between 6 p.m. and midnight, staying open later in "
                  "summer and on holidays, and Disney and Universal hotel guests often get early entry. Hours change by "
                  "date, so check the park's calendar for yours.",
         "events": "Most big parks run seasonal events: Halloween nights like Universal's Halloween Horror Nights and Six "
                   "Flags Fright Fest, Christmas events with lights and shows, and food festivals like EPCOT's. The park's "
                   "website or app calendar lists this year's dates.",
         "hopper": "A Park Hopper ticket lets you visit more than one park on the same day. It's worth it on longer "
                   "trips or if you want, say, dinner at EPCOT after a day at Magic Kingdom, but on a short trip most "
                   "families find one park a day is plenty.",
         "tickets": "Buy online ahead: it's usually cheaper than the gate, busy dates can sell out, and you skip the ticket "
                    "line. Load the tickets into the park's app, and check whether your date needs a park reservation.",
         "lost_items": "Go to the ride's exit or Guest Services: staff gather items after each ride and most parks run a "
                       "central lost and found, often with an online claim form for things turned in later. Zip phones "
                       "and keys in a pocket or use the ride lockers to avoid it.",
         "besides_rides": "Beyond the rides, there are shows, parades and fireworks, character meet-and-greets, signature "
                          "snacks, midway games for prizes, themed areas to explore and shop in, and often animal exhibits "
                          "or a water play area.",
         "how_it_works": "Most roller coasters have no engine on the train: a lift hill or a launch gives it energy, and "
                         "gravity turns that height into speed on the drops, while wheels above, below and beside the rail "
                         "lock it to the track. Brakes and computers keep trains a safe distance apart.",
         "stomach": "That stomach-drop feeling is brief weightlessness: on a drop, you and your seat fall together, so "
                    "your organs float up a little inside you, and your body reads the missing support as a lurch. Riders "
                    "call it airtime, and many coasters are designed around it.",
         "arrive": "Get there 30 to 60 minutes before opening, so you're through parking, bag check and the gates in "
                   "time for rope drop. The first hour after opening has the shortest lines of the day, so head "
                   "straight for the biggest rides.",
         "cost": "A one-day ticket usually costs about $50 to $90 at regional parks like Six Flags and about $110 to "
                 "$200 at Disney World or Universal. Buy online ahead, since gate prices are higher, pick off-peak or "
                 "multi-day tickets, which cost less per day, and check Costco, AAA and season-pass deals.",
         "worth": "A theme park is worth it if you love rides and plan ahead: on a quieter weekday, arriving at opening "
                  "with the app, you can fit 10 or more rides into a day. For a Disney or Universal trip, a multi-day "
                  "ticket gives the best value per day.",
         "why_popular": "Theme parks are popular because they mix thrills, themed worlds and characters people love, like "
                        "Harry Potter or Star Wars, into a day that works for every age. Big parks keep adding rides, "
                        "shows and seasonal events, so there's always something new.",
         "benefits": "A park day is a break from routine full of laughs and adrenaline, it's great for family bonding, "
                     "and you'll easily walk 15,000 to 20,000 steps. Working up to a big coaster is a safe way to face a "
                     "fear, too.",
         "choose": "Choose by who's going: Legoland and Magic Kingdom suit young kids, Cedar Point and Six Flags are for "
                   "thrill seekers, and Universal and Disney mix both with famous films. Compare ticket prices, crowd "
                   "calendars and travel time, and check the ride list against everyone's height.",
         "safety": "Theme parks are very safe: in the US the chance of a serious injury on a ride is about 1 in 15 "
                   "million rides. Follow each ride's height and health rules, keep loose items in a locker or zip "
                   "pocket, stay seated until the ride stops, drink water often in the heat, and agree on a meeting "
                   "spot in case you get separated.",
         "kids": "With kids, check the height chart on the park's map before you go so nobody is disappointed at a "
                 "ride, and use rider swap (child swap) so parents take turns without queuing twice. Plan a midday "
                 "break in a shady show or back at the hotel, bring a stroller for under-5s, and write your phone "
                 "number on a wristband.",
         "height": "Most rides have a posted minimum height: kiddie rides often start at about 36 inches (91 cm), family "
                   "coasters at 40 to 42 inches (102 to 107 cm), and big coasters at 48 to 54 inches (122 to 137 cm). "
                   "Staff measure kids at the ride entrance, and the park's website or app lists every ride's limit, "
                   "so check before you go.",
         "alone": "Going alone is great: single-rider lines often cut waits by more than half, you can re-ride your "
                  "favorites as often as you like, and you eat when you want. Plan your route in the park's app, carry "
                  "a power bank, and don't be shy about asking staff or other guests to take your photo.",
         "weather": "Rainy days often have the shortest lines: bring a poncho rather than an umbrella and quick-drying "
                    "shoes, and expect outdoor coasters to pause during lightning and reopen after the storm, while "
                    "indoor rides and shows keep running. On hot days, ride in the morning, drink water every hour and "
                    "take a midday break indoors.",
         "thrill": "The most intense rides are usually a park's tallest coaster or drop tower: Top Thrill 2 and Steel "
                   "Vengeance at Cedar Point, Fury 325 at Carowinds and Formula Rossa in Abu Dhabi, the world's "
                   "fastest at 149 mph, top most lists. The park map marks thrill levels, so build up from the medium "
                   "coasters.",
         "length": "Plan a full day, about 8 to 10 hours, for a big theme park and 4 to 6 hours for a smaller one. For "
                   "resorts with several parks, like Walt Disney World or Universal Orlando, most families spend 3 to 5 "
                   "days.",
         "access": "Most big parks have a disability access service: Disney's DAS and Universal's Attraction Assistance "
                   "Pass give you a return time instead of a physical wait in line. Wheelchairs and ECVs can be rented "
                   "at the entrance, and the park's accessibility guide lists which rides need a transfer.",
         "tips": "Download the park's app before you go: it has the map, live wait times, show schedules and mobile "
                 "food ordering, and paper maps are free at the entrance. Arrive before opening and ride the biggest attractions first, work through one area "
                 "at a time instead of zigzagging, eat at off-peak times like 11 a.m. or 2:30 p.m., and take a midday "
                 "break.",
         "rides": "Ride the park's headliners first, right at opening: its biggest coaster, the main water ride and the "
                  "newest attraction, since their lines grow fastest. Mix in shows and dark rides at midday, save a second "
                  "headliner for the last hour, and check the app's wait times to slot rides in when lines dip.",
         "shows": "Don't miss the park's nighttime spectacular, like the fireworks over Cinderella Castle at Magic Kingdom, "
                  "plus its parades and character meet-and-greets. Check showtimes in the app and claim a spot 30 to 45 "
                  "minutes early for the big ones.",
         "getting_there": "Big parks have huge paid parking lots, about $30 to $35 a day at Disney World and Universal "
                          "Orlando and less at regional parks, so arrive early to park closer, or use your hotel's free "
                          "shuttle, a rideshare drop-off or public transit where it runs. Snap a photo of your parking row.",
         "lockers": "Most parks rent lockers near the entrance and next to the big coasters, which are often free for the "
                    "length of the ride or $10 to $25 for the day. Many coasters ban loose items, so a small zip bag helps.",
         "reentry": "Yes, most parks allow same-day re-entry: keep your ticket and get your hand stamped or rescan it at "
                    "the gate. A break back at the hotel in the hot midday hours is a popular way to recharge.",
         "motion_sick": "If you get motion sick, stick to rides that go mostly forward, like most big coasters, and skip "
                        "spinning rides like the teacups and motion simulators. Sit near the front, keep your eyes on the "
                        "horizon, eat lightly beforehand, and try ginger or a pill like Dramamine 30 to 60 minutes before.",
         "food": "Park meals run about $15 to $25 each, so eat at off-peak times like 11 a.m. or 2:30 p.m., order ahead in "
                 "the park's app, and save room for its signature treats, like Dole Whip at Disney or Butterbeer at "
                 "Universal. Most parks also let you bring snacks and a refillable water bottle.",
         "history": "The oldest amusement park still running is Bakken, north of Copenhagen, open since 1583, and "
                    "Tivoli Gardens followed in 1843. Disneyland, opened in California in 1955, was the first modern "
                    "theme park built around themed lands.",
         "records": "Walt Disney World in Florida is the biggest theme park resort, about 25,000 acres with four theme "
                    "parks, and its Magic Kingdom is the most visited park in the world, with about 17 million guests a "
                    "year. Disneyland in California and Universal Studios Japan come next.",
     }},

    {"id": "water_park",
     "names": [r"water ?parks?", r"aqua ?parks?", r"typhoon lagoon", r"blizzard beach", r"volcano bay",
               r"schlitterbahn", r"hurricane harbor", r"great wolf lodge", r"kalahari", r"wave pools?",
               r"water slides?", r"waterslides?"],
     "keywords": ["water", "waterpark", "waterparks", "aqua", "aquapark", "typhoon", "blizzard", "volcano",
                  "schlitterbahn", "hurricane", "wolf", "kalahari", "wave", "waterslide", "waterslides"],
     "cells": {
        "lockers": "Yes, nearly every water park rents lockers by the entrance and the main pools, usually $10 to $30 a "
                   "day depending on size, and many open with a wristband or code. Carry only a waterproof phone pouch "
                   "and leave valuables at home or locked in the car.",
        "height": "Most big water slides need riders to be at least 42 to 48 inches (107 to 122 cm) tall, and some "
                  "speed slides also set a maximum height or weight, while the lazy river, wave pool and kids' area "
                  "have no minimum. Staff measure at each slide, and the park map or app lists every limit.",
        "weather": "Water parks stay open in light rain, since you're wet anyway, but slides and pools close when "
                   "lightning or thunder is within about 10 miles and usually reopen 30 minutes after the last strike. "
                   "On a stormy day, check the park's app before you go and ask about its rain-check policy.",
        "length": "Plan most of a day, about 5 to 7 hours, for a big water park: enough to ride the main slides twice, "
                  "float the lazy river and spend time in the wave pool. A small local park takes 3 to 4 hours, and "
                  "arriving at opening gets you the shortest lines.",
        "tips": "Arrive at opening and ride the biggest slides first, then save the lazy river and wave pool for the "
                "crowded afternoon. Wear water shoes and waterproof sunscreen (reapply every two hours), rent a "
                "locker for valuables, drink plenty of water, and pick a meeting spot in case your group splits up.",
        "alone": "Going to a water park alone is easy and fun: staff pair single riders onto raft rides, you can "
                 "re-ride your favorite slides as often as you like, and the lazy river is relaxing on your own. Rent "
                 "a locker for your phone and keys, and bring a waterproof pouch for photos.",
        "tickets": "Buy online ahead: it's usually cheaper than at the gate and guarantees entry on busy summer "
                   "weekends, when some parks sell out. Twilight tickets for the late afternoon cost less, and a season "
                   "pass pays off after two or three visits.",
        "thrill": "The scariest slides are the near-vertical speed slides, some with a trapdoor start where the floor "
                  "drops out beneath you, like Ko'okiri Body Plunge at Volcano Bay or Summit Plummet at Blizzard Beach, "
                  "along with water coasters and tall funnel slides. Park maps rate each slide's intensity, so you can "
                  "build up to the biggest one.",
        "worth": "A water park is worth it on a hot day if you love slides and pools: a full day of rides, lazy rivers "
                 "and wave pools usually costs less than a theme park, about $30 to $90. Go on a weekday or with an "
                 "online deal for the best value, and skip cool or rainy days.",
        "lost_items": "Anything that comes off on a slide, like glasses, a hat or a phone, usually ends up in the splash "
                      "pool or the slide's filter, so tell a lifeguard right away and check lost and found at guest "
                      "services before you leave. A sports strap keeps glasses on, and phones are safest in a locker.",
        "arrive": "Get there 20 to 30 minutes before opening so you can park, change and grab a locker, then head "
                  "straight to the biggest slides while the lines are short. On hot summer weekends popular parks can "
                  "reach capacity, so arriving early also makes sure you get in.",
        "reentry": "Most water parks let you leave and come back the same day with a hand stamp or by rescanning your "
                   "ticket, handy for lunch at the car, but a few don't, so ask at the gate before you head out.",
        "photos": "You can take photos in the pools and lazy river with a phone in a waterproof pouch, but most slides "
                  "ban phones and cameras, since they can fly loose and hit someone, so leave them in a locker before "
                  "you climb. Some slides allow a GoPro on a chest or wrist strap; check the rules first.",
         "bring": "Bring a swimsuit without metal zippers or rivets (many slides ban them), water shoes for hot "
                  "pavement, waterproof sunscreen, a towel, goggles, a waterproof phone pouch and a change of "
                  "clothes. Most parks rent lockers and lend life jackets free, so leave valuables at home.",
         "dress": "Wear a swimsuit with no metal buckles, zippers or rivets, since many slides ban them, and a rash "
                  "guard if you burn easily. Water shoes save your feet on hot pavement, and a cover-up and dry clothes "
                  "are handy for the trip home.",
         "safety": "Swim only in water that matches your ability, keep young kids in a life jacket (most parks lend them "
                   "free) and within arm's reach, and follow each slide's riding position and weight rules. Reapply "
                   "sunscreen every two hours and drink water often, since you dehydrate in the sun even while wet.",
         "kids": "Most water parks have a splash area for toddlers with mini slides and fountains, and the big slides "
                 "have height minimums, often 42 to 48 inches. Babies need swim diapers, life jackets are usually free "
                 "to borrow, and a shaded spot near the kids' area makes a good base.",
         "crowds": "Go on a weekday right at opening, early or late in the season, when lines for the big slides are "
                   "shortest; summer weekend afternoons are the busiest. Ride the most popular slides first, and save "
                   "the lazy river and wave pool for the crowded middle of the day.",
         "rides": "The most-loved water park rides are the big family raft rides, the lazy river, the wave pool, speed "
                  "slides with near-vertical drops and water coasters that push you uphill. Ride the biggest slides first "
                  "thing, since their lines grow fastest by midday.",
         "records": "Chimelong Water Park in Guangzhou, China, is the most visited water park in the world, and Disney's "
                    "Typhoon Lagoon and Blizzard Beach, Universal's Volcano Bay and Aquaventure at Atlantis Dubai are among "
                    "the biggest and best known.",
         "cost": "A day at a water park usually costs about $30 to $90 a person: local and regional parks are often $30 to "
                 "$50, while Disney's and Universal's water parks run about $70 to $90, and online deals or season passes "
                 "cut the price.",
         "food": "Most water parks don't allow outside food or coolers beyond baby food and medical needs, though some "
                 "have a picnic area outside the gate and a few allow coolers, so check the park's website. An empty "
                 "refillable water bottle is usually fine.",
     }},
]
