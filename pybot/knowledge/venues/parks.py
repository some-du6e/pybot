"""Theme parks and water parks. Rides, express passes, food rules and Disney days already have
knowledge entries (pybot/knowledge/entertainment/outings.py), so there are no cells for them here."""

VENUES = [
    {"id": "theme_park",
     "names": [r"amusement parks?", r"theme parks?", r"disneyland( paris| resort)?", r"(walt )?disney world",
               r"disney parks?", r"magic kingdom", r"epcot", r"universal studios( hollywood| orlando| japan)?",
               r"universal orlando", r"islands of adventure", r"six flags", r"cedar point", r"legoland",
               r"busch gardens", r"seaworld", r"knott's berry farm", r"dollywood", r"kings island", r"europa park",
               r"port ?aventura", r"alton towers", r"thorpe park", r"roller ?coasters?", r"thrill rides?",
               r"fun ?fairs?"],
     "keywords": ["amusement", "theme", "disneyland", "disney", "epcot", "universal", "flags", "cedar", "legoland",
                  "busch", "seaworld", "knott's", "dollywood", "kings", "europa", "portaventura", "port", "alton",
                  "thorpe", "roller", "rollercoaster", "rollercoasters", "coaster", "coasters", "thrill", "funfair",
                  "funfairs", "fun", "magic"],
     "elsewhere": ["food", "dress"],
     # Roller coaster heights and Disney trip lengths have their own entries.
     "defer": {"height": r"roller ?coasters?|coasters?|rollercoasters?",
               "length": r"disney\w*|universal orlando|how many (days|nights)"},
     "cells": {
         "bring": "Pack light: sunscreen, a refillable water bottle (counter-service spots give free ice water), a "
                  "portable charger, since the park app drains your battery, a poncho, and snacks if the park allows "
                  "them. Wear broken-in sneakers, and keep your phone and keys in a zip pocket or a small bag you can "
                  "stash in a locker for the big rides.",
         "crowds": "Get there 30 to 60 minutes before opening and ride the most popular attractions first, since lines "
                   "are shortest in the first and last hours of the day. Check live wait times in the park's app, use "
                   "single-rider lines on big coasters, and ride headliners during parades, fireworks or lunch, when "
                   "lines dip.",
         "best_time": "Weekdays from Tuesday to Thursday outside school holidays are the quietest: mid-January to early "
                      "March, late April to May and September to early November usually beat summer. Saturdays, "
                      "summer weeks and the holidays around Christmas, Easter and Thanksgiving are the busiest.",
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
         "food": "Most water parks don't allow outside food or coolers beyond baby food and medical needs, though some "
                 "have a picnic area outside the gate and a few allow coolers, so check the park's website. An empty "
                 "refillable water bottle is usually fine.",
     }},
]
