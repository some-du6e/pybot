"""Practical travel cells for Africa and Oceania: {place id: {aspect: text}}, merged into the places
in places_africa_oceania.py by modules/travel_destinations.py. Places inherit their parent's cells
(great_barrier_reef -> australia). The safari place covers East and Southern Africa as a whole. Each
cell answers its ask in the first sentence."""

CELLS = {
    "australia": {
        "tipping": "Tipping isn't expected in Australia, since wages are high; round up or leave about 10% at a "
                   "restaurant for great service, and skip it at cafés and pubs.",
        "plugs": "Australia uses Type I plugs (two angled flat pins) at 230 volts, so US, UK and European visitors "
                 "need an adapter.",
        "water": "Yes, tap water is safe to drink in Australian cities and towns.",
        "driving": "Australia drives on the left, and an English-language US licence is fine for visits (carry an "
                   "International Driving Permit to be safe in some states). Watch for kangaroos at dawn and dusk, "
                   "and plan fuel stops carefully in the outback.",
        "monsoon": "Northern Australia, including Cairns, Darwin and the Great Barrier Reef, has a wet season from "
                   "about November to April, with heat, storms, possible cyclones and box jellyfish in the sea "
                   "(stinger season). May to October, the dry season, is the best time to go north.",
        "budget": "Australia is expensive: plan on about A$200 to $300 a day per person mid-range, and budget for "
                  "domestic flights, since distances are huge.",
        "etiquette": "Australians are laid-back: use first names, take your turn shouting (buying) a round at the "
                     "pub, and bring something to share at a barbecue. Swim between the flags, wear sunscreen, and "
                     "respect Aboriginal sacred sites, such as Uluru, which visitors may no longer climb.",
        "timezone": "Sydney and Melbourne are on UTC+10, or UTC+11 with daylight saving from October to April, "
                    "about 14 to 16 hours ahead of New York; Brisbane skips daylight saving, and Perth is 2 to 3 "
                    "hours behind Sydney.",
    },
    "new_zealand": {
        "tipping": "Tipping isn't expected in New Zealand; leave about 10% only for exceptional service.",
        "plugs": "New Zealand uses the same Type I plugs as Australia at 230 volts, so US and European visitors "
                 "need an adapter.",
        "water": "Yes, tap water is safe to drink in New Zealand.",
        "language": "English is the main language, and Māori words are everywhere: kia ora means hello, and haere "
                    "mai means welcome.",
        "driving": "New Zealand drives on the left, and an English-language US licence is valid for 12 months. "
                   "Roads are narrow and winding, so allow more time than the map says, and give way at one-lane "
                   "bridges as signed.",
        "budget": "New Zealand costs about NZ$200 to $300 a day per person mid-range; campervans and holiday parks "
                  "save money.",
        "money": "New Zealand uses the New Zealand dollar (NZD), and cards and contactless work almost everywhere, "
                 "even at small cafés, though some places add a small card surcharge.",
        "timezone": "New Zealand is on UTC+12, or UTC+13 with daylight saving from late September to early April, "
                    "about 16 to 18 hours ahead of New York and 19 to 21 ahead of Los Angeles, among the first "
                    "places to see each new day.",
    },
    "egypt": {
        "tipping": "In Egypt, tipping (baksheesh) is expected for almost every service: leave about 10% at "
                   "restaurants even when service is added, and carry small notes for guides, drivers, porters and "
                   "bathroom attendants.",
        "plugs": "Egypt uses Type C and F plugs (two round pins) at 220 volts, so US and UK visitors need a European "
                 "adapter.",
        "water": "Don't drink the tap water in Egypt: stick to sealed bottled water, and skip ice and raw salads at "
                 "cheaper places.",
        "language": "Arabic is the language of Egypt, and English is widely spoken at hotels and major sites. Salam "
                    "alaykum (hello), shukran (thank you) and la shukran (no thanks, handy with vendors) are useful.",
        "dress": "At mosques in Egypt, cover your shoulders, arms and legs, women cover their hair with a scarf, and "
                 "everyone takes off their shoes. Elsewhere, loose clothing that covers shoulders and knees is "
                 "respectful and keeps the sun off.",
        "money": "Egypt uses the Egyptian pound (EGP). Cash is king for taxis, markets and tips, so carry small "
                 "notes; hotels and bigger restaurants take cards, and ATMs are common in cities.",
        "timezone": "Egypt is on UTC+2, or UTC+3 in summer since it brought back daylight saving time in 2023, "
                    "which keeps it usually 7 hours ahead of New York and 10 hours ahead of Los Angeles.",
    },
    "morocco": {
        "tipping": "Tipping is customary in Morocco: leave about 10% at restaurants, a few dirhams at cafés, and tip "
                   "guides, drivers and hammam attendants.",
        "plugs": "Morocco uses Type C and E plugs (two round pins) at 220 volts, so US and UK visitors need a "
                 "European adapter.",
        "water": "Stick to bottled water in Morocco: city tap water is treated, but it often upsets visitors' "
                 "stomachs.",
        "language": "Moroccans speak Darija (Moroccan Arabic) and Amazigh (Berber), and French is widely used; "
                    "English is common in tourist areas. Salam alaykum (hello) and shukran (thank you) are useful.",
        "dress": "In Morocco, dress modestly, covering shoulders and knees, especially in the medinas and rural "
                 "areas; women don't need to cover their hair, though a light scarf is handy. Most mosques are "
                 "closed to non-Muslims, except Casablanca's Hassan II Mosque, which runs guided tours.",
        "packing": "For Morocco, pack loose, breathable clothes that cover your shoulders and knees, comfortable "
                   "shoes for the medinas' uneven lanes, a scarf for sun, dust and mosque visits, and a warm "
                   "layer, since desert and mountain nights get cold even in summer.",
        "etiquette": "In Morocco, greet with salam alaykum, use your right hand to eat and give things, haggle with "
                     "a smile in the souks, and ask before photographing people, who may expect a small tip. During "
                     "Ramadan, avoid eating or drinking in public in the daytime.",
        "money": "Morocco uses the dirham (MAD), a closed currency you get on arrival from ATMs or exchange "
                 "offices. You need cash in the souks, taxis and small restaurants, while riads and big hotels "
                 "take cards.",
        "timezone": "Morocco stays on UTC+1 most of the year, switching back to UTC+0 during Ramadan: 6 hours "
                    "ahead of New York in winter and 5 in summer.",
    },
    "south_africa": {
        "tipping": "In South Africa, tip 10 to 15% at restaurants, a few rand to car guards and petrol attendants, "
                   "and your guides and trackers at the end of a safari lodge stay.",
        "plugs": "South Africa uses Type M plugs (three large round pins) and the newer Type N at 230 volts; many "
                 "hotels have universal sockets, but bring a South African adapter.",
        "water": "Tap water is safe to drink in South Africa's cities, like Cape Town and Johannesburg.",
        "language": "South Africa has 12 official languages, including Zulu, Xhosa, Afrikaans and English, but "
                    "English is spoken everywhere visitors go. Try sawubona (hello in Zulu) or dankie (thanks in "
                    "Afrikaans).",
        "driving": "South Africa drives on the left, and an English-language US licence is accepted. Keep doors "
                   "locked and windows up in cities, avoid driving after dark in remote areas, and watch for "
                   "animals on rural roads.",
        "money": "South Africa uses the rand (ZAR). Cards and contactless are accepted almost everywhere, even at "
                 "markets, but carry some cash for tips to car guards and petrol attendants.",
        "timezone": "South Africa is on South Africa Standard Time (UTC+2) all year, with no daylight saving time: "
                    "7 hours ahead of New York in winter and 6 in summer, and 10 or 9 hours ahead of Los Angeles.",
    },
    "safari": {
        "tipping": "On safari, tip your guide about $10 to $20 per person per day and the camp staff about $5 to $10 "
                   "per guest per day, usually into a shared tip box, in US dollars or local currency.",
        "plugs": "Safari countries mix plug types: Kenya, Tanzania and Uganda mostly use UK-style three-pin plugs, "
                 "while South Africa, Botswana and Namibia use the large three-round-pin Type M, all at 220 to 240 "
                 "volts, so pack a universal adapter. Remote camps may charge devices only at set times.",
        "water": "Drink bottled or filtered water on safari: lodges and camps provide it, and tap water in most of "
                 "East and Southern Africa isn't safe for visitors.",
        "language": "On an East African safari, Swahili is the common language, though guides speak English: jambo "
                    "means hello, asante thank you and hakuna matata no worries. In Southern Africa, English is "
                    "widely spoken.",
        "monsoon": "East Africa's long rains fall from about late March to May and the short rains in November, "
                   "while Southern Africa's wet season runs from about November to March. The dry seasons are best "
                   "for game viewing, when animals gather at waterholes.",
        "etiquette": "On safari, stay quiet and seated in the vehicle, never stand up or get out unless your guide "
                     "says so, don't call out to or feed animals, and keep a respectful distance. Ask before "
                     "photographing people, especially in Maasai villages, and follow your camp's rules about "
                     "walking at night.",
        "money": "On safari, US dollars are widely used for tips and some park fees in Kenya and Tanzania (bring "
                 "newer bills, printed after 2009), and lodges take cards; South Africa, Botswana and Namibia have "
                 "their own currencies, and cards work well there.",
        "timezone": "East Africa (Kenya, Tanzania, Uganda) is on UTC+3 and southern Africa (South Africa, "
                    "Botswana, Zambia) on UTC+2, neither with daylight saving time: Nairobi is 8 hours ahead of "
                    "New York in winter and 7 in summer.",
    },
}
