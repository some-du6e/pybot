"""Travel destinations in Asia and the Middle East: place x aspect cells for
modules/travel_destinations.py. See that module's docstring for the keys."""

PLACES = [
    {"id": "japan", "names": ["japan"], "adj": ["japanese"],
     "islands": "Japan's island highlights are Okinawa for beaches, coral reefs and its own culture, Miyajima for "
                "the floating torii gate near Hiroshima, Yakushima for ancient cedar forests, and Naoshima for art "
                "museums in the Seto Inland Sea.",
     "not": ["japanese beetle", "japanese maple", "japanese class", "learn japanese", "japanese restaurant",
             "sea of japan"],
     "flight_time": "Nonstop flights from the US West Coast to Tokyo take about 11 to 12 hours, and from the "
                    "East Coast about 13 to 14 hours; the flight home is an hour or two shorter thanks to the "
                    "jet stream. With a connection, plan on 15 to 20 hours in total.",
     "overview": "Japan is an amazing choice. Get a Suica card for the trains, carry some cash, and split your "
                 "time between Tokyo and Kyoto, adding Osaka or Hiroshima if you can. Spring blossoms and autumn "
                 "leaves are the prettiest seasons; book ryokans and popular restaurants early, and don't tip.",
     "attractions": "Japan's classics are Tokyo (Shibuya Crossing, Senso-ji temple in Asakusa, Shinjuku and the "
                    "teamLab digital art museums), Kyoto (the red torii gates of Fushimi Inari, the golden "
                    "Kinkaku-ji and the Arashiyama bamboo grove), the friendly deer of Nara, Osaka's Dotonbori, "
                    "Hiroshima's Peace Memorial, and Mount Fuji from Hakone.",
     "best_time": "Spring (late March to early April) for the cherry blossoms and autumn (October to November) "
                  "for the red maple leaves are the best times to visit Japan, with mild, clear weather. Summer "
                  "is hot and humid, with a rainy season in June, and Golden Week (late April to early May) is "
                  "crowded and expensive.",
     "transport": "Trains are the best way around Japan: the Shinkansen bullet train links Tokyo, Kyoto, Osaka "
                  "and Hiroshima, and city subways are fast and spotless. A Suica or Pasmo IC card (also in Apple "
                  "Wallet) covers local trains, buses and convenience stores. Since its 2023 price rise, the "
                  "Japan Rail Pass pays off only for long trips like Tokyo to Hiroshima and back, so price your "
                  "route first.",
     "stay": "Japan has good options at every budget: business hotels like Toyoko Inn or Dormy Inn for clean, "
             "central rooms, capsule hotels for a cheap novelty night, hostels, and at least one night in a "
             "ryokan, a traditional inn with tatami rooms, futons, hot-spring baths and a multi-course dinner. In "
             "Tokyo, Shinjuku and Shibuya are convenient bases; in Kyoto, stay near Kyoto Station or Gion.",
     "souvenirs": "Popular Japanese souvenirs include matcha and green tea, wagashi sweets and regional KitKat "
                  "flavours, chopsticks, a folding fan or furoshiki wrapping cloth, Japanese kitchen knives, and "
                  "anime or Ghibli goods from Akihabara. Don Quijote stores stock almost everything, and many "
                  "shops offer tax-free shopping for tourists.",
     "crafts": "Japan is famous for its crafts: look for washi paper, lacquerware, Arita or Kutani porcelain, "
               "Kyoto's Kiyomizu pottery, hand-forged knives from Sakai or Seki, indigo-dyed textiles, kokeshi "
               "dolls and furoshiki cloths. Kyoto's shops around Nishiki Market and Kiyomizu-dera are great for "
               "browsing.",
     "food": "In Japan, try sushi at a counter or conveyor-belt restaurant, a bowl of ramen, tempura, "
             "okonomiyaki and takoyaki in Osaka, wagyu beef, and kaiseki, the multi-course meal of Kyoto. "
             "Convenience-store onigiri and egg sandwiches are surprisingly good, and department-store food halls "
             "(depachika) are a feast.",
     "culture": "To experience Japanese culture, stay a night in a ryokan, soak in an onsen hot spring, join a "
                "tea ceremony in Kyoto, and visit temples early before the crowds. Catch a local festival "
                "(matsuri) if one is on, take a cooking class, and eat at a tiny izakaya. Learn a few words like "
                "arigatou gozaimasu (thank you).",
     "etiquette": "A few Japanese etiquette basics: take off your shoes in homes, ryokans and some temples; "
                  "don't tip, since it can cause confusion; keep your voice down and phone calls off on trains; "
                  "avoid eating while walking; and never stand chopsticks upright in rice. Carry your trash, as "
                  "public bins are rare.",
     "money": "Japan is still fairly cash-based: cards work in hotels, chains and big stores, but carry yen for "
              "small restaurants, shrines and rural areas, and 7-Eleven ATMs reliably take foreign cards. Don't "
              "tip anywhere; good service is simply expected.",
     "language": "Handy Japanese phrases: konnichiwa (hello), arigatou gozaimasu (thank you), sumimasen (excuse "
                 "me, also used to call a waiter), eigo o hanasemasu ka? (do you speak English?) and kore o "
                 "kudasai (this one, please). City signs and trains are in English too, and a translation app's "
                 "camera mode helps with menus.",
     "safety": "Japan is one of the safest countries in the world: violent crime and pickpocketing are rare, and "
               "lost wallets often come back. The main risks are natural, so note the earthquake guidance in your "
               "hotel and install the Safety Tips app for alerts. In nightlife areas like Kabukicho, ignore touts.",
     "packing": "For Japan, pack light: you'll carry bags on trains, and luggage forwarding (takkyubin) can ship "
                "suitcases between hotels. Bring comfortable slip-on shoes, since you'll take them off often, "
                "socks without holes, a small towel or handkerchief (many restrooms have no paper towels), a coin "
                "purse and a bag for your trash.",
     "photo": "Shoot Japan's icons early: Fushimi Inari and the Arashiyama bamboo grove are nearly empty around "
              "sunrise, and golden hour flatters temples. Look for contrasts like Shinjuku's neon alleys at night "
              "or Mount Fuji framed by the Chureito Pagoda. Ask before photographing people, and note that Gion's "
              "private lanes and some temple interiors ban photos.",
     "daytrips": "From Tokyo, take day trips to Nikko's shrines, Kamakura's Great Buddha, or Hakone for Mount "
                 "Fuji views and hot springs. From Kyoto, go to Nara's deer park and giant Buddha (under an hour), "
                 "Osaka for street food, or Himeji Castle. Hiroshima and Miyajima are an easy day by Shinkansen "
                 "from Osaka.",
     "duration": "Ten days to two weeks is ideal for a first trip to Japan: about four days in Tokyo, three in "
                 "Kyoto with a day trip to Nara, one or two in Osaka, and a night in Hakone or Hiroshima. With "
                 "only a week, stick to Tokyo and Kyoto.",
     "budget": "Japan is cheaper than many expect: business hotels run about ¥10,000-20,000 a night, a bowl of "
               "ramen is around ¥1,000, and convenience-store meals are cheap and good. Use an IC card instead "
               "of taxis, eat set lunches, and price the JR Pass against single tickets before buying it.",
     "car": "You don't need a car in most of Japan: trains and buses cover the cities, and driving in Tokyo is "
            "slow, with expensive parking. A rental car is worth it in Hokkaido, Okinawa and the countryside; "
            "you'll need an International Driving Permit from home, and Japan drives on the left."},

    {"id": "tokyo", "names": ["tokyo"], "parent": "japan",
     "overview": "Tokyo is a fantastic choice. Base yourself in Shinjuku or Shibuya, get a Suica card for the "
                 "trains, and mix temples like Senso-ji with neon nights in Shinjuku and the food halls in "
                 "department stores. It's huge, so plan each day around one or two neighbourhoods.",
     "attractions": "Tokyo's must-sees are Senso-ji temple in Asakusa, the Shibuya Scramble Crossing (watch it "
                    "from Shibuya Sky), Meiji Shrine next to Harajuku, Shinjuku's neon streets and Golden Gai "
                    "bars, the teamLab digital art museums, and Tsukiji Outer Market for breakfast sushi. For "
                    "views, go up the Tokyo Skytree or the free Metropolitan Government Building observatory.",
     "transport": "Tokyo's trains and subways go everywhere: the JR Yamanote loop line links Shinjuku, Shibuya, "
                  "Harajuku, Ueno and Tokyo Station, and the Tokyo Metro fills the gaps. Tap a Suica or Pasmo "
                  "card at the gates and avoid the 8 to 9 am rush. Taxis are clean but pricey, and trains stop "
                  "around midnight.",
     "transit": "Tokyo has two subway systems, Tokyo Metro and Toei, plus JR lines like the Yamanote loop; "
                "together they make the world's busiest rail network, and Shinjuku Station is the busiest station "
                "on earth, with about 3.5 million passengers a day. One Suica or Pasmo card works on all of them.",
     "stay": "Shinjuku is Tokyo's most convenient base, with its huge station; Shibuya is lively and central; "
             "Ginza and the area around Tokyo Station suit a quieter, upscale stay; and Asakusa and Ueno are "
             "cheaper and more traditional. Pick a hotel a few minutes' walk from a JR Yamanote line station.",
     "food": "In Tokyo, eat sushi at Tsukiji Outer Market, ramen at a ticket-machine shop (Ichiran and Afuri are "
             "easy starters), yakitori under the train tracks in Yurakucho, monjayaki in Tsukishima, and "
             "everything in a depachika food hall. The izakayas of Shinjuku's Omoide Yokocho are great for small "
             "plates and a beer."},

    {"id": "kyoto", "names": ["kyoto"], "parent": "japan",
     "overview": "Kyoto is a highlight of any Japan trip. Give it at least three days, see Fushimi Inari and "
                 "Kiyomizu-dera early before the crowds, and walk the lanes of Gion at dusk. A night in a ryokan "
                 "and a day trip to Nara's deer park round it out nicely.",
     "attractions": "Kyoto's highlights are the thousands of orange torii gates at Fushimi Inari, the golden "
                    "Kinkaku-ji pavilion, Kiyomizu-dera's wooden terrace, the Arashiyama bamboo grove, and the "
                    "old geisha district of Gion. Visit the big sights at opening time; Fushimi Inari is open "
                    "around the clock and quietest at dawn.",
     "transport": "In Kyoto, buses reach most temples but get crowded, so mix them with the subway, the JR line "
                  "to Arashiyama and Fushimi Inari, and the Keihan line along the river. Renting a bicycle is a "
                  "great way to see the flat city, and an IC card like Suica or ICOCA works on almost everything.",
     "stay": "In Kyoto, stay near Kyoto Station for easy train connections, around Shijo and Kawaramachi for "
             "restaurants and shopping, or in Gion and Higashiyama for old-town charm near the temples. It's the "
             "best place in Japan to splurge on a ryokan or a restored machiya townhouse.",
     "food": "Kyoto is the home of kaiseki, the refined multi-course meal, as well as yudofu (simmered tofu), "
             "yuba (tofu skin) and matcha everything. Wander Nishiki Market for pickles, skewers and sweets, and "
             "try a shojin ryori Buddhist vegetarian lunch at a temple in Arashiyama."},

    {"id": "osaka", "names": ["osaka"], "parent": "japan",
     "transport": "Osaka is easy by train: the Osaka Metro's Midosuji Line runs through Umeda, Shinsaibashi and Namba, "
                  "and the JR Osaka Loop Line circles the center, with the JR Pass covering JR lines. Tap an ICOCA or "
                  "other IC card, or your phone, at the gates, and Kyoto, Nara and Kobe are all under an hour away by "
                  "train.",
     "transit": "Osaka's subway is the Osaka Metro: eight subway lines plus the New Tram, the busiest being the "
                "Midosuji Line through Umeda, Shinsaibashi and Namba, while JR West's Osaka Loop Line circles the "
                "center above ground. Pay with an ICOCA or any Japanese IC card.",
     "overview": "Osaka is fun and food-obsessed: base yourself around Namba or Umeda, eat takoyaki and "
                 "okonomiyaki in Dotonbori, see Osaka Castle, and use it as a hub for day trips to Kyoto, Nara "
                 "and Himeji.",
     "attractions": "Osaka's best sights are Dotonbori's neon canal and food stalls, Osaka Castle and its park, "
                    "the retro Shinsekai district, Kuromon Market, Universal Studios Japan with Super Nintendo "
                    "World, and the Umeda Sky Building's observatory. Kyoto and Nara are each under an hour away.",
     "food": "Osaka is called Japan's kitchen, so eat your way through Dotonbori: takoyaki (octopus balls), "
             "okonomiyaki (savoury pancakes), kushikatsu (fried skewers) and kitsune udon. Kuromon Market is "
             "great for fresh seafood and wagyu skewers."},

    {"id": "hiroshima", "names": ["hiroshima", "miyajima"], "parent": "japan",
     "attractions": "In Hiroshima, see the Peace Memorial Park and Museum and the Atomic Bomb Dome, then take the "
                    "ferry to Miyajima island for the \"floating\" torii gate of Itsukushima Shrine, friendly "
                    "deer and the hike or ropeway up Mount Misen. Try Hiroshima-style okonomiyaki, layered with "
                    "noodles."},

    {"id": "thailand", "names": ["thailand", "bangkok", "phuket", "chiang mai", "krabi", "koh samui"],
     "adj": ["thai"], "not": ["thai curry recipe", "thai basil", "thai restaurant"],
     "flight_time": "There are no nonstop flights from the US to Thailand, so plan on about 17 to 22 hours of "
                    "travel with one connection, often in Tokyo, Seoul, Taipei, Hong Kong or the Middle East, "
                    "with the West Coast at the shorter end.",
     "safety": "Thailand is generally safe for travellers. Street food is usually fine: pick busy stalls where"
               " food is cooked fresh in front of you, and drink bottled water. Watch for common scams like "
               "the \"Grand Palace is closed today\" tuk-tuk trick, use Grab or metered taxis, and wear a helmet"
               " on scooters.",
     "budget": "Thailand is very affordable: street-food meals cost about 50 to 100 baht ($1.50 to 3), "
               "guesthouses around 500 to 1,000 baht a night and comfortable hotels 1,500 to 3,000 baht. The "
               "islands and Bangkok's rooftop bars cost more, while overnight trains and buses keep transport "
               "cheap.",
     "packing": "For Thailand, pack light, breathable clothes plus one outfit that covers shoulders and knees "
                "for temples, sandals you can slip off at temple doors, reef-safe sunscreen, insect repellent "
                "and a light rain jacket for the wet season. Clothes are cheap there, so leave room in your "
                "bag.",
     "overview": "Thailand is a great pick. A classic two-week route is Bangkok for temples and street food, "
                 "Chiang Mai for culture and elephant sanctuaries, then a few days on the islands around Krabi, "
                 "Phuket or Koh Samui. Go between November and February for the best weather, and dress modestly "
                 "at temples.",
     "attractions": "Thailand's highlights are Bangkok's Grand Palace, Wat Pho and Wat Arun, the temples and night "
                    "markets of Chiang Mai, ethical elephant sanctuaries in the north, and the islands and "
                    "beaches: Phuket, Krabi's Railay Beach, Koh Phi Phi and Koh Samui. The ancient ruins of "
                    "Ayutthaya make an easy day trip from Bangkok.",
     "best_time": "The best time to visit Thailand is the cool, dry season from November to February, with "
                  "sunny days and lower humidity. March to May is very hot, and the rainy season runs roughly "
                  "June to October, though the Gulf islands like Koh Samui get their heaviest rain from October "
                  "to December instead.",
     "transport": "In Bangkok, use the BTS Skytrain and MRT subway to beat the traffic, the river boats on the "
                  "Chao Phraya, and the Grab app for taxis. Between regions, cheap domestic flights save time, "
                  "while the overnight sleeper train to Chiang Mai is an experience in itself. Ferries and "
                  "speedboats connect the islands.",
     "stay": "In Bangkok, stay near the BTS Skytrain in Sukhumvit or Silom for convenience, or by the river for "
             "views and the old-town temples. Chiang Mai's Old City is walkable and full of temples, and on the "
             "islands you can pick anything from beach bungalows to luxury resorts.",
     "food": "In Thailand, try pad thai, green curry, tom yum soup, som tam (papaya salad), khao soi in Chiang "
             "Mai, and mango sticky rice. Street food is the highlight: look for busy stalls with high turnover, "
             "and explore night markets like Bangkok's Chinatown on Yaowarat Road.",
     "culture": "To experience Thai culture, visit temples at sunrise, take a cooking class in Chiang Mai, watch "
                "a Muay Thai fight, and join a festival like Songkran (April) or Loy Krathong (November). Spend "
                "time at an ethical elephant sanctuary rather than riding elephants.",
     "etiquette": "In Thailand, cover your shoulders and knees at temples, take off your shoes before entering "
                  "temples and homes, never touch anyone's head or point your feet at people or Buddha images, "
                  "and never criticise the royal family, which is illegal. A wai (palms together) and a smile go "
                  "a long way.",
     "souvenirs": "Popular Thai souvenirs include silk scarves (Jim Thompson is the famous brand), elephant "
                  "pants, handmade soaps and spa products, celadon pottery, Thai spices and curry pastes, and "
                  "wood carvings from Chiang Mai's night markets. Haggling is normal at markets, so smile and "
                  "start lower.",
     "islands": "Thailand's islands split by coast: on the Andaman side, Phuket is the easy, lively hub, Krabi "
                "and Railay have limestone cliffs, and Koh Phi Phi and Koh Lanta are great for snorkelling and "
                "chilling; in the Gulf, Koh Samui is resort-friendly, Koh Phangan has the Full Moon Party, and Koh "
                "Tao is the place to learn to dive. The Andaman coast is best November to April.",
     "money": "Thailand uses the baht; cards work in malls and hotels, but street food, markets and tuk-tuks are "
              "cash only, and local ATMs charge a fee of around 220 baht per withdrawal. Tipping isn't "
              "required, though leaving small change or 20 to 100 baht for good service is appreciated."},

    {"id": "bali", "names": ["bali", "ubud", "seminyak", "canggu", "uluwatu"], "adj": ["balinese"],
     "islands": "From Bali, the easiest island trips are Nusa Penida and Nusa Lembongan for cliffs, manta rays and "
                "snorkelling, the car-free Gili Islands off Lombok for beaches and turtles, and Lombok itself for "
                "quieter beaches and Mount Rinjani.",
     "flight_time": "From the US, getting to Bali takes about 20 to 30 hours with one or two connections, "
                    "usually via Tokyo, Seoul, Taipei, Singapore, Hong Kong or Doha; from the West Coast, 20 "
                    "to 24 hours is typical.",
     "budget": "Bali is great value: guesthouses and homestays cost about $20 to 40 a night, private pool "
               "villas from around $80 to 150, a meal at a local warung $2 to 5, and a private driver about "
               "$40 to 60 a day. Western-style cafés and beach clubs in Seminyak and Canggu cost much more.",
     "packing": "For Bali, pack light, breathable clothes, swimwear, a sarong (handy for temples, where "
                "shoulders and knees must be covered), reef-safe sunscreen, insect repellent, sandals and a "
                "light rain jacket for the wet season. Bring some cash, since many warungs and markets don't "
                "take cards.",
     "overview": "Bali is a lovely choice. Split your stay between Ubud for rice terraces, temples and culture and "
                 "a beach area like Seminyak, Canggu or Uluwatu, hire a driver for day trips, and visit in the dry "
                 "season (April to October). Wear a sarong at temples and catch the Kecak dance at Uluwatu.",
     "attractions": "Bali's highlights are the Tegallalang rice terraces and the Monkey Forest in Ubud, the "
                    "clifftop temples of Uluwatu (stay for the Kecak fire dance at sunset) and Tanah Lot, the "
                    "Tirta Empul water temple, sunrise on Mount Batur, and the beaches of Seminyak and Nusa Dua. "
                    "A day trip to Nusa Penida brings dramatic cliffs and manta-ray snorkelling.",
     "best_time": "The best time to visit Bali is the dry season, April to October, with sunny days and lower "
                  "humidity; May, June and September are ideal, since July and August are busiest. The wet "
                  "season (November to March) brings heavy afternoon showers but greener landscapes and lower "
                  "prices.",
     "transport": "Bali has little public transport, so most visitors hire a private driver for day trips (about "
                  "$40-60 a day), use the Grab or Gojek apps for short rides, or rent a scooter if they're "
                  "experienced riders with an international licence. Traffic is slow, so allow more time than "
                  "the map suggests.",
     "stay": "Choose your Bali base by mood: Ubud for rice fields, yoga and culture; Seminyak and Canggu for "
             "beach clubs, cafés and surfing; Uluwatu for cliffs and surf breaks; and Nusa Dua or Sanur for calm "
             "family beaches and resorts. Private pool villas are surprisingly affordable.",
     "food": "In Bali, try nasi goreng and mie goreng, babi guling (roast suckling pig), bebek betutu "
             "(slow-cooked duck), sate lilit and nasi campur at a local warung. Smoothie bowls and fresh "
             "coconuts are everywhere, and a Balinese cooking class in Ubud is a great experience.",
     "culture": "To experience Balinese culture, visit temples like Tirta Empul (wear a sarong and sash), watch a "
                "Legong or Kecak dance in Ubud, take a cooking class, walk through the rice fields, and look out "
                "for the little canang sari offerings on the pavement (don't step on them).",
     "souvenirs": "Good Bali souvenirs include wood carvings, silver jewellery from Celuk, batik and ikat "
                  "textiles, sarongs, rattan bags, Balinese coffee and spices. Ubud Art Market is great for "
                  "browsing; bargain politely, starting around half the asking price.",
     "beaches": "Bali's best beaches include Padang Padang and Bingin near Uluwatu, calm Nusa Dua and Sanur for "
                "families and snorkelling, sunset spots in Seminyak and Canggu, and on Nusa Penida, the famous "
                "Kelingking and Crystal Bay. The west coast has strong surf, so swim between the flags."},

    {"id": "china", "names": ["china", "beijing", "shanghai"], "adj": ["chinese"], "ambiguous": ["china"],
     "not": ["fine china", "china cabinet", "china plates", "made in china", "chinese food recipe",
             "chinese new year", "learn chinese", "chinese restaurant", "great wall of china facts"],
     "overview": "China is fascinating. A classic first trip combines Beijing (the Great Wall and the "
                 "Forbidden City), Xi'an (the Terracotta Warriors) and Shanghai, linked by high-speed trains, "
                 "plus Guilin or Chengdu if you have time. Set up Alipay or WeChat Pay before you go, and note"
                 " that Google, WhatsApp and Instagram are blocked, so plan your apps ahead.",
     "food": "In China, eat regionally: Peking duck and dumplings in Beijing, xiaolongbao soup dumplings in "
             "Shanghai, hotpot and mapo tofu in Chengdu, dim sum in Guangzhou and Hong Kong, and hand-pulled "
             "noodles in Xi'an. Night markets are a highlight.",
     "transport": "China's high-speed rail network is the best way to travel: Beijing to Shanghai takes about "
                  "4.5 hours, and fast trains reach Xi'an, Chengdu, Guilin and more. Book on Trip.com or the "
                  "12306 app with your passport and arrive early for security. City metros are cheap, clean "
                  "and signed in English.",
     "attractions": "China's highlights are the Great Wall (Mutianyu is a great section near Beijing), Beijing's "
                    "Forbidden City and Temple of Heaven, the Terracotta Warriors in Xi'an, Shanghai's Bund, the "
                    "karst scenery of Guilin and Yangshuo, the giant pandas in Chengdu, and the Zhangjiajie "
                    "mountains.",
     "best_time": "The best times to visit China are spring (April to May) and autumn (September to October), "
                  "with mild, clear weather in most regions. Avoid Chinese New Year and the first week of October "
                  "(Golden Week), when trains and sights are packed.",
     "money": "China runs on mobile payments, so set up Alipay or WeChat Pay with your foreign card before you "
              "go; many small shops and taxis don't take cards. Carry some yuan in cash as a backup. Tipping "
              "isn't expected."},

    {"id": "india", "names": ["india", "delhi", "new delhi", "jaipur", "agra", "taj mahal", "goa", "kerala"],
     "adj": ["indian"], "ambiguous": True,
     "not": ["indian food recipe", "indian restaurant", "indian ocean", "native american", "american indian"],
     "flight_time": "Nonstop flights from New York or Newark to Delhi or Mumbai take about 14 to 16 hours, and"
                    " from San Francisco about 16 to 17. With a connection in Europe or the Middle East, plan "
                    "on 20 hours or more.",
     "overview": "India is unforgettable. For a first trip, try the Golden Triangle (Delhi, Agra for the Taj "
                 "Mahal and Jaipur), then add Varanasi, Kerala or Goa. Go between October and March, book "
                 "trains early, drink bottled water and dress modestly at temples.",
     "food": "In India, try butter chicken and tandoori dishes in Delhi, dal makhani, biryani (Hyderabad's is "
             "famous), masala dosa in the south, Goan fish curry, and street snacks like pani puri and "
             "samosas, with masala chai or a lassi. Drink bottled water and pick busy stalls where food is "
             "cooked fresh.",
     "culture": "To experience Indian culture, watch the evening Ganga aarti in Varanasi, visit a gurdwara "
                "like Delhi's Bangla Sahib, where anyone can share the free community meal, take a cooking "
                "class, and time your trip with Diwali or Holi. Dress modestly, take off your shoes at "
                "temples, and eat with your right hand.",
     "transport": "In India, trains are the classic way to travel: book ahead on IRCTC or an app, choose AC "
                  "classes for comfort, and take fast trains like the Vande Bharat or Shatabdi between nearby "
                  "cities. Domestic flights save time on long hops, and in cities use Uber, Ola or auto-"
                  "rickshaws, agreeing the fare first if there's no meter.",
     "attractions": "India's classic first trip is the Golden Triangle: Delhi, Agra for the Taj Mahal (go at "
                    "sunrise; it's closed on Fridays), and Jaipur's forts and palaces. Add Varanasi's ghats on the "
                    "Ganges, Kerala's backwaters by houseboat, Goa's beaches, or Rajasthan's Udaipur and Jodhpur.",
     "best_time": "The best time to visit most of India is October to March, when it's dry and cooler. April to "
                  "June gets extremely hot in the north, and the monsoon brings heavy rain from June to "
                  "September, though that's a good time for Ladakh in the far north."},

    {"id": "vietnam", "names": ["vietnam", "hanoi", "ho chi minh city", "saigon", "hoi an", "ha long bay"],
     "adj": ["vietnamese"],
     "budget": "Vietnam is one of Asia's best-value trips: a bowl of pho costs about 40,000 to 70,000 dong "
               "($1.50 to 3), comfortable hotels run $20 to 50 a night, and domestic flights are often under "
               "$50. An overnight Ha Long Bay cruise is the main splurge.",
     "overview": "Vietnam is a fantastic choice. Travel north to south: Hanoi, an overnight cruise on Ha Long "
                 "Bay, Hoi An's old town, and Ho Chi Minh City with the Mekong Delta, linked by cheap domestic"
                 " flights or trains. Allow two weeks, and check the regional weather, which varies a lot.",
     "transport": "In Vietnam, cheap domestic flights link Hanoi, Da Nang and Ho Chi Minh City, and the "
                  "Reunification Express train runs the length of the country. Grab works well in cities for "
                  "cars and motorbike taxis, and sleeper buses are the budget option.",
     "stay": "In Vietnam, stay in Hanoi's Old Quarter for street life, on an overnight boat in Ha Long Bay, in"
             " or near Hoi An's old town or An Bang Beach, and in District 1 in Ho Chi Minh City. Hotels and "
             "homestays are great value.",
     "attractions": "Vietnam's highlights are Hanoi's Old Quarter, a cruise on Ha Long Bay, Hoi An's lantern-lit "
                    "old town, Hue's imperial citadel, Ho Chi Minh City and the Cu Chi Tunnels, the Mekong Delta, "
                    "and the rice terraces of Sapa. Most people travel the length of the country north to south.",
     "best_time": "Vietnam's weather varies by region: the north (Hanoi, Ha Long Bay) is best from October to "
                  "April, central Vietnam (Hoi An, Hue) from February to August, and the south (Ho Chi Minh City) "
                  "in the dry season, December to April. March and April work well for the whole country.",
     "food": "In Vietnam, try pho, banh mi, bun cha in Hanoi, cao lau noodles in Hoi An, fresh spring rolls, and "
             "egg coffee. Street stalls with plastic stools are often the best food in town."},

    {"id": "korea", "names": ["south korea", "korea", "seoul", "busan"], "adj": ["korean"],
     "not": ["north korea", "korean bbq recipe", "korean restaurant", "learn korean", "korean drama"],
     "overview": "South Korea is a great choice. Spend a few days in Seoul for palaces, markets and food, take"
                 " the KTX to Busan for beaches and seafood, and add Gyeongju for history or Jeju Island for "
                 "nature. Spring and autumn are the best seasons, and a T-money card covers transport.",
     "food": "In South Korea, try Korean barbecue (samgyeopsal pork belly), bibimbap, kimchi stew, fried "
             "chicken with beer (chimaek), tteokbokki (spicy rice cakes), and street snacks like hotteok at "
             "Gwangjang and Myeongdong markets.",
     "transport": "In South Korea, the KTX high-speed train links Seoul and Busan in about 2.5 hours, and "
                  "Seoul's subway is fast, cheap and signed in English. Load a T-money card for subways, buses"
                  " and convenience stores, and use Naver Map or KakaoMap, since Google Maps directions are "
                  "limited.",
     "attractions": "Seoul's highlights are Gyeongbokgung Palace (wear a hanbok and get in free), Bukchon Hanok "
                    "Village, the shopping streets of Myeongdong and Hongdae, N Seoul Tower, Gwangjang Market for "
                    "street food, and a DMZ tour. Busan, about 2.5 hours away by KTX train, has beaches and the "
                    "colourful Gamcheon Culture Village.",
     "best_time": "The best times to visit South Korea are spring (April to May) for cherry blossoms and autumn "
                  "(late September to November) for fall colours, with mild, dry weather. Summer is hot, humid "
                  "and rainy, and winter is cold but good for skiing."},

    {"id": "singapore", "names": ["singapore"],
     "transport": "Singapore's MRT trains are clean, cheap and reach almost everywhere, including Changi Airport, and "
                  "you just tap a contactless bank card or phone at the gates, the same as on the buses. Grab and taxis "
                  "are reasonably priced, and Marina Bay, Chinatown and Gardens by the Bay are easy to walk between.",
     "transit": "Singapore's train system is the MRT (Mass Rapid Transit), opened in 1987: six lines and over 140 "
                "stations, several of them fully driverless, with LRT lines feeding some suburbs. Fares depend on "
                "distance, and you pay by tapping a contactless card or phone.",
     "attractions": "Singapore's highlights are Gardens by the Bay and its Supertree light show, Marina Bay "
                    "Sands, hawker centres like Maxwell and Lau Pa Sat, Sentosa Island, the Singapore Zoo and "
                    "Night Safari, Chinatown and Little India, and the indoor waterfall at Jewel Changi Airport.",
     "food": "In Singapore, eat at the hawker centres: Hainanese chicken rice, chilli crab, laksa, char kway "
             "teow, satay and kaya toast for breakfast. Maxwell, Lau Pa Sat and Newton are great places to start."},

    {"id": "dubai", "names": ["dubai", "abu dhabi"],
     "transport": "The Dubai Metro's Red Line is the cheapest way around, running from the airport past Downtown and "
                  "the Burj Khalifa to Dubai Marina, with a women-and-children carriage and a Gold Class car; pay with "
                  "a Nol card. Taxis, Careem and Uber are affordable for everything else, since summer heat makes "
                  "walking hard.",
     "transit": "Dubai's subway is the Dubai Metro, opened in 2009: its driverless Red and Green lines run mostly on "
                "elevated tracks, and the Red Line is one of the longest driverless metro lines in the world. Riders "
                "pay with a Nol card, and a tram serves the Dubai Marina area.",
     "overview": "Dubai is a great winter getaway. Book the Burj Khalifa at sunset, do a desert safari, "
                 "explore the old souks by abra, and spend a day at the beach or a waterpark. Visit between "
                 "November and March, and dress modestly in malls and the old town.",
     "food": "In Dubai, try shawarma, Emirati dishes like machboos (spiced rice with meat) and luqaimat (sweet"
             " dumplings), Lebanese mezze, and camel-milk chocolate. The city has everything from cheap eats "
             "in Deira to celebrity-chef restaurants.",
     "culture": "In Dubai, dress modestly in malls, souks and the old town (cover shoulders and knees), save "
                "swimwear for beaches and pools, avoid public displays of affection, and don't eat or drink in"
                " public during daylight in Ramadan. Alcohol is served only in licensed hotels, bars and "
                "restaurants.",
     "attractions": "Dubai's highlights are the Burj Khalifa observation decks, the Dubai Mall and its fountain "
                    "show, a desert safari with dune bashing, the old souks and abra boats on Dubai Creek, the "
                    "Palm Jumeirah, the Museum of the Future, and beaches like JBR and Kite Beach.",
     "best_time": "The best time to visit Dubai is November to March, when days are sunny and around 25°C. "
                  "Summer (June to September) is extremely hot, often above 40°C, though hotel prices drop."},

    {"id": "maldives", "names": ["maldives"],
     "attractions": "In the Maldives, the highlights are the water itself: snorkelling house reefs, diving with "
                    "manta rays and whale sharks (South Ari Atoll), sandbank picnics, sunset dolphin cruises, and "
                    "a night in an overwater villa. Local islands like Maafushi offer a cheaper stay with "
                    "guesthouses.",
     "best_time": "The best time to visit the Maldives is the dry season, November to April, with calm seas, "
                  "sunshine and great visibility. May to October is the wetter southwest monsoon, with more "
                  "rain and wind but lower prices and good manta season."},
]
