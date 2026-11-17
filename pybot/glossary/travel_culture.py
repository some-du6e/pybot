"""Holidays, festivals, customs and sights that travelers and curious people ask about: "What is Holi?",
"I'm going to Mexico in November. What is the Day of the Dead?", "What's a torii gate?". Each entry says
what the thing is, when or where it happens, and the one thing a visitor should know."""

TERMS = [
    # holidays and festivals around the world
    {"term": "thanksgiving", "aka": ["thanksgiving day"],
     "def": "Thanksgiving is the American harvest holiday on the fourth Thursday of November (Canada's comes on "
            "the second Monday of October), when families give thanks over a big meal of roast turkey, stuffing, "
            "mashed potatoes, cranberry sauce and pumpkin pie. It traces back to the Pilgrims' 1621 harvest feast "
            "with the Wampanoag people."},
    {"term": "christmas", "aka": ["christmas day", "xmas"],
     "def": "Christmas, on December 25, is when Christians celebrate the birth of Jesus, and many people of other "
            "backgrounds keep it as a family holiday too. Traditions include decorating a tree, exchanging gifts, "
            "Santa Claus, carols, church services and a big festive meal."},
    {"term": "easter", "aka": ["easter sunday"],
     "def": "Easter Sunday, in March or April, is the most important day of the Christian year: it marks the "
            "resurrection of Jesus and ends the 40 days of Lent. Traditions include church services, a family meal, "
            "decorated and chocolate eggs, egg hunts and the Easter Bunny."},
    {"term": "hanukkah", "aka": ["chanukah", "hanukah"],
     "def": "Hanukkah, the Jewish festival of lights, lasts eight nights in November or December. It recalls the "
            "rededication of the Temple in Jerusalem, when one day's oil burned for eight days, so families light "
            "one more candle on the menorah each night, eat fried latkes and jelly doughnuts, and play dreidel."},
    {"term": "passover", "aka": ["pesach"],
     "def": "Passover (Pesach) is a Jewish spring festival of seven or eight days in March or April that recalls "
            "how the Israelites escaped slavery in Egypt. It opens with the Seder, a family meal that retells the "
            "story with symbolic foods, and all week people eat matzah, a flat unleavened bread, instead of bread."},
    {"term": "ramadan", "aka": ["ramadhan", "ramzan"],
     "def": "During Ramadan, the ninth month of the Islamic calendar, Muslims fast every day between dawn and "
            "sunset, with no food or drink, and focus on prayer, reflection and charity. Each evening the fast is "
            "broken with a meal called iftar, often starting with dates and water, and the month closes with the "
            "festival of Eid al-Fitr. It starts about 11 days earlier each year."},
    {"term": "eid al fitr", "aka": ["eid", "eid ul fitr", "eid al-fitr", "eid mubarak"],
     "def": "Eid al-Fitr, the \"festival of breaking the fast,\" is the joyful Muslim holiday that ends Ramadan, with "
            "morning prayers at the mosque, new clothes, family visits, sweets and gifts of money for children. Eid "
            "al-Adha, about two months later, honors Abraham's faith, and families share meat with relatives and "
            "the poor."},
    {"term": "diwali", "aka": ["deepavali", "divali"],
     "def": "Diwali, or Deepavali, is India's biggest festival: five days of lights in October or November, kept "
            "by Hindus, Sikhs and Jains. Homes glow with clay oil lamps (diyas) and colorful rangoli patterns, "
            "people set off fireworks, swap sweets and pray to Lakshmi, goddess of wealth, marking light's win over "
            "darkness."},
    {"term": "holi", "aka": ["holi festival", "festival of colors", "festival of colours"],
     "def": "Holi, the Hindu festival of colors, falls on the full moon in March: crowds throw bright powder and "
            "colored water at each other to welcome spring and celebrate good beating evil. If you join in, wear "
            "old white clothes and rub oil on your skin and hair so the color washes out."},
    {"term": "lunar new year", "aka": ["chinese new year"],
     "def": "Lunar New Year (Chinese New Year) is the biggest holiday in China and much of East Asia, landing "
            "between late January and mid-February, with each year named for one of 12 zodiac animals. Families "
            "gather for a reunion dinner, give red envelopes of money, set off firecrackers and watch lion and "
            "dragon dances, and the season ends 15 days later with the Lantern Festival."},
    {"term": "kwanzaa",
     "def": "Kwanzaa, from December 26 to January 1, honors African American culture and heritage and was "
            "created in 1966. Each night families light one candle on a kinara for one of seven principles, like "
            "unity (umoja) and creativity (kuumba), and the week ends with a feast called karamu."},
    {"term": "halloween", "aka": ["all hallows eve"],
     "def": "Halloween, on October 31, grew from the Celtic festival of Samhain, when people believed the boundary "
            "between the living and the dead grew thin. Today it's a night of costumes, trick-or-treating for "
            "candy, carved jack-o'-lanterns and haunted houses."},
    {"term": "day of the dead", "aka": ["dia de los muertos", "día de los muertos", "dia de muertos",
                                        "día de muertos"],
     "def": "On November 1 and 2, Mexican families keep the Day of the Dead (Día de los Muertos) to honor "
            "relatives who have died. They build home altars called ofrendas with photos, orange marigolds, "
            "candles, sugar skulls and the person's favorite foods, and gather at cemeteries with music and food. "
            "It's a joyful remembrance, not a Mexican Halloween."},
    {"term": "cinco de mayo",
     "def": "Cinco de Mayo (May 5) remembers the day in 1862 when a smaller Mexican army beat French troops "
            "at the Battle of Puebla. In most of Mexico it's a minor holiday, but in the US it has become a big "
            "party for Mexican culture, with parades, mariachi music and food; Mexico's Independence Day is "
            "September 16."},
    {"term": "carnival", "aka": ["carnaval", "rio carnival", "brazilian carnival", "venice carnival",
                                 "carnival in rio", "carnival of venice"],
     "sense": ["rio", "brazil", "brazilian", "venice", "venetian", "lent", "samba", "trinidad", "mardi", "parade",
               "parades", "costume", "costumes", "festival", "masks", "salvador"],
     "def": "Carnival is the festival held in the days before Lent, in February or early March, with parades, "
            "costumes, music and street parties. Rio de Janeiro's is the most famous, with samba schools parading "
            "in the Sambadrome and street parties called blocos, while Venice's is known for elaborate masks."},
    {"term": "mardi gras", "aka": ["fat tuesday"],
     "def": "Mardi Gras means \"Fat Tuesday\" in French: the last day of feasting before Lent, in February or "
            "early March. New Orleans marks it with weeks of parades where riders on floats throw beads to the "
            "crowds, plus jazz, costumes and king cake, a ring of sweet dough with a tiny plastic baby hidden "
            "inside."},
    {"term": "oktoberfest",
     "def": "Munich's Oktoberfest is the world's biggest beer festival, running about 16 days from mid or late "
            "September to the first Sunday of October. Millions of visitors drink liter mugs of beer in huge "
            "tents, eat pretzels and roast chicken, and many wear lederhosen and dirndls; it began in 1810 with a "
            "royal wedding."},
    {"term": "christmas market", "aka": ["christmas markets", "weihnachtsmarkt", "german christmas market"],
     "def": "A Christmas market is an outdoor holiday market, a tradition from Germany and Austria, open from late "
            "November to Christmas Eve, with wooden stalls selling ornaments, crafts, gingerbread, sausages and "
            "hot mulled wine (Glühwein). Nuremberg, Dresden, Vienna and Strasbourg have famous ones."},
    {"term": "st patrick's day", "aka": ["saint patrick's day", "st patricks day", "st paddy's day",
                                         "st. patrick's day"],
     "def": "St. Patrick's Day, March 17, is Ireland's national holiday, honoring the patron saint who brought "
            "Christianity to Ireland in the 5th century. People wear green and shamrocks and enjoy parades, Irish "
            "music and dancing; Dublin holds a five-day festival, and Chicago even dyes its river green."},
    {"term": "bastille day", "aka": ["fete nationale", "14 juillet"],
     "def": "Bastille Day, July 14, is France's national day, marking the storming of the Bastille prison in 1789 at "
            "the start of the French Revolution. Paris celebrates with a military parade down the Champs-Élysées "
            "and fireworks at the Eiffel Tower."},
    {"term": "hogmanay",
     "def": "Hogmanay is the Scottish celebration of New Year's Eve, best known for Edinburgh's huge street party "
            "with fireworks over the castle and everyone singing \"Auld Lang Syne\" at midnight. A tradition called "
            "first-footing makes the first visitor of the new year bring a gift for luck."},
    {"term": "midsummer", "aka": ["midsommar", "midsummer eve"],
     "def": "Midsummer celebrates the longest days of the year, around June 21, and is one of Sweden's biggest "
            "holidays. People dance around a flower-covered maypole, wear flower crowns and eat pickled herring, "
            "new potatoes and strawberries, with drinking songs, in the light of a night that barely gets dark."},
    {"term": "la tomatina", "aka": ["tomatina", "tomato festival"],
     "def": "La Tomatina is a festival in Buñol, near Valencia in Spain, held on the last Wednesday of August, when "
            "thousands of people throw overripe tomatoes at each other for one hour. Tickets are required now, and "
            "goggles, old clothes and closed shoes are a must."},
    {"term": "running of the bulls", "aka": ["san fermin", "san fermín", "encierro", "pamplona bull run"],
     "def": "The running of the bulls is part of Pamplona's San Fermín festival in Spain, July 6 to 14, when runners "
            "dash ahead of six bulls through the narrow old-town streets to the bullring each morning at 8 a.m. "
            "It's dangerous, so most visitors watch from a rented balcony."},
    {"term": "songkran", "aka": ["thai new year", "songkran festival"],
     "def": "Songkran, the Thai New Year from April 13 to 15, turns the whole country into a giant water "
            "fight: people soak everyone in the streets with buckets and water guns, and gently pour water over "
            "Buddha statues and elders' hands for good luck. Chiang Mai and Bangkok throw the biggest parties, so "
            "keep your phone in a waterproof pouch."},
    {"term": "loy krathong", "aka": ["yi peng"],
     "def": "Loy Krathong is a Thai festival at the full moon in November, when people float small baskets called "
            "krathongs, made of banana leaves with candles and flowers, on rivers to let go of bad luck and honor "
            "the water spirits. In Chiang Mai it coincides with Yi Peng, when thousands of paper lanterns are "
            "released into the sky."},
    {"term": "chuseok",
     "def": "Chuseok is Korea's harvest festival, often called Korean Thanksgiving, held over three days in "
            "September or early October. Families return to their hometowns, honor their ancestors with food "
            "offerings, visit family graves and eat songpyeon, half-moon rice cakes."},
    {"term": "hanami", "aka": ["cherry blossom viewing"],
     "def": "Hanami is the Japanese custom of enjoying the cherry blossoms, when friends, families and coworkers "
            "picnic under the blooming trees in late March and early April. Popular spots like Tokyo's Ueno Park "
            "fill up early, so people stake out a place with a blue tarp in the morning."},
    {"term": "obon", "aka": ["bon festival", "bon odori"],
     "def": "Obon is a Japanese Buddhist festival in mid-August that honors the spirits of ancestors, who are "
            "believed to return home. Families visit graves, light lanterns to guide the spirits and join Bon Odori "
            "folk dances, and many people travel back to their hometowns, so trains get busy."},
    {"term": "matsuri", "aka": ["japanese festival", "japanese festivals"],
     "def": "A matsuri is a Japanese festival, usually held by a local shrine, with portable shrines (mikoshi) "
            "carried through the streets, taiko drumming, food stalls and people in yukata. Famous ones include "
            "Kyoto's Gion Matsuri in July and the Sapporo Snow Festival in February."},
    # Japan
    {"term": "torii", "aka": ["torii gate", "torii gates"],
     "def": "A torii is the traditional gate at the entrance to a Shinto shrine, usually two posts and two crossbeams "
            "painted vermilion. It marks the boundary between the everyday world and sacred ground; the most famous "
            "are the thousands of gates at Kyoto's Fushimi Inari shrine and the \"floating\" torii at Miyajima."},
    {"term": "shinto",
     "def": "Shinto is Japan's native religion, centered on kami, spirits found in nature, places and ancestors, "
            "who are honored at shrines marked by torii gates. Most Japanese mix Shinto and Buddhist customs, like "
            "a shrine visit at New Year and a Buddhist funeral."},
    {"term": "shinto shrine", "aka": ["jinja", "japanese shrine"],
     "def": "A Shinto shrine (jinja) is a place of worship for kami, the spirits of Japan's native religion, entered "
            "through a torii gate. To pray, rinse your hands at the water basin, toss a coin in the box, bow twice, "
            "clap twice and bow once more."},
    {"term": "shrine", "sense": ["japan", "japanese", "kyoto", "tokyo", "shinto", "torii", "nara", "osaka"],
     "def": "In Japan, a shrine (jinja) is a Shinto place of worship for kami, the spirits of Japan's native "
            "religion, entered through a torii gate, while temples are Buddhist. To pray at a shrine, rinse your "
            "hands at the water basin, toss a coin, bow twice, clap twice and bow once more."},
    {"term": "geisha", "aka": ["geiko", "maiko"],
     "def": "A geisha is a traditional Japanese entertainer trained for years in dance, music, conversation and the "
            "tea ceremony, who performs at teahouses and banquets. In Kyoto they're called geiko and apprentices "
            "maiko; you may glimpse them in the Gion district in the evening, but don't block their way or take "
            "photos without asking."},
    {"term": "yukata",
     "def": "A yukata is a light cotton kimono worn in summer, at festivals and fireworks, and as a robe at ryokans "
            "and hot spring towns. Wrap the left side over the right (right over left is for the dead) and tie it "
            "with a sash called an obi."},
    {"term": "tea ceremony", "aka": ["japanese tea ceremony", "chanoyu", "chado"],
     "def": "The Japanese tea ceremony (chanoyu) is a ritual of preparing and serving powdered green tea, matcha, "
            "with precise, graceful movements in a quiet tatami room. It reflects Zen ideas of harmony, respect and "
            "calm, and Kyoto has many places where visitors can join one."},
    {"term": "zen garden", "aka": ["japanese rock garden", "karesansui", "dry garden"],
     "def": "A Zen garden, or Japanese rock garden, is a dry landscape of raked gravel, rocks and moss made for quiet "
            "meditation, with the raked lines suggesting flowing water. The most famous is at Ryoan-ji temple in "
            "Kyoto."},
    {"term": "bento", "aka": ["bento box", "ekiben"],
     "def": "A bento is a Japanese boxed meal for one, usually rice with fish or meat, pickles and vegetables in "
            "neat compartments. Train stations sell regional ones called ekiben for the journey, and convenience "
            "stores sell cheap, fresh ones every day."},
    {"term": "kaiseki", "aka": ["kaiseki ryori"],
     "def": "Kaiseki is a traditional Japanese multi-course dinner of small, beautifully arranged seasonal dishes, "
            "from sashimi to simmered and grilled courses, served in a set order. Ryokans often serve it, and Kyoto "
            "is its home."},
    {"term": "pagoda",
     "def": "A pagoda is a tiered tower with several roofs, built at Buddhist temples across Asia to hold sacred "
            "relics. Famous ones include Kyoto's five-story pagoda at Toji temple and the golden Shwedagon Pagoda "
            "in Yangon, Myanmar."},
    {"term": "capsule hotel", "aka": ["pod hotel"],
     "def": "A capsule hotel is a Japanese budget hotel where you sleep in a small pod about the size of a single "
            "bed, with a light, outlet and curtain, plus lockers, shared bathrooms and often a public bath. A night "
            "costs about 3,000 to 6,000 yen, and many have women-only floors."},
    {"term": "jr pass", "aka": ["japan rail pass", "jr rail pass"],
     "def": "The Japan Rail Pass (JR Pass) gives visitors unlimited rides on JR trains, including most bullet trains, "
            "for 7, 14 or 21 days. Since its 2023 price rise (about 50,000 yen for 7 days), it pays off only if you "
            "take several long rides, like Tokyo to Kyoto and Hiroshima and back."},
    # Southeast and South Asia
    {"term": "wai",
     "def": "The wai is the traditional Thai greeting: press your palms together at chest height and bow your head "
            "slightly. It means hello, thank you or sorry; the younger person usually wais first, and you can "
            "simply smile and nod to shop and restaurant staff."},
    {"term": "longtail boat", "aka": ["long tail boat", "long-tail boat"],
     "def": "A longtail boat is a narrow wooden Thai boat driven by a car engine on a long pole, with the propeller at "
            "the end. They're the water taxis between beaches and islands around Krabi, Phuket and Phi Phi; agree "
            "on the price first."},
    {"term": "night market", "aka": ["night bazaar"],
     "def": "A night market is an evening street market of food stalls, snacks, clothes and souvenirs, popular in "
            "Taiwan, Thailand, Hong Kong, Singapore and Malaysia. It's the best place to try lots of cheap local "
            "dishes, so bring cash and come hungry."},
    {"term": "hawker centre", "aka": ["hawker center", "hawker stall", "hawker stalls"],
     "def": "A hawker centre is an open-air food court in Singapore or Malaysia with dozens of stalls selling cheap "
            "local dishes like chicken rice, laksa and satay. A few stalls even have Michelin stars, and locals "
            "reserve a table by leaving a packet of tissues on it."},
    # Middle East and North Africa
    {"term": "souk", "aka": ["souq"],
     "def": "A souk is a traditional market in the Arab world and North Africa, a maze of stalls selling spices, "
            "rugs, lanterns, leather, ceramics and jewelry. Marrakech's souks are famous; haggling is expected, so "
            "start at about half the first price and walk away politely if it's too high."},
    {"term": "bazaar", "aka": ["grand bazaar"],
     "def": "A bazaar is a marketplace of shops and stalls, especially in the Middle East and South Asia, like "
            "Istanbul's Grand Bazaar, with over 4,000 shops selling carpets, lamps, spices and jewelry. Bargaining "
            "is part of the experience."},
    {"term": "medina",
     "def": "A medina is the old walled quarter of a North African city, with narrow winding lanes, souks, mosques "
            "and riads, like the medinas of Marrakech and Fez in Morocco. Cars can't enter most of them and it's "
            "easy to get lost, so an offline map or a licensed guide helps."},
    {"term": "riad",
     "def": "A riad is a traditional Moroccan house built around an inner courtyard or garden, often with a "
            "fountain. Many in the medinas of Marrakech and Fez are now small guesthouses, a quiet and beautiful "
            "alternative to big hotels."},
    {"term": "hammam", "aka": ["turkish bath", "moroccan bath"],
     "def": "A hammam is a traditional Turkish or Moroccan steam bath: you relax in a hot, steamy room, then get "
            "scrubbed with a rough mitt and soap and rinsed off. Visiting one in Istanbul or Marrakech is a classic "
            "travel experience."},
    {"term": "mosque",
     "def": "A mosque is a Muslim place of worship, often with a dome and a minaret tower from which the call to "
            "prayer is sung. Visitors are usually welcome outside prayer times if they dress modestly, cover "
            "shoulders and knees (women also cover their hair) and take off their shoes."},
    # Europe
    {"term": "gondola", "aka": ["venetian gondola"],
     "def": "A gondola is the traditional flat-bottomed rowing boat of Venice, steered by a gondolier standing at the "
            "back with a single oar. A 30-minute ride costs a fixed rate of about 90 euros by day and 110 euros in "
            "the evening, for up to five people."},
    {"term": "gondola", "sense": ["ski", "skiing", "lift", "lifts", "slope", "slopes", "cable", "summit", "resort"],
     "def": "A gondola is a cable car with small enclosed cabins that carry people up a mountain, used at ski resorts "
            "and scenic peaks. Unlike a chairlift, you can sit inside with your skis or snowboard off, sheltered "
            "from the wind."},
    {"term": "vaporetto", "aka": ["vaporettos", "vaporetti"],
     "def": "A vaporetto is a Venice water bus, the main public transport along the Grand Canal and out to islands "
            "like Murano, Burano and the Lido. A single ride costs about 9.50 euros, so a 1- to 7-day pass is better "
            "value if you'll ride a few times."},
    {"term": "piazza",
     "def": "A piazza is an Italian town square and the heart of local life, lined with cafés, churches and palaces, "
            "like Piazza Navona in Rome or Piazza San Marco in Venice. It's where people meet for coffee, a "
            "gelato or the evening stroll."},
    {"term": "aperitivo", "aka": ["aperitivo hour"],
     "def": "Aperitivo is the Italian pre-dinner drink hour, usually from about 6 to 9 p.m., when bars serve a spritz, "
            "Negroni or glass of wine with free snacks like olives, chips and small bites. In Milan and Turin the "
            "snacks are often a whole buffet."},
    {"term": "aperitif", "aka": ["apéritif", "apero", "apéro"],
     "def": "An aperitif is a drink served before a meal to wake up the appetite, like a spritz, vermouth, Campari, "
            "pastis or a glass of dry sparkling wine. In France and Italy it's a social ritual with friends and "
            "small snacks."},
    {"term": "passeggiata",
     "def": "The passeggiata is the Italian evening stroll, when locals dress up and walk slowly along the main "
            "street or piazza before dinner to see friends and be seen. Join in with a gelato in hand."},
    {"term": "siesta",
     "def": "A siesta is a rest or nap after lunch during the hottest part of the day, a tradition in Spain and other "
            "warm countries. In Spain many small shops close from about 2 to 5 p.m. and reopen into the evening, "
            "and dinner often starts at 9 or 10 p.m."},
    {"term": "pintxos", "aka": ["pinchos"],
     "def": "Pintxos are the Basque version of tapas: small bites, often on a slice of bread held with a toothpick, "
            "lined up on bar counters in San Sebastián and Bilbao. Locals hop from bar to bar having one or two at "
            "each with a small glass of wine."},
    {"term": "fado",
     "def": "Fado is Portugal's soulful traditional music, sung by one voice with Portuguese guitars, about longing, "
            "love and fate, a feeling called saudade. Hear it in the small fado houses of Lisbon's Alfama and "
            "Bairro Alto, where the room goes silent when the singing starts."},
    {"term": "fika",
     "def": "Fika is the Swedish coffee break, a daily ritual of coffee with something sweet like a cinnamon bun, "
            "shared with friends or coworkers. It's as much about slowing down and talking as about the coffee."},
    {"term": "lagom",
     "def": "Lagom is a Swedish word meaning \"just the right amount,\" not too much and not too little. It describes "
            "a balanced, moderate way of living, from work-life balance to simple, uncluttered homes."},
    {"term": "beer garden", "aka": ["biergarten"],
     "def": "A beer garden (Biergarten) is an outdoor space with long shared tables under shady trees, where people "
            "drink beer and eat pretzels, sausages and roast chicken. Munich's are the most famous, and many let you "
            "bring your own food if you buy their drinks."},
    {"term": "autobahn",
     "def": "The Autobahn is Germany's highway network, famous because many stretches have no speed limit, though "
            "130 km/h is recommended and plenty of sections do have limits. Keep right except to pass, never pass "
            "on the right, and watch for very fast cars coming up behind you."},
    {"term": "oyster card",
     "def": "An Oyster card is London's reusable smart card for fares on the Tube, buses and most trains. A "
            "contactless bank card or phone now works the same way, with the same fares and daily caps, so most "
            "visitors don't need one."},
    {"term": "eurail pass", "aka": ["eurail", "interrail", "interrail pass", "eurail global pass"],
     "def": "A Eurail pass (Interrail for European residents) gives unlimited train travel in up to 33 European "
            "countries for a set number of days. It pays off for long or frequent trips, but high-speed and night "
            "trains need a seat reservation for a small extra fee."},
    {"term": "fjord", "aka": ["fiord"],
     "def": "A fjord is a long, narrow, deep inlet of the sea between steep cliffs, carved by glaciers during the ice "
            "ages. Norway's Geirangerfjord and Nærøyfjord and New Zealand's Milford Sound are famous for their "
            "waterfalls and dramatic scenery."},
    {"term": "midnight sun",
     "def": "The midnight sun is when the sun stays above the horizon all night in summer, north of the Arctic "
            "Circle. In northern Norway, Sweden and Finland it lasts from about May to July, and even Iceland, just "
            "south of the circle, has nights that never get dark in June."},
    # the Americas and the Pacific
    {"term": "cenote", "aka": ["cenotes"],
     "def": "A cenote is a natural sinkhole filled with clear, cool groundwater, formed when limestone collapses, "
            "and Mexico's Yucatán Peninsula has thousands. Swimming in one, like Ik Kil near Chichén Itzá or Dos "
            "Ojos near Tulum, is a highlight of a trip there."},
    {"term": "pinata", "aka": ["piñata"],
     "def": "A piñata is a decorated container, often papier-mâché shaped like a star or an animal, filled with "
            "candy and small toys. At Mexican birthday parties and Christmas posadas, blindfolded kids take turns "
            "hitting it with a stick until it breaks."},
    {"term": "pura vida",
     "def": "Pura vida, Spanish for \"pure life,\" is Costa Rica's national motto and an all-purpose phrase for "
            "hello, goodbye, thanks and \"all good.\" It sums up the relaxed, grateful attitude Costa Ricans are "
            "known for."},
    {"term": "tango", "aka": ["argentine tango"],
     "def": "Tango is a passionate partner dance and music born in the late 1800s in the working-class neighborhoods "
            "of Buenos Aires and Montevideo. In Buenos Aires you can watch a tango show or join a milonga, a social "
            "dance night, often with a beginner class first."},
    {"term": "samba",
     "def": "Samba is Brazil's signature music and dance, with a fast, syncopated beat from Afro-Brazilian roots. It "
            "is the heart of Rio's Carnival, where samba schools parade through the Sambadrome with drummers and "
            "dancers in dazzling costumes."},
    {"term": "aloha", "aka": ["aloha spirit"],
     "def": "Aloha is the Hawaiian word for hello and goodbye, and it also means love, compassion and kindness. The "
            "\"aloha spirit\" is a way of treating people with warmth and respect; mahalo means thank you."},
    {"term": "hula", "aka": ["hula dance"],
     "def": "Hula is the traditional Hawaiian dance, in which graceful hand and hip movements tell a story, set to "
            "chants or songs with drums and ukulele. It's a sacred art that keeps Hawaiian history and legends "
            "alive."},
    {"term": "luau", "aka": ["lu'au", "hawaiian luau"],
     "def": "A luau is a Hawaiian feast and party, traditionally with kalua pig roasted in an underground oven, "
            "poi, poke and haupia coconut pudding, followed by hula and fire-knife dancing. The best-known ones on "
            "Maui and Oahu sell out, so book a few weeks ahead."},
    {"term": "lei",
     "def": "A lei is a Hawaiian garland of flowers, leaves, shells or nuts worn around the neck, given as a symbol "
            "of welcome, love or celebration at arrivals, birthdays and graduations. Accept one graciously and "
            "don't take it off in front of the person who gave it."},
    {"term": "haka",
     "def": "The haka is a traditional Māori war dance from New Zealand, with fierce chanting, stamping, slapping and "
            "facial expressions. It was performed before battle and today at weddings, funerals and important "
            "events, and the All Blacks rugby team performs one before every match."},
    # safari and nature
    {"term": "safari", "aka": ["wildlife safari", "african safari"],
     "def": "A safari is a trip to see wild animals in their natural habitat, usually on game drives in open 4x4 "
            "vehicles with a guide at dawn and dusk, when animals are most active. Kenya's Masai Mara, Tanzania's "
            "Serengeti, South Africa's Kruger and Botswana's Okavango Delta are top choices, best in the dry "
            "season from June to October."},
    {"term": "safari", "sense": ["browser", "apple", "iphone", "ipad", "mac", "macbook", "web", "chrome", "tabs",
                                 "bookmarks", "website", "websites"],
     "def": "Safari is Apple's web browser, built into every iPhone, iPad and Mac. It syncs your bookmarks, tabs and "
            "passwords through iCloud, and blocks many trackers by default."},
    {"term": "game drive", "aka": ["game drives"],
     "def": "A game drive is a guided safari outing in an open 4x4 vehicle to spot wildlife, usually about three "
            "hours at dawn or late afternoon, when animals are most active. Guides track animals and share "
            "sightings by radio, so you see far more than driving yourself."},
    {"term": "big five", "aka": ["big 5", "big five animals"],
     "def": "The Big Five are Africa's five most famous large animals to see on safari: the lion, leopard, elephant, "
            "rhino and Cape buffalo. Hunters first named them as the hardest to hunt on foot; Kruger in South "
            "Africa and the Masai Mara in Kenya give a good chance of seeing all five."},
    {"term": "great migration", "aka": ["wildebeest migration", "great wildebeest migration"],
     "def": "The Great Migration is the yearly loop of about 1.5 million wildebeest, plus zebras and gazelles, "
            "through Tanzania's Serengeti and Kenya's Masai Mara, following the rains and fresh grass. The "
            "dramatic Mara River crossings, with crocodiles waiting, happen roughly July to September."},
    {"term": "hot spring", "aka": ["hot springs", "thermal spring", "thermal springs"],
     "def": "A hot spring is a natural pool of water heated deep underground by volcanic rock, often rich in "
            "minerals. Famous ones include Japan's onsen, Iceland's geothermal lagoons and the springs of "
            "Yellowstone, where many are far too hot to touch."},
    {"term": "cloud forest", "aka": ["cloud forests"],
     "def": "A cloud forest is a tropical mountain forest wrapped in mist and low clouds most of the year, thick with "
            "mosses, orchids and ferns. Costa Rica's Monteverde is the most famous, with hanging bridges, zip lines "
            "and a chance to spot the resplendent quetzal."},
    # ways to stay and see a place
    {"term": "homestay", "aka": ["home stay"],
     "def": "A homestay is staying in a local family's home as a paying guest, often with meals included, instead of "
            "a hotel. It's one of the best ways to experience daily life, food and language, popular with students "
            "and in places like rural Japan, Vietnam and Costa Rica."},
    {"term": "day trip", "aka": ["day excursion"],
     "def": "A day trip is an outing to a nearby town or sight that you visit and return from on the same day, "
            "without moving hotels, like Versailles from Paris or Nara from Kyoto. Leave early and check the last "
            "train or bus back."},
    {"term": "hop on hop off bus", "aka": ["hop on hop off", "hop on hop off tour", "sightseeing bus"],
     "def": "A hop-on hop-off bus is a sightseeing bus that loops past a city's main attractions, letting you get off "
            "at any stop and catch a later bus on the same ticket, usually valid for 24 or 48 hours. It's an easy "
            "way to see a big city on a first visit."},
    {"term": "walking tour", "aka": ["free walking tour", "free walking tours"],
     "def": "A walking tour is a guided walk through a city's main sights and stories, usually two to three hours. "
            "On a \"free\" walking tour you pay the guide what you think it was worth at the end, about $10 to $20 "
            "a person, and they're a great first-day introduction."},
    {"term": "city pass", "aka": ["citypass", "museum pass", "city card", "tourist pass", "sightseeing pass"],
     "def": "A city pass is a discount card that covers entry to a city's main attractions, sometimes with public "
            "transport, for a set price over a few days, like the Paris Museum Pass or New York CityPASS. It pays "
            "off if you'll visit three or four paid sights a day."},
]
