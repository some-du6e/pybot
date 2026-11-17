"""Travel destinations in Europe: place x aspect cells for modules/travel_destinations.py.
See that module's docstring for the keys. Keep each cell to two or three sentences."""

PLACES = [
    {"id": "paris", "names": ["paris"], "adj": ["parisian"], "parent": "france", "ambiguous": True,
     "not": ["paris hilton", "plaster of paris", "paris texas", "paris agreement", "paris climate"],
     "overview": "Paris is a great choice. Book the Louvre and the Eiffel Tower online ahead, get around by "
                 "Métro and on foot, and stay central (Le Marais or Saint-Germain) so the sights are walkable. "
                 "Spring and early autumn have the nicest weather, and always say \"bonjour\" when you walk into "
                 "a shop.",
     "attractions": "The big four in Paris are the Eiffel Tower, the Louvre (book a timed ticket online), "
                    "Notre-Dame, which reopened in December 2024, and Montmartre with the Sacré-Cœur. Add the "
                    "Musée d'Orsay for the Impressionists, a walk up the Champs-Élysées to the Arc de Triomphe, "
                    "and a Seine river cruise at dusk.",
     "best_time": "April to June and September to October are the sweet spot for Paris: mild days around "
                  "15-25°C, parks in bloom or turning gold, and fewer crowds than July and August, when many "
                  "locals leave town. Winter is grey and chilly but cheaper, with festive lights in December.",
     "transit": "Paris's subway is the Métro, run by RATP: 16 lines and over 300 stations, plus the RER suburban "
                "trains that reach the airports, Disneyland and Versailles. Châtelet-Les Halles is its biggest hub. "
                "Tickets work on the Navigo Easy card or the RATP app.",
     "transport": "The Métro is the best way to get around Paris: 16 lines, trains every few minutes, and a "
                  "station within a short walk of almost anywhere. Load tickets on a Navigo Easy card or the "
                  "RATP app, take the RER for the airports and Versailles, and walk between nearby sights, since "
                  "central Paris is compact. Vélib' bikes are handy too.",
     "stay": "For a first visit, stay central: Le Marais (3rd and 4th arrondissements) for charm and cafés, "
             "Saint-Germain-des-Prés (6th) for classic Left Bank elegance, or the Latin Quarter (5th) for "
             "better-value hotels near Notre-Dame. Being near Métro line 1 or 4 makes getting around easy.",
     "souvenirs": "Popular Paris souvenirs include Eiffel Tower figurines, French perfume, a silk scarf, "
                  "macarons from Ladurée or Pierre Hermé, and prints or vintage posters from the bouquinistes, "
                  "the green book stalls along the Seine. For food gifts that travel well, pick up Mariage "
                  "Frères tea, good chocolate or Dijon mustard.",
     "food": "In Paris, start the day with a croissant or pain au chocolat from a boulangerie, then try a "
             "croque-monsieur at a café, steak frites, French onion soup and a cheese plate. Save room for "
             "crêpes and macarons. Set-menu lunches (formules) are the best-value way to eat well.",
     "culture": "Live like a Parisian: linger over coffee at a café terrace, shop at an open-air market like "
                "the Marché d'Aligre, picnic by the Seine or in the Luxembourg Gardens, and explore a "
                "neighbourhood like Canal Saint-Martin. Always say \"bonjour\" when entering a shop, and "
                "learning a few French phrases gets you a warmer welcome.",
     "etiquette": "In Paris, always greet with \"bonjour\" (or \"bonsoir\" in the evening) when you enter a "
                  "shop or café; skipping it comes across as rude. Keep your voice down in restaurants, don't "
                  "rush the waiter (ask for \"l'addition\" when you want the bill), and dress smart-casual "
                  "rather than in sportswear.",
     "money": "Service is included in French restaurant bills, so tipping in Paris is optional: rounding up or "
              "leaving a euro or two for good service is plenty, maybe 5 to 10% at a nice dinner. Cards are "
              "accepted almost everywhere, but carry a little cash for markets and small cafés.",
     "language": "A few French phrases go a long way in Paris: bonjour (hello), merci (thank you), s'il vous "
                 "plaît (please), excusez-moi (excuse me) and parlez-vous anglais? (do you speak English?). "
                 "Most people in tourist areas speak some English, but opening with bonjour gets a much warmer "
                 "welcome.",
     "safety": "Paris is generally safe, but pickpocketing is common on the Métro (especially line 1), around "
               "the Eiffel Tower, at Sacré-Cœur and in the Louvre. Keep your phone and wallet zipped away, "
               "ignore petition-signers and \"friendship bracelet\" sellers, and use a crossbody bag.",
     "packing": "For Paris, pack comfortable walking shoes (cobblestones are tough on heels), layers and a light "
                "rain jacket or umbrella, since the weather changes fast. Parisians dress smart-casual in "
                "neutral colours, so a nice jacket or scarf blends in better than sportswear. A zipped crossbody "
                "bag keeps pickpockets out.",
     "daytrips": "The easiest day trips from Paris are the Palace of Versailles (about 40 minutes on the RER C), "
                 "Monet's garden at Giverny (spring to autumn), the château of Fontainebleau, and the champagne "
                 "houses of Reims, 45 minutes away by TGV. Mont-Saint-Michel and the Loire Valley châteaux are "
                 "doable too, but make for long days.",
     "duration": "Four or five days is a good first visit to Paris: enough for the Eiffel Tower, the Louvre and "
                 "the Orsay, Montmartre, the Marais and a day trip to Versailles without rushing. With two or "
                 "three days, pick one big museum and spend the rest walking the Seine and the neighbourhoods.",
     "budget": "Paris can be done on a budget: stay in a hostel or a hotel farther out on a Métro line, picnic "
               "with bread, cheese and wine from a market, eat the set-menu lunch instead of dinner out, and "
               "enjoy the free sights, like Notre-Dame, the Sacré-Cœur, the Seine banks and the Luxembourg "
               "Gardens. Many national museums are free for EU residents under 26.",
     "photo": "The best photo spots in Paris are Trocadéro for the classic Eiffel Tower shot (go at sunrise to "
              "beat the crowds), the Pont Alexandre III, the steps of the Sacré-Cœur, the Louvre pyramid at blue "
              "hour, and the free rooftop of Galeries Lafayette. The Eiffel Tower sparkles for five minutes "
              "every hour after dark.",
     "car": "You don't need a car in Paris: traffic and parking are a headache, and the Métro, RER and walking "
            "cover everything. Rent one only for countryside trips like the Loire Valley or Normandy, and pick "
            "it up on your way out of the city."},

    {"id": "france", "names": ["france"], "adj": ["french"],
     "not": ["french fries", "french toast", "french press", "french bulldog", "french braid", "french horn"],
     "flight_time": "A nonstop flight from New York to Paris takes about 7 to 7.5 hours, and the return about "
                    "8.5; from Chicago it's around 8.5 hours and from Los Angeles about 11. Overnight flights "
                    "from the US land in the morning, so try to sleep on board.",
     "stay": "In France, stay central in Paris (Le Marais or Saint-Germain), in an old-town hotel in Nice or "
             "Avignon for the Riviera and Provence, and in a château hotel or a chambre d'hôte (B&B) in the "
             "Loire Valley or Normandy for a memorable countryside stay.",
     "overview": "France is a great choice. Spend a few days in Paris, then add a region: Provence and the "
                 "Riviera for sun, the Loire Valley for châteaux, or Normandy for Mont-Saint-Michel and the D-Day "
                 "beaches. TGV trains link the big cities, and a few words of French go a long way.",
     "attractions": "France's highlights are Paris (the Eiffel Tower, the Louvre), the Palace of Versailles, "
                    "Mont-Saint-Michel, the Loire Valley châteaux, Provence's lavender fields (late June to "
                    "July), the French Riviera from Nice to Monaco, the D-Day beaches of Normandy, and the wine "
                    "regions of Bordeaux and Burgundy.",
     "best_time": "The best times to visit France are May to June and September to October: pleasant weather, "
                  "harvest season in the wine regions, and fewer crowds than July and August, which are peak "
                  "beach months. Winter is the time for skiing in the Alps.",
     "transport": "TGV high-speed trains link Paris with Lyon, Marseille, Bordeaux and Nice in a few hours; "
                  "book early on SNCF Connect for the cheapest fares. Rent a car for the countryside, like "
                  "Provence, the Loire Valley or Normandy, where trains and buses are sparse.",
     "food": "Eat regionally in France: croissants and steak frites in Paris, crêpes and galettes in Brittany, "
             "bouillabaisse in Marseille, coq au vin and boeuf bourguignon in Burgundy, and cheese everywhere. "
             "Pair dinner with the local wine, and buy a fresh baguette every morning.",
     "souvenirs": "Good souvenirs from France include perfume and lavender products from Provence, wine and "
                  "champagne, Dijon mustard, salted-butter caramels from Brittany, Laguiole knives, Limoges "
                  "porcelain, and a striped Breton shirt.",
     "culture": "To experience French culture, slow down: long lunches, market mornings, an apéritif before "
                "dinner and an evening stroll. Say bonjour when you enter shops, try the local cheese and wine "
                "wherever you are, and catch a village fête in summer.",
     "language": "Learn a few French basics before you go: bonjour (hello), merci (thank you), s'il vous plaît "
                 "(please), excusez-moi (excuse me) and parlez-vous anglais? (do you speak English?). Starting "
                 "with bonjour matters more than perfect French.",
     "money": "France uses the euro, cards work almost everywhere, and service is included in restaurant bills, "
              "so tipping is optional: round up or leave a euro or two, a bit more at a nice dinner."},

    {"id": "london", "names": ["london"], "parent": "uk",
     "not": ["london broil", "jack london", "london fog", "london bridge is falling"],
     "overview": "London is a great choice. Tap a contactless card on the Tube and buses, see the free museums "
                 "like the British Museum and the National Gallery, and book the Tower of London and a West End "
                 "show ahead. Pack a rain jacket whatever the season.",
     "attractions": "London's highlights are the Tower of London and Tower Bridge, Westminster Abbey and Big Ben, "
                    "Buckingham Palace (try to catch the Changing of the Guard), the British Museum and the "
                    "National Gallery (both free), and the London Eye. Add a walk along the South Bank, Borough "
                    "Market and a West End show.",
     "best_time": "May to September is the best time to visit London, with long days, mild temperatures around "
                  "18-24°C and parks in full bloom. It can rain any time of year, so bring a light jacket. "
                  "December is festive with Christmas markets and lights, and January to March is cheapest.",
     "transit": "London's subway is the London Underground, known as the Tube: 11 lines and 272 stations, and it "
                "opened in 1863 as the world's first underground railway. The Elizabeth line, the Overground and "
                "the DLR add more routes, and you pay by tapping a contactless card or phone.",
     "transport": "The Tube is the easiest way around London: just tap a contactless bank card or phone on the "
                  "yellow readers, and daily fare caps mean you never pay more than a day pass. The red "
                  "double-decker buses are cheaper and great for sightseeing, and central London is very "
                  "walkable. Black cabs are pricey.",
     "stay": "For a first visit to London, stay central: South Kensington for the museums and Hyde Park, Covent "
             "Garden or Soho for theatres and nightlife, Westminster for the big sights, or Bloomsbury for value "
             "near the British Museum. Being a short walk from a Tube station matters more than the exact area.",
     "souvenirs": "Popular London souvenirs include tea from Fortnum & Mason or Twinings, shortbread, a red phone "
                  "box or double-decker bus model, Paddington Bear, and Harry Potter gifts from the Platform 9¾ "
                  "shop at King's Cross. For something classier, try a Liberty scarf or a print from the British "
                  "Museum shop.",
     "food": "In London, try fish and chips, a full English breakfast, a Sunday roast with Yorkshire pudding in "
             "a pub, afternoon tea with scones and clotted cream, and a curry, since the city's Indian food is "
             "excellent. Borough Market is a great place to graze.",
     "culture": "To get a feel for London life, spend an evening in a traditional pub, see a West End show or a "
                "football match, browse the markets (Borough, Camden, Portobello Road), and take afternoon tea. "
                "Stand on the right on Tube escalators, and always queue: Londoners take it seriously.",
     "money": "Contactless cards work almost everywhere in London, including the Tube and buses, so you'll "
              "barely need cash. Restaurants often add a 12.5% service charge; if not, tip 10 to 15%. Nobody "
              "expects a tip when you order at the bar in a pub.",
     "safety": "London is generally safe, but watch for phone snatchers on bikes and mopeds (keep your phone "
               "away from the curb) and pickpockets on the Tube and in busy spots like Oxford Street and "
               "Leicester Square. Late at night, use black cabs or a rideshare app rather than unlicensed "
               "minicabs.",
     "daytrips": "Great day trips from London include Windsor Castle (under an hour away), Stonehenge with Bath, "
                 "Oxford and Cambridge (about an hour by train each), the white cliffs of Dover, and the "
                 "Cotswolds villages. The Harry Potter studio tour near Watford is a favourite too.",
     "duration": "Four or five days is a good first visit to London: enough for Westminster and the Tower, two or "
                 "three museums, a West End show and a market or two. Add a day or two for a trip to Windsor, "
                 "Oxford or Stonehenge.",
     "budget": "London is pricey, but many of its best museums are free (the British Museum, the National "
               "Gallery, Tate Modern, the V&A and the Natural History Museum), so are the parks, and contactless "
               "fare caps keep transport costs down. Eat at markets and pubs, and look for same-day theatre "
               "deals on the TodayTix app.",
     "packing": "For London, pack layers and a waterproof jacket or compact umbrella, since showers come in every "
                "season, plus comfortable shoes for lots of walking. Bring a UK plug adapter (type G).",
     "photo": "Classic London shots: Big Ben from Westminster Bridge, Tower Bridge from the river path at blue "
              "hour, the pastel houses of Notting Hill, St Paul's from the Millennium Bridge, and the skyline "
              "from the Sky Garden, which is free if you book a slot.",
     "car": "You don't need a car in London: the Tube and buses are faster, and driving in the centre means the "
            "daily Congestion Charge, the ULEZ fee for older cars and expensive parking. Rent one only for "
            "countryside trips like the Cotswolds."},

    {"id": "uk", "names": ["england", "united kingdom", "great britain", "britain", "uk"], "adj": ["british"],
     "not": ["english muffin", "english language", "english class", "english teacher", "english homework",
             "learn english", "speak english", "british shorthair", "english bulldog", "new england"],
     "flight_time": "A nonstop flight from New York to London takes about 7 hours (the return is closer to 8),"
                    " from Chicago about 8 and from Los Angeles about 10.5. Most US flights leave in the "
                    "evening and land the next morning.",
     "food": "In Britain, try fish and chips, a full English breakfast, a Sunday roast with Yorkshire pudding,"
             " a Cornish pasty, a ploughman's lunch in a pub, chicken tikka masala, and afternoon tea with "
             "scones, clotted cream and jam. Sticky toffee pudding is the classic dessert.",
     "souvenirs": "Popular British souvenirs include tea and shortbread, Paddington Bear, a red phone box or "
                  "double-decker bus model, Harry Potter gifts, Scottish tartan or cashmere, and Cadbury "
                  "chocolate.",
     "culture": "To experience British culture, spend an evening in a traditional pub, take afternoon tea, see"
                " a West End show or a football match, and stroll a Cotswolds village. Queue politely, say "
                "please and thank you often, and expect plenty of self-deprecating humour.",
     "overview": "The UK is a great choice. Spend a few days in London, then add Edinburgh, the Cotswolds, Bath "
                 "or the Lake District. Trains link the cities (book ahead for cheaper fares), contactless cards "
                 "work everywhere, and pack a rain jacket in any season.",
     "attractions": "Britain's highlights are London (the Tower, Westminster, the British Museum), Edinburgh's "
                    "castle and Royal Mile, Stonehenge and the Roman baths in Bath, Oxford and Cambridge, the "
                    "Cotswolds villages, the Lake District, the Scottish Highlands, and York's medieval walls.",
     "best_time": "May to September is the best time to visit the UK, with long days and the mildest weather; "
                  "June and September are less crowded than the school holidays in July and August. Expect some "
                  "rain whenever you go.",
     "transport": "Trains are the easiest way to travel around Britain: London to Edinburgh takes about 4.5 "
                  "hours, and booking ahead or buying a railcard cuts fares a lot. Rent a car for the Cotswolds, "
                  "the Lake District or the Highlands, and remember they drive on the left."},

    {"id": "scotland", "names": ["scotland", "edinburgh", "scottish highlands", "isle of skye"], "adj": ["scottish"],
     "islands": "Scotland's must-see islands are Skye for the Old Man of Storr, the Fairy Pools and the Quiraing, "
                "Mull and Iona for wildlife and history, Islay for whisky distilleries, and Orkney for Neolithic "
                "sites like Skara Brae.",
     "not": ["scottish fold"],
     "overview": "Scotland is a great choice. Spend a few days in Edinburgh, then head to the Highlands by car"
                 " or tour for Glencoe, Loch Ness and the Isle of Skye. Visit May to September, pack a "
                 "waterproof jacket and midge repellent, and book Skye accommodation early.",
     "food": "In Scotland, try haggis with neeps and tatties, Cullen skink (smoked haddock soup), fresh salmon"
             " and seafood, a full Scottish breakfast, shortbread, cranachan for dessert, and a dram of single"
             " malt whisky.",
     "attractions": "Scotland's highlights are Edinburgh's castle, the Royal Mile and Arthur's Seat, the Highlands "
                    "and Glencoe, Loch Ness, the Isle of Skye, the Glenfinnan Viaduct (the \"Harry Potter\" "
                    "bridge), and whisky distilleries in Speyside or on Islay.",
     "best_time": "May to September is the best time for Scotland, with long days for exploring the Highlands; "
                  "May and June are often drier, while midges bite on the west coast from June to August. "
                  "Edinburgh is busiest in August during the Fringe festival."},

    {"id": "ireland", "names": ["ireland", "dublin"], "adj": ["irish"],
     "not": ["northern ireland assembly", "irish setter", "irish stew recipe", "irish coffee"],
     "overview": "Ireland is a great choice. Spend a couple of days in Dublin, then rent a car (they drive on "
                 "the left) for the west coast: the Cliffs of Moher, Galway, the Ring of Kerry or the Dingle "
                 "Peninsula. Visit May to September for the longest days, and pack a rain jacket whatever the "
                 "forecast.",
     "food": "In Ireland, try a full Irish breakfast, Irish stew, seafood chowder with brown soda bread, "
             "oysters in Galway, boxty (potato pancakes), and a pint of Guinness in a traditional pub. Many "
             "pubs serve hearty food all day.",
     "culture": "To experience Irish culture, find a pub with a traditional music session (Galway, Doolin and "
                "Dublin have plenty), catch a Gaelic football or hurling match, visit the Aran Islands, where "
                "Irish is still spoken, and chat with locals; the Irish love a good conversation.",
     "transport": "Renting a car is the best way to explore Ireland's countryside; they drive on the left and "
                  "rural roads are narrow. Irish Rail and Bus Éireann link Dublin with Galway, Cork and "
                  "Killarney, and day tours from Dublin reach the Cliffs of Moher and the Giant's Causeway.",
     "souvenirs": "Popular Irish souvenirs include an Aran wool sweater, a Claddagh ring, Waterford Crystal, "
                  "Irish whiskey, Belleek pottery, a tin whistle and Irish linen. Avoca shops are great for "
                  "blankets and crafts.",
     "attractions": "Ireland's highlights are Dublin (the Book of Kells at Trinity College, the Guinness "
                    "Storehouse, Temple Bar), the Cliffs of Moher, the Ring of Kerry and the Dingle Peninsula "
                    "drives, Galway's pubs and live music, Killarney National Park, and the Giant's Causeway in "
                    "Northern Ireland.",
     "best_time": "May to September is the best time to visit Ireland, with the longest days and mildest weather; "
                  "May, June and September are less crowded than midsummer. Bring a rain jacket in any month."},

    {"id": "rome", "names": ["rome"], "parent": "italy",
     "not": ["ancient rome", "when in rome", "rome was not built", "fall of rome", "rome total war"],
     "overview": "Rome is wonderful. Book the Colosseum and the Vatican Museums ahead, stay in the historic "
                 "centre so you can walk everywhere, and eat the classic pastas: carbonara, cacio e pepe and "
                 "amatriciana. Spring and autumn are the best seasons, and cover your shoulders for churches.",
     "attractions": "Rome's must-sees are the Colosseum and Roman Forum, the Vatican Museums and Sistine Chapel, "
                    "St. Peter's Basilica, the Pantheon, the Trevi Fountain and the Spanish Steps. Book the "
                    "Colosseum and the Vatican ahead, then spend an evening wandering Trastevere and Piazza "
                    "Navona.",
     "best_time": "April to early June and September to October are the best times to visit Rome: warm, sunny "
                  "days around 20-27°C with fewer crowds than summer. July and August are very hot and busy, and "
                  "winter is mild and quiet, a good time for museums.",
     "transport": "Central Rome is best explored on foot, since most sights are within a few kilometres of each "
                  "other. The metro is handy for the Vatican (Ottaviano stop) and the Colosseum, buses and trams "
                  "fill the gaps, and you can tap a contactless card at the gates. Use only the official white "
                  "taxis.",
     "stay": "In Rome, stay in the historic centre near the Pantheon or Piazza Navona to walk everywhere, in "
             "Trastevere for cobbled lanes and great restaurants, in Monti for a lively area by the Colosseum, or "
             "in Prati near the Vatican for quieter, better-value hotels.",
     "souvenirs": "Good Rome souvenirs include leather goods (gloves, wallets, bags), religious items from shops "
                  "near the Vatican, limoncello, olive oil, dried pasta and spices from the Campo de' Fiori "
                  "market, and handmade paper or stationery. Skip the fake designer stalls.",
     "food": "In Rome, try the four classic pastas: cacio e pepe, carbonara, amatriciana and gricia. Add supplì "
             "(fried rice balls), pizza al taglio by the slice, fried artichokes in the Jewish Ghetto, and gelato "
             "from a shop where the colours look natural, not neon.",
     "culture": "Do as the Romans do: order coffee standing at the bar (cappuccino is a morning drink), eat "
                "dinner late, around 8 or 9 pm, join the evening passeggiata stroll, and fill your bottle at the "
                "free nasoni drinking fountains. Cover your shoulders and knees for churches like St. Peter's.",
     "safety": "Rome is generally safe, but pickpockets work the crowds at the Colosseum, the Trevi Fountain, the "
               "Vatican, on bus 64 and on metro line A. Keep bags zipped in front of you, decline \"free\" "
               "bracelets and roses, and take only official white taxis.",
     "daytrips": "Easy day trips from Rome include Pompeii via Naples by fast train, the ancient port of Ostia "
                 "Antica (about 40 minutes), Tivoli's Villa d'Este gardens and Hadrian's Villa, hilltop Orvieto, "
                 "and Florence, just 1.5 hours away by high-speed train.",
     "duration": "Three or four days is ideal for a first visit to Rome: a day each for the Colosseum and Forum, "
                 "the Vatican, and the historic centre (the Pantheon, Trevi and Piazza Navona), plus a fourth for "
                 "Trastevere, the Borghese Gallery or a day trip."},

    {"id": "italy", "names": ["italy"], "adj": ["italian"],
     "islands": "Italy's best islands are Sicily for history, food and Mount Etna, Sardinia for beaches with "
                "turquoise water, Capri for glamour and the Blue Grotto, and the volcanic Aeolian Islands (Lipari, "
                "Stromboli, Salina) for island hopping. Ischia and Procida, near Naples, are quieter alternatives "
                "to Capri.",
     "not": ["italian dressing", "italian sausage", "italian seasoning", "italian bread", "italian greyhound",
             "italian restaurant"],
     "flight_time": "A nonstop flight from New York to Rome takes about 8.5 to 9 hours, and the return about "
                    "10. From the West Coast, expect 12 hours or more, usually with a connection in Europe.",
     "overview": "Italy is a great choice. For a first trip, combine Rome, Florence and Venice by high-speed "
                 "train, book big sights like the Colosseum, the Vatican and the Uffizi ahead, and go in spring "
                 "or early autumn to avoid the summer heat and crowds.",
     "attractions": "Italy's classic first-trip route is Rome (the Colosseum and the Vatican), Florence (the "
                    "Uffizi, Michelangelo's David and the Duomo) and Venice (St. Mark's Square and the Grand "
                    "Canal), linked by fast trains. Add the Amalfi Coast, the cliffside villages of Cinque Terre, "
                    "or Tuscany's hill towns if you have more time.",
     "best_time": "The best times to visit Italy are April to June and September to October, when it's warm but "
                  "not scorching and the crowds are thinner. July and August are hot and packed, especially on "
                  "the coast, and many Italians take their holidays around Ferragosto (August 15).",
     "transport": "Trains are the best way to travel around Italy: Frecciarossa and Italo high-speed trains link "
                  "Rome, Florence, Venice, Milan and Naples in 1.5 to 3.5 hours, and booking fast trains early "
                  "saves money. Rent a car only for countryside regions like Tuscany or Puglia, and never drive "
                  "into a city's ZTL zone, which brings fines.",
     "stay": "In Italy, mix city hotels with an agriturismo, a working farm stay, in Tuscany or Umbria. In the "
             "cities, stay within walking distance of the centre: the historic centre in Rome, near the Duomo in "
             "Florence, and anywhere on the main islands in Venice.",
     "souvenirs": "Great souvenirs from Italy include leather goods from Florence, Murano glass and carnival "
                  "masks from Venice, limoncello and hand-painted ceramics from the Amalfi Coast, olive oil, "
                  "balsamic vinegar from Modena, and truffle products. Buy glass and leather from reputable "
                  "shops, since fakes are common.",
     "food": "Eat regionally in Italy: carbonara and cacio e pepe in Rome, bistecca alla fiorentina in Florence, "
             "risotto and cicchetti in Venice, pizza in Naples, and pesto in Liguria. Have a gelato every day, an "
             "espresso standing at the bar, and an aperitivo with a spritz before dinner.",
     "culture": "To experience Italian culture, slow down: linger over long lunches, join the evening "
                "passeggiata, have an aperitivo, and drink your coffee at the bar. Stay at an agriturismo, take a "
                "cooking class, learn a few words like buongiorno and grazie, and cover shoulders and knees in "
                "churches.",
     "money": "Italy uses the euro. Tipping isn't expected: there's often a small coperto (cover charge) on the "
              "bill, and rounding up or leaving 5 to 10% is a nice extra for great service. Cards are widely "
              "accepted, but keep some cash for cafés and small shops.",
     "language": "Useful Italian phrases: buongiorno (good morning), grazie (thank you), per favore (please), "
                 "scusi (excuse me), il conto, per favore (the bill, please) and parla inglese? (do you speak "
                 "English?). Italians appreciate any effort.",
     "packing": "For Italy, pack comfortable walking shoes for cobblestones, light breathable clothes for summer, "
                "and a scarf or light layer to cover shoulders and knees in churches like St. Peter's. Italy "
                "uses type F and L plugs, and a crossbody bag helps in crowds."},

    {"id": "venice", "names": ["venice"], "parent": "italy", "not": ["venice beach", "venice california"],
     "best_time": "The best times to visit Venice are April to June and September to October, with mild "
                  "weather and fewer crowds than summer. Carnival in February is magical but busy, and winter "
                  "brings acqua alta (high tides) and the quietest streets.",
     "food": "In Venice, go for cicchetti (small bites) with a spritz at a bacaro wine bar, sarde in saor "
             "(sweet-and-sour sardines), black squid-ink risotto, fegato alla veneziana (liver and onions), "
             "and tiramisù, which comes from the Veneto region.",
     "stay": "In Venice, stay near St. Mark's or the Rialto to be central, in quieter Dorsoduro or Cannaregio "
             "for a local feel, or on the Lido for beaches. Staying in the city itself, not in Mestre, lets "
             "you enjoy the evenings after the day-trippers leave.",
     "overview": "Venice is magical. Stay at least one night so you see it after the day-trippers leave (they pay "
                 "an access fee on peak days), buy a vaporetto pass, and explore beyond St. Mark's: the "
                 "Dorsoduro and Cannaregio neighbourhoods, plus the islands of Murano and Burano.",
     "attractions": "Venice's highlights are St. Mark's Square and Basilica, the Doge's Palace, the Rialto Bridge "
                    "and market, a vaporetto ride down the Grand Canal (line 1 is the scenic one), and the "
                    "islands of Murano for glassmaking and colourful Burano. Getting lost in the back lanes away "
                    "from the crowds is half the fun.",
     "transport": "Venice has no cars: you walk or ride the vaporetto water buses, and a 1- to 7-day pass pays "
                  "off quickly since single tickets are pricey. Gondolas are a splurge for the experience, while "
                  "the traghetto gondola ferries cross the Grand Canal for a couple of euros."},

    {"id": "florence", "names": ["florence", "tuscany"], "parent": "italy", "ambiguous": True,
     "transport": "Florence's historic center is compact and mostly car-free, so walk: the Duomo, the Uffizi and the "
                  "Ponte Vecchio are 10 to 15 minutes apart. A tram links Santa Maria Novella station with the airport, "
                  "trains reach Pisa and Rome easily, and don't drive into the center, where camera-enforced ZTL zones "
                  "fine visitors' cars.",
     "not": ["florence nightingale", "florence and the machine"],
     "overview": "Florence is a gem. Book the Uffizi, the Accademia and the Duomo climb ahead, stay in the "
                 "walkable centre, and save an evening for sunset at Piazzale Michelangelo. It's a great base for "
                 "day trips to Siena, Pisa and the Chianti wine country.",
     "attractions": "Florence's must-sees are Michelangelo's David at the Accademia, the Uffizi Gallery, the Duomo "
                    "(climb Brunelleschi's dome, booked ahead), the Ponte Vecchio, and the sunset view from "
                    "Piazzale Michelangelo. The Pitti Palace and Boboli Gardens are just across the river.",
     "food": "In Florence, try bistecca alla fiorentina (a huge T-bone steak), ribollita bread soup, lampredotto "
             "sandwiches from a street cart, and schiacciata sandwiches. The Mercato Centrale is great for "
             "grazing, and Chianti wine country is right next door."},

    {"id": "spain", "names": ["spain"], "adj": ["spanish"],
     "islands": "Spain's islands come in two groups: the Balearics in the Mediterranean, with Mallorca for beaches "
                "and mountain villages, Ibiza for nightlife and hidden coves, and quieter Menorca; and the Canary "
                "Islands off Africa, like Tenerife and Gran Canaria, which are warm all year.",
     "not": ["spanish class", "spanish homework", "learn spanish", "spanish rice", "spanish omelette recipe",
             "spanish teacher"],
     "stay": "In Madrid, stay around Sol, Huertas or Malasaña to walk to the sights; in Barcelona, the Gothic "
             "Quarter, El Born or Eixample; and in Seville, Santa Cruz near the cathedral. Paradores, historic"
             " castles and monasteries turned into state-run hotels, make a memorable splurge.",
     "overview": "Spain is a great choice. Combine Madrid, Barcelona and Andalusia (Seville and Granada) by "
                 "high-speed train, book the Sagrada Família and the Alhambra well ahead, and embrace late "
                 "dinners and tapas. Spring and autumn beat the summer heat.",
     "attractions": "Spain's highlights are Barcelona (Gaudí's Sagrada Família and Park Güell), Madrid (the Prado "
                    "and the Royal Palace), Seville's Alcázar and cathedral, Granada's Alhambra, and the beaches "
                    "of the Costa del Sol and the Balearic Islands. High-speed AVE trains link the main cities in "
                    "a few hours.",
     "best_time": "The best times to visit Spain are spring (April to June) and autumn (September to October), "
                  "when it's warm and sunny but not scorching. July and August get very hot inland, often "
                  "35-40°C in Seville and Madrid, though they're peak months on the beaches.",
     "transport": "High-speed trains are the best way to cover Spain: Madrid to Barcelona takes about 2.5 hours, "
                  "and Renfe, Iryo and Ouigo compete on the main routes, so book early for low fares. Cities have "
                  "good metros, and a rental car is best for Andalusia's white villages.",
     "food": "In Spain, go for tapas: patatas bravas, jamón ibérico, croquetas, tortilla española and pimientos "
             "de Padrón. Try paella in Valencia, where it was born, pintxos in San Sebastián, and churros with "
             "chocolate. Spaniards eat late: lunch around 2 pm and dinner after 9.",
     "culture": "To live like a local in Spain, shift your clock: a long lunch at 2, a stroll, then tapas and "
                "dinner after 9 pm. Hop between tapas bars, see a flamenco show in Seville or Granada, catch a "
                "local fiesta, and learn a few phrases like hola, gracias and la cuenta, por favor.",
     "souvenirs": "Good souvenirs from Spain include vacuum-packed jamón ibérico, saffron, olive oil, turrón "
                  "(almond nougat), painted ceramics from Seville or Granada, a hand fan, and espadrilles. "
                  "Leather goods are a classic splurge.",
     "money": "Spain uses the euro and cards are accepted almost everywhere. Tipping is modest: locals round up "
              "or leave a few coins at bars and around 5 to 10% at a sit-down restaurant for good service."},

    {"id": "barcelona", "names": ["barcelona"], "parent": "spain", "not": ["fc barcelona", "barcelona fc"],
     "overview": "Barcelona is a fantastic choice. Book the Sagrada Família and Park Güell ahead, stay in the "
                 "Gothic Quarter or Eixample, and eat tapas late like the locals. Watch your belongings on Las "
                 "Ramblas and the metro, and go in spring or early autumn.",
     "attractions": "Barcelona's highlights are Gaudí's Sagrada Família (book ahead), Park Güell, Casa Batlló and "
                    "Casa Milà, the Gothic Quarter, La Boqueria market off Las Ramblas, and Barceloneta beach. "
                    "For views, head up Montjuïc or to the Bunkers del Carmel at sunset.",
     "transport": "Barcelona is easy to get around by metro, which is cheap and reaches all the main sights; a "
                  "T-casual card gives you 10 rides. The Gothic Quarter and El Born are best on foot, and the "
                  "Aerobús links the airport with Plaça de Catalunya.",
     "stay": "In Barcelona, stay in the Gothic Quarter or El Born for atmosphere and walkability, Eixample for "
             "elegant streets near Gaudí's buildings, or Gràcia for a more local, village feel. Barceloneta suits "
             "beach lovers.",
     "food": "In Barcelona, try tapas like patatas bravas and pan con tomate, seafood paella or black rice by the "
             "beach, crema catalana for dessert, and vermouth before a Sunday lunch. La Boqueria is fun, but the "
             "Santa Caterina market is less crowded.",
     "safety": "Barcelona is safe overall but has some of Europe's busiest pickpockets, especially on Las "
               "Ramblas, the metro, at La Boqueria and on the beach. Keep your phone off café tables, wear your "
               "bag in front, and never leave things unattended on the sand."},

    {"id": "madrid", "names": ["madrid"], "parent": "spain", "not": ["real madrid", "atletico madrid"],
     "transport": "Madrid's Metro is fast and cheap, with 12 lines plus a short shuttle, and Line 8 runs to every "
                  "airport terminal; a 10-trip ticket or a tourist pass on a reloadable card saves money. The center, "
                  "from the Puerta del Sol to the Prado and Retiro Park, is very walkable, and taxis are reasonably "
                  "priced.",
     "transit": "Madrid's subway is the Metro de Madrid, opened in 1919: 12 lines plus a short shuttle and about 300 "
                "stations make it one of the largest metro networks in Europe, and Cercanias commuter trains add "
                "another layer.",
     "overview": "Madrid is a great pick: see the Prado and Retiro Park, eat churros at San Ginés and tapas in "
                 "La Latina, and stay near Sol or Huertas to walk everywhere. Toledo and Segovia make excellent "
                 "day trips by train.",
     "attractions": "Madrid's highlights are the Prado Museum (Velázquez and Goya), the Reina Sofía with Picasso's "
                    "Guernica, the Royal Palace, Retiro Park, Plaza Mayor and the Puerta del Sol. The Sunday El "
                    "Rastro flea market and a tapas crawl through La Latina are great local experiences."},

    {"id": "portugal", "names": ["portugal", "lisbon", "porto", "algarve"], "adj": ["portuguese"],
     "islands": "Portugal's islands are the Azores, nine green volcanic islands with crater lakes, hot springs and "
                "whale watching (São Miguel is the easiest start), and Madeira, with dramatic cliffs, levada walks "
                "and mild weather all year.",
     "overview": "Portugal is a great choice. Spend a few days in Lisbon with a day trip to Sintra, take the "
                 "train to Porto for the port cellars and the Douro Valley, and finish on the Algarve's "
                 "beaches. Spring and autumn are ideal, and it's one of Western Europe's best-value countries.",
     "transport": "Trains link Lisbon and Porto in about three hours, and buses reach the Algarve. In Lisbon, "
                  "ride the metro and the historic Tram 28, and expect hills everywhere. Rent a car for the "
                  "Douro Valley or the Algarve coast.",
     "stay": "In Lisbon, stay in Baixa or Chiado to walk everywhere, Alfama for old-town charm and fado, or "
             "Príncipe Real for boutique hotels. In Porto, Ribeira and the area by São Bento station are "
             "convenient, and on the Algarve, Lagos is a lively base.",
     "souvenirs": "Popular Portuguese souvenirs include hand-painted azulejo tiles, cork goods, tinned "
                  "sardines in colourful packaging, port wine, Barcelos rooster figures and ceramics. Lisbon's"
                  " Feira da Ladra flea market is fun to browse.",
     "attractions": "Portugal's highlights are Lisbon's Alfama district and Belém (have a custard tart at "
                    "Pastéis de Belém), the fairytale palaces of Sintra, Porto's riverside and port-wine cellars, "
                    "the Douro Valley vineyards, and the golden cliffs and beaches of the Algarve.",
     "best_time": "The best times to visit Portugal are spring (March to May) and autumn (September to October), "
                  "with warm, sunny days and fewer crowds. Summer is hot and busy on the Algarve beaches, and "
                  "winter is mild but rainier in Lisbon and Porto.",
     "food": "In Portugal, try pastéis de nata (custard tarts), bacalhau (salt cod), grilled sardines, the "
             "francesinha sandwich in Porto, bifanas (pork sandwiches) and fresh seafood. Pair it with vinho "
             "verde or a glass of port."},

    {"id": "amsterdam", "names": ["amsterdam", "netherlands", "holland"], "adj": ["dutch"],
     "not": ["dutch oven", "go dutch", "dutch braid"],
     "overview": "Amsterdam is a great choice. Book the Anne Frank House and the Van Gogh Museum ahead, take a"
                 " canal cruise, rent a bike, and explore the Jordaan. Visit in April or May for the tulips at"
                 " Keukenhof, and watch the bike lanes when you walk.",
     "food": "In Amsterdam, try a fresh stroopwafel at the Albert Cuyp market, raw herring with onions, "
             "bitterballen with a beer, Dutch apple pie, poffertjes (mini pancakes), and an Indonesian "
             "rijsttafel, a Dutch colonial-era feast of many small dishes.",
     "stay": "In Amsterdam, stay in the canal ring or the Jordaan for charm and walkability, De Pijp for a "
             "lively, local feel near the Albert Cuyp market, or the Museum Quarter by the Rijksmuseum and "
             "Vondelpark. Hotels are pricey and fill up, so book early.",
     "souvenirs": "Popular Dutch souvenirs include Delft Blue pottery, stroopwafels, Gouda or Edam cheese, "
                  "certified tulip bulbs, wooden clogs and Miffy goods. The cheese shops of the Nine Streets "
                  "and the Albert Cuyp market are good places to shop.",
     "attractions": "Amsterdam's highlights are the canal ring (take a canal cruise), the Rijksmuseum, the Van "
                    "Gogh Museum, the Anne Frank House (tickets are released online and sell out fast), the "
                    "Jordaan neighbourhood, Vondelpark and the A'DAM Lookout. In spring, the Keukenhof tulip "
                    "gardens are a short trip away.",
     "best_time": "April to May is the classic time for Amsterdam, with tulips at Keukenhof (mid-March to mid-May) "
                  "and King's Day on April 27, though it's busy. June to September brings the warmest weather, and "
                  "the winter Light Festival makes December special.",
     "transport": "Amsterdam is best by bike or on foot: the centre is compact and flat, and rentals are "
                  "everywhere. Trams cover the rest, and you just tap a contactless card in and out. When walking, "
                  "watch the bike lanes, since cyclists don't slow down."},

    {"id": "germany", "names": ["germany", "berlin", "munich"], "adj": ["german"],
     "not": ["german shepherd", "german chocolate", "learn german", "german class"],
     "overview": "Germany is a great pick. Combine Berlin for history and nightlife, Munich for beer gardens "
                 "and Neuschwanstein Castle, and the Rhine Valley or the Black Forest, linked by fast ICE "
                 "trains. Summer is best for beer gardens, and December for the Christmas markets.",
     "food": "In Germany, try bratwurst and currywurst, schnitzel, pretzels, sauerbraten, spätzle and Black "
             "Forest cake, with a beer in a Munich beer garden. Berlin is also famous for its döner kebabs.",
     "attractions": "Germany's highlights are Berlin (the Brandenburg Gate, the Reichstag dome, the East Side "
                    "Gallery and Museum Island), Munich and its beer gardens, fairy-tale Neuschwanstein Castle, "
                    "the castles and vineyards of the Rhine Valley, the Black Forest, and the Christmas markets "
                    "of Nuremberg and Cologne.",
     "best_time": "May to September is the best time to visit Germany for warm weather and beer gardens; "
                  "Oktoberfest runs from late September in Munich. Late November and December bring the famous "
                  "Christmas markets.",
     "transport": "Germany's Deutsche Bahn ICE trains link the big cities quickly, and the Deutschlandticket "
                  "monthly pass covers all local and regional trains, buses and trams nationwide. City transit is "
                  "excellent, so you rarely need a car outside the countryside."},

    {"id": "switzerland", "names": ["switzerland", "zurich", "geneva", "interlaken", "zermatt", "lucerne"],
     "adj": ["swiss"], "not": ["swiss cheese", "swiss army", "swiss roll", "swiss chard"],
     "overview": "Switzerland is stunning. Base yourself in Lucerne and Interlaken or Zermatt, ride a scenic "
                 "train like the Glacier Express, and price a Swiss Travel Pass. It's expensive, so picnic "
                 "from Migros or Coop supermarkets. June to September is best for hiking.",
     "food": "In Switzerland, try cheese fondue and raclette, rösti (crispy potato cakes), Zürcher "
             "Geschnetzeltes (veal in cream sauce), and Swiss chocolate from makers like Lindt, Sprüngli or "
             "Läderach. Mountain huts serve hearty meals with Alpine views.",
     "attractions": "Switzerland's highlights are the Matterhorn from Zermatt, the Jungfrau region (Interlaken, "
                    "Grindelwald and Lauterbrunnen), Lucerne with Mount Pilatus and Rigi, the Glacier Express "
                    "and Bernina Express scenic trains, Chillon Castle on Lake Geneva, and Zurich's old town.",
     "best_time": "June to September is best for hiking and mountain views in Switzerland, with all the high "
                  "passes open; December to March is ski season. Spring and autumn are quieter but some "
                  "mountain lifts close for maintenance.",
     "transport": "Switzerland's trains, buses and boats are superb and run like clockwork. If you'll move "
                  "around a lot, a Swiss Travel Pass covers most transport and many museums and discounts "
                  "mountain railways; for fewer trips, a Half Fare Card often saves more."},

    {"id": "prague", "names": ["prague", "czech republic", "czechia"],
     "transport": "Prague's metro, trams and buses share one ticket system, and a 24- or 72-hour pass is cheap; buy it "
                  "in the PID Litacka app or at machines, and validate paper tickets before boarding. The old town is "
                  "best on foot, tram 22 is a scenic ride up to the castle, and buses link the airport to the metro.",
     "transit": "Prague's subway is the Prague Metro, opened in 1974, with three lines, A (green), B (yellow) and C "
                "(red), and 61 stations. It shares tickets with the city's tram network, one of the largest in the "
                "world.",
     "attractions": "Prague's highlights are the Charles Bridge (go early to beat the crowds), Prague Castle and "
                    "St. Vitus Cathedral, Old Town Square and its astronomical clock, the Jewish Quarter, and the "
                    "view from Petřín Hill. It's compact, walkable and good value.",
     "best_time": "The best times to visit Prague are April to June and September to October, with mild weather "
                  "and fewer crowds. December is magical for the Christmas markets, but cold."},

    {"id": "croatia", "names": ["croatia", "dubrovnik", "split croatia"], "adj": ["croatian"],
     "islands": "Croatia's favourite islands are Hvar for its lively harbour town and lavender fields, Korčula for "
                "its walled old town and wine, Brač for Zlatni Rat beach, Vis for unspoiled quiet, and Mljet for "
                "its national park. Ferries and catamarans from Split and Dubrovnik link them.",
     "attractions": "Croatia's highlights are Dubrovnik's old town and city walls, Diocletian's Palace in Split, "
                    "the waterfalls of Plitvice Lakes National Park, the islands of Hvar and Korčula, and Krka "
                    "National Park. Ferries link the coast and islands in summer.",
     "best_time": "The best times to visit Croatia are May to June and September, when the sea is warm, the "
                  "weather sunny, and Dubrovnik and Split less crowded than in July and August."},

    {"id": "greece", "names": ["greece", "santorini", "mykonos", "athens", "crete", "greek islands"],
     "adj": ["greek"], "not": ["greek yogurt", "greek salad recipe", "greek mythology", "greek god", "greek gods"],
     "flight_time": "From the US East Coast, nonstop flights to Athens take about 9.5 to 10.5 hours (many are "
                    "seasonal); otherwise connect in Europe for 12 to 15 hours in total. Flights from Athens "
                    "to the islands then take under an hour.",
     "stay": "On Santorini, stay in Oia or Imerovigli for caldera views and sunsets, Fira for nightlife and "
             "buses, or Kamari and Perissa for beaches and lower prices. In Athens, Plaka and Koukaki are "
             "walkable and close to the Acropolis, and on other islands a room near the main port town makes "
             "ferries easy.",
     "souvenirs": "Good souvenirs from Greece include olive oil and olive-oil soap, Greek honey, ouzo, mastiha"
                  " from Chios, handmade leather sandals, evil-eye (mati) charms, worry beads (komboloi) and "
                  "ceramics. Small family shops in Plaka and on the islands are the best places to buy.",
     "culture": "To experience Greek culture, linger over long, late dinners at a taverna, share meze, join a "
                "village festival (panigyri) if one is on, and visit the ancient sites early in the day. "
                "Greeks are warm and hospitable, and a few words like kalimera (good morning) and efcharistó "
                "(thank you) go a long way.",
     "packing": "For Greece in summer, pack light, breathable clothes, swimwear, a sun hat, sunglasses and "
                "strong sunscreen, sandals plus sturdy shoes for ancient sites and island paths, and a light "
                "layer for windy ferry decks. Bring something that covers shoulders and knees for monasteries.",
     "overview": "Greece is a great choice. Spend a day or two in Athens for the Acropolis, then hop to two or "
                 "three islands by ferry, for example Santorini, Naxos and Crete. Go in June or September for warm "
                 "seas without the peak crowds, and book Santorini stays early.",
     "attractions": "Greece's highlights are the Acropolis and Parthenon in Athens, Santorini's whitewashed "
                    "villages and caldera sunsets in Oia, Mykonos's beaches and windmills, the ancient sites of "
                    "Delphi and Olympia, the cliff-top monasteries of Meteora, and Crete's beaches and the palace "
                    "of Knossos.",
     "best_time": "The best times to visit Greece are late May to June and September to early October: warm "
                  "seas, sunny days and fewer crowds than July and August, which are hot and packed on Santorini "
                  "and Mykonos. Many island hotels and ferries scale back from November to April.",
     "transport": "Ferries are the way to hop between the Greek islands: fast catamarans are quicker but pricier, "
                  "slow ferries cheaper and steadier, and in summer it's worth booking ahead. Short flights from "
                  "Athens save time for far islands like Crete or Rhodes, and renting a car or ATV is the easiest "
                  "way around an island.",
     "food": "In Greece, eat souvlaki and gyros, a Greek salad with a slab of feta, moussaka, grilled fish by the "
             "water, spanakopita and plenty of tzatziki. Finish with baklava or loukoumades (honey doughnuts) and "
             "a frappé or Greek coffee.",
     "islands": "For a first trip to the Greek islands, Santorini is the one for caldera views and sunsets, "
                "Mykonos for beaches and nightlife, Naxos and Paros for relaxed villages and great beaches, and "
                "Crete for a bit of everything, from gorges to the palace of Knossos. Santorini, Naxos and Paros "
                "are linked by short ferries.",
     "beaches": "Some of Greece's best beaches are Elafonissi and Balos on Crete, Navagio (Shipwreck) Beach on "
                "Zakynthos, Myrtos on Kefalonia, Red Beach and Perissa on Santorini, and Paradise Beach on "
                "Mykonos. Naxos and Milos are great for quieter coves."},

    {"id": "iceland", "names": ["iceland", "reykjavik", "reykjavík"], "adj": ["icelandic"],
     "flight_time": "Nonstop flights from the US East Coast to Reykjavík (Keflavík) take about 5.5 to 6 hours,"
                    " from the Midwest about 6 to 7 and from Seattle or Denver about 7.5. Icelandair lets you "
                    "add a stopover in Iceland on the way to Europe at no extra airfare.",
     "stay": "In Iceland, central Reykjavík is the best base for the Golden Circle and day tours, with hotels "
             "and guesthouses near the restaurants. On the Ring Road, stay in towns like Vík, Höfn and "
             "Akureyri, book farm stays and guesthouses early for summer, or rent a campervan for flexibility.",
     "souvenirs": "Popular Icelandic souvenirs include a lopapeysa (hand-knitted wool sweater), wool blankets "
                  "and mittens, Blue Lagoon skincare, lava-stone jewellery, flaky sea salt, Icelandic "
                  "chocolate and a bottle of Brennivín. Look for \"handknitted in Iceland\" labels, since many "
                  "cheaper sweaters are imported.",
     "culture": "To experience Icelandic culture, soak in a neighbourhood geothermal pool like the locals "
                "(shower without a swimsuit first, as the rules require), browse the Kolaportið flea market, "
                "catch live music in Reykjavík, and try lamb soup and skyr. Icelanders are informal and go by "
                "first names.",
     "overview": "Iceland is incredible. Rent a car to drive the Golden Circle and the south coast, soak in a hot "
                 "spring, and pack waterproof layers whatever the season. Summer brings the midnight sun and open "
                 "roads; September to March is your chance for the Northern Lights.",
     "attractions": "Iceland's highlights are the Golden Circle (Thingvellir, the Geysir area and Gullfoss "
                    "waterfall), the Blue Lagoon, the south coast's Seljalandsfoss and Skógafoss waterfalls and "
                    "the black-sand beach at Reynisfjara, the Jökulsárlón glacier lagoon, and the Snæfellsnes "
                    "peninsula. Whale watching and the Northern Lights are bucket-list extras.",
     "best_time": "June to August is the best time to visit Iceland for road trips, hiking and the midnight sun, "
                  "with all roads open and temperatures around 10-15°C. For the Northern Lights, go between late "
                  "September and March, when the nights are long and dark. May and September balance both.",
     "transport": "Renting a car is the best way to see Iceland: the Ring Road (Route 1) loops the whole country, "
                  "and the Golden Circle and south coast are easy drives from Reykjavík. In winter, choose a 4x4 "
                  "and check road.is and the weather every day. Without a car, guided bus tours cover the main "
                  "sights.",
     "packing": "For Iceland, pack layers in every season: a waterproof, windproof jacket and trousers, a warm "
                "wool or fleece layer, a hat and gloves, sturdy waterproof boots, and a swimsuit for the hot "
                "springs. Summer nights are bright, so bring an eye mask.",
     "food": "In Iceland, try lamb soup (kjötsúpa), Arctic char and langoustine, skyr (thick yogurt), the famous "
             "hot dogs from Bæjarins Beztu in Reykjavík, and rye bread baked in the hot ground. The adventurous "
             "can taste fermented shark with a shot of Brennivín.",
     "budget": "Iceland is expensive, so save by sharing a rental car, buying groceries at Bónus or Krónan "
               "instead of eating out, drinking the excellent tap water, and choosing guesthouses or a campervan "
               "over hotels. Buy any alcohol at the airport duty-free on arrival.",
     "photo": "Iceland is a photographer's dream: shoot Skógafoss and Seljalandsfoss (you can walk behind it) in "
              "soft morning light, the icebergs at Jökulsárlón and Diamond Beach at sunrise, and the Northern "
              "Lights with a tripod, a wide lens and exposures of 5 to 15 seconds. Bring lens cloths for the "
              "spray.",
     "safety": "Iceland is very safe from crime; the real dangers are nature. Stay well back from the waves at "
               "Reynisfjara (sneaker waves are deadly), keep to marked paths at geothermal areas, never walk on a "
               "glacier without a guide, and check road.is and vedur.is before driving.",
     "duration": "A week is a good first trip to Iceland: Reykjavík, the Golden Circle, the south coast to "
                 "Jökulsárlón and the Snæfellsnes peninsula. To drive the whole Ring Road without rushing, allow "
                 "10 to 14 days."},

    {"id": "istanbul", "names": ["istanbul", "cappadocia"],
     "transport": "Get an Istanbulkart, a refillable card for the metro, trams, buses, the Marmaray trains under the "
                  "Bosphorus and the ferries between the European and Asian sides, which double as a cheap scenic "
                  "cruise. The T1 tram links Sultanahmet with the Grand Bazaar and Kabatas, and traffic is heavy, so "
                  "rail beats taxis at rush hour.",
     "transit": "Istanbul's rail system combines the Istanbul Metro, about a dozen lines on both sides of the city, "
                "with the Marmaray line, which crosses under the Bosphorus in an undersea tunnel, plus trams, "
                "funiculars and ferries. Its Tunel, opened in 1875, is the world's second-oldest underground railway "
                "after London's.",
     "attractions": "Istanbul's highlights are the Hagia Sophia, the Blue Mosque, Topkapı Palace, the Basilica "
                    "Cistern, the Grand Bazaar and the Spice Bazaar, and a ferry ride on the Bosphorus between "
                    "Europe and Asia. Elsewhere in Turkey, Cappadocia's hot-air balloons and the ruins of Ephesus "
                    "are must-sees.",
     "best_time": "The best times to visit Istanbul are April to May and September to November, with mild "
                  "weather and fewer crowds; tulips fill the parks in April. Summers are hot and busy, and "
                  "winters cool and rainy."},

    {"id": "europe", "names": ["europe"], "adj": ["european"],
     "flight_time": "From the US East Coast, nonstop flights to Western Europe take about 6.5 to 9 hours (New "
                    "York to London or Paris is about 7), and from the West Coast about 10 to 12. Flights home"
                    " take an hour or so longer because of headwinds.",
     "overview": "Europe is a great choice. Pick a region rather than trying to see everything: three or four "
                 "cities in two weeks, linked by train, like Paris, Amsterdam and Berlin or Rome, Florence and "
                 "Venice. Travel in May, June or September for good weather without the summer crowds.",
     "attractions": "For a first trip to Europe, the classic picks are Paris, Rome, Barcelona, Amsterdam and "
                    "London, with Prague, Vienna and Florence close behind. In two weeks, choose three or four "
                    "cities close together, like Paris, Amsterdam and Berlin or Rome, Florence and Venice, and "
                    "link them by train. Are you after history, food, beaches or nightlife?",
     "best_time": "May, June and September are the best months for Europe: long, warm days and everything open, "
                  "without the peak crowds, heat and prices of July and August. December is lovely for "
                  "Christmas markets in Germany, Austria and Prague, and southern Europe stays mild into October.",
     "transport": "Trains are the best way to get around Europe: high-speed lines link Paris, London, Brussels, "
                  "Amsterdam, Germany, Spain and Italy, centre to centre. Compare point-to-point tickets booked "
                  "early with a Eurail pass, which pays off if you take lots of long trips. Budget airlines like "
                  "Ryanair and easyJet cover longer hops cheaply.",
     "budget": "For Europe on a budget, favour Portugal, Spain, Greece, Poland, Hungary and the Czech Republic "
               "over Switzerland, London and Scandinavia, travel in spring or autumn, book trains early or fly "
               "budget airlines, stay in hostels or apartments, and make lunch your big meal, since set lunch "
               "menus are much cheaper than dinner.",
     "packing": "For Europe, pack light enough to carry your bag up stairs and onto trains: a carry-on suitcase "
                "or 40-litre backpack, comfortable shoes for cobblestones, layers, a light rain jacket, a plug "
                "adapter (type C/F, plus type G for the UK and Ireland), and one smarter outfit for nice "
                "restaurants and churches.",
     "duration": "For two weeks in Europe, three or four bases is the sweet spot, for example London, Paris and "
                 "Amsterdam, or Rome, Florence, Venice and the Amalfi Coast. Allow at least three nights per city "
                 "and link them by train.",
     "money": "Most of Europe uses the euro, but the UK (pounds), Switzerland (francs), the Czech Republic, "
              "Hungary, Poland, Denmark, Sweden and Norway have their own currencies. Cards and phones work "
              "almost everywhere; carry a little cash for markets, and always choose to pay in the local "
              "currency when a card machine asks.",
     "safety": "Europe is generally very safe for travellers; the main problem is pickpocketing in crowded "
               "tourist spots and on public transport in cities like Barcelona, Rome, Paris and Prague. Use a "
               "zipped crossbody bag, keep your phone off café tables, and ignore petition and \"found ring\" "
               "scams."},
]
