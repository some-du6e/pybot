"""Outing asks that fell back or got the wrong facet in the round-4 sweep (task #669): park tickets
(online or at the gate, seniors, re-entry, Halloween event tickets, the park app), water parks (what
to wear, non-swimmers, glasses, pregnancy), concert crews (green room, load-in, the sound engineer,
roadie jobs, meet-and-greet nerves), ticket timing and dynamic pricing, festivals (camping or a hotel,
kids, glamping, food vendors, allergies) and live theater (eating in your seat, giving actors notes,
the Scottish play, when women started acting). Each entry needs its own ask words plus the place, so
a park, band or show name alone never fires."""

_PARK = ["amusement park*", "theme park*", "park", "parks", "disney*", "disneyland", "magic kingdom", "epcot",
         "universal", "universal studios", "six flags", "cedar point", "busch gardens", "seaworld", "legoland",
         "knott's", "knotts", "dollywood", "kings island", "carowinds", "hersheypark", "kennywood",
         "silver dollar city", "water park*", "waterpark*", "park's", "parks'"]
_NOT_PARK = ["national park*", "state park*", "dog park*", "skate park*", "car park*", "trampoline park*",
             "ballpark", "park ranger*", "parking garage"]
_WATER = ["water park*", "waterpark*", "water slide*", "waterslide*", "lazy river", "wave pool*", "typhoon lagoon",
          "blizzard beach", "volcano bay", "aquatica", "hurricane harbor", "great wolf lodge", "kalahari",
          "schlitterbahn", "wet n wild"]
_FEST = ["festival*", "fest", "glastonbury", "coachella", "tomorrowland", "bonnaroo", "lollapalooza", "primavera",
         "roskilde", "sziget", "lowlands", "electric forest", "edc", "outside lands", "governors ball"]
_LIVE_THEATER = ["broadway", "west end", "a play", "the play", "a musical", "the musical", "musicals", "opera",
                 "ballet", "playhouse", "live theater", "live theatre", "intermission", "interval", "off broadway",
                 "matinee", "the performance"]

