"""Driving: skills, road rules, parking, tolls, car seats, traffic and road-trip packing (task #147).

Rules lead with the US answer, since most askers are there, then the UK or Europe where it differs.
Learning to drive in general, parallel parking, snow, accidents and warning lights are fallback
topics (pybot/topics/leisure.py); these entries answer the narrower asks those topics got wrong."""

from ._words import NOT_CAR

ENTRIES = [
    {"id": "transport.driving.highway_first_time",
     "any": ["first time on the highway", "highway for the first time", "first time on the freeway",
             "freeway for the first time", "first time on the motorway", "driving on the highway", "drive on the highway",
             "highway driving", "freeway driving", "motorway driving", "on the highway", "on the freeway",
             "on the motorway", "on the interstate"],
     "also": [["first time", "first", "new driver", "new drivers", "learning to drive", "learner", "nervous", "scared",
               "afraid", "anxious", "anxiety", "beginner", "never", "confident", "confidence", "tips", "advice",
               "terrified", "teen", "teenager", "just got my license"]],
     "not": ["merge", "merging", "speed limit", "speed limits", "toll", "tolls", "break down", "broke down", "overheat*",
             "accident", "accidents", "crash", "flat tire", "sleepy", "tired", "drowsy", "ambulance", "police", "shak*",
             "vibrat*", "noise"],
     "answers": ["Start on a quiet stretch at a calm time, like a weekend morning, with an experienced driver beside "
                 "you. Use the on-ramp to speed up to the flow of traffic, stay in the right lane except to pass, and "
                 "keep at least a 3-second gap to the car ahead. Check your mirrors every few seconds and signal early "
                 "before any lane change."],
     "ask": ""},
    {"id": "transport.driving.anxiety",
     "any": ["nervous driver", "nervous about driving", "anxious driver", "driving anxiety", "anxiety about driving",
             "scared to drive", "afraid to drive", "afraid of driving", "scared of driving", "fear of driving",
             "nervous when driving", "nervous when i drive", "anxious when driving", "anxious when i drive",
             "nervous behind the wheel", "more confident driving", "confident driver", "confidence driving",
             "confidence behind the wheel", "hands shake when driving", "hands shake when i drive"],
     "not": ["highway", "freeway", "motorway", "merge", "merging", "test", "exam", "night", "dark", "rain", "snow"],
     "answers": ["Build confidence in small steps: practice on quiet roads at calm times, then add busier streets, "
                 "highways and night driving one at a time, ideally with a calm passenger. Plan the route ahead so "
                 "nothing surprises you, leave extra following distance, and remember that slowing down or pulling "
                 "over to reset is always allowed. A refresher lesson or two with an instructor helps a lot."],
     "ask": "Is there a kind of road that worries you most?"},
    {"id": "transport.driving.daily_hours",
     "any": ["hours of driving", "hours a day", "hours per day", "how long can i drive", "how many hours can i drive",
             "how long should i drive", "drive in a day", "drive per day", "driving per day", "driving a day",
             "miles a day", "miles per day", "how far can i drive", "how far should i drive"],
     "also": [["drive", "driving", "road trip", "road trips", "behind the wheel", "long drive"]],
     "not": ["commute", "commuting", "practice", "permit", "learner", "teen", "teenager", "uber", "lyft", "truck driver",
             "electric", "ev", "walk", "walking", "run", "running", "bike", "cycling"],
     "answers": ["Most people manage 8 to 10 hours of driving a day, about 400 to 600 miles, with a 15-minute break "
                 "every 2 hours; US truck drivers are capped at 11. Swap drivers if you can, avoid driving through the "
                 "night, and stop as soon as you're yawning, drifting or missing exits."],
     "ask": "Where are you driving to?"},
    {"id": "transport.driving.lane_change",
     "any": ["change lanes", "changing lanes", "lane change", "lane changes", "switch lanes", "switching lanes",
             "signal a lane", "turn signal", "turn signals", "blinker", "blinkers", "use my signal", "use my indicator",
             "signal before"],
     "not": NOT_CAR + ["swim", "swimming", "pool", "bowling", "career", "job"],
     "answers": ["Turn your signal on about 5 seconds, or 100 feet, before you move over, check the mirror, then glance "
                 "over your shoulder for the blind spot. Move over smoothly without slowing down, one lane at a time, "
                 "and switch the signal off once you're in. Never change lanes in an intersection or across a solid "
                 "line."],
     "ask": ""},
    {"id": "transport.driving.front_seat",
     "any": ["front seat", "front seats", "ride in the front", "sit in the front", "sit up front", "ride up front",
             "ride shotgun", "passenger seat"],
     "also": [["kid", "kids", "child", "children", "son", "daughter", "year old", "year olds", "age", "how old", "old enough",
               "teen", "toddler"]],
     "not": ["plane", "flight", "bus", "train", "roller coaster", "theater", "movie", "class", "classroom"],
     "answers": ["Kids should ride in the back seat until age 13: front airbags inflate with enough force to injure a "
                 "child, and the back is the safest place in a crash. Until then, keep them in the right car seat or "
                 "booster for their size, in the back."]},
    {"id": "transport.driving.merging",
     "any": ["merge", "merging", "merges", "merge onto", "merging onto", "merge into", "zipper merge"],
     "also": [["highway", "highways", "freeway", "motorway", "interstate", "traffic", "lane", "lanes", "on ramp",
               "ramp", "road", "drive", "driving", "car"]],
     "not": ["company", "companies", "file", "files", "pdf", "document", "documents", "cells", "spreadsheet", "photo",
             "photos", "video", "account", "accounts", "branch", "git", "cultures", "families", "households", "bank"],
     "answers": ["Use the whole on-ramp to get up to the speed of traffic, which is much safer than merging slowly. "
                 "Signal early, check your mirror and look over your shoulder for the blind spot, then pick a gap and "
                 "slide in smoothly without stopping, unless traffic is at a standstill. Where two lanes merge in "
                 "heavy traffic, take turns like a zipper."],
     "ask": ""},
    {"id": "transport.driving.four_way_stop",
     "any": ["four way stop", "four way stops", "4 way stop", "4 way stops", "all way stop", "all way stops",
             "three way stop", "3 way stop"],
     "answers": ["The first car to come to a complete stop goes first. If two arrive at the same time, the car on the "
                 "right goes first, and if two facing each other arrive together, the one going straight or turning "
                 "right goes before the one turning left. When in doubt, make eye contact and wave the other driver "
                 "through."]},
    {"id": "transport.driving.right_on_red",
     "any": ["right on red", "right turn on red", "turn right on a red", "turn right at a red", "right on a red",
             "left on red", "left turn on red", "turn left on a red", "turn on red"],
     "answers": ["In the US and Canada you can usually turn right on a red light after a full stop, once you've "
                 "yielded to pedestrians and traffic, unless a 'No Turn on Red' sign says otherwise. New York City "
                 "bans it unless a sign allows it. In the UK and most of Europe, a red light means no turning at all "
                 "unless a green arrow shows."]},
    {"id": "transport.driving.emergency_vehicle",
     "any": ["ambulance", "ambulances", "fire truck", "fire trucks", "fire engine", "fire engines", "emergency vehicle",
             "emergency vehicles", "siren", "sirens", "flashing lights behind"],
     "also": [["behind", "pull over", "pull to", "move over", "approach*", "coming", "comes", "driving", "drive",
               "road", "lane", "lanes", "traffic", "intersection", "what do i do", "what should i do", "do when"]],
     "not": ["call", "calling", "number", "cost", "costs", "bill", "insurance", "career", "job", "toy", "toys",
             "costume", "museum", "noise", "pulled me over", "pulls me over", "pull me over", "pulled over"],
     "answers": ["Pull over to the right edge of the road and stop until it passes, but keep out of intersections: if "
                 "you're already in one, drive through it first, then pull over. On a divided highway only the traffic "
                 "going the same way needs to stop, and most states have move-over laws that require you to change "
                 "lanes or slow down for stopped emergency vehicles."],
     "ask": ""},
    {"id": "transport.driving.pulled_over",
     "any": ["pulled me over", "pulls me over", "pull me over", "pulled over by", "traffic stop", "get pulled over",
             "gets pulled over", "getting pulled over", "got pulled over"],
     "also": [["police", "cop", "cops", "officer", "trooper", "sheriff", "traffic stop", "speeding", "ticket"]],
     "answers": ["Signal and pull over to the right as soon as it's safe, turn off the engine, switch on the interior "
                 "light at night, and keep your hands on the wheel. Stay in the car unless asked to get out, say before "
                 "you reach for your license or registration, and stay calm and polite: if you disagree with a ticket, "
                 "contest it later in court, not at the roadside."],
     "ask": ""},
    {"id": "transport.driving.yellow_light",
     "any": ["yellow light", "yellow lights", "amber light", "amber lights", "yellow traffic light", "amber traffic light",
             "light turns yellow", "light turned yellow", "flashing yellow", "yellow arrow"],
     "not": ["dashboard", "warning light", "engine", "check engine", "tire", "tires", "led", "bulb", "bulbs", "lamp",
             "plant", "plants", "leaves", "sky", "skin", "eyes", "fog light", "fog lights"],
     "answers": ["A yellow light means the signal is about to turn red, so stop if you can do it safely, and go through "
                 "only if you're too close to stop smoothly. Speeding up to beat it causes many crashes. A flashing "
                 "yellow means slow down and proceed with care, and a flashing yellow arrow lets you turn left after "
                 "yielding to oncoming traffic."]},
    {"id": "transport.driving.driving_age",
     "any": ["how old do you have to be", "how old do i have to be", "how old does my", "how old does a", "how old must",
             "driving age", "age to drive", "age to get a license", "age to get a licence", "age to get my license",
             "old enough to drive", "minimum age", "legal age", "age limit", "age requirement", "at what age",
             "what age"],
     "also": [["drive", "driving", "license", "licence", "licensed", "learner", "permit", "drivers"]],
     "not": ["rent", "rental", "renting", "scooter", "e scooter", "moped", "motorcycle", "bike", "boat", "drink",
             "drinking", "vote", "uber", "lyft", "golf cart", "atv", "tractor"],
     "answers": ["In most US states you can get a learner's permit at 15 or 16 and a driver's license at 16, with full "
                 "privileges at 17 or 18; a few rural states, like South Dakota, allow a permit at 14. In the UK you "
                 "can drive a car at 17, and in most of Europe at 18. Your state's DMV or your country's licensing "
                 "website lists the exact steps."]},
    {"id": "transport.driving.drive_on_left",
     "any": ["drive on the left", "driving on the left", "left side of the road", "right hand drive", "left hand drive",
             "wrong side of the road", "drive on the right", "driving on the right", "right side of the road",
             "drive on the other side"],
     "answers": ["It takes an hour or two to get used to. Rent an automatic so you aren't shifting with your other "
                 "hand, keep yourself, the driver, next to the center line, and take roundabouts clockwise, giving way "
                 "to traffic from the right. Be most careful when pulling out of parking lots and gas stations, when "
                 "it's easy to slip back into habit."],
     "ask": ""},
    {"id": "transport.driving.practice_hours",
     "any": ["how many hours", "hours of practice", "practice hours", "hours of driving", "driving hours",
             "supervised driving", "supervised hours", "hours behind the wheel", "practice driving", "practicing driving",
             "hours should she practice", "hours should he practice", "hours should i practice", "hours do i need"],
     "also": [["drive", "driving", "permit", "learner", "license", "licence", "road test", "driving test",
               "behind the wheel"]],
     "not": ["sleep", "sleeping", "nap", "piano", "guitar", "instrument", "violin", "work", "study", "homework",
             "truck driver", "trucker", "commute", "commuting", "uber", "lyft", "a day driving", "road trip",
             "per day", "a day", "long drive"],
     "weight": 0.1,
     "answers": ["Most US states require 40 to 60 hours of supervised driving before a teen's road test, about 10 of "
                 "them at night, and a learner's permit held for at least six months. Spread the hours across quiet "
                 "streets, highways, rain and darkness rather than one route, and add a few lessons with an "
                 "instructor to practice the test maneuvers."],
     "ask": ""},
    {"id": "transport.driving.night",
     "any": ["driving at night", "drive at night", "night driving", "driving in the dark", "drive in the dark",
             "nighttime driving", "driving after dark", "drive after dark", "night time driving", "driving home at night",
             "headlight glare", "glare from headlights", "oncoming headlights"],
     "answers": ["Dim your dashboard lights, keep the windshield clean inside and out, and slow down so you can stop "
                 "within the distance your headlights show. Use high beams on empty roads but dip them for oncoming "
                 "cars, and look toward the right edge of the road instead of into their glare. If glare or blur "
                 "bothers you a lot, get your eyes checked."],
     "ask": ""},
    {"id": "transport.driving.rain",
     "any": ["driving in the rain", "drive in the rain", "driving in rain", "drive in rain", "driving in heavy rain",
             "rainy roads", "wet roads", "hydroplan*", "aquaplan*", "rain driving", "driving in a storm",
             "driving in storms", "driving in a thunderstorm", "drive in a storm", "driving in the fog",
             "driving in fog", "drive in fog", "foggy roads"],
     "answers": ["Slow down and leave at least a 4-second gap, since stopping takes much longer on wet roads, and turn "
                 "your headlights on, low beams in fog. Skip cruise control and steer around standing water. If the "
                 "car starts to hydroplane, ease off the gas and steer straight without braking hard until the tires "
                 "grip again."],
     "ask": ""},
    {"id": "transport.driving.speed_limits",
     "any": ["speed limit", "speed limits", "how fast can i drive", "how fast can you drive", "fastest you can drive"],
     "not": NOT_CAR + ["e scooter", "school bus", "train", "trains", "plane", "boat"],
     "answers": ["In the US, interstate limits are usually 65 to 75 mph, up to 85 on one Texas toll road, with 25 to "
                 "35 mph common in towns and less near schools. UK motorways are 70 mph, most of Europe allows 120 to "
                 "130 km/h on highways, and parts of Germany's autobahn have no fixed limit but a recommended 130 km/h. "
                 "The posted sign always wins."]},
    {"id": "transport.driving.test",
     "any": ["driving test", "road test", "driver test", "drivers test", "driving exam", "road exam", "driver exam",
             "behind the wheel test"],
     "also": [["nervous", "anxious", "anxiety", "scared", "worried", "stress", "stressed", "tips", "advice", "pass",
               "passing", "fail", "failed", "prepare", "ready", "next week", "tomorrow"]],
     "not": ["written", "theory", "permit test", "knowledge test", "hours"],
     "answers": ["Practice the roads around the test center and the standard maneuvers, like parallel parking, "
                 "three-point turns and backing up, until they feel boring. On the day, make your mirror and shoulder "
                 "checks obvious, come to full stops behind the line, keep to the speed limit and signal every turn. "
                 "A small mistake rarely fails you, so if you slip, carry on calmly."],
     "ask": "When is your test?"},
    {"id": "transport.driving.tight_spot",
     "any": ["tight spot", "tight spots", "tight space", "tight spaces", "small spot", "small space", "narrow spot",
             "narrow space", "tight parking", "squeeze into", "compact spot"],
     "also": [["park", "parking", "parked", "garage", "car"]],
     "answers": ["Go slowly, use your mirrors and backup camera, and back in when you can: reversing into a tight space "
                 "and driving out is easier than the other way round. Pull far enough past the space before you turn "
                 "in, straighten up as soon as you're centered, and fold your mirrors in narrow garages. If you can't "
                 "open the doors comfortably, find another spot."],
     "ask": ""},
    {"id": "transport.driving.back_in",
     "any": ["back into", "reverse into", "reverse park", "reverse parking", "backing into", "reversing into",
             "back in", "backing in", "reversing in", "back up into", "backing up into"],
     "also": [["park", "parking", "space", "spaces", "spot", "spots", "bay", "garage", "driveway", "parking lot"]],
     "not": ["back in time", "back in the day", "back in shape", "back into shape", "parallel park*"],
     "answers": ["Drive past the space until your rear bumper is about one space beyond it, then shift into reverse and "
                 "turn the wheel fully toward the space while checking both mirrors and the camera. Straighten the "
                 "wheel as the car lines up between the lines, and creep back until you're centered. Going slowly and "
                 "stopping to correct is fine."],
     "ask": ""},
    {"id": "transport.driving.hill_parking",
     "any": ["park on a hill", "parking on a hill", "park on hills", "parking on hills", "park uphill", "park downhill",
             "parking uphill", "parking downhill", "hill parking", "on a hill", "on hills", "on a slope", "on a steep"],
     "also": [["park", "parking", "parked", "wheels", "curb", "kerb"]],
     "answers": ["Facing downhill, turn your front wheels toward the curb. Facing uphill with a curb, turn them away from "
                 "it and let the car roll back gently until the tire rests against it; with no curb, turn them toward "
                 "the edge of the road. Either way, set the parking brake, and leave a manual in gear: first uphill, "
                 "reverse downhill."]},
    {"id": "transport.driving.find_parked_car",
     "any": ["where i parked", "where i park", "where i left my car", "find my car", "lost my car", "where my car is",
             "find my parked car", "lose my car"],
     "also": [["park", "parked", "parking", "car", "garage", "lot", "mall", "airport", "forget", "forgot", "forgetting"]],
     "not": ["key", "keys", "keychain", "buy", "buying", "dealer"] + NOT_CAR,
     "answers": ["Snap a photo of the nearest level or row sign as you walk away, or drop a pin: Google Maps and Apple "
                 "Maps both save your parking spot automatically when your phone connects to the car by Bluetooth or "
                 "CarPlay. Many malls and airport garages also have license-plate locators at the pay stations."],
     "ask": ""},
    {"id": "transport.driving.rental_ticket",
     "any": ["parking ticket", "parking tickets", "parking fine", "parking fines", "speeding ticket", "speeding tickets",
             "traffic ticket", "traffic tickets", "toll", "tolls", "red light camera", "camera ticket", "speed camera",
             "toll violation"],
     "also": [["rental", "rentals", "rented", "rental car", "hire car", "rent a car", "renting"]],
     "answers": ["The ticket follows the car, so the rental company gets it, pays it and charges your card on file, "
                 "usually adding an admin fee of $25 to $50 per ticket. Paying it yourself right away with the city or "
                 "toll agency is cheaper, so look it up by plate or ticket number and keep the receipt in case the "
                 "company bills you anyway."],
     "ask": ""},
    {"id": "transport.driving.tolls",
     "any": ["toll road", "toll roads", "toll", "tolls", "e zpass", "ezpass", "fastrak", "sunpass", "toll pass",
             "toll passes", "toll booth", "toll booths", "toll plaza", "turnpike", "toll tag", "transponder"],
     "not": ["toll free", "death toll", "number", "phone", "call", "rental", "rentals", "rented", "rental car",
             "hire car", "carpool", "carpools", "carpooling", "hov", "bridge"],
     "answers": ["Most toll roads now charge electronically: a transponder like E-ZPass in the East and Midwest, "
                 "SunPass in Florida or FasTrak in California pays the lowest rate, and without one a camera reads "
                 "your plate and mails a bill, often with a surcharge. Google Maps and Waze can route you around tolls "
                 "if you'd rather avoid them."],
     "ask": "Where are you driving?"},
    {"id": "transport.driving.car_seats",
     "any": ["car seat", "car seats", "booster seat", "booster seats", "rear facing", "forward facing", "infant seat",
             "child seat", "baby seat"],
     "not": ["airplane", "plane", "flight", "flights", "fly", "flying", "cover", "covers", "leather", "clean",
             "cleaning", "stain", "stains", "heated", "massage", "booster shot", "vaccine", "uber", "lyft", "taxi"],
     "answers": ["Keep your baby rear-facing until at least age 2, and ideally until they reach the seat's height or "
                 "weight limit, then use a forward-facing seat with a harness to about age 5. A booster comes next "
                 "until the seat belt fits properly, around 4 ft 9 in (145 cm) and age 8 to 12, and kids belong in the "
                 "back seat until 13. Many fire stations check the fit for free."],
     "ask": "How old is your child?"},
    {"id": "transport.driving.road_rage",
     "any": ["road rage", "aggressive driver", "aggressive drivers", "aggressive driving", "tailgat*", "tailgating me",
             "tailgates me", "tailgater", "tailgaters", "riding my bumper", "on my bumper", "honking at me",
             "honked at me", "cut me off", "cuts me off", "cutting me off", "rude drivers", "angry drivers",
             "angry driver"],
     "answers": ["Don't engage: skip the eye contact and gestures, let them pass and leave plenty of space, even if that "
                 "means changing lanes or slowing down. If someone tailgates you, move over when you can rather than "
                 "braking. If a driver follows you, don't go home; drive to a police station or a busy, well-lit place "
                 "and call 911."],
     "ask": ""},
    {"id": "transport.driving.traffic_jams_why",
     "any": ["traffic jam", "traffic jams", "phantom jam*", "traffic congestion", "stop and go traffic", "gridlock",
             "traffic backs up", "traffic slows"],
     "also": [["why", "cause", "causes", "caused", "happen", "happens", "how come", "what makes", "reason", "reasons"]],
     "not": ["now", "today", "right now", "current", "currently", "tonight", "this morning", "live", "avoid"],
     "answers": ["Many jams start with no accident at all: in dense traffic, one driver brakes a little, the next brakes "
                 "harder, and the slowdown ripples backward as a stop-and-go wave, a so-called phantom jam. Lanes "
                 "merging, rubbernecking and simply more cars than the road can carry at rush hour do the rest. "
                 "Keeping a steady gap instead of braking hard helps smooth the wave out."]},
    {"id": "transport.driving.traffic_lights_how",
     "any": ["traffic light", "traffic lights", "traffic signal", "traffic signals", "stoplight", "stoplights",
             "stop light", "stop lights"],
     "also": [["work", "works", "working", "know when", "change", "changes", "timed", "timing", "sensor", "sensors"]],
     "not": ["yellow", "amber", "red light camera", "right on red", "invent*", "first", "history", "broken", "out"],
     "answers": ["Most traffic lights run on timers set for the intersection's usual traffic, often coordinated so cars "
                 "at the speed limit hit a run of greens. Many also have sensors, usually wire loops cut into the road "
                 "or cameras above it, that spot waiting cars and change the light sooner, and pedestrian buttons and "
                 "emergency-vehicle signals can trigger a change too."]},
    {"id": "transport.driving.road_trip_packing",
     "any": ["pack", "packing", "bring", "take with", "keep in the car", "need in the car", "have in the car"],
     "also": [["road trip", "road trips", "long drive", "drive across", "driving across", "cross country"]],
     "not": ["entertain*", "games", "snacks", "music", "playlist", "songs", "podcasts", "dog", "dogs", "cat", "pet",
             "baby", "toddler"],
     "answers": ["Beyond clothes, pack a phone charger and mount, offline maps, water and snacks, sunglasses, a "
                 "first-aid kit, a blanket and a flashlight, plus your license, registration and insurance card. Check "
                 "the spare tire and jack, and add jumper cables, plus an ice scraper in winter. A small trash bag and "
                 "wet wipes keep the car livable."],
     "ask": "Where are you headed?"},
    {"id": "transport.driving.airport_parking",
     "any": ["airport parking", "park at the airport", "parking at the airport", "park my car at the airport",
             "leave my car at the airport", "airport parking lot*", "airport garage*", "long term parking"],
     "answers": ["Airport parking usually costs about $10 to $25 a day in economy or long-term lots and $30 to $50 or more "
                 "in garages next to the terminal at big airports. Booking online ahead, or using an off-site lot with a "
                 "free shuttle, saves the most, and for a long trip a rideshare or train both ways can cost less."],
     "ask": "How long will you be away?"},
    {"id": "transport.driving.road_trip_breaks",
     "any": ["how often should i stop", "how often should we stop", "how often to stop", "stop to rest", "take breaks",
             "take a break", "rest stop", "rest stops", "how often should i take a break", "how many breaks",
             "stop and rest", "breaks on a road trip", "breaks while driving"],
     "also": [["road trip", "road trips", "long drive", "driving", "drive", "behind the wheel"]],
     "not": ["work", "studying", "study", "computer", "screen", "gym", "workout", "kids", "baby", "toddler", "dog", "pet"],
     "answers": ["Stop every 2 hours or about 100 to 150 miles for at least 15 minutes, to stretch, use the restroom and "
                 "refocus, and take a longer break for meals. Swap drivers at stops if you can, and pull over right away "
                 "if you're yawning, your eyelids feel heavy or you drift in your lane."],
     "ask": ""},
    # weight: weekend-getaway lists (0.60) answer "a scenic drive for a weekend trip" with places, not drives
    {"id": "transport.driving.scenic_drives",
     "any": ["scenic drive", "scenic drives", "scenic road", "scenic roads", "scenic route", "scenic routes",
             "beautiful drive*", "prettiest drive*", "most beautiful road*", "best drives", "scenic road trip*",
             "pretty drive*", "beautiful road trip*"],
     "not": ["train", "trains", "rail", "railway", "bike", "bikes", "cycling", "walk", "walking", "hike", "hiking",
             "near me", "nearby"],
     "weight": 0.15,
     "answers": ["Famous scenic drives include California's Pacific Coast Highway from San Francisco to Big Sur, the Blue "
                 "Ridge Parkway through Virginia and North Carolina, Going-to-the-Sun Road in Glacier National Park and "
                 "the Overseas Highway across the Florida Keys. Abroad, try Australia's Great Ocean Road, Iceland's Ring "
                 "Road or Italy's Amalfi Coast."],
     "ask": "Which part of the country are you in?"},
    {"id": "transport.driving.city_parking",
     "any": ["parking", "park my car", "parking spot", "parking spots", "parking space", "parking spaces", "place to park",
             "where to park", "find parking", "find a spot", "spot to park", "park downtown", "park in the city"],
     "also": [["downtown", "city center", "city centre", "in the city", "in town", "midtown", "the city", "busy city",
               "concert", "game", "stadium", "event"]],
     "not": ["airport", "mall", "hill", "parallel", "tight", "back into", "ticket", "fine", "tickets", "fines", "hospital",
             "apartment", "garage door", "rental", "disabled", "handicap*", "bike", "bikes", "park and ride",
             "amusement park", "theme park", "national park", "dog park"],
     "answers": ["In a busy downtown, book a garage ahead in an app like SpotHero or ParkWhiz, which is often cheaper than "
                 "the drive-up rate, or use the city's parking app to find and pay for street meters. Arriving before "
                 "9 a.m. or after the evening rush makes it far easier, and parking a few blocks out, or at a park and "
                 "ride, and walking in saves money."],
     "ask": ""},
]
