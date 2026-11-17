"""Hired and shared rides: taxis, ride-hailing apps, carpools, rental cars and car sharing.
Carpool benefits and safety, taxi alternatives and booking a taxi ahead are answered elsewhere
(list rows and the topic fallback), so those cells are left out here."""

MODES = [
    {"id": "taxi",
     "keywords": ["taxi", "taxis", "taxicab", "taxicabs", "cab", "cabs", "minicab", "minicabs"],
     "names": [r"taxis?", r"taxicabs?", r"cabs?", r"minicabs?"],
     "not": [r"cab (sav|sauv|franc)\w*", r"(truck|tractor|crew|double|extended|king|regular) cab", r"cab of (the|my|a) truck",
             r"taxi (driver|drivers) (job|jobs|salary|license|licence)", r"(become|becoming|be) an? (taxi|cab) driver",
             r"water taxis?", r"taxi (way|ways)|taxiway\w*|taxi(ing|s)? (to|on) the runway", r"(driverless|self driving|autonomous|robo) ?(taxis?|cabs?)|robotaxis?|waymo"],
     "carried": False,
     "safety": "Licensed taxis are generally safe. Use an official taxi rank or book through the company or a taxi app, "
               "check the driver's ID and that the meter is running, sit in the back, and share your trip details with a "
               "friend. Avoid unmarked cars offering rides at airports and stations.",
     "cost": "Taxis are metered almost everywhere: in US cities, expect a starting fee of about $3 plus roughly $2 to $3.50 "
             "a mile, so a 5-mile ride often costs $15 to $25 before the tip, with extra for nights, airports or waiting "
             "in traffic. Many airports have flat fares to downtown, and asking for an estimate first avoids surprises.",
     "tipping": "In the US and Canada, tip taxi drivers about 15 to 20% of the fare, a bit more if they help with heavy "
                "bags. In the UK and much of Europe, rounding up or about 10% is normal, and in Japan and South Korea "
                "tipping isn't expected.",
     "first_time": "You can hail a taxi on the street when its roof light is on, wait at a taxi rank at stations, airports "
                   "and hotels, or book one by phone or in a taxi app. Tell the driver where you're going, check that "
                   "the meter starts, and ask for a receipt in case you leave something behind.",
     "kids": "In many places, including most US states and the UK, licensed taxis are exempt from car seat laws, but a "
             "crash is just as dangerous, so bring your own car seat or a travel booster if you can. Some taxi companies "
             "and ride apps offer cars with child seats if you book ahead.",
     "pets": "Service dogs must be accepted by law in most countries, but other pets are up to the driver, so mention your "
             "pet when you book. A carrier for a small pet or a blanket for a dog helps, and apps like Uber Pet let you "
             "request a pet-friendly ride for a small extra fee.",
     "luggage": "A standard taxi fits about two large suitcases plus carry-ons, so for a family or lots of bags, book a "
                "minivan or XL taxi ahead. Drivers usually help load the bags, and some cities add a small luggage "
                "charge.",
     "downsides": "Taxis usually cost more than rideshare apps or transit, the meter keeps running in traffic, and they can "
                  "be hard to find late at night or outside city centers. In some places drivers take long routes or "
                  "refuse card payment, so ask for the meter and check how to pay first.",
     "etiquette": "Sit in the back unless it's normal to ride up front (as in Australia), say where you're going clearly, "
                  "and keep food and loud calls to a minimum. Wear your seatbelt, have your payment ready, and tip the "
                  "usual amount for the country."},

    {"id": "rideshare",
     "keywords": ["uber", "ubers", "lyft", "lyfts", "rideshare", "rideshares", "ridesharing", "ride", "rides", "hailing"],
     "names": [r"ubers?", r"lyfts?", r"ride ?shar(e|es|ing)", r"ride ?hail(ing)?", r"rideshares?"],
     "not": [r"uber ?eats", r"(drive|driving|work|working) (for|as an?) (uber|lyft|rideshare)",
             r"(uber|lyft|rideshare) driver (job|jobs|pay|salary|earnings|requirements|account)",
             r"(become|becoming|be) an? (uber|lyft|rideshare) driver", r"door ?dash",
             r"ride ?shar(e|ing) with (my )?(coworkers|colleagues|neighbors|neighbours|friends)", r"(driverless|self driving|autonomous) (uber|ubers|lyft|lyfts|rides?|ride ?shar\w*)|robotaxis?|waymo"],
     "carried": False,
     "safety": "Uber and Lyft are generally safe, and a few habits help: match the license plate, car and driver photo in "
               "the app before you get in, ask the driver who they're picking up instead of giving your name, sit in the "
               "back, and share your trip status with a friend. Wait indoors until the car arrives.",
     "cost": "Uber and Lyft prices combine a base fare, per-mile and per-minute rates and a booking fee, so a typical "
             "15- to 20-minute city ride often costs about $15 to $30 in the US, more at rush hour, late at night or in "
             "bad weather when surge pricing kicks in. Compare both apps, and schedule airport rides ahead.",
     "tickets": "You don't usually need to, since a car typically arrives within a few minutes in cities, but for an "
                "early-morning airport run or a busy holiday you can schedule a ride ahead in the Uber or Lyft app, up to "
                "30 days in advance. Scheduling locks in a price estimate and a pickup time.",
     "tipping": "Tipping on Uber and Lyft isn't required, but in the US it's customary to tip 15 to 20% or a few dollars "
                "in the app after the ride, and drivers keep all of it. Tip a bit more for help with heavy bags, a long "
                "wait or bad weather.",
     "first_time": "Download the app, add a payment method, and enter where you're going: you'll see the price and can "
                   "pick a ride type, like standard, XL for groups, or a shared ride. Confirm the pickup spot, then match "
                   "the plate, car and driver photo before you get in; you pay, tip and rate in the app afterward.",
     "kids": "Unlike taxis, rideshare cars in most US states must follow car seat laws, so bring your own car seat or "
             "booster, or use Uber Car Seat where it's offered. Riders need to be 18 for their own account, though Uber "
             "and Lyft offer teen accounts for 13- to 17-year-olds in some areas, with parents following each trip.",
     "pets": "Uber Pet and Lyft's pet-friendly rides let you bring a pet for a small extra fee, usually a few dollars. "
             "Otherwise it's up to the driver, so message them first and use a carrier or a blanket. Service animals "
             "must be accepted on every ride by law.",
     "luggage": "A standard Uber or Lyft fits about two large suitcases and two carry-ons; for more bags or people, choose "
                "UberXL or Lyft XL, which seat six. For airport pickups, follow the signs to the rideshare zone and set "
                "your pickup to the right terminal.",
     "benefits": "Ride-hailing apps show the price upfront, let you track the car as it arrives, take payment "
                 "automatically, and let you rate every driver, so there's no haggling or hunting for cash. They're "
                 "usually cheaper than taxis outside peak times and run 24/7 in most cities.",
     "downsides": "Prices jump with surge pricing at rush hour, late at night, in bad weather and after big events, and "
                  "waits and cancellations are common in suburbs and small towns. You also need a working phone with "
                  "data, and solo rides cost far more than transit.",
     "eco": "A solo Uber or Lyft ride emits more CO2 than driving yourself, because drivers also cover empty miles "
            "between passengers. Shared rides, electric options like Uber Green, and combining rideshare with transit "
            "make it greener.",
     "etiquette": "Be at the pickup spot when the car arrives, sit in the back, greet the driver and confirm their name, "
                  "and ask before eating, drinking or changing the music. Keep your seatbelt on, close the door gently, "
                  "and rate and tip after the ride."},

    {"id": "carpool",
     "incentives": "Many cities, states and employers reward carpoolers: free or reserved parking, HOV lanes and toll "
                   "discounts, subsidized vanpools, pre-tax commuter benefits for vanpools, and guaranteed-ride-home "
                   "programs if you get stuck at work. Check your employer's commuter program and your region's ride-share "
                   "agency, often reachable through 511.",
     "keywords": ["carpool", "carpools", "carpooling", "carpooled", "carpooler", "carpoolers", "pool", "pooling", "vanpool",
                  "vanpools", "vanpooling", "van", "share", "sharing"],
     "names": [r"car ?pool(s|ing|ed|ers?)?", r"vanpool(s|ing)?", r"van pool(s|ing)?",
               r"ride ?shar(e|ing) with (my )?(coworkers|colleagues|neighbors|neighbours|friends)",
               r"car shar(e|ing) with (a |my )?(coworker|coworkers|colleague|colleagues|neighbor|neighbors|friend|friends)"],
     "carried": False,
     "cost": "Sharing with one other person roughly halves your gas, tolls and parking, and with three people it cuts "
             "them by about two-thirds, often $1,000 or more a year on a typical commute. To split fairly, divide those "
             "costs equally or take turns driving; if one person always drives, agree on a per-mile share upfront (many "
             "use the IRS mileage rate as a guide).",
     "downsides": "The main downsides are less flexibility and a little more time: you leave and come home on the group's "
                  "schedule, so staying late or running errands is harder, pickups add detours, and one late rider holds "
                  "everyone up. Agreeing on a wait limit, a cost split and a backup ride home avoids most of the friction.",
     "pros_cons": "Pros: you split gas, tolls and parking, get to use the faster carpool lanes, and share the driving and "
                  "the emissions. Cons: you lose some say over when you leave, pickups add time, and one late rider holds "
                  "everyone up. It works best with two to four people who live close together and keep similar hours.",
     "worth": "Usually, yes, if someone nearby keeps similar hours: sharing with one other person roughly halves your gas, "
              "tolls and parking, and you can use the faster carpool lanes. It pays off less when your schedule changes "
              "a lot or the pickup adds a big detour, so try it for a week or two before committing.",
     "rules": "Carpooling itself needs no special license, as long as riders only share costs rather than pay the driver "
              "a profit. Carpool (HOV) lanes usually need at least two people in the car, counting the driver, and three "
              "on some busy highways; the signs show the minimum and the hours, and driving solo in one can cost a fine of "
              "a few hundred dollars.",
     "etiquette": "Be ready on time, since most carpools agree on a short wait limit like five minutes, and text early if "
                  "you're running late or not coming. Agree on music, calls, food and temperature, keep the car clean, "
                  "and pay your share or take your turn driving without being reminded.",
     "first_time": "Start by asking coworkers or neighbors who live nearby, or check your employer's commuter program, "
                   "your region's ride-matching service and community boards. Agree on a schedule, pickup spots, a wait "
                   "limit and how costs are split, and try it for a week or two before committing.",
     "how_it_works": "In a carpool, two or more people who live and work near each other share one car for the trip, taking "
                     "turns driving or splitting gas, tolls and parking. A vanpool is the bigger version: 5 to 15 commuters "
                     "share a leased van that one or two of them drive, and the monthly fare, often subsidized by employers "
                     "or transit agencies, covers the van, fuel and insurance.",
     "eco": "Carpooling cuts emissions per person roughly in half with two people and by two-thirds with three, since "
            "everyone shares one car's CO2. It also means fewer cars in traffic and less parking needed.",
     "kids": "For a school carpool, agree on a weekly schedule and backup drivers, make sure every car has the right car "
             "seat or booster for each child, share emergency contacts and allergies, and set clear rules on pickup "
             "times and snacks in the car."},

    {"id": "car_rental",
     "documents": "To rent a car you'll need your valid driver's license, a credit card in the driver's name and often a "
                  "second ID; abroad, many countries also want an International Driving Permit alongside your license, "
                  "and some agencies ask for your passport and return flight details.",
     "insurance": "You often don't need the counter's insurance: your own US auto policy usually extends to rentals, and "
                  "many credit cards include collision damage cover when you pay with them. Check both before you go; if "
                  "you have neither, or you're renting abroad, the rental company's collision damage waiver (about $15 "
                  "to $30 a day) is worth it.",
     "tickets": "Yes, book a rental car as early as you can, especially for holidays and summer, since prices rise as cars "
                "sell out and most bookings can be canceled for free. Check the price again a week or two before your "
                "trip, because rates sometimes drop and you can rebook.",
     "keywords": ["rental", "rentals", "rent", "renting", "rented", "hire", "hiring", "hertz", "avis", "sixt"],
     "names": [r"rental cars?", r"car rentals?", r"rent(ing|ed)? (a|an) (car|suv|van|minivan|convertible)",
               r"hir(e|ing) (a|an) car", r"car hire", r"rent a car", r"(hertz|avis|enterprise|sixt|alamo) (rental|rentals|car|cars)"],
     "carried": False,
     "first_time": "To rent a car you'll need a valid driver's license, a credit card in the driver's name (debit cards "
                   "often mean extra checks or a bigger deposit), and usually to be 25 or older, since drivers 21 to 24 pay "
                   "a young-driver fee. Before you drive off, photograph any damage, check the fuel level and policy "
                   "(full-to-full is best), and know what insurance you already have.",
     "cost": "Rental cars in the US usually cost about $40 to $80 a day for an economy car before taxes and fees, which "
             "can add 20 to 30% at airports. The counter's insurance adds about $15 to $30 a day, and drivers under 25 pay "
             "roughly $20 to $35 a day extra. Book early, compare prices, and skip the prepaid fuel.",
     "rules": "In the US the minimum rental age is usually 20 or 21 (18 in New York and Michigan), and drivers under 25 pay "
              "a daily young-renter fee. Abroad, many countries also want an International Driving Permit with your "
              "license, and some companies set an upper age limit around 70 to 75.",
     "kids": "Rental companies rent car seats for about $10 to $15 a day, often capped per rental, but quality varies, so "
             "many parents bring their own, and US airlines check car seats for free. Reserve the seat when you book, and "
             "check it's installed properly and fits your child's age and size.",
     "pets": "Most big rental companies allow pets as long as you return the car clean and free of pet hair, or you'll pay "
             "a cleaning fee. Use a crate or a seat cover, and check the company's pet policy when you book.",
     "tips": "Book early and compare prices across sites, pick up away from the airport if it's cheaper, and photograph "
             "the car inside and out before you leave. Check whether your own insurance or credit card covers rentals "
             "before buying the counter's, return the car with a full tank, and keep your receipts."},

    {"id": "car_sharing",
     "downsides": "Car sharing works best for short, planned trips: cars can be scarce at busy times, you pay by the hour "
                  "and per mile beyond a daily limit, and late returns carry fees. You also need to leave the car clean and "
                  "fueled for the next person.",
     "keywords": ["share", "sharing", "zipcar", "turo", "getaround", "club"],
     "names": [r"car ?shar(e|ing)( service| services| app| apps| program| programs| club| clubs)?", r"car clubs?", r"zipcars?",
               r"turo", r"getaround"],
     "not": [r"car shar(e|ing) with"],
     "carried": False,
     "first_time": "Car-sharing services like Zipcar let you rent a car by the hour: you sign up once (they check your "
                   "driving record), book a car in the app, unlock it with your phone or card, and return it to its home "
                   "spot, or park anywhere in the zone with free-floating services. Gas and insurance are usually "
                   "included.",
     "cost": "Zipcar-style car sharing usually costs a monthly or yearly membership plus about $10 to $20 an hour or $80 "
             "to $150 a day, with gas and insurance included. If you drive less than a few thousand miles a year, it's "
             "often far cheaper than owning a car, and peer-to-peer apps like Turo can be cheaper for whole days.",
     "benefits": "Car sharing gives you a car when you need one without paying for insurance, maintenance, parking or "
                 "depreciation, and you can pick the right car for each trip, from a small hatchback to a van. It works "
                 "best in cities where you walk, bike or take transit most days."},
]