ENTRIES = [
    {"id": "ent.asks.park_online_vs_gate",
     "any": ["online", "at the gate", "at the door", "at the entrance", "on the day", "in advance", "ahead of time",
             "box office", "ticket booth", "ticket window", "in person"],
     "also": [["ticket*", "admission", "entry", "pass", "passes"], _PARK,
              ["cheaper", "cheapest", "save", "saving", "savings", "discount*", "price", "prices", "cost", "costs",
               "more expensive", "less expensive", "better", "worth"]],
     "not": _NOT_PARK + ["concert*", "movie*", "flight*", "museum*", "broadway", "zoo"],
     "weight": 0.1,
     "answers": ["Online is almost always cheaper: buying on the park's website ahead of time usually saves $10 to $30 a "
                 "ticket over the gate price, and parks like Six Flags and Cedar Point discount date-specific tickets "
                 "bought days or weeks ahead even more. You also skip the ticket line, and busy days can sell out. For "
                 "a family, check AAA, Costco, your employer's perks site or authorized sellers like Undercover Tourist "
                 "before you buy."],
     "ask": ""},
    {"id": "ent.asks.park_senior_discount",
     "any": ["senior*", "over 60", "over 62", "over 65", "retiree*", "retired", "pensioner*", "elderly",
             "older adult*", "65 year old", "70 year old", "grandparents", "aarp", "in their 60s", "in their 70s",
             "in their sixties", "in their seventies", "elderly parents"],
     "also": [["discount*", "cheaper", "deal*", "reduced", "price*", "ticket*", "free", "cost*", "rate*"], _PARK],
     "not": _NOT_PARK + ["high school", "senior year", "grad night", "senior trip", "prom", "wheelchair*",
                         "scooter*", "rides for"],
     "weight": 0.15,
     "answers": ["Some do, mostly regional parks: Cedar Point, Kings Island, Knott's Berry Farm and Dollywood have sold "
                 "cheaper senior tickets, often for guests 62 and older and close to the child price. Disney, Universal "
                 "and SeaWorld don't, since they only price kids and adults, though AAA, Costco and online date "
                 "deals still help. Check the park's ticket page and bring ID that shows your age."],
     "ask": ""},
    {"id": "ent.asks.park_reentry",
     "any": ["re enter", "reenter", "re entry", "reentry", "come back in", "get back in", "go back in",
             "leave and come back", "leave and return", "leave the park", "leave for lunch", "come back later",
             "hand stamp", "stamp my hand", "stamp our hands", "in and out privileges", "readmission", "re admission"],
     "also": [_PARK],
     "not": _NOT_PARK + ["concert*", "festival*", "stadium", "airport", "museum*", "lost"],
     "weight": 0.2,
     "answers": ["Usually yes: at most parks you get your hand stamped or just keep your ticket or wristband when you "
                 "exit, and it gets you back in the same day, so a midday break at your car or hotel is easy. Disney "
                 "and Universal let you leave and come back any time on a same-day ticket. A few water parks and "
                 "smaller parks don't allow re-entry, so ask at the exit gate before you go."],
     "ask": ""},
    {"id": "ent.asks.halloween_event_ticket",
     "any": ["halloween horror nights", "hhn", "fright fest", "scary farm", "howl o scream", "halloweekends",
             "not so scary", "oogie boogie", "boo bash", "halloween event*", "halloween night*", "halloween party",
             "halloween parties", "haunt night*", "haunted house*"],
     "also": [["separate ticket*", "separate admission", "extra ticket*", "own ticket", "included", "include",
               "includes", "extra cost", "cost extra", "costs extra", "pay extra", "additional", "upcharge",
               "regular ticket*", "regular admission", "day ticket*", "season pass*", "same ticket", "separate",
               "extra"],
              ["ticket*", "admission", "pass", "passes", "entry", "cost*", "price*", "pay"],
              _PARK + ["universal's", "knott's", "halloween horror nights", "hhn", "fright fest", "scary farm",
                       "howl o scream", "halloweekends", "not so scary", "oogie boogie", "boo bash"]],
     "not": _NOT_PARK + ["scary for", "too scary", "kids", "costume*", "school", "office", "church",
                         "trunk or treat"],
     "weight": 0.2,
     "answers": ["Usually it's a separate ticket. Universal's Halloween Horror Nights, Knott's Scary Farm, Busch Gardens' "
                 "Howl-O-Scream and Disney's Halloween parties run after day guests leave and need their own ticket, "
                 "often $50 to $150 or more. Six Flags Fright Fest and Cedar Point's HalloWeekends are the exception: "
                 "they're included with a regular ticket or season pass, with only some extras, like haunted house "
                 "fast lanes, costing more. Popular nights sell out, so buy ahead."],
     "ask": ""},
    {"id": "ent.asks.park_app",
     "any": ["app", "apps", "my disney experience", "disneyland app", "park app", "park's app"],
     "also": [_PARK, ["worth", "download*", "need", "should i", "use", "useful", "help*", "paper map", "map", "maps",
                      "wait time*", "good for"]],
     "not": _NOT_PARK + ["ticket app", "parking app", "pay", "buy tickets", "refund"],
     "weight": 0.2,
     "answers": ["Download it: the official park app is the most useful thing you can bring, with live ride wait times, "
                 "a map that shows where you are, show times, mobile food ordering and, at Disney and Universal, "
                 "Lightning Lane or Express bookings. Grab a paper map at the entrance as a backup and pack a portable "
                 "charger, since the app drains your battery fast."],
     "ask": ""},
    {"id": "ent.asks.water_park_wear",
     "any": ["wear", "wearing", "bring", "pack", "packing", "what to take", "what should i take", "outfit*",
             "swimsuit*", "bathing suit*", "clothes", "clothing"],
     "also": [_WATER],
     "not": ["glasses", "eyeglasses", "contacts", "contact lens*", "pregnan*", "food", "snack*", "lunch", "cooler",
             "drinks", "jewelry", "wig", "makeup"],
     "weight": 0.2,
     "answers": ["Wear a swimsuit with no metal studs, zippers or buckles, since many slides ban them, a rash guard if you "
                 "burn easily, and flip-flops or water shoes for hot pavement and stairs. Pack waterproof sunscreen, a "
                 "towel, a waterproof phone pouch, goggles for the wave pool, a refillable water bottle if allowed and "
                 "dry clothes for the ride home; a locker keeps the rest safe. Little ones need swim diapers."],
     "ask": ""},
    {"id": "ent.asks.water_park_non_swimmer",
     "any": ["can not swim", "cannot swim", "can not really swim", "can not swim well", "not really swim",
             "do not swim", "not a swimmer", "barely swim", "not a strong swimmer", "not a good swimmer", "weak swimmer",
             "non swimmer*", "nonswimmer*", "do not know how to swim", "never learned to swim", "bad swimmer",
             "poor swimmer", "afraid of water", "scared of water", "afraid of the water", "scared of the water",
             "not swim"],
     "also": [_WATER, ["safe", "okay", "ok", "fun", "enjoy", "still", "go", "ride*", "should i", "can i", "worth",
                       "anything"]],
     "weight": 0.2,
     "answers": ["Yes: lots of non-swimmers love water parks. The lazy river, raft and tube rides and most body slides end "
                 "in shallow splash pools you can stand up in, and lifeguards watch every pool. Borrow a free life "
                 "jacket (most parks lend them), stay in the wave pool's shallow end, and read the depth sign and rider "
                 "rules at each ride, since a few drop into deeper water."],
     "ask": ""},
    {"id": "ent.asks.water_park_glasses",
     "any": ["glasses", "eyeglasses", "spectacles", "contacts", "contact lens*", "prescription goggles"],
     "also": [_WATER + ["slides", "slide"]],
     "not": ["sunglasses for", "drinking glasses", "glass bottle*"],
     "weight": 0.2,
     "answers": ["Take them off for the slides: nearly every water park makes you remove glasses, and they rarely survive a "
                 "splashdown. Leave them in a locker or with someone in your group, wear a strap like Croakies on the "
                 "lazy river and in the wave pool, or get prescription swim goggles for the pools. Daily contact lenses "
                 "work too if you keep your eyes shut on drops and splashes, so bring a spare pair."],
     "ask": ""},
    {"id": "ent.asks.water_park_pregnancy",
     "any": ["pregnan*", "expecting", "months along", "weeks along", "trimester", "baby bump"],
     "also": [_WATER + ["slides", "water rides"]],
     "weight": 0.2,
     "answers": ["It's best to skip the slides: almost every water park bars pregnant guests from slides and raft rides "
                 "because of the sudden drops, jolts and hard splashdowns. The lazy river, calm pools and splash areas "
                 "are usually fine, but stay out of strong wave pools, drink plenty of water, rest in the shade so you "
                 "don't overheat, and check with your doctor or midwife first."],
     "ask": ""},
    {"id": "ent.asks.green_room",
     "any": ["green room*", "greenroom*"],
     "weight": 0.2,
     "answers": ["A green room is the backstage lounge where performers wait and relax before and after a show: usually "
                 "couches, drinks and snacks from the artist's rider, mirrors, a bathroom and often a screen showing the "
                 "stage, and TV studios have them for talk-show guests too. It's rarely green; the name goes back to "
                 "1600s English theaters, and one theory is that the rooms were painted green to rest actors' eyes "
                 "after the bright stage lights."],
     "ask": ""},
    {"id": "ent.asks.stage_load_in",
     "any": ["set up", "setup", "build the stage", "building the stage", "load in", "load out", "put up the stage",
             "build a stage", "assemble", "tear down", "take down", "pack up"],
     "also": [["stage", "stages", "concert*", "tour", "tours", "arena*", "stadium*", "the show", "a show"],
              ["how long", "how many hours", "how many days", "how quickly", "how fast", "how much time"]],
     "not": ["tent*", "drum*", "tv", "projector", "camp*", "home theater", "speaker*", "booth", "stall"],
     "weight": 0.15,
     "answers": ["For a big arena show, the crew loads in early in the morning and has the stage, lights and sound built "
                 "in about 8 to 12 hours, then tears it all down in 3 to 5 hours after the encore so the trucks can drive "
                 "overnight to the next city. Stadium stages take several days to build, so the biggest tours carry two "
                 "or three identical steel structures that leapfrog ahead of the band."],
     "ask": ""},
    {"id": "ent.asks.sound_engineer",
     "any": ["sound engineer*", "sound guy*", "sound tech*", "sound person", "front of house", "foh", "mixing desk",
             "soundboard", "sound board", "audio engineer*", "mixing engineer*", "monitor engineer*", "sound desk",
             "sound booth"],
     "also": [["do", "does", "job", "role", "work", "doing", "control", "what is"]],
     "not": ["podcast*", "home studio", "recording studio", "become", "career", "degree", "school", "best spot",
             "best place", "stand", "best sound engineer*", "famous", "history", "greatest"],
     "weight": 0.15,
     "answers": ["The front-of-house engineer at the desk mixes everything the crowd hears, live: balancing each "
                 "instrument and voice, riding the vocal level so it sits on top, adding effects like reverb and delay, "
                 "and adjusting the EQ as the room fills with people and the sound changes. A separate monitor engineer, "
                 "usually at the side of the stage, mixes what each musician hears in their in-ear monitors or wedges."],
     "ask": ""},
    {"id": "ent.asks.become_roadie",
     "any": ["roadie*", "stagehand*", "stage hand*", "concert crew", "tour crew", "touring crew", "road crew",
             "crew for a band", "work on tour", "work for a band", "work at concerts", "guitar tech*", "lighting tech*",
             "concert rigger*"],
     "also": [["become", "becoming", "get a job", "get into", "start", "how do i", "how do people", "how did",
               "how can i", "career", "apply", "hired", "work as", "jobs"],
              ["band", "bands", "concert*", "tour", "touring", "music", "artist*", "musician*", "show*", "roadie*",
               "stagehand*", "crew"]],
     "weight": 0.2,
     "answers": ["Most roadies start local: they work as stagehands at arenas and theaters, often through the IATSE union "
                 "or an event-staffing company, help local bands load in, or learn sound, lighting or rigging at a trade "
                 "school or community college. Touring jobs come through contacts, so be reliable, learn one specialty "
                 "well, like guitar tech, monitors or lighting, and tell crew chiefs you want to go on the road."],
     "ask": ""},
    {"id": "ent.asks.meet_greet_nerves",
     "any": ["what should i say", "what do i say", "what to say", "what can i say", "what should i bring",
             "what to bring", "nervous", "how should i act", "what should i do"],
     "also": [["meet and greet*", "meet & greet", "meet n greet", "meeting my favorite", "meet my favorite",
               "meet the band", "meeting the band", "meet them backstage", "meet the cast", "meeting the cast"]],
     "not": ["stage door", "date", "parents", "in laws", "boss", "interview"],
     "weight": 0.15,
     "answers": ["Keep it short and sincere: say hi, tell them one specific thing, like the song that got you through a "
                 "hard year or the first show you saw, and thank them. You'll usually get 30 seconds to a minute, so "
                 "decide your one line and your photo pose ahead, have anything you want signed ready with a pen, and "
                 "don't worry about nerves; artists meet nervous fans every night and love hearing what their music "
                 "means."],
     "ask": ""},
    {"id": "ent.asks.ticket_price_timing",
     "any": ["prices drop", "price drop*", "prices go down", "price go down", "prices come down", "get cheaper",
             "gets cheaper", "wait to buy", "closer to the date", "closer to the show", "closer to the concert",
             "last minute", "day of the show", "day of the concert", "prices fall"],
     "also": [["ticket*"], ["concert*", "show", "shows", "gig", "gigs", "tour", "festival*", "band", "artist", "event*",
                            "stubhub", "seatgeek", "ticketmaster"]],
     "not": ["broadway", "musical*", "flight*", "train*", "hotel*", "lottery", "rush"],
     "weight": 0.15,
     "answers": ["Sometimes: for shows that haven't sold out, resale prices on StubHub, SeatGeek and Vivid Seats often "
                 "fall in the last day or two as sellers try to unload them, and the box office can release extra seats "
                 "near the date. For in-demand tours prices usually climb instead, so buy early from the official "
                 "seller. A middle path is a price alert on a resale app, checked in the final week."],
     "ask": ""},
    {"id": "ent.asks.dynamic_pricing",
     "any": ["dynamic pricing", "dynamic price*", "surge pricing", "platinum ticket*", "official platinum",
             "demand pricing", "demand based pricing"],
     "weight": 0.2,
     "answers": ["Dynamic pricing means Ticketmaster raises prices automatically while lots of people are trying to buy, "
                 "the way airlines and Uber do, so the same seat can cost $90 at 10 a.m. and $400 a few minutes later; "
                 "'Official Platinum' seats are regular seats sold that way. The artist and promoter choose to use it, "
                 "and fees add more on top. To dodge the spikes, join every presale, buy standard tickets right at the "
                 "on-sale time and check again near the date."],
     "ask": ""},
    {"id": "ent.asks.virtual_concert_at_home",
     "any": ["feel like", "feel more like", "more like the real", "more like a real", "feel real", "more immersive",
             "more fun", "make it special", "at home", "like being there"],
     "also": [["virtual concert*", "livestream*", "live stream*", "livestreamed concert*", "streamed concert*",
               "online concert*", "concert stream*", "virtual show*", "virtual gig*", "streaming concert*"]],
     "not": ["host", "my band", "we want to stream", "set up a livestream", "camera", "free"],
     "weight": 0.15,
     "answers": ["Treat it like a night out: put it on your biggest screen, connect a soundbar or good headphones, dim the "
                 "lights, silence your phone and clear some space to dance. Wear the band's shirt, make drinks and "
                 "snacks, invite a few friends or join the live chat, and watch at the scheduled start rather than the "
                 "replay, so you're sharing it with the crowd in real time."],
     "ask": ""},
    {"id": "ent.asks.festival_camp_or_hotel",
     "any": ["hotel*", "airbnb*", "air bnb", "accommodation*", "off site", "offsite", "hostel*", "stay nearby",
             "rent a room"],
     "also": [_FEST, ["camp", "camping", "campsite*", "campground*", "tent*", "glamping", "on site", "onsite"]],
     "not": ["food festival*", "film festival*"],
     "weight": 0.15,
     "answers": ["Camping is cheaper and keeps you in the middle of everything, with no daily commute and late nights "
                 "around the tents, but you trade away sleep, showers and a real bathroom. A hotel or Airbnb means proper "
                 "rest and a hot shower, but rooms near festival dates are pricey, book up early and add a shuttle or "
                 "taxi each day, often with long queues at night. Glamping is the middle ground: a ready-pitched tent "
                 "with a real bed on site."],
     "ask": ""},
    {"id": "ent.asks.festival_with_kids",
     "any": ["kid", "kids", "child", "children", "toddler*", "baby", "babies", "my son", "my daughter", "year old",
             "family", "families"],
     "also": [["music festival*", "festival*", "glastonbury", "bonnaroo", "lollapalooza"],
              ["take", "taking", "bring", "bringing", "safe", "fun", "family friendly", "kid friendly", "allowed",
               "tips", "how do", "what do", "need"]],
     "not": ["teen*", "13 year old", "14 year old", "15 year old", "16 year old", "17 year old", "without an adult",
             "alone", "by herself", "by himself", "food festival*", "film festival*", "book festival*",
             "christmas", "diwali", "holi", "lantern", "mid autumn", "festival of"],
     "weight": 0.1,
     "answers": ["Choose a festival with a family area or kids' program and check its age rules, since many let under-10s "
                 "or under-12s in free with an adult. Bring kids' ear defenders, because stages are loud for young "
                 "ears, plus sunscreen, snacks, water and a wagon or carrier for naps. Write your phone number on a "
                 "wristband or their arm, take a photo of them each morning, and agree on a meeting spot, like the "
                 "info tent, in case you get separated."],
     "ask": ""},
    {"id": "ent.asks.glamping",
     "any": ["glamping", "glamp", "luxury camping", "bell tent*", "pre pitched tent*", "boutique camping"],
     "also": [["worth", "cost*", "price*", "how much", "pay", "extra", "money", "good idea", "should i", "better",
               "or"]],
     "weight": 0.2,
     "answers": ["It's worth it if sleep and comfort matter to you: you arrive to a pitched bell tent, pod or tipi with "
                 "real beds, usually near nicer toilets, showers and charging points, with nothing to carry or pitch in "
                 "the rain. It often costs several hundred dollars or pounds for the weekend on top of your ticket, so "
                 "for a group sharing tents, or anyone happy to rough it for a few nights, regular camping is better "
                 "value."],
     "ask": ""},
    {"id": "ent.asks.food_festival_vendor",
     "any": ["vendor*", "stall", "booth", "food truck*", "sell food", "selling food", "sell my", "become a vendor",
             "vendor application*"],
     "also": [["festival*", "food fair*", "fairs", "farmers market*", "street fair*", "market*"],
              ["become", "how do i", "how can i", "apply", "sign up", "get a spot", "get a booth", "start", "sell",
               "selling", "permit*", "license*", "need"]],
     "not": ["take card*", "cards", "cash", "allerg*", "vegetarian", "vegan", "gluten", "kids", "overspend*",
             "budget"],
     "weight": 0.15,
     "answers": ["Apply through the festival's vendor page, usually several months ahead: expect a booth fee, often $100 "
                 "to $1,000 or a share of sales, plus a temporary food permit from the local health department, "
                 "liability insurance and a food handler's certificate. Keep the menu to two or three items you can "
                 "serve fast, price in round numbers, and bring a tent, a handwashing station, a card reader and more "
                 "food than you think you'll need."],
     "ask": ""},
    {"id": "ent.asks.food_festival_allergy",
     "any": ["allerg*", "peanut*", "nut free", "tree nut*", "celiac", "coeliac", "shellfish", "epipen*", "epi pen*",
             "anaphyla*"],
     "also": [["festival*", "food fair*", "street food", "food truck*", "food stall*", "vendors", "stalls"],
              ["safe", "safely", "careful", "avoid", "eat", "eating", "what can i", "how do i", "how can i", "tips",
               "food", "order*", "worried"]],
     "not": ["pollen", "hay fever", "bee*", "wasp*", "sting*", "grass", "dust"],
     "weight": 0.2,
     "answers": ["Ask each vendor about ingredients and cross-contact before you order, since stalls often share fryers, "
                 "grills and serving spoons, and stick to simpler dishes you can check. Carry two epinephrine "
                 "auto-injectors and an allergy card, and tell your group what to do in an emergency and where first "
                 "aid is. Many festivals list vendors and menus online, so you can message them ahead, and some label "
                 "allergen-friendly stalls."],
     "ask": ""},
    {"id": "ent.asks.theater_eat_drink",
     "any": ["eat", "eating", "drink", "drinks", "drinking", "snack*", "food", "candy", "wine", "beer", "cocktail*"],
     "also": [_LIVE_THEATER, ["during", "allowed", "okay", "ok", "can i", "can you", "can we", "bring", "take",
                              "in my seat", "in the seat", "into", "inside", "permitted", "rude"]],
     "not": ["movie*", "cinema*", "film*", "before the show", "dinner before", "restaurant*", "where to eat",
             "places to eat", "dinner theater"],
     "weight": 0.2,
     "answers": ["At most Broadway and West End theaters, yes: you can buy drinks and snacks at the bar, often in a lidded "
                 "souvenir cup, and take them to your seat, though many playhouses, opera houses and ballets keep food "
                 "and drink in the lobby, and outside food is usually not allowed. Choose quiet snacks without crinkly "
                 "wrappers, unwrap them before the curtain goes up, and save eating for intermission during a quiet "
                 "play."],
     "ask": ""},
    {"id": "ent.asks.giving_actors_notes",
     "any": ["give notes", "giving notes", "give note", "notes to actors", "notes to my actors", "notes to the actors",
             "notes to the cast", "notes to my cast", "director's notes", "give feedback", "giving feedback",
             "give criticism", "critique", "correct them", "correcting"],
     "also": [["actor*", "actress*", "cast", "cast members", "performer*", "rehearsal*", "directing", "my play",
               "the play", "the show", "the musical", "scene*", "stage"]],
     "not": ["employee*", "coworker*", "essay*", "boss", "manager", "writing", "script"],
     "weight": 0.2,
     "answers": ["Make notes specific, doable and about the character, not the actor: instead of 'that felt flat', try "
                 "'Jo wants him to stay, so really fight for it on that line.' Start with what's working, give one or "
                 "two notes per scene, and phrase them as things to try rather than mistakes. Give general notes to the "
                 "whole cast at once so nobody feels singled out, and save personal or touchy ones for a quiet word "
                 "one-on-one."],
     "ask": ""},
    {"id": "ent.asks.scottish_play",
     "any": ["scottish play", "macbeth curse", "curse of macbeth", "say macbeth", "saying macbeth", "said macbeth",
             "macbeth bad luck", "macbeth superstition", "macbeth unlucky"],
     "weight": 0.2,
     "answers": ["Saying 'Macbeth' inside a theater is said to bring bad luck, so actors call it 'the Scottish play' "
                 "instead. The superstition is often blamed on the witches' spells in the play and on a long history of "
                 "accidents, injuries and even riots during its productions. If someone slips, tradition says they must "
                 "leave the theater, spin around three times, spit or swear, and knock to be let back in."],
     "ask": ""},
    {"id": "ent.asks.women_start_acting",
     "any": ["women", "woman", "female*", "actress*"],
     "also": [["start acting", "started acting", "begin acting", "began acting", "first actress*", "allowed to act",
               "allowed on stage", "allowed to perform", "first acted", "start performing", "started performing",
               "act on stage", "acting on stage", "on stage", "onstage", "the stage", "in theater", "in theatre"],
              ["when", "first", "history", "start*", "began", "begin", "allowed", "why"]],
     "not": ["shakespeare*", "globe", "elizabethan", "today", "nowadays", "how to become", "career", "best actress",
             "oscar*", "movie*", "film*"],
     "weight": 0.15,
     "answers": ["Women were acting professionally in Italy's commedia dell'arte troupes by the 1560s, and in Spain and "
                 "France soon after, but England only allowed actresses in 1660, when Charles II reopened the theaters; "
                 "Margaret Hughes is often named the first, as Desdemona. Before that, teenage boys played the women's "
                 "parts. In Japan, women were banned from kabuki in 1629, which is why men still play its female "
                 "roles."],
     "ask": ""},
]
