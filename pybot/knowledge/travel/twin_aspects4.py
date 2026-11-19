"""Other aspects of the everyday travel topics, round 4 (task #296): what a wellness retreat day looks
like, kids at a science museum, zip line limits, adventures for people afraid of heights, snorkeling
as a weak swimmer, checking a vacation rental before booking and when it isn't as listed, rental-car
fuel options, the walk-around before driving off and renting with a debit card, resort fees, finding
a tour guide, tipping on free walking tours, planned versus free days, tracking trip spending, street
food, a travel first-aid kit, post-trip blues, pushy street vendors and learning a few phrases.

Each of these got another topic's reply on main (a first day at work, the beach packing list, photo
tips, smoke odor at home), so most need no weight; the rental-car asks beat car_rental's general
cells at 0.76 with one."""

_RENTAL_HOME = ["vacation rental", "vacation rentals", "beach house", "rental house", "airbnb", "airbnbs", "vrbo",
                "cabin rental", "lake house", "holiday rental", "holiday let", "villa", "rental property", "cottage",
                "the rental", "our rental", "my rental", "the listing", "listing"]

_CAR = ["rental car", "rental cars", "rent a car", "renting a car", "rented a car", "car rental", "car hire",
        "hire car", "hertz", "avis", "enterprise", "sixt", "budget rental", "alamo", "national car"]

_TRIP = ["trip", "trips", "travel", "traveling", "travelling", "vacation", "holiday", "abroad", "overseas",
         "backpacking", "visiting", "visit", "tour", "touring"]

