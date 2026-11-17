"""Concerts, music festivals and virtual concerts. What to bring to a concert, when to arrive,
ticket prices, VIP packages, meeting the band, the biggest festivals and festival packing already
have answers (pybot/knowledge/entertainment/outings.py, the ent.festival_packing fallback row)."""

VENUES = [
    {"id": "concert",
     "names": [r"concerts?", r"gigs?", r"live music", r"live shows?", r"arena shows?", r"stadium shows?", r"mosh ?pits?"],
     "not": [r"gig (economy|work|worker|workers|job|jobs)", r"side gigs?", r"(school|band|choir|orchestra|classical|symphony"
             r"|holiday|christmas|piano|violin|recital) concerts?", r"recitals?", r"symphony", r"philharmonic",
             r"orchestras?", r"concert (band|pianist|violinist|hall seating chart)"],
     "keywords": ["concert", "concerts", "gig", "gigs", "live", "arena", "stadium", "mosh", "moshpit"],
     "elsewhere": ["bring", "arrive", "tickets", "dress"],
     # Ticket prices by artist size: pybot/knowledge/entertainment/outings.py
     "defer": {"cost": r"tickets?"},
     "cells": {
        "lockers": "Most arenas and stadiums don't have lockers, and many enforce a clear-bag policy (about 12 by 6 by "
                   "12 inches) or allow only a small clutch, so pack light and leave the rest in your car or hotel. Some "
                   "venues offer a paid bag check, and nearby lockers can be booked online through apps like Bounce.",
        "crowds": "To beat the crowds, arrive when doors open or near the end of the opener, use the bathrooms and buy "
                  "merch while the opener plays, and pick a spot near an exit or the side of the floor. After the show, "
                  "leave during the last song or wait 15 to 20 minutes for the exits and trains to clear.",
         "cost": "A concert usually costs about $50 to $150 a ticket for a well-known artist, $20 to $40 for a club "
                 "show, and $150 to $500 or more for good seats at the biggest stadium tours, plus fees. Parking, drinks "
                 "and merch add up, so set a budget for the night.",
         "safety": "Stay hydrated, wear earplugs and keep your phone and cards in a front pocket or crossbody bag. "
                   "Agree on a meeting point, since phone signal often drops in big crowds; if the floor gets too "
                   "packed, move to the edges or the back, and tell security or staff right away if someone needs help.",
         "alone": "Going to a concert alone is more common than you'd think, and lots of fun: you pick your spot, can "
                  "slip closer to the stage, and the fans around you are usually friendly. Share your plans with a "
                  "friend, keep your phone charged for the trip home, and chat with people in line or at the merch stand.",
         "seats": "General admission means no assigned spot, usually a standing floor where whoever arrives first gets "
                  "closest to the stage, while reserved seats are numbered, so you can arrive later. For a great GA "
                  "spot, line up early and head for the barrier, or the middle by the soundboard, where the sound is best.",
         "first_time": "Doors open about an hour before the show, then one or two opening acts play for 30 to 45 "
                       "minutes each before the headliner's 90-minute to 2-hour set, often with an encore. Expect it to be "
                       "loud and to stand most of the time, so wear comfy shoes, bring earplugs and eat beforehand.",
         "length": "A concert usually runs about 3 to 4 hours from doors to the end: one or two opening acts of 30 to 45 "
                   "minutes, then the headliner for 90 minutes to 2 hours. Big stadium tours can run longer; Taylor "
                   "Swift's Eras Tour sets lasted about three and a half hours.",
         "hearing": "Yes, bring earplugs: concerts often reach 100 to 110 decibels, which can damage hearing in under 15 "
                    "minutes. High-fidelity earplugs like Loop or Eargasm (about $25 to $35) turn the volume down evenly "
                    "so the music still sounds clear, and foam ones from a pharmacy work in a pinch.",
         "food": "Most venues ban outside food and drinks, though many allow an empty refillable bottle or a sealed "
                 "bottle of water, and medical needs are an exception; the venue's website lists its rules. Eat before "
                 "you go, since arena food is pricey.",
         "kids": "Kids can go to most concerts, though some venues set a minimum age or need an adult with under-16s, "
                 "and anyone over about 2 usually needs a full-price ticket. Bring proper ear defenders, since kids' "
                 "ears are more sensitive, choose seats over a standing floor, and pick an all-ages show that ends early.",
         "photos": "Phone photos and short videos are fine at most concerts, but professional cameras with detachable "
                   "lenses aren't, and some artists run phone-free shows with sealed pouches. Keep your phone low and "
                   "your clips short so you don't block the people behind you.",
         "records": "The biggest concert crowd on record is Rod Stewart's free New Year's Eve show on Copacabana Beach in "
                    "Rio in 1994, with about 3.5 million people, and Madonna drew about 1.6 million to the same beach in "
                    "2024. Taylor Swift's Eras Tour is the highest-grossing tour ever, at over $2 billion.",
         "find_shows": "Follow your favorite artists on Bandsintown or Songkick, which alert you when they announce a show "
                       "near you, sign up for your local venues' and Ticketmaster's newsletters, and follow artists on "
                       "social media, where presale codes usually appear first.",
         "best_performer": "Artists famous for their live shows include Beyoncé, Bruce Springsteen, Taylor Swift, Coldplay, "
                           "Bruno Mars and P!nk today, and Queen's 1985 Live Aid set is often called the greatest live "
                           "performance ever; Springsteen still plays three-hour sets.",
         "merch": "Yes, there's almost always a merch stand selling tour T-shirts, hoodies and posters, usually about $40 to "
                  "$60 for a shirt. Lines are shortest right when doors open or during the opening act, and many tours "
                  "sell the same items online.",
         "weather": "For an outdoor show in the rain, bring a poncho, since most venues ban umbrellas, wear waterproof shoes "
                    "and keep your phone in a zip bag. Shows usually go on in the rain and pause only for lightning, so "
                    "check the venue's social media for delays.",
         "leave_early": "Leaving during the encore or the last song is the classic way to beat the crowds and traffic, and "
                        "nobody minds if you slip out quietly. Big shows usually end on the biggest hit, so a look at the "
                        "tour's setlist on setlist.fm tells you when you're near the end.",
         "sing_along": "Yes, singing along is half the fun at a concert, and artists often hold the mic out to the crowd "
                       "for the big chorus. Just keep it to the songs everyone knows, rather than shouting over the quiet "
                       "moments.",
         "worth": "For most people a concert is worth it: hearing an artist you love live, with the whole crowd singing "
                  "along, is something streaming can't match. Pick seats with a clear view, get there for the headliner, "
                  "and go with friends who love the music too.",
         "why_popular": "Concerts are popular because live music feels bigger than a recording: the volume, the lights, "
                        "the crowd singing every word and the thrill of seeing an artist you love in person. It's a "
                        "shared night out, and touring is now where most artists earn their money.",
         "benefits": "Live music lifts your mood, eases stress and gives you a feeling of connection with the crowd "
                     "around you. It's a fun social outing, a way to discover opening acts, and a memory you keep for "
                     "years.",
         "choose": "Pick an artist you already love or a genre you enjoy, check setlist.fm to see what they play live, "
                   "and read reviews of the tour. Then choose a venue size you like: clubs feel intimate, while arenas "
                   "have the big production.",
         "etiquette": "Don't push to get closer, keep your phone below head height, skip loud chatter during quiet songs, "
                      "and keep big signs and hats from blocking the view. In a mosh pit, pick up anyone who falls, and "
                      "give the people around you a little space.",
     }},

    {"id": "music_festival",
     "names": [r"music festivals?", r"(rock|edm|dance|electronic|jazz|folk|country|metal|indie|pop|hip hop|rap|camping) "
               r"festivals?", r"festivals?", r"coachella", r"glastonbury", r"lollapalooza", r"bonnaroo", r"tomorrowland",
               r"electric daisy carnival", r"edc", r"rock in rio", r"primavera sound", r"austin city limits",
               r"reading and leeds", r"download festival", r"sziget", r"roskilde", r"summerfest", r"outside lands",
               r"governors ball", r"stagecoach", r"ultra music festival", r"rolling loud", r"burning man"],
     # A bare "festival" is a music festival unless something else names its kind.
     "not": [r"(film|movie|food|beer|wine|book|literary|comedy|fringe|art|arts|cultural|culture|religious|lantern|lights?"
             r"|diwali|holi|harvest|christmas|holiday|kite|flower|tulip|cherry blossom|science|dance and theater|theater"
             r"|theatre|chili|garlic|cheese|pumpkin|balloon|street|renaissance|medieval|chinese|lunar|spring|moon"
             r"|mid autumn|dragon boat|winter|ice|snow|light|water) festivals?", r"festival of (lights|colou?rs|\w+)",
             r"film fest", r"oktoberfest", r"mardi gras", r"festive", r"sundance", r"cannes", r"tribeca", r"berlinale"],
     "keywords": ["festival", "festivals", "coachella", "glastonbury", "lollapalooza", "bonnaroo", "tomorrowland",
                  "edc", "electric", "rio", "primavera", "austin", "reading", "download", "sziget", "roskilde",
                  "summerfest", "outside", "governors", "stagecoach", "ultra", "rolling", "burning"],
     "elsewhere": ["bring", "dress", "records"],
     "cells": {
        "lockers": "Most big festivals rent lockers near the entrance, often with phone charging inside, for about $20 "
                   "to $50 a weekend, and they sell out, so book one in the festival app ahead. Otherwise carry a small "
                   "crossbody bag or fanny pack and keep cash and cards in a front pocket.",
        "reentry": "It depends on the festival: many one-day and city festivals have no re-entry, so once you leave you "
                   "can't come back, while camping festivals let you go in and out of the arena all day with your "
                   "wristband. The festival's FAQ page says which, so check before you go.",
        "photos": "Yes, phones and small cameras are fine at nearly every festival, but professional cameras with "
                  "detachable lenses, selfie sticks, GoPro poles and drones are usually banned. Keep your phone zipped "
                  "in a front pocket in crowds, bring a power bank, and film in short bursts so you and the people "
                  "behind you can enjoy the set.",
        "crowds": "To dodge the worst crowds, arrive when the gates open, watch headliners from the side of the field "
                  "rather than front and center, and use toilets and food stalls during a big set, when lines are "
                  "short. Plan your exit too: leave a song early or wait 30 minutes after the last set for the crowd to "
                  "clear.",
        "getting_there": "Check the festival's travel page: most run shuttle buses from nearby train stations or city centers, "
                         "and parking often needs a pass bought in advance. Rideshare pickup zones jam after the last set, so "
                         "book a shuttle or walk a little way out before you call a car.",
         "food": "Most festivals don't allow outside food or drinks in the main arena, apart from an empty refillable "
                 "water bottle and snacks for medical needs, but camping festivals usually let you bring your own food "
                 "and drinks to the campsite, often with no glass. The festival's FAQ page lists the exact rules.",
         "safety": "Stick with a buddy and set a meeting point, since phone signal often drops in big crowds, and keep "
                   "cash and your phone in a front pocket or bum bag. Drink water often, wear sunscreen and earplugs, "
                   "never leave a drink unattended, know where the medical tent is, and step out of any crowd that feels "
                   "too tight.",
         "alone": "Lots of people go to festivals solo, and festival crowds are famously friendly, so it's easy to meet "
                  "people. Share your plans and location with a friend, pick a landmark as your base, camp near the info "
                  "or welfare tent, and look for solo-goer groups on the festival's Facebook page or subreddit.",
         "camping": "Arrive early for a good pitch, near the toilets but not next to them, and bring a tent you've "
                    "practiced putting up, a sleeping bag and mat for cold nights, earplugs and an eye mask, a head "
                    "torch, wet wipes and a small padlock. Pack light, since the car park is often a long walk from the "
                    "campsite.",
         "tickets": "Sign up for the festival's newsletter and presale, since big festivals like Glastonbury and "
                    "Coachella sell out in minutes or hours, and register and save your payment details beforehand. Buy "
                    "only from the official site or its resale partner, since fake tickets and wristbands are common.",
         "cost": "A weekend ticket for a big festival usually costs about $300 to $600 (Coachella general admission is "
                 "around $500 to $600 with fees, Glastonbury about 375 pounds), while day tickets at smaller festivals "
                 "run $50 to $150. Travel, camping, food and drinks can easily double that.",
         "when": "Most big festivals return at about the same time each year: Coachella over two weekends in April, "
                 "Bonnaroo in June, Glastonbury in late June, Tomorrowland over two weekends in July and Lollapalooza "
                 "in early August. Each festival announces exact dates months ahead on its website.",
         "worth": "Usually yes if you love several acts on the lineup: a weekend ticket costs about the same as three or "
                  "four concerts and gets you dozens of artists, food, art and a big shared atmosphere. It's less worth "
                  "it if you only care about one act, dislike crowds or hate camping.",
         "why_popular": "Festivals are popular because you see dozens of artists in one trip, discover new music, and "
                        "spend a few carefree days with friends, often with camping, art and food on top. For many "
                        "people they're the highlight of the summer.",
         "benefits": "Festivals pack loads of live music into one ticket, help you discover new artists, and are great "
                     "for making memories and friends; time outdoors, dancing and a break from routine lift your mood, "
                     "too.",
         "first_time": "For your first festival, plan the must-see acts in the festival app but leave time to wander, "
                       "since finding new bands is half the fun. Wear broken-in shoes, pack sunscreen, earplugs, a power "
                       "bank and a refillable bottle, set a meeting point with friends, and pace yourself with food, "
                       "water and rest.",
         "weather": "Pack for rain whatever the forecast says: a poncho, waterproof boots, spare socks and bin bags to "
                    "keep clothes dry. For heat, bring a hat, sunscreen and a refillable bottle, find shade at midday, "
                    "and layer up at night, since temperatures drop fast after sunset.",
         "kids": "Many festivals welcome kids, with free or cheap tickets for under-12s and family camping and kids' "
                 "areas; Glastonbury, Camp Bestival and Latitude are known for it. Bring ear defenders, a wagon or "
                 "sturdy stroller, and a wristband with your phone number on it.",
         "length": "Most music festivals run 2 to 4 days, with music from about noon until midnight or later, and camping "
                   "festivals like Glastonbury open the site a day or two early. One-day city festivals usually last 8 "
                   "to 12 hours.",
         "volunteer": "Many festivals swap a free ticket for volunteer shifts at gates, bars, info points or recycling, "
                      "usually about three 8-hour shifts with a refundable deposit; in the UK, charities like Oxfam run "
                      "volunteer teams at Glastonbury and other big festivals. Applications open months ahead on the "
                      "festival's website.",
         "seats": "To get close to the stage, arrive during the act before your favorite and move forward as people "
                  "leave between sets. The middle near the sound desk has the best sound, and the sides are easier to "
                  "get out of for water and toilets.",
         "arrive": "If you're camping, arrive when the gates open on the first day, since the best pitches go early, and "
                   "allow time for long entry lines and bag checks. With a day ticket, aim to get there an hour before "
                   "the first act you really want to see.",
     }},

    {"id": "virtual_concert",
     "names": [r"virtual (concerts?|shows?|gigs?|music events?|festivals?)", r"online (concerts?|gigs?|music festivals?)",
               r"live ?stream(ed|s)? (concerts?|shows?|gigs?|performances?)", r"streamed (concerts?|shows?|gigs?)",
               r"(concerts?|gigs?) online", r"(concert|show) live ?streams?", r"in game concerts?",
               r"(streaming|streams|streamed) (a |the |their |his |her |this |that )?(live )?(concerts?|gigs?)",
               r"(fortnite|roblox|metaverse) (concerts?|shows?)"],
     "keywords": ["virtual", "online", "livestream", "livestreamed", "live", "stream", "streamed", "streams", "game",
                  "fortnite", "roblox", "metaverse"],
     "cells": {
         "how_it_works": "A virtual concert is streamed live or as a scheduled premiere on YouTube, Twitch, Instagram Live "
                         "or TikTok, or sold through ticketed sites like Veeps and Nugs.net, and some happen inside games "
                         "like Fortnite and Roblox. You watch on a phone, computer or TV, often with live chat, and "
                         "ticketed shows email you a link or code.",
         "cost": "Many are free on YouTube, Twitch, Instagram or TikTok, especially album-launch streams and in-game shows "
                 "in Fortnite or Roblox. Full concerts by big artists are often ticketed, usually about $10 to $30 on "
                 "sites like Veeps or Nugs.net, with a replay window of a few days.",
         "bring": "All you need is a steady internet connection and a phone, laptop or smart TV; casting it to a big TV "
                  "with good speakers or headphones makes it feel much more like the real thing. For in-game concerts in "
                  "Fortnite or Roblox, set up a free account and install the game beforehand.",
         "artists": "Travis Scott's 2020 Astronomical show in Fortnite drew over 12 million players, and Ariana Grande, "
                    "Marshmello and Eminem have played Fortnite too; Lil Nas X performed in Roblox, and BTS's Bang Bang "
                    "Con The Live set a record with about 756,000 paying viewers. Dua Lipa's Studio 2054 was another big "
                    "one.",
         "worth": "They're worth it for the price: you get a front-row view from home for free or about $10 to $30, "
                  "with no travel or crowds. They can't match the energy of being there, so they're best for artists "
                  "you can't easily see live.",
         "why_popular": "Virtual concerts took off in 2020 when venues closed, and they stay popular because anyone can "
                        "watch from anywhere, often free, with close-up camera angles and live chat. In-game shows in "
                        "Fortnite and Roblox reach millions of young fans at once.",
         "tips": "Test your stream and sound before it starts, cast it to your biggest screen, dim the lights and use "
                 "good headphones or speakers. Join the live chat or set up a watch party with friends, and check the "
                 "replay window in case you miss part of it.",
     }},
]
