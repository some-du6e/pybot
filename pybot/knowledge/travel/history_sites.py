"""History cells: {place id: {"history": text}}, merged into the places tables by
modules/travel_destinations.py. They answer "What historical sites should I visit in Rome?",
"What castles should I see in Scotland?", "I love history, what should I see in Kyoto?" and
"educational travel" asks with the place's named historic sights and museums, plus one practical
tip. A place without a cell falls back to its attractions cell."""

CELLS = {
    "europe": {
        "history": "For history, Europe's headliners are Rome's Colosseum and Forum, the Acropolis in Athens, "
                   "Versailles outside Paris, the Tower of London, Berlin's Wall and Brandenburg Gate, medieval "
                   "Prague, Istanbul's Hagia Sophia and the D-Day beaches in Normandy. Pick a few close together, "
                   "like Rome, Florence and Venice, and link them by train.",
    },
    "france": {
        "history": "France's history highlights are the Palace of Versailles, the Loire Valley châteaux such as "
                   "Chambord and Chenonceau, Mont-Saint-Michel, the D-Day beaches and American Cemetery in "
                   "Normandy, walled Carcassonne, and Roman Provence, with the Pont du Gard and the arenas of Nîmes "
                   "and Arles.",
    },
    "paris": {
        "history": "Paris is full of history: Notre-Dame and the stained glass of Sainte-Chapelle on the Île de "
                   "la Cité, the Louvre, once a royal palace, the Conciergerie where Marie Antoinette was held, "
                   "Napoleon's tomb at Les Invalides, the Catacombs, and the Palace of Versailles, about 40 minutes "
                   "away by RER train.",
    },
    "uk": {
        "history": "England's history musts are the Tower of London and Westminster Abbey, Stonehenge, the Roman "
                   "Baths in Bath, Hadrian's Wall, Windsor and Warwick castles, Canterbury Cathedral, the colleges "
                   "of Oxford and Cambridge, and York's medieval walls and Minster.",
    },
    "london": {
        "history": "London's best history stops are the Tower of London and the Crown Jewels, Westminster Abbey, "
                   "the Houses of Parliament, the free British Museum, St Paul's Cathedral, the Churchill War "
                   "Rooms, and Hampton Court Palace, Henry VIII's home on the Thames. Buckingham Palace's State "
                   "Rooms open to visitors in summer.",
    },
    "scotland": {
        "history": "Scotland's must-see castles are Edinburgh Castle at the top of the Royal Mile, Stirling "
                   "Castle, Urquhart Castle on Loch Ness, Eilean Donan near Skye and cliff-top Dunnottar. For more "
                   "history, walk the Culloden battlefield near Inverness, tour Holyrood Palace, and see Skara Brae "
                   "on Orkney, a Stone Age village older than the pyramids.",
    },
    "ireland": {
        "history": "Ireland's history highlights are Newgrange, a passage tomb older than the pyramids, the Rock "
                   "of Cashel, Kilkenny and Blarney castles, the Book of Kells at Trinity College and Kilmainham "
                   "Gaol in Dublin, and the monastic ruins of Glendalough. If you're tracing family roots, EPIC, "
                   "Dublin's emigration museum, is a good start.",
    },
    "italy": {
        "history": "Italy is one big history museum: the Colosseum, Roman Forum and Vatican in Rome, Pompeii and "
                   "Herculaneum near Naples, Renaissance Florence, the Doge's Palace in Venice, Ravenna's "
                   "Byzantine mosaics, and the Greek temples of Paestum and Sicily's Valley of the Temples. Book "
                   "the Colosseum and the Vatican Museums ahead.",
    },
    "rome": {
        "history": "In Rome, start with the Colosseum, Roman Forum and Palatine Hill on one ticket, then the "
                   "Pantheon, the Vatican Museums and St Peter's Basilica, Castel Sant'Angelo, the Baths of "
                   "Caracalla, and the Appian Way with its catacombs. Book the Colosseum and Vatican ahead, and a "
                   "guided tour brings the ruins to life.",
    },
    "venice": {
        "history": "Venice's history centers on St Mark's Basilica and the Doge's Palace, where the Bridge of "
                   "Sighs leads to the old prisons. Add the Rialto Bridge, the Jewish Ghetto (the world's first, "
                   "from 1516), the Gallerie dell'Accademia, and a boat out to Torcello, the lagoon's oldest "
                   "settlement.",
    },
    "florence": {
        "history": "Florence is the cradle of the Renaissance: see the Duomo and climb Brunelleschi's dome, the "
                   "Uffizi Gallery, Michelangelo's David at the Accademia, the Palazzo Vecchio, the Medici Chapels "
                   "and the Ponte Vecchio. Around Tuscany, medieval Siena, the towers of San Gimignano and the "
                   "Leaning Tower of Pisa are easy day trips.",
    },
    "spain": {
        "history": "Spain's history highlights are the Alhambra in Granada, Córdoba's Mezquita, Seville's Alcázar "
                   "and cathedral, medieval Toledo, the Roman aqueduct in Segovia, and Madrid's Royal Palace and "
                   "Prado Museum. Book the Alhambra weeks ahead, as tickets sell out.",
    },
    "barcelona": {
        "history": "Barcelona's history is in the Gothic Quarter, with its cathedral and the Roman ruins under the "
                   "City History Museum (MUHBA), the church of Santa Maria del Mar, Montjuïc Castle, and Gaudí's "
                   "Sagrada Família and Casa Batlló from the city's modernista heyday. A walking tour of the old "
                   "town ties it together.",
    },
    "madrid": {
        "history": "Madrid's history stops are the Royal Palace, the Prado's royal art collection, Plaza Mayor and "
                   "the old Habsburg quarter, the Reina Sofía with Picasso's Guernica, and the Temple of Debod, a "
                   "real Egyptian temple. Toledo, Segovia and the El Escorial monastery are easy day trips by "
                   "train.",
    },
    "portugal": {
        "history": "Portugal's history shines in Lisbon's Belém Tower and Jerónimos Monastery from the Age of "
                   "Discovery, São Jorge Castle, Sintra's Pena Palace and Moorish Castle, Porto's old Ribeira "
                   "quarter, the university city of Coimbra, the Roman temple in Évora, and the walled village of "
                   "Óbidos.",
    },
    "amsterdam": {
        "history": "Amsterdam's must-see history is the Anne Frank House (book weeks ahead), the Rijksmuseum's "
                   "Golden Age art by Rembrandt and Vermeer, the 17th-century canal ring, the Royal Palace on Dam "
                   "Square, the Jewish Cultural Quarter and the National Maritime Museum. Haarlem, Delft and the "
                   "Kinderdijk windmills make easy day trips.",
    },
    "germany": {
        "history": "Germany's history highlights are Berlin's Brandenburg Gate, Reichstag, Museum Island and the "
                   "Berlin Wall at Bernauer Strasse and the East Side Gallery; Neuschwanstein Castle and the Dachau "
                   "memorial in Bavaria; Cologne Cathedral; and the medieval walled town of Rothenburg ob der "
                   "Tauber. Nuremberg's Courtroom 600 tells the story of the war-crimes trials.",
    },
    "switzerland": {
        "history": "Switzerland's history is in Bern's medieval old town and arcades, Château de Chillon on Lake "
                   "Geneva, Lucerne's wooden Chapel Bridge, the three castles of Bellinzona, the abbey library of "
                   "St. Gallen, and in Geneva, the Palais des Nations and the Red Cross Museum.",
    },
    "prague": {
        "history": "Prague is a history lover's dream: Prague Castle and St Vitus Cathedral, the Charles Bridge, "
                   "the Old Town Square with its Astronomical Clock from 1410, the synagogues and old cemetery of "
                   "the Jewish Quarter, and Vyšehrad fortress. Kutná Hora's bone chapel and the castle town of "
                   "Český Krumlov make great day trips.",
    },
    "croatia": {
        "history": "Croatia's history highlights are Dubrovnik's city walls and marble old town, Diocletian's "
                   "Palace in Split, built for a Roman emperor around 300 AD, the Roman amphitheatre in Pula, the "
                   "Euphrasian Basilica's mosaics in Poreč, and medieval Trogir. Walk Dubrovnik's walls early, "
                   "before the heat and the cruise crowds.",
    },
    "greece": {
        "history": "Greece's history musts are the Acropolis, the Parthenon and the Acropolis Museum in Athens, "
                   "the oracle at Delphi, ancient Olympia, Mycenae and the theatre of Epidaurus in the "
                   "Peloponnese, the monasteries of Meteora on their rock pillars, and the Minoan palace of Knossos "
                   "on Crete. Visit the big sites at opening time to beat the heat.",
    },
    "iceland": {
        "history": "Iceland's history centers on Þingvellir, where one of the world's oldest parliaments first met "
                   "in 930, the National Museum and the Settlement Exhibition in Reykjavík, built around a "
                   "Viking-age longhouse, and turf-roofed farms like Glaumbær in the north. Þingvellir is on the "
                   "Golden Circle drive, an easy day from Reykjavík.",
    },
    "istanbul": {
        "history": "Istanbul spans the Roman, Byzantine and Ottoman empires: see Hagia Sophia, the Blue Mosque, "
                   "Topkapı Palace of the sultans, the Basilica Cistern, the Grand Bazaar and the old Theodosian "
                   "walls. In Cappadocia, the rock-cut churches of the Göreme Open-Air Museum and the underground "
                   "city of Derinkuyu are the highlights.",
    },
    "japan": {
        "history": "For history and learning in Japan, see the Tokyo National Museum in Ueno, Kyoto's Imperial "
                   "Palace, Nijo Castle and temples, Nara's Todai-ji with its giant bronze Buddha, the white Himeji "
                   "Castle, and Hiroshima's Peace Memorial Park and Museum, which tell the story of the 1945 atomic "
                   "bombing.",
    },
    "tokyo": {
        "history": "Tokyo's history stops are Senso-ji in Asakusa, the city's oldest temple, the Imperial Palace "
                   "East Gardens on the grounds of old Edo Castle, Meiji Jingu shrine, and the Tokyo National "
                   "Museum in Ueno Park, Japan's oldest and largest. Day trips to Kamakura's Great Buddha and the "
                   "ornate shrines of Nikko add samurai-era history.",
    },
    "kyoto": {
        "history": "Kyoto was Japan's capital for over 1,000 years: see Nijo Castle with its squeaky nightingale "
                   "floors, the Kyoto Imperial Palace, Kinkaku-ji, Kiyomizu-dera and Fushimi Inari, and the old "
                   "geisha district of Gion. Nara's Todai-ji temple, home to a giant bronze Buddha, is under an "
                   "hour away by train.",
    },
    "osaka": {
        "history": "Osaka's history centers on Osaka Castle and its museum, with the Osaka Museum of History next "
                   "door, plus Shitenno-ji, founded in 593 and one of Japan's oldest temples, and the Sumiyoshi "
                   "Taisha shrine. Himeji Castle and Nara's temples are easy day trips.",
    },
    "hiroshima": {
        "history": "In Hiroshima, the Peace Memorial Park and Museum tell the story of the 1945 atomic bombing, "
                   "with the ruined A-Bomb Dome left as it stood. Rebuilt Hiroshima Castle is nearby, and a ferry "
                   "takes you to Miyajima's Itsukushima Shrine and its floating torii gate.",
    },
    "thailand": {
        "history": "Thailand's history highlights are the temple ruins of the old capitals Ayutthaya and "
                   "Sukhothai, Bangkok's Grand Palace with the Emerald Buddha, Wat Pho and Wat Arun, the old walled "
                   "city of Chiang Mai, and the Death Railway and Bridge on the River Kwai in Kanchanaburi. "
                   "Ayutthaya is an easy day trip from Bangkok.",
    },
    "bali": {
        "history": "Bali's heritage lives in its Hindu temples: sea-cliff Tanah Lot and Uluwatu, Besakih, the "
                   "'mother temple' on Mount Agung, the holy springs of Tirta Empul, and the 11th-century Goa Gajah "
                   "elephant cave. Add Ubud's royal palace and the UNESCO-listed Jatiluwih rice terraces, still "
                   "watered by the centuries-old subak system.",
    },
    "china": {
        "history": "China's history highlights are the Great Wall (Mutianyu is less crowded than Badaling), "
                   "Beijing's Forbidden City, Temple of Heaven and Summer Palace, the Terracotta Warriors in Xi'an, "
                   "and Shanghai's Bund. For the Silk Road, add the Mogao Caves at Dunhuang; book the Forbidden "
                   "City online ahead, as tickets sell out.",
    },
    "india": {
        "history": "India's history musts are the Taj Mahal and Agra Fort, Delhi's Red Fort, Qutub Minar and "
                   "Humayun's Tomb, Jaipur's Amber Fort and Hawa Mahal, the ruins of Hampi, the cave temples of "
                   "Ellora and Ajanta, and Varanasi's ghats on the Ganges. The Delhi, Agra and Jaipur Golden "
                   "Triangle covers the classics in a week.",
    },
    "vietnam": {
        "history": "Vietnam's history stops are Hanoi's Temple of Literature, Hoa Lo Prison and the Ho Chi Minh "
                   "Mausoleum, the Imperial City in Hue, Hoi An's old trading port, the DMZ, and in Ho Chi Minh "
                   "City, the War Remnants Museum, the Reunification Palace and the Cu Chi Tunnels.",
    },
    "korea": {
        "history": "Korea's history highlights are Seoul's Gyeongbokgung and Changdeokgung palaces (free if you "
                   "wear a hanbok), Bukchon Hanok Village, the War Memorial of Korea, a guided DMZ tour, and "
                   "Gyeongju, the ancient Silla capital with Bulguksa Temple and its royal burial mounds.",
    },
    "singapore": {
        "history": "Singapore's history is told at the National Museum of Singapore, the Asian Civilisations "
                   "Museum, Fort Canning Park, the Buddha Tooth Relic Temple in Chinatown, the Sultan Mosque in "
                   "Kampong Glam, and the Changi Chapel and Museum on World War II.",
    },
    "dubai": {
        "history": "For Dubai's history, wander the Al Fahidi Historical Neighbourhood with its wind-tower houses, "
                   "cross Dubai Creek by abra to the gold and spice souks, and visit the Etihad Museum on the 1971 "
                   "founding of the UAE. In Abu Dhabi, Qasr Al Hosn fort, the Sheikh Zayed Grand Mosque and the "
                   "Louvre Abu Dhabi are worth the trip.",
    },
    "nyc": {
        "history": "New York's history stops are the Statue of Liberty and Ellis Island (book the ferry ahead), "
                   "the 9/11 Memorial & Museum, the Tenement Museum on the Lower East Side, Federal Hall, on the "
                   "spot where George Washington was sworn in, and the Metropolitan Museum of Art. End with a walk "
                   "across the 1883 Brooklyn Bridge.",
    },
    "hawaii": {
        "history": "Hawaii's history is best seen at Pearl Harbor on Oahu, with the USS Arizona Memorial and the "
                   "Battleship Missouri, Honolulu's Iolani Palace, the only royal palace in the US, the Bishop "
                   "Museum, and Pu'uhonua o Honaunau, an ancient place of refuge on the Big Island. Reserve the "
                   "free USS Arizona Memorial tickets online ahead.",
    },
    "las_vegas": {
        "history": "Las Vegas history is best at the Neon Museum's boneyard of old casino signs, the Mob Museum "
                   "downtown, and Fremont Street, the city's original casino strip. Hoover Dam, built in the "
                   "1930s, is about 45 minutes away and runs tours inside.",
    },
    "san_francisco": {
        "history": "San Francisco's history stops are Alcatraz (book the ferry weeks ahead), the cable cars and "
                   "the free Cable Car Museum, Mission Dolores, the city's oldest building, Chinatown, the oldest "
                   "in North America, and Fort Point under the Golden Gate Bridge. The Maritime National "
                   "Historical Park has old ships to board.",
    },
    "los_angeles": {
        "history": "Los Angeles' history starts at El Pueblo and Olvera Street, where the city was founded in "
                   "1781, then the Hollywood Walk of Fame and TCL Chinese Theatre, the Academy Museum of Motion "
                   "Pictures, the La Brea Tar Pits with their Ice Age fossils, and the Ronald Reagan Presidential "
                   "Library in Simi Valley.",
    },
    "washington_dc": {
        "history": "Washington, D.C. is made for history: the Lincoln Memorial, Washington Monument and WWII "
                   "Memorial on the National Mall, free Smithsonian museums like American History and African "
                   "American History and Culture, the Declaration of Independence at the National Archives, "
                   "Capitol tours, and Arlington Cemetery across the river.",
    },
    "chicago": {
        "history": "Chicago's history is best seen on an architecture boat tour of the river, then at the Chicago "
                   "History Museum, the Field Museum, the Art Institute, and the Water Tower, which survived the "
                   "Great Fire of 1871. Frank Lloyd Wright's home and studio in Oak Park is a short train ride "
                   "away.",
    },
    "new_orleans": {
        "history": "New Orleans history stops are the French Quarter, Jackson Square and St. Louis Cathedral, the "
                   "National WWII Museum, St. Louis Cemetery No. 1 (by guided tour only), the Garden District's "
                   "mansions, and the Whitney Plantation, which tells the story of slavery. A walking tour of the "
                   "Quarter brings the Creole past to life.",
    },
    "alaska": {
        "history": "Alaska's history is best in Sitka, with its Russian Bishop's House and totem park, Skagway's "
                   "Klondike Gold Rush National Historical Park and White Pass railway, and the Alaska Native "
                   "Heritage Center in Anchorage, where Alaska Native groups share their traditions.",
    },
    "miami": {
        "history": "Miami's history stops are Vizcaya Museum and Gardens, a 1916 Italian-style villa on the bay, "
                   "the Art Deco Historic District in South Beach, Little Havana's Calle Ocho, and the HistoryMiami "
                   "Museum downtown. In Key West, tour the Hemingway Home and Fort Zachary Taylor.",
    },
    "caribbean": {
        "history": "The Caribbean's best history stops are Old San Juan and its El Morro fortress in Puerto Rico, "
                   "Havana's colonial old town, Brimstone Hill Fortress on St Kitts, Port Royal in Jamaica, once "
                   "the pirates' capital, and Willemstad's colorful Dutch waterfront on Curaçao.",
    },
    "mexico": {
        "history": "Mexico's history highlights are the Maya cities of Chichén Itzá, Palenque, Uxmal and Tulum, "
                   "the Pyramids of the Sun and Moon at Teotihuacán near Mexico City, the National Museum of "
                   "Anthropology, and colonial towns like Oaxaca, Guanajuato and San Miguel de Allende. Reach the "
                   "big ruins at opening time to beat the heat.",
    },
    "cancun": {
        "history": "From Cancún, the best history trips are Chichén Itzá, about 2.5 hours away, where an early "
                   "start beats the crowds, the cliff-top ruins of Tulum above the sea, the jungle pyramids of Cobá "
                   "and Ek Balam, and the colonial town of Valladolid. Many tours pair Chichén Itzá with a swim in a "
                   "cenote.",
    },
    "mexico_city": {
        "history": "Mexico City's history stops are the Templo Mayor Aztec ruins beside the Zócalo and the "
                   "Metropolitan Cathedral, Diego Rivera's murals in the National Palace, the National Museum of "
                   "Anthropology, Chapultepec Castle, and the pyramids of Teotihuacán an hour away. Go to "
                   "Teotihuacán early, before the heat and crowds.",
    },
    "peru": {
        "history": "Peru's history highlights are Machu Picchu, Cusco's Qorikancha temple and the walls of "
                   "Sacsayhuamán, the Sacred Valley ruins of Ollantaytambo and Pisac, Lima's colonial center and "
                   "Larco Museum, and the Nazca Lines, best seen from a small plane. Book Machu Picchu tickets well "
                   "ahead, as daily entries are capped.",
    },
    "canada": {
        "history": "Canada's history highlights are Old Quebec's walls and the Plains of Abraham, Montreal's Old "
                   "Port and Notre-Dame Basilica, Parliament Hill and the Canadian Museum of History in Ottawa, the "
                   "Halifax Citadel and Pier 21, and L'Anse aux Meadows, a Viking site in Newfoundland. In "
                   "Vancouver, see Stanley Park's totem poles and the Museum of Anthropology.",
    },
    "banff": {
        "history": "Banff's history is at the Cave and Basin National Historic Site, the hot springs where "
                   "Canada's national parks began in 1885, the Whyte Museum of the Canadian Rockies, and the "
                   "castle-like Fairmont Banff Springs hotel from 1888. The Banff Park Museum downtown is Western "
                   "Canada's oldest natural history museum.",
    },
    "safari": {
        "history": "Africa's history highlights include Egypt's pyramids and Luxor temples, the rock-hewn churches "
                   "of Lalibela in Ethiopia, the stone ruins of Great Zimbabwe, Robben Island and the Apartheid "
                   "Museum in South Africa, and the Swahili old towns of Lamu in Kenya and Stone Town on Zanzibar.",
    },
    "south_africa": {
        "history": "South Africa's history stops are Robben Island, where Nelson Mandela was held for 18 years "
                   "(book the ferry ahead), the Apartheid Museum and Constitution Hill in Johannesburg, Mandela "
                   "House in Soweto, the District Six Museum and Bo-Kaap in Cape Town, and the Cradle of "
                   "Humankind's fossil caves.",
    },
    "egypt": {
        "history": "Egypt's history musts are the Pyramids of Giza and the Sphinx, the Grand Egyptian Museum next "
                   "to them, Luxor's Karnak and Luxor temples, the Valley of the Kings with Tutankhamun's tomb, Abu "
                   "Simbel, and Philae near Aswan. A Nile cruise between Luxor and Aswan links the temples, and a "
                   "licensed Egyptologist guide brings them to life.",
    },
    "morocco": {
        "history": "Morocco's history highlights are Fes el-Bali, the old medina where Al Quaraouiyine university "
                   "was founded in 859, Marrakech's Bahia Palace, Saadian Tombs and Koutoubia Mosque, the Roman "
                   "ruins of Volubilis, the mud-brick kasbah of Aït Benhaddou, and Casablanca's Hassan II Mosque. "
                   "Hire a licensed guide for the maze of the Fes medina.",
    },
    "australia": {
        "history": "Australia's history is at The Rocks and Hyde Park Barracks in Sydney, the convict ruins of Port "
                   "Arthur in Tasmania, the Australian War Memorial in Canberra, the Old Melbourne Gaol, and the "
                   "ancient Aboriginal rock art of Kakadu and Uluru, where Anangu guides share stories tens of "
                   "thousands of years old.",
    },
    "new_zealand": {
        "history": "New Zealand's history highlights are the Waitangi Treaty Grounds in the Bay of Islands, where "
                   "the 1840 treaty was signed, Te Papa museum in Wellington, the Māori galleries of the Auckland "
                   "War Memorial Museum, Te Puia in Rotorua for Māori arts and culture, and the gold-rush cottages "
                   "of Arrowtown near Queenstown.",
    },
}
