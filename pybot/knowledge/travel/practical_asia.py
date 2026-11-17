"""Practical travel cells for Asia and the Middle East: {place id: {aspect: text}}, merged into the
places in places_asia.py by modules/travel_destinations.py. Cities inherit their country's cells
through `parent` (kyoto -> japan). Each cell answers its ask in the first sentence."""

CELLS = {
    "japan": {
        "tipping": "Don't tip in Japan: it isn't expected anywhere, and staff may even chase you down to return the "
                   "money. Good service is part of the price, and upscale hotels and restaurants may add a 10% "
                   "service charge.",
        "plugs": "Japan uses Type A two-flat-pin plugs, like the US, at 100 volts, so most American chargers work "
                 "without an adapter (three-prong plugs need one). Visitors from the UK, Europe or Australia need "
                 "an adapter; phone and laptop chargers handle 100 V fine.",
        "water": "Yes, tap water is safe to drink everywhere in Japan, and restaurants serve free water or tea with "
                 "every meal.",
        "driving": "Japan drives on the left, and to rent a car you need an International Driving Permit (the 1949 "
                   "Geneva type) along with your licence. Tolls are high and city parking is scarce, so drive only "
                   "in rural areas like Hokkaido, Okinawa or the Japanese Alps.",
        "dress": "Japan's temples and shrines have no strict dress code, but modest clothing is respectful. You'll "
                 "take off your shoes in temple halls, ryokans and some restaurants, so wear easy slip-on shoes and "
                 "socks without holes.",
        "meals": "Japanese meal times are early: lunch from about 11:30 am to 1:30 pm, when set-menu lunch deals are "
                 "cheapest, and dinner from 6 to 8 pm. Many restaurants close by 10 pm, but izakayas, ramen shops "
                 "and convenience stores keep going late.",
        "blossoms": "Cherry blossoms in Japan usually peak from late March to early April in Tokyo, Kyoto and Osaka, "
                    "and a few weeks later in the north (late April in Tohoku, early May in Hokkaido). The blooms "
                    "last about a week, so follow the bloom forecasts and book hotels early.",
        "foliage": "Japan's autumn leaves (koyo) peak from late October in Hokkaido and the mountains to mid "
                   "November to early December in Tokyo and Kyoto. Kyoto's temples, like Tofuku-ji and Eikando, "
                   "Nikko and Hakone are classic spots.",
        "monsoon": "Japan's rainy season (tsuyu) runs from early June to mid-July across most of the country, while "
                   "Hokkaido barely gets one; typhoons are most likely from August to October, mainly in Okinawa "
                   "and the south. Tsuyu means humid drizzle more than all-day downpours, so trips still work.",
        "timezone": "Japan is on Japan Standard Time (UTC+9) all year, with no daylight saving time: 14 hours "
                    "ahead of New York in winter and 13 in summer, and 17 or 16 hours ahead of Los Angeles. When "
                    "it's 8 pm in New York, it's 9 or 10 am the next day in Tokyo.",
    },
    "thailand": {
        "tipping": "Tipping isn't required in Thailand, but it's appreciated: leave the change or 20 to 50 baht at "
                   "casual restaurants, about 10% at nicer places without a service charge, and 50 to 100 baht for "
                   "guides, drivers and massage therapists.",
        "plugs": "Thailand uses 220-volt power, and most sockets take both US-style flat pins and European round "
                 "pins, so many chargers work without an adapter. UK plugs need one, and check that hair dryers "
                 "handle 220 V.",
        "water": "Don't drink the tap water in Thailand: stick to bottled or filtered water, which is cheap "
                 "everywhere, and use refill stations. Ice in restaurants and cafés is usually made from purified "
                 "water and is fine.",
        "language": "Thai is the language, and English is widely spoken in tourist areas. Learn sawasdee (hello) and "
                    "khob khun (thank you), adding khrap if you're a man or kha if you're a woman to be polite.",
        "driving": "Thailand drives on the left, and you need an International Driving Permit to rent a car or "
                   "scooter legally; many travel insurance policies won't cover a scooter crash without a "
                   "motorcycle licence. Traffic is chaotic, so many visitors use Grab or hire a driver instead.",
        "dress": "At Thai temples, cover your shoulders and knees (no tank tops, shorts or short skirts), take off "
                 "your shoes before entering temple buildings, and never point your feet at a Buddha image. The "
                 "Grand Palace in Bangkok is strict, so wear long trousers or a long skirt.",
        "monsoon": "Thailand's rainy season runs from about May to October in Bangkok, the north and the Andaman "
                   "coast (Phuket, Krabi), with the heaviest rain in September; the Gulf islands like Koh Samui get "
                   "theirs from October to December. Rain usually comes in short afternoon downpours, and prices "
                   "drop.",
        "timezone": "Thailand is on Indochina Time (UTC+7) all year, with no daylight saving time: 12 hours ahead "
                    "of New York in winter and 11 in summer, and 15 or 14 hours ahead of Los Angeles.",
    },
    "bali": {
        "tipping": "Tipping in Bali isn't required, but it's appreciated: many restaurants add a 5 to 10% service "
                   "charge, and 10,000 to 20,000 rupiah for drivers, porters and spa staff is a kind gesture.",
        "plugs": "Bali uses Type C and F plugs (two round pins) at 230 volts, so US and UK visitors need a "
                 "European-style adapter.",
        "water": "Don't drink Bali's tap water: use bottled or refill-station water, and be careful with ice and "
                 "salads at cheap places to avoid Bali belly.",
        "language": "Indonesian (Bahasa Indonesia) and Balinese are spoken, and English is common in tourist areas. "
                    "Terima kasih (thank you) and selamat pagi (good morning) are good to know.",
        "driving": "Bali drives on the left. To ride a scooter legally you need an International Driving Permit "
                   "that covers motorcycles, police stop tourists often, and traffic is chaotic, so many visitors "
                   "hire a driver instead.",
        "dress": "At Bali's temples, wear a sarong and sash (often lent or rented at the entrance) and cover your "
                 "shoulders. Don't climb on shrines, and step around the small canang sari offerings on the ground.",
        "monsoon": "Bali's rainy season runs from about November to March, with heavy afternoon showers and high "
                   "humidity, while April to October is the dry season. The wet months are greener, cheaper and "
                   "quieter, and mornings are often sunny.",
        "etiquette": "In Bali, use your right hand to give and receive things, dress modestly away from the beach, "
                     "don't touch anyone's head, and step around the offerings on the pavement. Wear a sarong at "
                     "temples, and keep calm and smiling when you bargain.",
        "money": "Bali uses the Indonesian rupiah (IDR), with big numbers: a simple meal might cost 50,000 rupiah. "
                 "Cards work in hotels and nicer restaurants, but carry cash for warungs, markets and drivers, and "
                 "use ATMs attached to banks.",
        "timezone": "Bali is on Central Indonesia Time (UTC+8), an hour ahead of Jakarta, with no daylight saving "
                    "time: 13 hours ahead of New York in winter and 12 in summer, and 16 or 15 hours ahead of Los "
                    "Angeles.",
    },
    "vietnam": {
        "tipping": "Tipping isn't required in Vietnam, but it's appreciated: leave small change or 5 to 10% at nicer "
                   "restaurants, and tip guides, drivers and Ha Long Bay cruise crews a little.",
        "plugs": "Vietnam uses 220-volt power, and most sockets take both US-style flat pins and European round "
                 "pins, so many chargers work without an adapter.",
        "water": "Don't drink the tap water in Vietnam; stick to bottled or filtered water. Ice in city restaurants "
                 "and cafés is usually made from purified water.",
        "language": "Vietnamese is the language, and English is common in hotels and tourist areas. Xin chào "
                    "(hello) and cảm ơn (thank you) go a long way, and a translation app helps with menus.",
        "monsoon": "Vietnam's rainy season depends on the region: about May to October in the north (Hanoi) and "
                   "south (Ho Chi Minh City), but September to December in central Vietnam (Hoi An, Hue, Da Nang), "
                   "when typhoons and floods are possible.",
        "dress": "At pagodas and temples in Vietnam, cover your shoulders and knees, take off your shoes before "
                 "going inside, and remove your hat. The Ho Chi Minh Mausoleum is strict: no shorts, tank tops or "
                 "short skirts.",
        "etiquette": "In Vietnam, dress modestly at temples, take off your shoes in homes, use both hands to give or "
                     "receive things from elders, and keep your cool when bargaining, since losing your temper "
                     "means losing face.",
        "money": "Vietnam uses the dong (VND), with notes up to 500,000 dong (about $20). Cash rules at street "
                 "stalls, markets and taxis, while hotels and nicer restaurants take cards; the blue 20,000 and "
                 "500,000 notes look alike, so check before you pay.",
        "timezone": "Vietnam is on Indochina Time (UTC+7) all year, with no daylight saving time: 12 hours ahead "
                    "of New York in winter and 11 in summer, and 15 or 14 hours ahead of Los Angeles.",
    },
    "korea": {
        "tipping": "Tipping isn't expected in South Korea, and people may be puzzled if you leave extra; upscale "
                   "hotels add a service charge instead.",
        "plugs": "South Korea uses Type C and F plugs (two round pins) at 220 volts, so US and UK visitors need an "
                 "adapter.",
        "water": "Tap water in South Korea is safe to drink, but most locals drink filtered water, and restaurants "
                 "serve it free.",
        "language": "Korean is the language; Seoul's subway and street signs are in English, but fewer people speak "
                    "it outside tourist areas. Annyeonghaseyo (hello) and kamsahamnida (thank you) go a long way, "
                    "and Papago is the best translation app.",
        "driving": "South Korea drives on the right, and you can rent a car with an International Driving Permit; "
                   "it's most useful on Jeju Island, while trains and buses are easier on the mainland.",
        "blossoms": "South Korea's cherry blossoms bloom from late March in Jeju and Busan to early April in Seoul. "
                    "Jinhae's festival, Seoul's Yeouido and Seokchon Lake, and Gyeongju are the famous spots.",
        "foliage": "Korea's autumn leaves peak from mid-October in the mountains to early November around Seoul; "
                   "Seoraksan and Naejangsan national parks and Seoul's palaces are classic spots.",
        "monsoon": "South Korea's monsoon (jangma) runs from late June to late July, with heavy rain and humidity, "
                   "and typhoons can follow in August and September. Spring and autumn are the nicest seasons.",
        "etiquette": "In South Korea, bow slightly when greeting, use both hands to give or receive things "
                     "(especially with elders), take off your shoes in homes and some restaurants, and let the "
                     "eldest start eating first. Don't stick chopsticks upright in rice.",
        "money": "South Korea uses the won (KRW). Cards and phones work almost everywhere, even in taxis and "
                 "markets, but carry some cash for street food, and use a T-money card for transport.",
        "timezone": "South Korea is on Korea Standard Time (UTC+9), the same as Japan, with no daylight saving "
                    "time: 14 hours ahead of New York in winter and 13 in summer, and 17 or 16 hours ahead of Los "
                    "Angeles.",
    },
    "china": {
        "tipping": "Tipping isn't customary in China and may even be refused in restaurants; the exception is "
                   "private tour guides and drivers, who do expect a tip.",
        "plugs": "China uses 220-volt power, and most sockets take US-style flat pins (Type A), European round pins "
                 "(Type C) and the angled Type I, so many chargers plug straight in; check your devices handle "
                 "220 V.",
        "water": "Don't drink tap water in China unless it's boiled: buy bottled water, or use the kettle and free "
                 "bottles hotels provide.",
        "language": "Mandarin Chinese is the official language, and English is limited outside big hotels and "
                    "tourist sites, so download a translation app and offline maps before you go. Nǐ hǎo (hello) "
                    "and xièxie (thank you) help.",
        "driving": "You can't drive in China on a foreign licence or an International Driving Permit; you'd need a "
                   "temporary Chinese licence, so most visitors use high-speed trains, taxis, DiDi or a hired "
                   "driver.",
        "etiquette": "In China, use both hands to give or take business cards and gifts, don't stick chopsticks "
                     "upright in rice, and let the host order and pay at group meals. Haggle at markets but not in "
                     "fixed-price shops, and avoid gifts of clocks, which are linked to death.",
        "timezone": "All of China runs on one time zone, China Standard Time (UTC+8), with no daylight saving "
                    "time: 13 hours ahead of New York in winter and 12 in summer, and 16 or 15 hours ahead of Los "
                    "Angeles.",
    },
    "india": {
        "tipping": "In India, tip about 10% at restaurants if no service charge is added, and give small amounts "
                   "(₹50 to ₹100) to porters, drivers and hotel staff; guides and drivers on multi-day tours expect "
                   "more.",
        "plugs": "India uses Type C, D and M plugs at 230 volts; a universal adapter covers them, and US devices "
                 "need one.",
        "water": "Don't drink the tap water in India: use sealed bottled or filtered water (many hotels provide "
                 "it), avoid ice from unknown sources, and brush your teeth with bottled water.",
        "language": "Hindi and English are India's main official languages, and each state has its own, like Tamil, "
                    "Bengali or Marathi. English works in hotels and tourist areas, and namaste (hello) and "
                    "dhanyavaad (thank you) are welcome everywhere.",
        "driving": "India drives on the left, but driving yourself isn't recommended, since traffic is chaotic and "
                   "rules are loosely followed. Hiring a car with a driver is cheap and the usual choice for "
                   "visitors.",
        "dress": "At temples, mosques and gurdwaras in India, cover your shoulders and legs, take off your shoes, "
                 "and cover your head at gurdwaras like Amritsar's Golden Temple, where scarves are provided. Some "
                 "temples bar leather, so leave belts and bags behind.",
        "packing": "For India, pack loose, lightweight cotton clothes that cover your shoulders and knees, a scarf "
                   "or shawl for temples and sun, slip-on shoes for the many places where you take them off, a "
                   "rain jacket in the monsoon, and a small medical kit with rehydration salts.",
        "budget": "India is very affordable: mid-range travel costs about $40 to $80 a day per person, and "
                  "backpackers manage on $25 or less, while heritage palace hotels cost far more.",
        "monsoon": "India's monsoon runs from about June to September across most of the country, with heavy rain "
                   "and flooding in Mumbai, Kerala and Goa, while Rajasthan gets less. October to March is the best "
                   "time for most trips.",
        "etiquette": "In India, greet with namaste, use your right hand to eat and to give or take things, take off "
                     "your shoes at temples and homes, and dress modestly, covering shoulders and knees. Public "
                     "displays of affection are frowned on, and it's polite to ask before photographing people.",
        "money": "India uses the rupee (₹, INR). Cash is still essential for street food, rickshaws and markets, "
                 "while hotels and restaurants take cards; visitors can't bring rupees in from abroad, so use an "
                 "ATM on arrival.",
        "timezone": "India uses a single time zone, India Standard Time (UTC+5:30), with no daylight saving time: "
                    "10.5 hours ahead of New York in winter and 9.5 in summer, and 13.5 or 12.5 hours ahead of Los "
                    "Angeles.",
    },
    "singapore": {
        "tipping": "Tipping isn't expected in Singapore: restaurants add a 10% service charge plus GST, and nobody "
                   "tips at hawker centres or in taxis.",
        "plugs": "Singapore uses UK-style Type G three-pin plugs at 230 volts, so US and European visitors need an "
                 "adapter.",
        "water": "Yes, Singapore's tap water is safe to drink straight from the tap.",
        "language": "English is Singapore's main working language, alongside Mandarin, Malay and Tamil, so getting "
                    "around is easy, and you'll hear Singlish phrases like can lah.",
        "budget": "Singapore is pricey for Asia: about S$200 to $300 a day per person mid-range, mostly for hotels, "
                  "but hawker centre meals cost S$4 to $8 and the MRT is cheap.",
        "etiquette": "Singapore is strict about rules: no littering, no eating or drinking on the MRT, no "
                     "jaywalking, and chewing gum isn't sold, all with real fines. At hawker centres, a packet of "
                     "tissues on a table means the seat is taken.",
        "money": "Singapore uses the Singapore dollar (SGD), and cards and contactless work almost everywhere, "
                 "including the MRT; some hawker stalls take only cash or QR payments, so carry a little cash.",
        "timezone": "Singapore is on UTC+8 all year, with no daylight saving time: 13 hours ahead of New York in "
                    "winter and 12 in summer, and 16 or 15 hours ahead of Los Angeles.",
    },
    "dubai": {
        "tipping": "In Dubai, many restaurants add a service charge, but tipping another 10 to 15% is common; round "
                   "up taxi fares and give porters, valets and drivers a few dirhams.",
        "plugs": "Dubai and the UAE use UK-style Type G three-pin plugs at 230 volts, so US and European visitors "
                 "need an adapter.",
        "water": "Dubai's tap water is desalinated and safe, but most people drink bottled water, which is cheap "
                 "everywhere.",
        "language": "Arabic is the official language, but English is spoken everywhere in Dubai, from shops to "
                    "taxis; marhaba (hello) and shukran (thank you) are nice touches.",
        "dress": "In Dubai, cover your shoulders and knees in malls, souks and old Dubai, and save swimwear for "
                 "beaches and pools. At the Jumeirah Mosque or Abu Dhabi's Sheikh Zayed Grand Mosque, women also "
                 "cover their hair and wear long, loose clothes (abayas are lent at the door).",
        "packing": "For Dubai, pack light, breathable clothes that cover your shoulders and knees for malls, souks "
                   "and the old town, plus swimwear for the beach and pool, sunglasses, a hat and high-SPF "
                   "sunscreen. Bring a light layer or scarf, since malls, taxis and the metro are strongly "
                   "air-conditioned.",
        "money": "Dubai uses the UAE dirham (AED), pegged to the US dollar at about 3.67; cards are accepted "
                 "almost everywhere, but carry some cash for the souks, small shops and the abra water taxis.",
        "timezone": "Dubai is on Gulf Standard Time (UTC+4) all year: 9 hours ahead of New York in winter and 8 in "
                    "summer, and 12 or 11 hours ahead of Los Angeles.",
    },
    "maldives": {
        "tipping": "Maldives resorts add a 10% service charge, but many guests also tip their butler, room "
                   "attendant and dive crew, often in US dollars at the end of the stay.",
        "plugs": "The Maldives uses UK-style Type G three-pin plugs at 230 volts, though many resorts have "
                 "universal sockets.",
        "water": "Drink the bottled or filtered water your resort provides; tap water in the Maldives is "
                 "desalinated and best avoided.",
        "dress": "On local islands and in Malé, dress modestly (cover your shoulders and knees) and wear swimwear "
                 "only on designated bikini beaches; resorts have no dress rules beyond their restaurants.",
        "monsoon": "The Maldives' wet southwest monsoon runs from about May to October, bringing more rain, wind "
                   "and choppy seas, while December to April is the dry, sunny season. The wet months are cheaper "
                   "and still warm.",
        "money": "The Maldives uses the rufiyaa (MVR), but resorts price everything in US dollars and charge it to "
                 "your room, so you rarely need cash; bring small US bills for tips.",
        "timezone": "The Maldives is on UTC+5 all year, 10 hours ahead of New York in winter and 9 in summer, "
                    "though some resorts set their clocks an hour ahead on their own island time to give guests "
                    "more daylight.",
    },
}