ENTRIES = [
    {"id": "travel.retreat.what_to_expect",
     "any": ["wellness retreat", "wellness retreats", "yoga retreat", "yoga retreats", "meditation retreat",
             "health retreat", "spa retreat", "detox retreat", "mindfulness retreat", "retreat"],
     "also": [["expect", "first day", "first time", "what happens", "what is it like", "typical day", "schedule",
               "never been", "nervous", "a day like", "do all day"]],
     "not": ["pack", "packing", "bring", "wear", "worth", "cost", "price", "silent", "company retreat",
             "work retreat", "team retreat", "corporate", "church", "military", "glacier", "staff retreat",
             "writing retreat"],
     "answers": ["Expect a gentle, structured day: an orientation or welcome circle on arrival, then a rhythm of "
                 "morning yoga or meditation, healthy meals at set times, a workshop, hike or treatment, free time to "
                 "rest, and a calm evening session. Most retreats ask you to cut back on phones, alcohol and caffeine, "
                 "and everything beyond the core schedule is optional, so join in at your own pace."],
     "ask": ""},
    {"id": "travel.kids.science_museum",
     "any": ["science museum", "science museums", "science center", "science centre", "science centers",
             "children's museum", "childrens museum", "natural history museum", "discovery center",
             "air and space museum", "aquarium", "planetarium"],
     "also": [["engaged", "interested", "entertained", "bored", "boredom", "keep them", "fun", "excited",
               "attention", "get the most", "make the most", "enjoy"],
              ["kid", "kids", "child", "children", "toddler", "toddlers", "son", "daughter", "little ones",
               "year old", "year olds", "grandkids", "grandchildren"]],
     "not": ["teen", "teens", "teenage", "teenagers", "fort", "castle", "historic", "art museum", "job", "work"],
     "answers": ["Let them steer: have each child pick two or three exhibits from the map instead of trying to see "
                 "everything, and head first to the hands-on areas and the live demos or planetarium shows, which "
                 "most science museums run on a schedule. Give them a mission, like finding five animals or the "
                 "strangest machine, keep it to about two hours with a snack break, and end with the gift shop or a "
                 "treat."],
     "ask": ""},
    {"id": "travel.adventure.zip_line_limits",
     "any": ["zip line", "zip lines", "zip lining", "zipline", "ziplines", "ziplining", "zip liner", "zip tour"],
     "also": [["weight", "weight limit", "weigh", "pounds", "lbs", "kg", "age", "how old", "minimum", "limit",
               "limits", "too heavy", "overweight", "plus size", "requirements", "wear", "what to wear", "kids",
               "child", "children", "year old"]],
     "not": ["bag", "jacket", "zipper", "sewing", "backyard", "build", "install", "diy"],
     "answers": ["Most zip line courses take riders from about 70 to 250 or 275 pounds (30 to 125 kg) and from age 7 "
                 "to 10, and many weigh you at check-in, so check the operator's site before you book. Wear "
                 "closed-toe shoes and clothes that fit under a harness, tie back long hair, and leave loose items in "
                 "a locker. You're clipped in the whole time, and on most lines a guide or an automatic brake slows "
                 "you at the end."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.adventure.afraid_of_heights",
     "any": ["afraid of heights", "scared of heights", "fear of heights", "terrified of heights", "hate heights",
             "heights scare me", "not good with heights", "acrophobia"],
     "also": [["adventure", "adventures", "adventurous", "thrill", "thrills", "exciting", "activities", "activity",
               "something fun", "try something", "bucket list", "adrenaline"]],
     "answers": ["Plenty of adventures stay low or go under water: white-water rafting, sea kayaking, snorkeling or a "
                 "first scuba dive, surfing lessons, caving, horseback riding or a canyon hike. If you'd like to test "
                 "your nerves gently, try a short, low zip line or a guided via ferrata, where you're clipped to the "
                 "rock the whole way."],
     "ask": ""},
    {"id": "travel.snorkel.non_swimmer",
     "any": ["snorkel", "snorkeling", "snorkelling", "snorkel tour", "snorkeling tour"],
     "also": [["swim", "swimmer", "swimming", "swimmers"],
              ["know how to", "need to", "have to", "can not swim", "not swim", "non swimmer", "weak swimmer",
               "not a strong", "not a good", "bad swimmer", "poor swimmer", "strong swimmer", "good swimmer"]],
     "answers": ["You don't need to be a strong swimmer, just comfortable in the water. Wear a snorkel vest or life "
                 "jacket, which most tour boats lend for free, so you float without effort, and start in calm, "
                 "shallow water where you can stand. Practice breathing through the snorkel with your face in the "
                 "water for a minute first, and stay close to a guide or a buddy."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.rental.check_before_booking",
     "any": ["before booking", "before we book", "before i book", "before booking it", "before we sign",
             "check before", "look for", "red flags", "what to look for", "watch out for", "things to check",
             "what should we check", "what should i check", "what to check"],
     "also": [_RENTAL_HOME],
     "not": ["scam", "scams", "cleaning fee", "deposit", "long term", "lease", "landlord", "apartment hunting",
             "roommate", "car", "job", "investment", "buy", "buying"],
     "answers": ["Read the recent reviews, not just the rating, and check the map so 'beachfront' really means on the "
                 "sand. Confirm the bed setup, parking, air conditioning, Wi-Fi and what's supplied, like towels, "
                 "linens and beach gear, and compare the total with cleaning, service and pet fees included. Book "
                 "and pay only through the platform, and read the cancellation policy and house rules, such as "
                 "quiet hours and guest limits."],
     "ask": ""},
    {"id": "travel.rental.not_as_described",
     "any": ["does not look like the photos", "does not look like the pictures", "doesn't look like the photos",
             "not like the photos", "not like the pictures", "not as described", "not what was advertised",
             "different from the photos", "different from the listing", "nothing like the pictures",
             "nothing like the photos", "nothing like the listing", "misleading photos", "looks nothing like",
             "not as advertised", "does not match the listing", "does not match the photos", "not match the listing"],
     "also": [_RENTAL_HOME + ["rental", "place", "apartment", "house", "condo"]],
     "not": ["car", "dress", "clothes", "shirt", "shoes", "dating", "profile", "food", "hair", "order", "package"],
     "answers": ["Photograph and film every problem right away, then message the host through the app so there's a "
                 "written record, and give them a short chance to fix it. If they can't, contact the platform's "
                 "support within a day of check-in: Airbnb and Vrbo can rebook you or refund you when a place is "
                 "seriously different from the listing, but only if you report it quickly instead of staying on for "
                 "days first."],
     "ask": ""},
    {"id": "travel.car_rental.prepay_fuel",
     "any": ["prepay for gas", "prepay gas", "prepaid gas", "prepaid fuel", "prepay fuel", "prepay for fuel",
             "fuel option", "fuel options", "fuel policy", "fuel purchase option", "full to full", "return it full",
             "return the car full", "refuel", "fill up the tank", "fill the tank", "gas tank", "tank of gas",
             "fuel service option", "return it empty"],
     "also": [_CAR + ["rental", "rent", "renting", "rented"]],
     "answers": ["Usually not: the prepaid tank is priced near local pump prices, but you pay for a full tank and get "
                 "nothing back for what's left, so it only pays off if you'll return it nearly empty, say before a "
                 "dawn flight. Otherwise choose full-to-full, fill up within a few miles of the drop-off and keep the "
                 "receipt, since letting the company refuel it costs about double the pump price."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.car_rental.inspect_car",
     "any": ["before driving", "before i drive", "before you drive", "before we drive", "before leaving the lot",
             "off the lot", "pick up the car", "picking up the car", "pick up a rental", "picking up a rental",
             "inspect", "inspection", "check the car", "walk around", "scratches", "dents", "existing damage",
             "pre existing damage", "photos of the car", "video of the car"],
     "also": [_CAR + ["rental", "rented car"]],
     "not": ["insurance", "credit card", "debit card", "gas", "fuel", "young driver", "apartment", "house", "move in",
             "moving in", "lease", "equipment", "i damaged", "accident", "crash", "i scratched", "dented it",
             "scratched it", "charged me", "returned", "buy", "buying", "used car"],
     "answers": ["Walk around the car with the agent's damage sheet and film a slow video of every side, the wheels, "
                 "the windshield and the interior, then point out any scratch or chip that isn't marked before you "
                 "leave. Check that the fuel level and mileage match the contract, the A/C and lights work, and the "
                 "spare tire and jack are there. Film it again when you return it."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.car_rental.debit_card",
     "any": ["debit card", "debit cards", "without a credit card", "no credit card", "do not have a credit card",
             "with a debit", "only have a debit"],
     "also": [_CAR + ["rental", "rent"]],
     "not": ["apartment", "house", "landlord", "lease", "hotel", "airbnb", "scooter", "bike", "equipment", "tools"],
     "answers": ["Often yes, with conditions: Enterprise, Hertz, Avis and most big US companies take debit cards at "
                 "airport and city branches, but they may run a credit check, ask for a return flight itinerary, hold "
                 "a few hundred dollars that takes days to come back, and limit you to standard cars. Some branches "
                 "and premium cars are credit-card only, so call the exact location before you book."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.hotel.resort_fee",
     "any": ["resort fee", "resort fees", "destination fee", "destination fees", "facility fee", "facility fees",
             "amenity fee", "amenity fees", "urban fee", "mandatory fee", "mandatory fees", "hidden hotel fees"],
     "answers": ["A resort fee is a mandatory nightly charge, often $25 to $50 in Las Vegas, Hawaii and Florida, that "
                 "hotels add for Wi-Fi, the pool or the gym whether you use them or not. You usually can't refuse it "
                 "at checkout, but since 2025 US hotels must include it in the price they show up front, so compare "
                 "totals, and some chains waive it on award stays booked with points."],
     "ask": "",
     "weight": 0.2},
    {"id": "travel.tours.find_guide",
     "any": ["tour guide", "tour guides", "local guide", "local guides", "private guide", "private guides",
             "private tour", "private tours", "city guide", "guided tour", "guided tours"],
     "also": [["find", "finding", "hire", "hiring", "choose", "pick", "good one", "reliable", "trust", "book a",
               "how do i get", "recommend"]],
     "not": ["fishing", "hunting", "climbing", "safari", "museum", "become", "becoming", "job", "career", "salary",
             "tip", "tipping", "free walking"],
     "answers": ["Look on Tripadvisor, GetYourGuide or Viator for guides with many recent, detailed reviews, or ask "
                 "your hotel or the local tourist office, which often keep a list of licensed guides. For a private "
                 "guide, message a few and pick the one who asks about your interests, and check they're licensed "
                 "where that's required, as at the big sites in Rome or Athens. A free walking tour is a cheap way to "
                 "find a guide you like."],
     "ask": ""},
    {"id": "travel.tours.free_walking_tip",
     "any": ["free walking tour", "free walking tours", "free tour", "free tours", "tip based tour",
             "tip based tours", "pay what you want tour", "walking tour", "walking tours"],
     "also": [["tip", "tipping", "how much", "really free", "pay", "catch", "give the guide", "expected"]],
     "answers": ["They're free to join, but the guides work for tips and often pay the company a fee per guest, so "
                 "plan on about $10 to $20 (or €10 to €15) per person for a two-hour tour, more if it was great and "
                 "less in cheaper countries. Bring cash, since many guides can't take cards, though some accept a "
                 "payment app."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.planning.leave_free_time",
     "any": ["spontaneity", "spontaneous", "go with the flow", "wing it", "leave room", "leave some room",
             "free time", "unplanned", "plan every day", "plan everything", "plan each day", "every minute",
             "overplan", "over plan", "overplanning", "over planning", "unscheduled", "downtime"],
     "also": [["trip", "vacation", "holiday", "travel", "itinerary", "travelling", "traveling", "honeymoon"]],
     "not": ["work", "job", "wedding planning", "party", "baby", "date night", "kids schedule", "school"],
     "answers": ["Plan the skeleton and leave the rest loose: book where you'll sleep, any timed tickets that sell "
                 "out and one main thing per day, then keep afternoons or every third day open for whatever you "
                 "discover. A short list of nearby backup ideas makes free time feel like a choice, not a gap."],
     "ask": ""},
    {"id": "travel.money.track_spending",
     "any": ["track expenses", "track my expenses", "track our expenses", "keep track of expenses",
             "keep track of spending", "keep track of my spending", "keep track of what we spend", "track spending",
             "track my spending", "track our spending", "travel expenses", "trip expenses", "expense tracker",
             "budget app", "track costs", "keep track of costs", "keep track of travel expenses"],
     "also": [_TRIP],
     "not": ["work", "business", "reimburse", "reimbursement", "tax", "taxes", "deduct", "company", "employer"],
     "answers": ["Use an app built for it: Trail Wallet or TravelSpend log each purchase in the local currency and "
                 "convert it against a daily budget, and Splitwise handles costs shared with friends. Paying mostly "
                 "with one card that has no foreign transaction fees gives you an automatic record, and a two-minute "
                 "check each evening catches overspending early."],
     "ask": ""},
    {"id": "travel.health.street_food",
     "any": ["street food", "street foods", "street vendor food", "food stalls", "food stall", "night market",
             "night markets", "hawker", "hawker centre", "hawker center", "food carts", "food cart"],
     "also": [["sick", "ill", "safe", "safely", "food poisoning", "stomach", "upset", "diarrhea", "avoid", "risk",
               "careful", "traveler's diarrhea", "bug"]],
     "answers": ["Eat where locals queue, since high turnover means fresh food, and pick dishes cooked hot in front of "
                 "you rather than ones that have been sitting out. Where tap water isn't safe, skip raw salads, fruit "
                 "you didn't peel, ice and sauces left in the sun, and clean your hands before you eat. Pack oral "
                 "rehydration salts and an antidiarrheal like loperamide, just in case."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.health.first_aid_kit",
     "any": ["first aid kit", "first-aid kit", "medical kit", "med kit", "medicine kit", "first aid supplies",
             "medicines to pack", "medicine to pack", "medications to pack", "medicine to bring",
             "medicines to bring", "medications to bring", "medicines should i bring", "medicine should i bring",
             "medications should i bring", "medicines should i pack", "medicine should i pack",
             "medications should i pack", "what medicine", "what medicines", "what medications", "which medicines"],
     "also": [_TRIP + ["road trip", "flight", "cruise", "pack", "packing"]],
     "not": ["dog", "dogs", "cat", "cats", "pet", "pets", "horse", "car kit", "home", "office", "school"],
     "answers": ["Pack bandages and blister plasters, antiseptic wipes, pain relievers like ibuprofen and "
                 "acetaminophen, an antihistamine, antidiarrheal tablets and rehydration salts, motion-sickness pills, "
                 "hydrocortisone cream, tweezers and small scissors. Add your prescriptions in their labeled bottles "
                 "with a few spare days' worth, plus sunscreen and insect repellent."],
     "ask": "",
     "weight": 0.1},
    {"id": "travel.feelings.post_trip_blues",
     "any": ["post vacation", "post-vacation", "post holiday", "post-holiday", "back from vacation",
             "back from my trip", "back from a trip", "back from our trip", "after vacation", "after a trip",
             "after my trip", "after our trip", "after the trip", "after traveling", "after travelling",
             "after holiday", "after my vacation", "after our vacation", "vacation blues", "holiday blues",
             "travel blues", "post travel", "post-travel", "since i got back", "since we got back"],
     "also": [["down", "sad", "blue", "blues", "depressed", "low", "empty", "funk", "slump", "miserable",
               "unmotivated", "hard to get back", "normal life", "back to reality", "bummed", "depression"]],
     "not": ["jet lag", "sick", "fever", "laundry", "unpack", "photos", "souvenirs", "covid", "pain", "injury",
             "weight", "gained"],
     "answers": ["Yes, post-vacation blues are very common, and they usually lift within a week or two as your routine "
                 "settles. Ease back in: leave a buffer day before work, plan something small to look forward to, "
                 "like a dinner out or a weekend trip, and keep one habit from the trip, such as morning walks or "
                 "cooking a dish you loved. Sorting your photos or sketching the next trip helps too."],
     "ask": ""},
    {"id": "travel.vendors.say_no",
     "any": ["street vendors", "street vendor", "vendors", "touts", "hawkers", "pushy sellers", "aggressive sellers",
             "pushy vendors", "aggressive vendors", "hustlers", "souvenir sellers", "people selling", "sellers"],
     "also": [["say no", "turn down", "decline", "refuse", "get rid of", "avoid", "handle", "deal with", "ignore",
               "polite", "politely", "leave me alone", "go away", "pushy", "aggressive"]],
     "not": ["license", "permit", "become", "start", "my booth", "my stall", "my business", "farmers market vendor",
             "wedding vendors", "vendor list", "software", "supplier", "suppliers", "invoice", "contract"],
     "answers": ["A smile, a firm 'no, thank you' (learn it in the local language) and a hand on your chest, then keep "
                 "walking, works almost everywhere: stopping or asking a price signals interest. Don't accept "
                 "'free' gifts like bracelets, flowers or a photo with an animal, since payment follows, and if "
                 "someone keeps following you, step into a shop or café."],
     "ask": ""},
    {"id": "travel.language.few_phrases",
     "any": ["learn a few words", "learn some words", "learn a few phrases", "learn some phrases", "basic phrases",
             "a few words", "local language", "learn the language", "learning the language", "few phrases",
             "speak the language", "know the language"],
     "also": [_TRIP + ["before i go", "before we go"],
              ["worth", "should i", "need to", "do i need", "important", "help", "matter", "bother", "is it rude",
               "which words", "which phrases", "what phrases", "what words"]],
     "not": ["fluent", "fluently", "move", "moving", "job", "work visa", "citizenship", "school", "class",
             "duolingo streak"],
     "answers": ["Yes: hello, please, thank you, excuse me, sorry and 'do you speak English?' take one evening to learn "
                 "and change how people treat you, since locals warm up fast when you try. Add numbers to ten, 'how "
                 "much?' and 'the bill, please', and download your translation app's offline pack for everything "
                 "else."],
     "ask": ""},
]
