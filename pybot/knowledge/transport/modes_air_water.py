"""Planes, ferries and cruise ships. Airport logistics (arrival times, security lines, layovers,
lost bags) and fear of flying are a separate area; these rows cover the mode itself."""

MODES = [
    {"id": "plane",
     "documents": "For US domestic flights, adults need a REAL ID-compliant driver's license or another accepted ID like a "
                  "passport, since REAL ID enforcement began in May 2025; kids under 18 flying with an adult don't need "
                  "ID at security. International flights need a passport, plus a visa or travel authorization where the "
                  "destination requires one.",
     "ears": "To ease ear pain on a plane, swallow, yawn or chew gum during the descent, when it's worst, or pinch your nose "
             "and gently blow with your mouth closed to pop your ears. Stay awake for landing, and if you're congested, a "
             "decongestant nasal spray about an hour before landing helps; babies do best feeding or sucking a pacifier.",
     "food": "Solid food like sandwiches, fruit and snacks can go through security and onto the plane, but drinks and "
             "other liquids over 100 ml (3.4 oz), including yogurt and soup, can't; bring an empty bottle to fill after "
             "security. Many airlines sell snacks on board, and long-haul flights include meals.",
     "productive": "On a long flight, download movies, shows, podcasts and playlists before you board, and bring a book or "
                   "e-reader, noise-canceling headphones and a charged power bank. Plan a nap around the destination's "
                   "night, walk the aisle every couple of hours, and save offline work like writing or planning for the "
                   "middle of the flight.",
     "accessibility": "Airlines must help passengers with disabilities: request wheelchair assistance when you book or at "
                      "least 48 hours ahead, and staff will take you from check-in through security to the gate and onto "
                      "the plane, usually boarding first. Your own wheelchair or mobility device flies free and can be used "
                      "up to the aircraft door.",
     "alternatives": "For trips under about 500 miles (800 km), the train is often the best alternative to flying: city "
                     "center to city center with no security lines. Sleeper trains and intercity buses cover longer "
                     "distances on a budget, and driving makes sense for a group or a road trip.",
     "keywords": ["plane", "planes", "airplane", "airplanes", "aeroplane", "aeroplanes", "airliner", "airliners", "flight",
                  "flights", "flying", "fly", "air", "airline", "airlines", "aircraft", "concorde"],
     "names": [r"planes?", r"air ?planes?", r"aeroplanes?", r"airliners?", r"flights?", r"flying", r"air travel",
               r"airlines?", r"by air", r"aircraft", r"fly(ing)? (to|from|with|home|back|out|alone|economy|business"
               r"|internationally|domestic\w*|long haul|across|abroad|overseas)", r"concorde"],
     "not": [r"inclined planes?", r"coordinate planes?", r"(geometric|flat|cartesian|xy|horizontal|vertical) planes?",
             r"planes? (shape|shapes|figure|figures|geometry|mirror|mirrors|of symmetry|wood|tool)", r"flight of (stairs|steps|fancy)",
             r"flight attendants? (job|jobs|career|careers|training|school|salary)", r"(become|becoming|be) an? (pilot|flight attendant)",
             r"flight (school|simulator|sim|instructor|training|lesson|lessons)", r"(fly|flying) (an? )?(kite|kites|drone|drones)",
             r"fly (fishing|tying|trap|traps|swatter)", r"flying (squirrel|squirrels|fish|insects?|ants?|termites?|saucers?"
             r"|colors|colours)", r"fruit fl(y|ies)", r"time flies", r"flight risk", r"fight or flight", r"paper (planes?|airplanes?)",
             r"(model|toy|rc|remote control) (planes?|airplanes?|aircraft)", r"(fear|afraid|scared|nervous|anxious|anxiety|phobia)"],
     "carried": False,
     "safety": "Yes, flying is the safest way to travel: airlines have around one fatal accident per several million "
               "flights, so you're far more likely to be hurt on the drive to the airport. Turbulence feels rough but "
               "rarely injures people who keep their seatbelt fastened, so keep yours loosely buckled whenever you're "
               "seated.",
     "kids": "Children under 2 can fly on a parent's lap, free on most US domestic flights and usually for about 10% of the "
             "fare internationally, though a seat with an approved car seat is safest. Feed babies or offer a pacifier "
             "during takeoff and landing for their ears, and pack snacks, a change of clothes, headphones and downloaded "
             "shows. On long flights, ask for a bassinet seat.",
     "pets": "Small dogs and cats can usually fly in the cabin in a carrier that fits under the seat, typically for about "
             "$100 to $150 each way on US airlines, and spots are limited, so book early. Larger pets travel in the hold "
             "or as cargo where allowed. Check the airline's carrier size rules, health certificate requirements, and any "
             "breed or temperature restrictions.",
     "eco": "Flying is one of the most carbon-intensive ways to travel: an economy round trip from New York to London "
            "produces roughly a tonne of CO2 per passenger, about a quarter of what a typical car emits in a year. For "
            "trips under about 500 miles, the train or bus is far greener, and when you do fly, nonstop economy flights "
            "are the lowest-impact choice.",
     "speed": "Airliners cruise at about 880 to 930 km/h (550 to 580 mph), 10 to 12 km (33,000 to 40,000 feet) up, and take "
              "off at around 250 to 290 km/h (150 to 180 mph). A strong jet stream tailwind can push their ground speed "
              "past 1,100 km/h (700 mph).",
     "motion_sickness": "To avoid airsickness, pick a seat over the wings, where the ride is smoothest, look out of the "
                        "window, and open the air vent above you. Eat a light meal, skip alcohol, keep your head still "
                        "against the headrest, and take a remedy like Dramamine or Bonine about an hour before boarding.",
     "sleep": "To sleep on a plane, pick a window seat to lean on, bring a neck pillow, an eye mask and earplugs or "
              "noise-canceling headphones, and wear comfortable layers. Skip caffeine and alcohol, buckle your seatbelt "
              "over your blanket so the crew won't wake you, and time your sleep to night at your destination.",
     "etiquette": "Board when your group is called, put your bag in the overhead bin wheels first and your personal item "
                  "under the seat in front, and recline slowly, never during meals. The middle seat gets both armrests, "
                  "use headphones for anything with sound, and let the rows ahead of you get off first.",
     "luggage": "Most airlines let you bring one carry-on bag (about 22 x 14 x 9 inches, or 56 x 36 x 23 cm) plus a "
                "personal item like a backpack, though basic economy and budget fares may include only the personal "
                "item. Liquids go in containers of 100 ml (3.4 oz) or less in one clear bag, and checked bags are usually "
                "capped at 23 kg (50 lb).",
     "tips": "Check in online 24 hours ahead, travel carry-on only if you can, and get to the airport 2 hours early for a "
             "domestic flight or 3 for an international one. On board, drink plenty of water, walk the aisle every couple "
             "of hours on long flights, and bring a neck pillow, headphones and a charged power bank.",
     "first_time": "For your first flight, check in online 24 hours before, and get to the airport about 2 hours early for "
                   "a domestic flight or 3 for an international one. Pack liquids in 100 ml bottles in a clear bag, keep "
                   "your ID and boarding pass handy at security, and be at the gate when boarding starts, usually 30 to 45 "
                   "minutes before departure.",
     "weather": "Yes, planes are built for bad weather: pilots and air traffic control route flights around "
                "thunderstorms, lightning strikes on airliners are common and harmless, and airlines delay or cancel "
                "flights when conditions are truly unsafe. Expect some turbulence, and keep your seatbelt fastened.",
     "how_it_works": "Planes fly because their wings are shaped and tilted so they push air downward as they move, which "
                     "creates lift that holds the plane up, while jet engines or propellers push it forward. The faster "
                     "it goes, the more lift the wings make, which is why planes need a long runway to take off.",
     "history": "The first powered airplane flight was made by Orville and Wilbur Wright on December 17, 1903, at Kitty "
                "Hawk, North Carolina: it lasted 12 seconds and covered 120 feet (37 m). The first scheduled airline began "
                "in Florida in 1914, flying passengers across Tampa Bay.",
     "records": {
         "fastest": "The fastest airliner ever was the Concorde, which cruised at about twice the speed of sound (2,180 km/h, "
                    "1,350 mph) and crossed from London to New York in about 3.5 hours until it retired in 2003. The "
                    "fastest crewed jet is the SR-71 Blackbird, at about 3,530 km/h (2,190 mph).",
         "biggest": "The biggest passenger plane is the Airbus A380, a double-decker certified for over 800 people (about "
                    "500 in a typical layout), with an 80 m (262 ft) wingspan. The largest plane ever by wingspan is the "
                    "Stratolaunch, at 117 m (385 ft).",
         "longest": "The longest nonstop flight is Singapore Airlines' Singapore to New York JFK route, about 15,300 km "
                    "(9,500 miles) and roughly 18 to 19 hours in the air. Qantas plans even longer nonstop flights from "
                    "Sydney to London and New York, at around 20 hours.",
         "busiest": "The world's busiest airport is Hartsfield-Jackson Atlanta, with over 100 million passengers a year, "
                    "followed by Dubai, Dallas Fort Worth, Tokyo Haneda and London Heathrow; Dubai is the busiest for "
                    "international travelers.",
         "oldest": "The first powered airplane flight was made by Orville and Wilbur Wright on December 17, 1903, at Kitty "
                   "Hawk, North Carolina: it lasted 12 seconds and covered 120 feet (37 m)."}},

    {"id": "ferry",
     "food": "Most ferries have a cafe or snack bar, and bigger ones have restaurants, so you can eat on board, and you can "
             "usually bring your own food and drinks too. On a rough crossing, eat lightly before you sail to avoid "
             "seasickness.",
     "arrive": "With a car, check in 30 to 60 minutes before departure, and foot passengers should arrive 15 to 30 minutes "
               "early. Check-in closes before the ferry leaves, so latecomers are often turned away even if the boat is "
               "still at the dock.",
     "missed": "Go to the ferry company's desk right away: many operators will move you to the next sailing, sometimes for "
               "a change fee, if there's space. Foot passengers usually have more flexibility than cars, and flexible "
               "tickets avoid the fee.",
     "accessibility": "Most modern ferries are accessible, with ramps or lifts, accessible restrooms and priority boarding, "
                      "and many offer assistance if you call ahead. If you're driving on, tell the operator when you book "
                      "so they can park you near an elevator.",
     "keywords": ["ferry", "ferries", "ferryboat", "hovercraft", "hydrofoil", "vaporetto", "water"],
     "names": [r"ferr(y|ies)", r"ferryboats?", r"water taxis?", r"water bus(es)?", r"vaporetto", r"hovercrafts?",
               r"hydrofoils?"],
     "carried": False,
     "safety": "Ferries are a very safe way to travel in most countries, with strict rules on crew, life jackets and "
               "inspections. Watch the safety briefing or read the card so you know where the life jackets and muster "
               "stations are, hold the handrails on stairs in rough seas, and keep children close on the outer decks.",
     "motion_sickness": "To avoid seasickness, sit in the middle of the ferry on a lower deck, where it moves least, and "
                        "look at the horizon or step out on deck for fresh air. Skip reading and screens, eat something "
                        "light beforehand, and take a remedy like Dramamine or Bonine about an hour before you sail.",
     "first_time": "Book ahead if you're taking a car, especially in summer and on holidays, but foot passengers can often "
                   "just buy a ticket on the day. Check in 30 to 60 minutes before departure with a car (15 to 30 on "
                   "foot), and bring ID for international routes. On longer crossings, grab a seat inside early or book "
                   "a cabin for overnight sailings.",
     "pets": "Most ferries take pets, but the rules differ: on many routes dogs stay in your car or in onboard kennels, "
             "while some ferries have pet-friendly lounges or cabins and let small pets in carriers come inside. Book "
             "your pet's place ahead, and check the paperwork for international crossings.",
     "cost": "Ferry fares vary widely: foot passengers often pay from a few dollars to about $20 for a short crossing, "
             "while bringing a car or booking a cabin costs much more, especially in summer. Book early for car spaces, "
             "and look for off-peak or midweek sailings.",
     "kids": "Ferries are great with kids: they can walk around and watch the water from the deck, and many bigger ferries "
             "have play areas and cafes. Children usually travel at reduced fares, often free under 4 or 5, but keep them "
             "close on the outer decks and bring something for seasickness if they're prone to it.",
     "luggage": "Foot passengers can usually bring suitcases on board and leave them in the luggage racks, and bikes often "
                "travel cheaply or free. If you drive on, take what you'll need for the crossing with you, since car "
                "decks are closed while the ferry is at sea."},
    {"id": "cruise",
     "cabin": "A balcony is worth the extra on scenic routes like Alaska, Norway or the Mediterranean and on longer "
              "cruises, where your own outdoor space gets real use. On a short Caribbean trip where you're mostly ashore "
              "or by the pool, an inside or ocean-view cabin saves hundreds. If you get seasick, pick a cabin low and in "
              "the middle of the ship.",
     "keywords": ["cruise", "cruises", "cruising"],
     "names": [r"cruises?", r"cruise ships?", r"cruise lines?", r"cruising"],
     "not": [r"cruise control", r"(cruise|cruising) (altitude|speed|speeds)", r"tom cruise", r"cruise missiles?",
             r"cruising (around|the strip|down the)"],
     "carried": False,
     "first_time": "For a first cruise, try a 3- to 5-night trip on a big-ship line like Royal Caribbean or Carnival to "
                   "see if you like it, and pick a midship cabin if you worry about seasickness. Fly into the port city "
                   "the day before, keep a carry-on with essentials for boarding day, and book popular shore excursions "
                   "and specialty dining early, since drinks, Wi-Fi and gratuities are usually extra.",
     "motion_sickness": "Most people feel little motion on a big modern cruise ship, which has stabilizers, but if you're "
                        "prone to it, book a cabin low and in the middle of the ship, where it moves least, and choose "
                        "calmer routes like the Caribbean. Get fresh air on deck, look at the horizon, and pack Bonine or "
                        "Dramamine, or ask your doctor about a scopolamine patch.",
     "tipping": "Most cruise lines add automatic gratuities of about $16 to $20 per person per day to your onboard "
                "account, which covers your cabin steward and dining staff, and drinks usually carry an 18 to 20% service "
                "charge. Extra cash tips for great service, for porters at the terminal and for tour guides on excursions "
                "are appreciated.",
     "packing": "Pack for a cruise like a resort trip: swimwear, a cover-up, sunscreen, comfortable shoes for shore days, "
                "a light jacket for evenings, and one or two dressier outfits for formal nights. Keep medicines, "
                "seasickness remedies and travel documents in your carry-on, and leave irons and surge-protector power "
                "strips at home, since most lines ban them.",
     "kids": "Cruises are great for families: lines like Disney, Royal Caribbean, Carnival and Norwegian have free kids' "
             "clubs by age group, usually from about 3, plus pools, waterslides and family cabins. Most lines require "
             "babies to be at least 6 months old, or 12 months on some longer voyages, so check before you book.",
     "safety": "Yes, cruising is very safe: serious accidents are rare, ships follow strict international safety rules, "
               "and everyone attends a muster drill at the start of the trip. The most common problems are stomach bugs "
               "like norovirus, so wash your hands often, plus slips on wet decks and too much sun or alcohol.",
     "documents": "For a closed-loop cruise that starts and ends at the same US port, US citizens can usually sail with a "
                  "birth certificate and a government photo ID instead of a passport, but a passport is strongly "
                  "recommended in case you have to fly home from a foreign port. Other cruises, and non-US citizens, "
                  "need a passport and sometimes visas, and kids need the same documents as adults.",
     "cost": "Mainstream cruises often cost about $70 to $200 per person per night for an inside cabin, with balconies and "
             "suites much more, and the fare covers your cabin, most meals and entertainment. Budget extra for "
             "gratuities, drinks, Wi-Fi, specialty dining and shore excursions, which can add a third or more to the trip.",
     "food": "Food is included in your cruise fare at the main dining room, the buffet and several casual spots, often "
             "around the clock, while specialty restaurants, alcohol, soda and premium coffee usually cost extra. Many "
             "lines let you bring a bottle or two of wine on board when you embark, so check the policy.",
     "etiquette": "Cruise etiquette is mostly common sense: be on time for the muster drill and back on board well before "
                  "the all-aboard time, don't save pool chairs with towels for hours, and follow the dress code on formal "
                  "nights. Keep balcony noise down at night, and tip the crew who look after you.",
     "pets": "Pets aren't allowed on almost any cruise, only service animals; the main exception is Cunard's Queen Mary 2, "
             "which has kennels for dogs and cats on its transatlantic crossings.",
     "accessibility": "Most big cruise ships have accessible cabins with roll-in showers, elevators to every deck and pool "
                      "lifts, but there are only a few such cabins, so book early and tell the line about your needs. "
                      "Some ports use small tender boats that can't take wheelchairs, so check each stop.",
     "benefits": "A cruise bundles your hotel, meals, entertainment and travel between destinations into one price, so you "
                 "unpack once and wake up somewhere new, and it's easy to plan for families or groups with different "
                 "interests.",
     "downsides": "Time in each port is short, often 6 to 10 hours, extras like drinks, Wi-Fi and excursions add up fast, "
                  "big ships can feel crowded, and stomach bugs and seasickness do happen.",
     "eco": "Cruises have a big carbon footprint, several times higher per traveler per day than a typical land vacation, "
            "and ships burn heavy fuel near ports. Choosing a newer ship that plugs into shore power, a shorter itinerary "
            "and a port you can reach without flying all help.",
     "records": {
         "biggest": "The biggest cruise ship is Royal Caribbean's Icon of the Seas, launched in 2024 at about 250,800 gross "
                    "tons, with room for about 7,600 passengers and 2,350 crew; its sister ship Star of the Seas, launched "
                    "in 2025, is about the same size."}},
]
