"""More practical outing asks the venue cells answer with the wrong facet: rain refunds at theme parks, ride photo
packages, military discounts, cancelled concerts, festival flu, tipping theater ushers, noisy snacks at a play,
vegetarian food at food festivals, and watching a missed concert stream later."""

_PARKS = ["theme park*", "amusement park*", "disney world", "disneyland", "disney parks", "universal studios",
          "universal orlando", "six flags", "cedar point", "kings island", "busch gardens", "seaworld", "legoland",
          "dollywood", "knott*", "hersheypark", "water park*", "magic kingdom", "disney", "universal"]

ENTRIES = [
    {"id": "ent.outing_more.rain_refund",
     "any": ["refund*", "money back", "rain check*", "raincheck*", "reschedul*", "change the date", "change our date",
             "change my date"],
     "also": [_PARKS, ["rain", "rains", "raining", "rainy", "storm*", "weather", "thunder*", "lightning", "hurricane*",
                       "closed", "closes", "close early", "rides close", "rides shut"]],
     "weight": 0.1,
     "answers": ["Usually not for rain alone: theme parks stay open in all but severe weather, and day tickets are "
                 "generally non-refundable, though outdoor rides pause during lightning. Many parks, including Six "
                 "Flags and Cedar Fair parks, give a rain check or a free return ticket if bad weather closes most "
                 "rides, so ask at guest services before you leave, and date-flexible tickets let you switch days "
                 "for a fee."],
     "ask": ""},
    {"id": "ent.outing_more.ride_photos",
     "any": ["ride photo*", "ride pictures", "on ride photo*", "photo pass*", "photopass", "memory maker",
             "photo package*", "photo plan*", "my universal photos", "park photographer*"],
     "also": [_PARKS + ["disney's", "universal's", "ride", "rides", "roller coaster*", "coaster*", "park", "parks"]],
     "weight": 0.15,
     "answers": ["They can be, if you'll ride a lot: one printed ride photo costs about $20 to $30, so a photo package "
                 "like Disney's Memory Maker or My Universal Photos, which covers every ride shot and the photographers "
                 "around the park, pays off after a handful of pictures, especially for a multi-day trip. For one or "
                 "two coasters, just buy the shots you love, or take a picture of the screen."],
     "ask": ""},
    {"id": "ent.outing_more.military_discount",
     "any": ["military", "veteran*", "service members", "servicemember*", "active duty", "armed forces"],
     "also": [_PARKS + ["park tickets", "park ticket", "theme parks", "parks"]],
     "not": ["museum*", "national park*", "state park*", "zoo*", "hotel*", "resort*", "cruise*", "flight*"],
     "weight": 0.15,
     "answers": ["Yes, most big parks do. Disney's Military Salute tickets, Universal's military tickets, SeaWorld and "
                 "Busch Gardens' Waves of Honor offers and Six Flags all give service members discounts, often for "
                 "family too. Buy through your base's ITT or MWR office or the park's military page, and bring a "
                 "military ID to the gate."],
     "ask": ""},
    {"id": "ent.outing_more.concert_cancelled",
     "any": ["cancel*", "postpone*", "reschedul*", "called off", "calls off", "rained out"],
     "also": [["concert*", "gig", "gigs", "show", "shows", "tour", "tours", "festival*", "event*", "performance*"],
              ["what happens", "refund*", "money back", "tickets", "ticket", "do i get", "will i get", "what do i do",
               "what should i do", "what now", "what if"]],
     "not": ["subscription*", "netflix", "series", "season", "renewed", "flight*", "hotel*", "trip", "wedding*",
             "party", "class", "classes", "school", "game", "match"],
     "weight": 0.1,
     "answers": ["If a concert is cancelled, you get a full refund, usually automatically to your card within a few "
                 "weeks if you bought from an official seller like Ticketmaster. If it's postponed, your tickets carry "
                 "over to the new date, and most sellers open a short window to ask for a refund instead. If you just "
                 "can't go, tickets are usually non-refundable, but you can resell them on the official resale "
                 "exchange."],
     "ask": ""},
    {"id": "ent.outing_more.cant_attend",
     "any": ["can not go", "cannot go", "can not make it", "cannot make it", "not able to go", "unable to go",
             "no longer go", "not going anymore", "change of plans", "plans changed", "got sick", "get sick before"],
     "also": [["concert*", "gig", "gigs", "show", "shows", "festival*", "game", "musical*", "play"],
              ["refund*", "money back", "ticket", "tickets", "resell*", "sell", "transfer*"]],
     "not": ["flight*", "hotel*", "airbnb", "class", "classes", "school", "wedding*"],
     "weight": 0.1,
     "answers": ["Most concert tickets are non-refundable unless the show is cancelled or moved, but you can usually "
                 "resell them on the seller's official exchange, like Ticketmaster's fan-to-fan resale, or transfer "
                 "them to a friend in the app. Ticket insurance bought at checkout is the one thing that refunds you "
                 "for illness or emergencies."],
     "ask": ""},
    {"id": "ent.outing_more.festival_flu",
     "any": ["festival flu", "get sick", "getting sick", "stay healthy", "staying healthy", "catch a cold",
             "sick after", "ill after"],
     "also": [["festival*", "coachella", "glastonbury", "bonnaroo", "lollapalooza", "rave*"]],
     "not": ["food poisoning", "food festival*", "film festival*", "motion sick*", "car sick*"],
     "weight": 0.1,
     "answers": ["Festival flu is common, since you're tired, crowded together and sharing everything. Sleep as much "
                 "as you can with earplugs and an eye mask, drink water all day and eat real meals, use hand "
                 "sanitizer before eating and after the toilets, and don't share drinks, vapes or bottles. Pack "
                 "painkillers, rehydration salts and throat lozenges just in case."],
     "ask": ""},
    {"id": "ent.outing_more.tip_ushers",
     "any": ["tip", "tips the", "tipping", "tipped"],
     "also": [["usher", "ushers", "usherette*", "theater staff", "theatre staff", "coat check", "cloakroom"]],
     "weight": 0.2,
     "answers": ["No, ushers aren't tipped at theaters in the US or the UK; they're paid staff, and on Broadway the "
                 "Playbill is free. The exception is Paris, where many theaters' ushers still work for tips, so hand "
                 "them a euro or two when they show you to your seat or give you a program. Tip the coat check about "
                 "a dollar or two per coat."],
     "ask": ""},
    {"id": "ent.outing_more.theater_noise",
     "any": ["candy", "sweets", "wrapper*", "crinkl*", "rustl*", "unwrap*", "cough*", "cough drop*", "lozenge*"],
     "also": [["play", "plays", "musical*", "broadway", "theater", "theatre", "opera", "ballet", "show", "the show",
               "symphony", "orchestra", "performance*", "recital*"],
              ["rude", "ok", "okay", "allowed", "polite", "annoy*", "noise", "noisy", "loud", "quiet", "quietly",
               "can i", "is it", "should i", "etiquette", "during"]],
     "not": ["movie*", "cinema*", "film*", "concert hall food", "dinner theater", "food festival*", "kids show*",
             "tv show*", "game show*", "cooking show*", "bring my own", "bring snacks", "bring food", "outside food"],
     "weight": 0.1,
     "answers": ["It's best avoided: the crinkle of a wrapper carries a long way in a quiet theater, and actors and "
                 "neighbors hear it. Unwrap sweets before the show starts or during applause, pick quiet snacks, and "
                 "save crunchy food for the intermission. For a cough, keep cough drops unwrapped in your pocket, and "
                 "cough into your sleeve during a loud moment."],
     "ask": ""},
    {"id": "ent.outing_more.food_festival_vegetarian",
     "any": ["vegetarian*", "vegan*", "plant based", "meat free", "gluten free", "allerg*", "dairy free", "halal",
             "kosher"],
     "also": [["food festival*", "food fair*", "street food festival*", "taste of", "food truck festival*",
               "night market*", "food truck*", "festival*", "fair", "fairs"],
              ["good", "options", "anything", "find", "eat", "food", "choices", "friendly", "ok", "okay", "safe"]],
     "not": ["film festival*", "music festival*", "recipe*", "cook*", "bake*"],
     "weight": 0.2,
     "answers": ["Usually yes: most food festivals have plenty of meat-free stalls, like falafel, pizza, dumplings, "
                 "noodles, tacos and desserts, and many label vegan and gluten-free dishes. Check the vendor list on the "
                 "festival's website or app first, and with an allergy, ask each stall what's in a dish and how "
                 "it's cooked, since shared grills and fryers are common."],
     "ask": ""},
    {"id": "ent.outing_more.stream_replay",
     "any": ["watch it later", "watch later", "watch it after", "replay*", "on demand", "rewatch*", "recording",
             "recorded", "missed it", "miss it", "missed the", "miss the", "can not watch it live",
             "cannot watch it live", "watch it back"],
     "also": [["livestream*", "live stream*", "virtual concert*", "online concert*", "concert stream*",
               "streamed concert*", "stream", "streamed", "streaming"],
              ["concert*", "gig", "gigs", "show", "shows", "festival*", "band*", "performance*", "set", "musical*"]],
     "not": ["school", "recital*", "graduation", "church", "wedding*", "funeral*", "class", "classes", "lecture*",
             "webinar*", "meeting*", "game", "match"],
     "weight": 0.1,
     "answers": ["Often yes, for a limited time: most paid livestreams, on platforms like Veeps and nugs.net, offer a "
                 "replay for 24 to 72 hours after the show, sometimes longer, and free YouTube streams usually stay up "
                 "as a video. Check the event page or your ticket email for the replay window before you buy."],
     "ask": ""},
]
