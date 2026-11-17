"""Practical travel cells for Europe: {place id: {aspect: text}}, merged into the places in
places_europe.py by modules/travel_destinations.py. Cities inherit their country's cells through
`parent` (rome -> italy), so only city-specific facts go on a city. Each cell answers its ask in the
first sentence."""

CELLS = {
    "france": {
        "tipping": "Tipping in France is optional, because service is included in menu prices by law (service "
                   "compris). Locals round up or leave a euro or two at a café, and 5 to 10% only for an excellent "
                   "dinner; round up taxi fares too.",
        "plugs": "France uses Type E sockets (two round pins plus an earth pin) at 230 volts, so bring a European "
                 "Type C or E adapter from the US or UK. Phone and laptop chargers handle 230 V, so you won't need "
                 "a converter.",
        "water": "Yes, tap water is safe to drink all over France. In restaurants, ask for une carafe d'eau and "
                 "you'll get free tap water instead of paying for bottled.",
        "driving": "France drives on the right. A US licence works for short visits (an International Driving "
                   "Permit is recommended), autoroutes have tolls and speed cameras are everywhere; in towns, "
                   "watch for priorité à droite, which gives way to traffic coming from the right.",
        "car": "Rent a car in France for the countryside, like Provence, the Dordogne, Normandy or the Loire "
               "châteaux, but not for Paris, where the Métro is far easier and parking is scarce. Most rentals "
               "are manual, so book an automatic early.",
        "dress": "French churches rarely enforce a dress code, but cover your shoulders and skip very short shorts "
                 "at Notre-Dame, Sacré-Cœur or Mont-Saint-Michel's abbey, men take off their hats, and keep your "
                 "voice down during services.",
        "budget": "France costs about €100 to €150 a day per person mid-range in the regions and €150 to €250 in "
                  "Paris, for a hotel, meals and sights. Set lunch menus (formules), market picnics and TGV "
                  "tickets booked early keep costs down.",
        "meals": "The French eat lunch from about noon to 2 pm and dinner from 7:30 to 9:30 pm, and many "
                 "restaurants close their kitchens in between. For a late or in-between meal, head to a brasserie, "
                 "café or crêperie, which serve all day.",
        "etiquette": "In France, always say bonjour (bonsoir in the evening) when you walk into a shop or café, and "
                     "merci, au revoir when you leave; skipping it seems rude. Keep your voice down in restaurants, "
                     "and ask for l'addition when you want the bill, since it won't come on its own.",
        "timezone": "France is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of New "
                    "York and 9 hours ahead of Los Angeles.",
    },
    "uk": {
        "tipping": "In the UK, tip 10 to 12.5% at restaurants when there's no service charge on the bill (many "
                   "London restaurants add 12.5%). Nobody tips for drinks at the pub bar, and for taxis you just "
                   "round up.",
        "plugs": "The UK uses Type G plugs with three rectangular pins at 230 volts, so visitors from the US or "
                 "Europe need a UK adapter. Phone and laptop chargers handle the voltage, and many hotels have USB "
                 "sockets too.",
        "water": "Yes, tap water is safe to drink throughout the UK, and pubs and restaurants will give you free "
                 "tap water if you ask.",
        "driving": "The UK drives on the left, and a US licence is fine for visits of up to 12 months. Most rental "
                   "cars are manual, so book an automatic early; at roundabouts give way to traffic from the right, "
                   "and skip driving in London, with its congestion charge.",
        "budget": "The UK is pricey: outside London plan on about £90 to £150 a day per person mid-range, and "
                  "£150 to £250 in London. Free national museums, pub lunches, supermarket meal deals and advance "
                  "train tickets help a lot.",
        "etiquette": "In the UK, queue patiently and never cut in, say please, thank you and sorry often, and stand "
                     "on the right on escalators. In pubs, order and pay at the bar, and take turns buying rounds "
                     "if you're with a group.",
        "money": "The UK uses the pound sterling (£, GBP), and contactless cards and phones work almost "
                 "everywhere, including buses and the Tube, so you'll need very little cash. Scotland and Northern "
                 "Ireland print their own notes, which are occasionally refused in England.",
        "timezone": "The UK is on Greenwich Mean Time (UTC+0) in winter and British Summer Time (UTC+1) from late "
                    "March to late October, usually 5 hours ahead of New York and 8 hours ahead of Los Angeles.",
    },
    "scotland": {
        "tipping": "Tipping in Scotland follows UK norms: 10 to 12.5% at restaurants when service isn't on the bill, "
                   "nothing for drinks at the pub bar, and rounding up taxi fares.",
        "plugs": "Scotland, like the rest of the UK, uses Type G three-pin plugs at 230 volts, so visitors from the "
                 "US or Europe need a UK adapter.",
        "water": "Yes, Scottish tap water is safe to drink and among the best-tasting in Europe, soft and fresh "
                 "from the hills and lochs.",
        "language": "English is spoken everywhere in Scotland, with Scots words like wee (small) and aye (yes). "
                    "Scottish Gaelic lives on in the Highlands and Hebrides, where road signs are bilingual, and "
                    "slàinte is the toast.",
        "driving": "Scotland drives on the left, and a US licence is fine for visits. Many Highland and island roads "
                   "are single-track, so pull into the passing places to let oncoming or faster cars by, and watch "
                   "for sheep.",
        "aurora": "On dark, clear nights from about September to March, the northern lights can appear "
                  "over northern Scotland, best in Shetland, Orkney, Caithness and the Highlands, far from town "
                  "lights. An alert app like AuroraWatch UK tells you when to look.",
        "money": "Scotland uses the British pound (£), with its own Scottish banknotes alongside Bank of England "
                 "ones; cards and contactless work almost everywhere, though small Highland shops may prefer cash.",
        "timezone": "Scotland, like the rest of the UK, is on UTC+0 in winter and UTC+1 in summer, usually 5 hours "
                    "ahead of New York and 8 hours ahead of Los Angeles.",
    },
    "ireland": {
        "tipping": "In Ireland, tip about 10 to 15% in restaurants for table service, unless a service charge is "
                   "already on the bill (common for groups). You don't tip for drinks at the pub bar, and for taxis "
                   "you just round up.",
        "plugs": "Ireland uses the same Type G three-pin plugs as the UK, at 230 volts, so visitors from the US or "
                 "Europe need an adapter.",
        "water": "Yes, tap water is safe to drink throughout Ireland, and pubs and restaurants will happily bring "
                 "you a jug of it for free.",
        "language": "English is spoken everywhere in Ireland, and Irish (Gaeilge) appears on road signs and is "
                    "still spoken in Gaeltacht areas like Connemara, Donegal and the Aran Islands. Sláinte means "
                    "cheers, and go raibh maith agat is thank you.",
        "driving": "Ireland drives on the left, and a US licence is fine for visits. Most rentals are manual, so "
                   "book an automatic early, and expect narrow, winding country roads with stone walls and "
                   "tractors, so allow extra time.",
        "budget": "Ireland is fairly expensive: plan on about €100 to €170 a day per person mid-range, more in "
                  "Dublin, where hotels are pricey. Countryside B&Bs, pub lunches and free museums help.",
        "etiquette": "Irish etiquette is relaxed: be friendly and up for a chat, take your turn buying a round if "
                     "you join a group at the pub, and never call Ireland part of Britain or the UK. Queueing "
                     "politely and a simple thanks go a long way.",
        "money": "Ireland uses the euro (€), while Northern Ireland, which is part of the UK, uses the pound; "
                 "cards and contactless work almost everywhere, even in pubs and taxis.",
        "timezone": "Ireland is on the same time as the UK, UTC+0 in winter and UTC+1 in summer, usually 5 hours "
                    "ahead of New York and 8 hours ahead of Los Angeles.",
    },
    "italy": {
        "tipping": "Tipping isn't expected in Italy: most restaurants add a coperto (cover charge) of €1 to €3 per "
                   "person, and some add a service charge. Rounding up or leaving a euro or two for good service is "
                   "plenty, and in cafés a few coins on the counter will do.",
        "plugs": "Italy uses Type L sockets (three round pins in a row) and Type F, at 230 volts, and a standard "
                 "European two-pin Type C plug fits almost all of them. US and UK visitors need that adapter; "
                 "chargers handle the voltage.",
        "water": "Yes, tap water is safe to drink in Italy, and Rome's free nasoni fountains are perfect for "
                 "refilling a bottle. Restaurants usually serve bottled water (naturale or frizzante), but you can "
                 "ask for tap water (acqua del rubinetto).",
        "driving": "Italy drives on the right, and US visitors legally need an International Driving Permit along "
                   "with their licence. Stay out of the ZTL limited-traffic zones in historic centres, where "
                   "cameras send big fines, and expect tolls on the autostrade.",
        "car": "Rent a car in Italy only for the countryside, like Tuscany, Umbria, Puglia, Sicily or the "
               "Dolomites; between cities, trains are faster and cheaper. Bring an International Driving Permit, "
               "book an automatic early (most rentals are manual), and never drive into a city's ZTL zone.",
        "dress": "For churches in Italy, especially St. Peter's Basilica, the Vatican Museums and Florence's Duomo, "
                 "cover your shoulders and knees: no tank tops, short shorts or short skirts, or you may be turned "
                 "away. A light scarf over your shoulders is an easy fix.",
        "budget": "Italy costs about €100 to €150 a day per person mid-range, more in Venice, Rome and on the "
                  "Amalfi Coast in summer. Save with set lunches, aperitivo snacks, coffee standing at the bar, "
                  "and regional trains instead of high-speed ones.",
        "meals": "Italians eat lunch from about 1 to 2:30 pm and dinner from 8 pm, later in the south, and many "
                 "restaurants don't open for dinner before 7:30. In between, the aperitivo, a drink with snacks "
                 "around 6 to 8 pm, bridges the gap.",
        "etiquette": "In Italy, greet shopkeepers with buongiorno, cover your shoulders and knees in churches, and "
                     "ask for the bill (il conto) when you're ready, since it won't come on its own. Skip "
                     "cappuccino after a meal, and don't sit or snack on monuments like the Spanish Steps, which "
                     "can earn a fine.",
        "timezone": "Italy is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of New "
                    "York and 9 hours ahead of Los Angeles.",
    },
    "venice": {
        "car": "You won't need a car in Venice: the historic centre has no roads, only canals and footbridges. "
               "Park at Piazzale Roma or Tronchetto (or more cheaply in Mestre) and get around on foot and by "
               "vaporetto water bus.",
    },
    "spain": {
        "tipping": "Tipping in Spain is small and optional: service is included, so locals leave loose change or "
                   "round up, and maybe 5 to 10% for a great dinner. Nobody tips more than a few coins at a tapas "
                   "bar or in a taxi.",
        "plugs": "Spain uses Type C and F plugs (two round pins) at 230 volts, so bring a European adapter from the "
                 "US or UK. Phone and laptop chargers work fine on 230 V.",
        "water": "Yes, tap water is safe to drink in Spain, though in places like Barcelona and the Balearic "
                 "Islands it tastes strongly of minerals or chlorine, so many people buy bottled or use a filter.",
        "language": "Spanish (castellano) is spoken everywhere in Spain, alongside Catalan in Barcelona and "
                    "Catalonia, Basque in the Basque Country and Galician in Galicia. Hola, gracias, por favor and "
                    "la cuenta, por favor (the bill, please) go a long way, and English is common in tourist areas.",
        "driving": "Spain drives on the right, and US visitors should carry an International Driving Permit with "
                   "their licence. Motorways are excellent (autopistas have tolls, autovías are free), but old city "
                   "centres are a maze of narrow streets with scarce parking.",
        "car": "A car is worth it for Andalusia's white villages, Galicia, the Costa Brava and the islands, but "
               "skip it in Madrid, Barcelona and Seville, where parking is expensive and transit is excellent. "
               "Bring an International Driving Permit and book an automatic early.",
        "dress": "Spain's cathedrals and churches ask for covered shoulders and no very short shorts, beachwear or "
                 "hats, and big ones like Seville Cathedral, Barcelona's Sagrada Família and Santiago de "
                 "Compostela enforce it. A light scarf or shirt in your bag solves it.",
        "budget": "Spain is good value for Western Europe: plan on about €80 to €130 a day per person mid-range, "
                  "more in Barcelona, Madrid and the Balearics. A menú del día set lunch with a drink costs about "
                  "€12 to €18 and is the best deal around.",
        "meals": "Spaniards eat late: lunch, the main meal, around 2 to 3:30 pm, and dinner from about 9 to 11 pm, "
                 "so restaurants are often empty before 8:30. Fill the gap with tapas in the early evening.",
        "etiquette": "In Spain, greet people with hola or buenos días, and friends with two cheek kisses. Don't rush "
                     "meals (ask for la cuenta when you want the bill), keep beachwear for the beach, and expect "
                     "small-town shops to close from about 2 to 5 pm.",
        "timezone": "Spain is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of New "
                    "York and 9 hours ahead of Los Angeles; the Canary Islands are an hour behind the mainland.",
    },
    "portugal": {
        "tipping": "Tipping in Portugal is modest: round up or leave 5 to 10% at restaurants for good service and a "
                   "few coins at cafés. It's appreciated but never expected, and taxi fares are simply rounded up.",
        "plugs": "Portugal uses Type F plugs (two round pins) at 230 volts, so US and UK visitors need a European "
                 "adapter.",
        "water": "Yes, tap water is safe to drink in Portugal, including in Lisbon and Porto, though locals often "
                 "order bottled water in restaurants.",
        "language": "Portuguese is the language, and English is widely spoken in Lisbon, Porto and the Algarve. Say "
                    "obrigado (thank you; obrigada if you're a woman), bom dia (good morning) and por favor, and "
                    "don't assume Spanish will do.",
        "driving": "Portugal drives on the right, and a US licence is valid for short stays. Many motorways use "
                   "electronic tolls, so rent a car with a Via Verde transponder, and avoid driving in Lisbon's "
                   "steep, narrow old centre.",
        "budget": "Portugal is one of Western Europe's best values: plan on about €70 to €120 a day per person "
                  "mid-range, a bit more in Lisbon and the Algarve in summer. A prato do dia (dish of the day) "
                  "lunch costs about €10 to €14.",
        "meals": "In Portugal, lunch runs from about 12:30 to 2:30 pm and dinner from 7:30 to 10 pm, a little "
                 "earlier than in Spain. The bread, olives and cheese put on the table aren't free: you pay only "
                 "for what you eat.",
        "money": "Portugal uses the euro (€). Cards are widely accepted, but small cafés, markets and taxis may "
                 "want cash; Multibanco bank ATMs are everywhere, while Euronet machines charge high fees.",
        "timezone": "Mainland Portugal and Madeira are on the same time as the UK, UTC+0 in winter and UTC+1 in "
                    "summer, usually 5 hours ahead of New York; the Azores are an hour behind Lisbon.",
    },
    "amsterdam": {
        "tipping": "Tipping in the Netherlands is modest: service is included, so round up or leave 5 to 10% at "
                   "restaurants for good service, and nobody expects a tip at the bar.",
        "plugs": "The Netherlands uses Type F plugs (two round pins) at 230 volts, so US and UK visitors need a "
                 "European adapter.",
        "water": "Yes, Dutch tap water is among the cleanest in Europe and safe to drink.",
        "language": "Dutch is the language, but nearly everyone in Amsterdam speaks excellent English, so you'll get "
                    "by easily. Hallo, dank je wel (thank you) and alsjeblieft (please) are appreciated.",
        "budget": "Amsterdam is pricey: plan on about €130 to €200 a day per person mid-range, mostly for hotels, "
                  "which cost less in nearby Haarlem or Utrecht. A museum card, picnics and a rented bike help.",
        "etiquette": "In Amsterdam, never walk in the red bike lanes, don't photograph the windows in the Red Light "
                     "District, and keep cannabis to coffeeshops, since smoking it in the street is banned in the "
                     "old centre. The Dutch are direct, so don't take blunt answers personally.",
        "money": "The Netherlands uses the euro (€), and cards rule: many shops and cafés are card-only, and a few "
                 "still refuse credit cards, so a contactless debit card is handy.",
        "timezone": "The Netherlands is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours "
                    "ahead of New York and 9 hours ahead of Los Angeles.",
    },
    "germany": {
        "tipping": "In Germany, round up or tip 5 to 10% at restaurants, and say the total you want to pay as you "
                   "hand over the money rather than leaving it on the table. Round up taxi fares by a euro or two.",
        "plugs": "Germany uses Type F (Schuko) plugs with two round pins at 230 volts, and slim European Type C "
                 "plugs fit too. US and UK visitors need an adapter; chargers handle the voltage.",
        "water": "Yes, German tap water is safe and tightly regulated, though restaurants serve bottled water "
                 "(often sparkling) rather than tap water by default.",
        "language": "German is the language, but English is widely spoken in cities and by younger people. Guten "
                    "Tag (hello), danke (thank you) and bitte (please, and you're welcome) are worth knowing.",
        "driving": "Germany drives on the right. Some autobahn stretches have no speed limit (130 km/h is advised), "
                   "so keep right except to pass and never pass on the right; a US licence is valid for six "
                   "months, and many cities have low-emission zones that need a sticker.",
        "budget": "Germany is mid-priced for Western Europe: plan on about €90 to €150 a day per person mid-range, "
                  "with Munich the most expensive. The Deutschlandticket monthly pass covers all regional trains "
                  "and city transit.",
        "etiquette": "In Germany, be punctual, wait for the green light before crossing even on an empty street, and "
                     "keep Sundays quiet, since shops are closed. Greet with a handshake and Guten Tag, and don't "
                     "mistake direct, no-small-talk service for rudeness.",
        "money": "Germany uses the euro (€), and it loves cash more than most of Europe: some cafés, bakeries and "
                 "small restaurants still don't take cards, so carry some cash, though contactless is spreading "
                 "fast.",
        "timezone": "Germany is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of New "
                    "York and 9 hours ahead of Los Angeles.",
    },
    "switzerland": {
        "tipping": "Tipping isn't expected in Switzerland, since service is included by law; locals round up or "
                   "leave a few francs for good service.",
        "plugs": "Switzerland uses Type J sockets at 230 volts: slim two-pin European (Type C) plugs fit, but bulky "
                 "Schuko plugs don't, so bring a Swiss adapter.",
        "water": "Yes, Swiss tap water is excellent, and you can drink from most public fountains too unless a sign "
                 "says kein Trinkwasser (not drinking water).",
        "language": "Switzerland has four national languages: German in the north and centre (Zurich, Bern, "
                    "Lucerne), French in the west (Geneva, Lausanne), Italian in Ticino (Lugano) and Romansh in "
                    "parts of Graubünden. English is widely spoken in tourist areas.",
        "driving": "Switzerland drives on the right, and you need a motorway vignette (CHF 40 a year) to use the "
                   "highways; rental cars usually have one. Many mountain passes close from autumn to early summer, "
                   "and resorts like Zermatt are car-free.",
        "budget": "Switzerland is one of Europe's most expensive countries: plan on about CHF 200 to 300 a day per "
                  "person mid-range. A Swiss Travel Pass or Half Fare Card, supermarket picnics from Coop or "
                  "Migros, and free fountain water help.",
        "money": "Switzerland uses the Swiss franc (CHF), not the euro, though many shops and hotels take euros at "
                 "a poor rate and give change in francs. Cards and contactless work almost everywhere.",
        "timezone": "Switzerland is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of "
                    "New York and 9 hours ahead of Los Angeles.",
    },
    "prague": {
        "tipping": "In Czechia, tip about 10% at restaurants and round up in cafés and pubs; tell the server the "
                   "total as you pay rather than leaving cash on the table.",
        "plugs": "Czechia uses Type E plugs (two round pins plus an earth pin) at 230 volts, so US and UK visitors "
                 "need a European adapter.",
        "water": "Yes, Prague's tap water is safe to drink, though restaurants serve bottled water unless you ask.",
        "language": "Czech is the language, and English is common in central Prague. Dobrý den (good day) and "
                    "děkuji (thank you) are appreciated.",
        "budget": "Prague is good value: plan on about €70 to €110 a day per person mid-range. Czechia uses the "
                  "koruna (CZK), not the euro, so pay in crowns and avoid exchange booths advertising zero "
                  "commission.",
        "money": "Czechia uses the Czech koruna (crown, CZK), not the euro. Cards and contactless work almost "
                 "everywhere; use bank ATMs, and avoid street exchange booths and Euronet ATMs, which give bad "
                 "rates.",
        "timezone": "Czechia is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of New "
                    "York and 9 hours ahead of Los Angeles.",
    },
    "croatia": {
        "tipping": "In Croatia, tipping around 10% at restaurants is appreciated for good service, and rounding up "
                   "is usual at cafés and in taxis.",
        "plugs": "Croatia uses Type C and F plugs (two round pins) at 230 volts, so US and UK visitors need a "
                 "European adapter.",
        "water": "Yes, tap water is safe to drink throughout Croatia, including on the islands.",
        "language": "Croatian is the language, and English is widely spoken along the coast. Bok (hi) and hvala "
                    "(thank you) are handy.",
        "driving": "Croatia drives on the right, and the A1 motorway from Zagreb to Split and beyond is excellent, "
                   "with tolls. Coastal roads are winding, and summer ferry queues to the islands get long, so book "
                   "car spots ahead.",
        "budget": "Croatia uses the euro and costs about €80 to €130 a day per person mid-range, much more in "
                  "Dubrovnik and Hvar in July and August. Konobas (family taverns), slow ferries and June or "
                  "September dates save money.",
        "money": "Croatia has used the euro (€) since 2023, when it replaced the kuna. Cards work in most places, "
                 "but keep some cash for small konobas, markets and island ferries.",
        "timezone": "Croatia is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 hours ahead of New "
                    "York and 9 hours ahead of Los Angeles.",
    },
    "greece": {
        "tipping": "Tipping in Greece is appreciated but modest: leave 5 to 10% or round up at tavernas, give taxi "
                   "drivers and hotel porters a euro or two, and tip tour guides a few euros.",
        "plugs": "Greece uses Type C and F plugs (two round pins) at 230 volts, so US and UK visitors need a "
                 "European adapter.",
        "water": "Tap water is safe to drink in Athens and most of mainland Greece, but on many islands, like "
                 "Santorini and Mykonos, it's desalinated or brackish, so drink bottled water there.",
        "language": "Greek is the language, and English is widely spoken in tourist areas. Yassas (hello), "
                    "kalimera (good morning) and efcharistó (thank you) earn warm smiles.",
        "driving": "Greece drives on the right, and US visitors need an International Driving Permit to rent a car. "
                   "Island roads are narrow and winding, and an ATV or scooter needs the matching licence class.",
        "budget": "Greece is mid-priced: plan on about €80 to €130 a day per person mid-range, more on Santorini "
                  "and Mykonos in summer. Gyros and souvlaki cost a few euros, and May, June and September bring "
                  "lower hotel prices.",
        "meals": "Greeks eat late: lunch around 2 to 3 pm and dinner from about 9 pm, so tavernas fill up late, "
                 "especially in summer.",
        "dress": "At Greek Orthodox churches and monasteries, cover your shoulders and knees. At Meteora's "
                 "monasteries women need a skirt below the knee (wraps are lent at the entrance) and men long "
                 "trousers.",
        "etiquette": "In Greece, greet with yassas or kalimera, and never push an open palm towards someone, which "
                     "is an insult (the moutza). Dress modestly at churches, accept the hospitality you're offered, "
                     "and put toilet paper in the bin, since old pipes clog.",
        "money": "Greece uses the euro (€). Cards are accepted in most hotels, restaurants and shops, but carry "
                 "cash for small tavernas, kiosks and island taxis, and use bank ATMs rather than Euronet "
                 "machines.",
        "timezone": "Greece is on Eastern European Time (UTC+2, or UTC+3 in summer), usually 7 hours ahead of New "
                    "York and 10 hours ahead of Los Angeles.",
    },
    "iceland": {
        "tipping": "Tipping isn't expected in Iceland, since service is included in prices, though leaving a little "
                   "for great service or a tour guide is appreciated.",
        "plugs": "Iceland uses Type C and F plugs (two round pins) at 230 volts, so US and UK visitors need a "
                 "European adapter.",
        "water": "Yes, Iceland's tap water is some of the purest in the world, so skip bottled water and refill. "
                 "The hot tap smells of sulphur because it's geothermal, but the cold water is fresh.",
        "language": "Icelandic is the language, but nearly everyone speaks excellent English. Takk (thank you) and "
                    "góðan daginn (good day) are nice to know.",
        "driving": "Iceland drives on the right, and a US licence is valid. Off-road driving is illegal and heavily "
                   "fined, the gravel F-roads need a 4x4 and open only in summer, and in winter you should check "
                   "road.is and safetravel.is before every drive.",
        "aurora": "Iceland's northern lights are visible from about late September to mid-April on dark, clear "
                  "nights, best between 10 pm and 2 am away from Reykjavík's lights. Check the aurora and cloud "
                  "forecast at vedur.is, and stay a few nights for a good chance.",
        "etiquette": "In Iceland, shower without a swimsuit before entering geothermal pools (it's required), "
                     "never drive off-road, stay behind the ropes at waterfalls and black-sand beaches, and don't "
                     "walk on the moss. Icelanders are informal, go by first names and don't expect tips.",
        "money": "Iceland uses the Icelandic króna (ISK), but you'll barely need cash: cards and phones work "
                 "everywhere, even for small purchases, and unstaffed gas stations need a card with a PIN.",
        "timezone": "Iceland is on UTC+0 all year, with no daylight saving time: 5 hours ahead of New York in "
                    "winter and 4 in summer, and the same as London in winter.",
    },
    "istanbul": {
        "tipping": "In Turkey, tip about 5 to 10% at restaurants in cash, round up taxi fares, and tip hammam "
                   "attendants and tour guides.",
        "plugs": "Turkey uses Type C and F plugs (two round pins) at 230 volts, so US and UK visitors need a "
                 "European adapter.",
        "water": "Istanbul's tap water is treated, but most locals drink bottled water and visitors should too; "
                 "it's cheap everywhere.",
        "language": "Turkish is the language, and English is common in Istanbul's tourist areas. Merhaba (hello), "
                    "teşekkür ederim (thank you) and lütfen (please) are useful.",
        "dress": "To visit Istanbul's mosques, like the Blue Mosque, cover your shoulders and knees, women cover "
                 "their hair with a scarf (often lent at the door), and everyone takes off their shoes. Avoid "
                 "prayer times, especially Friday midday.",
        "packing": "For Istanbul, pack comfortable walking shoes for the hills and cobblestones, layers (summers "
                   "are hot, winters cold and wet), and clothes that cover your shoulders and knees, plus a scarf "
                   "for women, for mosque visits.",
        "etiquette": "In Turkey, take off your shoes in homes and mosques, accept the tea you're offered, and haggle "
                     "with a smile in the Grand Bazaar. Cover your shoulders and knees at mosques, and keep public "
                     "displays of affection low-key in conservative neighbourhoods.",
        "money": "Turkey uses the Turkish lira (TRY). Cards are widely accepted in Istanbul, but carry cash for "
                 "bazaars, taxis and small shops, and pay in lira rather than euros or dollars for better prices.",
        "timezone": "Turkey is on UTC+3 all year, with no daylight saving time: 8 hours ahead of New York in "
                    "winter and 7 in summer, and 11 or 10 hours ahead of Los Angeles.",
    },
    "europe": {
        "tipping": "Tipping in Europe is much smaller than in the US: service is usually included, so round up or "
                   "leave 5 to 10% at restaurants for good service, and round up taxi fares. The UK and Ireland "
                   "lean towards 10 to 12.5%.",
        "plugs": "Most of continental Europe uses two-round-pin plugs (Types C, E and F) at 230 volts, so one "
                 "European adapter covers France, Germany, Italy, Spain and more. The UK and Ireland use the "
                 "three-pin Type G, and Swiss and Italian sockets still take a slim Type C plug.",
        "water": "Tap water is safe to drink across nearly all of Western and Northern Europe. Restaurants in "
                 "France, the UK and Ireland serve it free on request, while in Italy, Germany and Spain bottled "
                 "water is the norm.",
        "driving": "Continental Europe drives on the right, while the UK, Ireland, Malta and Cyprus drive on the "
                   "left. Some countries, including Italy, Spain, Greece and Austria, require an International "
                   "Driving Permit with a US licence, so get one before you go.",
        "language": "English will get you by in most of Europe's cities and tourist areas, especially in the "
                    "Netherlands, Scandinavia and Germany. It's less common in rural Spain, Italy and France, where "
                    "hello, please and thank you in the local language go a long way.",
        "timezone": "Most of continental Europe is on Central European Time (UTC+1, or UTC+2 in summer), usually 6 "
                    "hours ahead of New York; the UK, Ireland and Portugal are an hour behind that, and Greece and "
                    "Finland an hour ahead.",
    },
}
