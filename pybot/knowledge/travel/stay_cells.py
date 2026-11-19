"""Where-to-stay cells (task #296): "Where should we stay in Berlin?", "Which area of Dubai is best
for a hotel?", "Good hotels in Cape Town?" (hotel asks fall back to these) for the places whose table
had no stay cell, so those asks got the unknown-place template or nothing. Merged by
modules/travel_destinations.py (CELL_FILES); one key per place and aspect across all cell files, each
under 300 characters. Name the neighborhoods for the main cities first, then one stay tip."""

CELLS = {
    "uk": {"stay": "For a first trip to England, spend a few nights in London (South Bank, Covent Garden or "
                   "Kensington are easy bases), then add Bath, York or a Cotswolds village like Bourton-on-the-"
                   "Water. Outside the cities, a country pub with rooms or a B&B is the classic English stay."},
    "scotland": {"stay": "In Edinburgh, stay in the Old Town or New Town to walk to the castle and the Royal Mile, "
                         "and book months ahead for the August festivals. In the Highlands and on Skye, base "
                         "yourself in Inverness, Fort William or Portree, where cosy B&Bs fill up early in summer."},
    "ireland": {"stay": "In Dublin, stay near St Stephen's Green, Temple Bar or the Docklands to walk to the "
                        "sights (Temple Bar itself is loud at night). Out west, base yourself in Galway, Killarney "
                        "or Dingle, and try a family-run B&B or a castle hotel like Ashford for a splurge."},
    "germany": {"stay": "In Berlin, stay in Mitte for the sights or in Kreuzberg and Prenzlauer Berg for cafés and "
                        "nightlife; in Munich, the Altstadt or Maxvorstadt near the museums, and book months ahead "
                        "for Oktoberfest. Elsewhere, a small hotel in an old town like Heidelberg or Rothenburg is "
                        "a treat."},
    "switzerland": {"stay": "Base yourself in Lucerne or Interlaken for easy day trips into the Alps, or in "
                            "car-free Zermatt for Matterhorn views. In Zurich and Geneva, stay in the old town or "
                            "near the main station. Swiss hotels are pricey, so apartments, hostels or a farm "
                            "stay can save a lot."},
    "prague": {"stay": "In Prague, stay in the Old Town or Malá Strana below the castle to walk everywhere, or in "
                       "Vinohrady or Karlín for quieter, cheaper streets a short tram ride away. Rooms right on "
                       "Wenceslas Square get loud at night."},
    "croatia": {"stay": "In Dubrovnik, stay inside or just outside the Old Town walls, or in Lapad for beaches and "
                        "lower prices; in Split, in or near Diocletian's Palace. On the islands, Hvar Town is "
                        "lively and Korčula and Vis are calmer. Private apartments (sobe) beat hotels on value."},
    "istanbul": {"stay": "In Istanbul, stay in Sultanahmet to walk to Hagia Sophia, the Blue Mosque and Topkapı, "
                         "or across the Golden Horn in Karaköy, Galata or Beyoğlu for cafés and nightlife. In "
                         "Cappadocia, book a cave hotel in Göreme or Uçhisar and watch the balloons at dawn."},
    "europe": {"stay": "Stay central in each city: the old town in Prague or Kraków, the Gothic Quarter in "
                       "Barcelona, the Marais in Paris or Trastevere in Rome put the sights within walking "
                       "distance. Family-run hotels, guesthouses and apartments are often better value than "
                       "chains, and hostels suit solo travelers."},
    "china": {"stay": "In Beijing, stay near Wangfujing or in a courtyard hotel in the hutongs around "
                      "Nanluoguxiang, close to the Forbidden City; in Shanghai, near the Bund, People's Square or "
                      "the French Concession. Pick a hotel near a metro line and check it accepts foreign guests."},
    "india": {"stay": "In Delhi, stay in Connaught Place or South Delhi areas like Hauz Khas rather than hectic "
                      "Paharganj. In Jaipur and Udaipur, a heritage haveli or palace hotel is a treat, in Agra "
                      "stay near the Taj Mahal's East Gate for sunrise, and in Kerala spend a night on a houseboat."},
    "korea": {"stay": "In Seoul, stay in Myeongdong or Jongno for shopping and the palaces, Hongdae for nightlife "
                      "and a younger crowd, or Gangnam for a slicker feel; a hanok guesthouse in Bukchon is "
                      "memorable. In Busan, Haeundae is right on the beach and Seomyeon is central."},
    "singapore": {"stay": "In Singapore, stay around Marina Bay or the Civic District for the skyline and "
                          "sights, Chinatown or Clarke Quay for food and nightlife, or Bugis and Little India for "
                          "cheaper rooms. The city is compact and the MRT is excellent, so anywhere near a "
                          "station works."},
    "dubai": {"stay": "In Dubai, stay Downtown near the Burj Khalifa and Dubai Mall, at Dubai Marina or JBR for "
                      "the beach and waterfront dining, or on Palm Jumeirah for a resort. Deira and Bur Dubai, by "
                      "the Creek and the souks, are older and much cheaper."},
    "maldives": {"stay": "Most visitors stay at a one-island resort, reached from Malé by speedboat or seaplane, "
                         "and an overwater villa is the classic splurge. To save, stay in a guesthouse on a local "
                         "island like Maafushi or Thoddoo, where alcohol isn't served and swimwear is for the "
                         "bikini beach."},
    "san_francisco": {"stay": "In San Francisco, stay around Union Square for shopping, cable cars and transit, "
                              "near Fisherman's Wharf or North Beach for the waterfront and Italian cafés, or on "
                              "Nob Hill for grand old hotels. Skip the Tenderloin, a few blocks from Union "
                              "Square, and book early."},
    "los_angeles": {"stay": "LA is spread out, so pick a base by what you'll do: Santa Monica or Venice for the "
                            "beach, Hollywood for the Walk of Fame and studio tours, West Hollywood for "
                            "nightlife, or Downtown for museums and concerts. Anaheim is closest to Disneyland, "
                            "and you'll want a car."},
    "washington_dc": {"stay": "In Washington, D.C., stay Downtown or in Penn Quarter to walk to the National Mall "
                              "and the Smithsonian museums, Dupont Circle for restaurants and a neighborhood "
                              "feel, or Georgetown for historic charm. Arlington across the river is often "
                              "cheaper and on the Metro."},
    "chicago": {"stay": "In Chicago, stay in the Loop or River North to walk to Millennium Park, the Riverwalk "
                        "and the architecture cruises, or on the Magnificent Mile for shopping. Lincoln Park and "
                        "Wicker Park are quieter, local neighborhoods a short 'L' train ride away."},
    "new_orleans": {"stay": "In New Orleans, stay in the French Quarter to be in the middle of it all (rooms on "
                            "Bourbon Street are loud), the Marigny for live music on Frenchmen Street, or the "
                            "Garden District for oak-lined streets on the St. Charles streetcar. Book early for "
                            "Mardi Gras and Jazz Fest."},
    "yosemite": {"stay": "Inside Yosemite, the Ahwahnee and Yosemite Valley Lodge put you near the falls and "
                         "trailheads, and Curry Village has canvas tent cabins; they and the campgrounds book up "
                         "months ahead. Outside the park, El Portal, Groveland, Mariposa and Oakhurst have more "
                         "rooms."},
    "alaska": {"stay": "In Anchorage, stay downtown near the restaurants and the Coastal Trail; for Denali, book "
                       "a lodge by the park entrance or a wilderness lodge in Kantishna; and on the Kenai "
                       "Peninsula, Seward and Homer have cosy B&Bs and cabins. Summer rooms sell out, so book "
                       "early."},
    "miami": {"stay": "In Miami, stay in South Beach for the beach, Art Deco and nightlife, Brickell or Downtown "
                      "for a sleek city base, or Coconut Grove and Coral Gables for a calmer stay. In the Keys, "
                      "Key West's Old Town is walkable to Duval Street, and Islamorada is quieter."},
    "peru": {"stay": "In Lima, stay in Miraflores or Barranco, safe clifftop neighborhoods by the ocean. In "
                     "Cusco, stay near the Plaza de Armas or in San Blas, and rest the first day for the "
                     "altitude; for Machu Picchu, sleep in Aguas Calientes so you can catch an early bus up."},
    "canada": {"stay": "In Toronto, stay downtown near the waterfront or in Yorkville; in Montreal, Old Montreal "
                       "or the Plateau; in Vancouver, downtown, Yaletown or near Stanley Park; and in Quebec City, "
                       "inside the old walls. At Niagara Falls, a falls-view room on the Canadian side is worth "
                       "it."},
    "banff": {"stay": "Stay in the town of Banff to walk to restaurants and shops, or in Canmore, 20 minutes "
                      "away, where rooms are cheaper. Lake Louise has the grand Fairmont Chateau and a few lodges, "
                      "and Jasper is quieter. Book months ahead for summer, or reserve a park campground."},
    "south_africa": {"stay": "In Cape Town, stay at the V&A Waterfront, in the City Bowl below Table Mountain, "
                             "or by the beach in Camps Bay or Sea Point. For a safari, book a lodge in a private "
                             "reserve like Sabi Sand next to Kruger, or Kruger's own rest camps to save. In "
                             "Johannesburg, Sandton is the easy base."},
    "egypt": {"stay": "In Cairo, stay in Zamalek or Garden City by the Nile, or in Giza for a view of the "
                      "pyramids from your terrace. In Luxor, the East Bank has the historic Winter Palace and the "
                      "temples nearby, while the West Bank is quieter. A Nile cruise from Luxor to Aswan doubles "
                      "as your hotel."},
    "new_zealand": {"stay": "Base yourself in Queenstown for adventure sports and Milford Sound trips, Rotorua "
                            "for geothermal parks and Māori culture, and Auckland's CBD or Ponsonby for the "
                            "city. Motels and holiday parks with cabins are good value, and a campervan lets you "
                            "sleep at campsites anywhere."},
}
