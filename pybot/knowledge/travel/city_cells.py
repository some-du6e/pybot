"""City cells (task #606 batch 4): cities that the place tables fold into their country's names
(Lisbon in Portugal, Berlin in Germany, Seoul in Korea) answer "How many days do I need in Lisbon?"
with the city's own plan instead of the country's two-week route. Keyed by the matched name as
normalize() writes it; modules/travel_destinations.py looks a cell up here before the place's own
cells, and every other aspect still comes from the country. Each cell under 300 characters."""

CELLS = {
    "lisbon": {"duration": "Three days suits Lisbon: one for Alfama, the castle and a ride on Tram 28, one for Belém's "
                           "tower, monastery and custard tarts, and one for a day trip to Sintra's palaces. Add a "
                           "fourth to fit in Cascais's beaches or an evening of fado without rushing."},
    "porto": {"duration": "Two or three days covers Porto: a day for the Ribeira waterfront, the São Bento tiles and "
                          "the Livraria Lello, a day for the port cellars across the river in Gaia, and a third for "
                          "a Douro Valley wine tour."},
    "berlin": {"duration": "Three or four days suits Berlin: one for the Brandenburg Gate, the Reichstag dome and the "
                           "Holocaust Memorial, one for Museum Island, one for the Wall at Bernauer Strasse and the "
                           "East Side Gallery, and one for Kreuzberg's food and a day trip to Potsdam."},
    "munich": {"duration": "Two or three days covers Munich: the Marienplatz, the Viktualienmarkt and a beer hall on "
                           "day one, the Residenz, the English Garden and the museums on day two, and a day trip to "
                           "Neuschwanstein Castle or Salzburg on day three."},
    "athens": {"duration": "Two days covers Athens: the Acropolis and the Acropolis Museum on day one, then the "
                           "Ancient Agora, Plaka and a rooftop dinner facing the Parthenon. Add a third for the "
                           "National Archaeological Museum or a trip to Cape Sounion at sunset before the islands."},
    "santorini": {"duration": "Two or three nights is right for Santorini: watch the sunset in Oia, walk the caldera "
                              "path from Fira to Oia, swim at the Red or black-sand beaches, and take a caldera boat "
                              "trip to the volcano and hot springs. Longer than that, add another island."},
    "dublin": {"duration": "Two or three days suits Dublin: Trinity College and the Book of Kells, the Guinness "
                           "Storehouse, Kilmainham Gaol and a pub night in Temple Bar or beyond, plus a day trip to "
                           "Howth, Glendalough or the Cliffs of Moher."},
    "edinburgh": {"duration": "Two or three days suits Edinburgh: the Castle and the Royal Mile on day one, a hike up "
                              "Arthur's Seat, Holyrood and the New Town on day two, and a Highlands or Loch Ness tour "
                              "on day three. In August, add a day for the festivals."},
    "bangkok": {"duration": "Three days covers Bangkok: the Grand Palace, Wat Pho and Wat Arun along the river on day "
                            "one, Chatuchak Market (weekends) and a rooftop bar on day two, and a day trip to the "
                            "temples of Ayutthaya on day three, with street food every night."},
    "chiang mai": {"duration": "Three or four days suits Chiang Mai: the Old City temples and the Sunday Walking "
                               "Street, Doi Suthep at sunset, a Thai cooking class, and a day at an ethical elephant "
                               "sanctuary. Add a night in Pai or Chiang Rai's White Temple if you have more time."},
    "seoul": {"duration": "Four or five days suits Seoul: Gyeongbokgung Palace and Bukchon on day one, Myeongdong and N "
                          "Seoul Tower on day two, Hongdae and a jjimjilbang on day three, a DMZ tour on day four, "
                          "and Gwangjang Market and Gangnam to finish."},
    "beijing": {"duration": "Four days suits Beijing: Tiananmen Square and the Forbidden City on day one, the Great "
                            "Wall at Mutianyu on day two, the Temple of Heaven and the hutongs on day three, and the "
                            "Summer Palace and a Peking duck dinner on day four."},
    "shanghai": {"duration": "Two or three days covers Shanghai: the Bund and Nanjing Road, the Yu Garden and the "
                             "Old Town, the French Concession's leafy streets and a skyline view from Lujiazui, plus "
                             "a day trip to the canal town of Zhujiajiao or the gardens of Suzhou."},
    "hanoi": {"duration": "Two or three days suits Hanoi: the Old Quarter, Hoan Kiem Lake and the Temple of "
                          "Literature, a water puppet show and a street-food tour, and the Ho Chi Minh Mausoleum. "
                          "Add an overnight cruise on Ha Long Bay or a day in Ninh Binh."},
    "hoi an": {"duration": "Two or three days suits Hoi An: the lantern-lit Ancient Town at night, a tailor fitting "
                           "and a cooking class, a bike ride through the rice paddies to An Bang beach, and a morning "
                           "trip to the My Son ruins."},
    "cusco": {"duration": "Give Cusco and the Sacred Valley four or five days: two in Cusco to adjust to the altitude "
                          "and see the Plaza de Armas, Qorikancha and Sacsayhuamán, one in the Sacred Valley for Pisac "
                          "and Ollantaytambo, and one or two for Machu Picchu by train."},
    "marrakech": {"duration": "Three days suits Marrakech: the medina's souks, the Bahia Palace and Jemaa el-Fnaa at "
                              "dusk on day one, the Jardin Majorelle and a hammam on day two, and a day trip to the "
                              "Atlas Mountains or Essaouira on day three."},
    "cape town": {"duration": "Four or five days suits Cape Town: Table Mountain and the V&A Waterfront, Robben "
                              "Island, a drive down to Cape Point and the penguins at Boulders Beach, and a day in the "
                              "Stellenbosch and Franschhoek winelands."},
    "vancouver": {"duration": "Three days suits Vancouver: Stanley Park by bike and Granville Island on day one, "
                              "Gastown, Chinatown and the Capilano Suspension Bridge on day two, and a day trip to "
                              "Whistler or the ferry to Victoria on day three."},
    "toronto": {"duration": "Two or three days covers Toronto: the CN Tower, the waterfront and St. Lawrence Market on "
                            "day one, Kensington Market, the ROM and the Distillery District on day two, and a day "
                            "trip to Niagara Falls, about 90 minutes away, on day three."},
    "montreal": {"duration": "Two or three days suits Montreal: Old Montreal and the Notre-Dame Basilica, a walk up "
                             "Mount Royal, the Plateau's bagels and smoked meat, and the Jean-Talon Market. Add a "
                             "day or two in Quebec City, about three hours away by train."},
    "dubrovnik": {"duration": "Two days covers Dubrovnik: walk the city walls early before the heat and the cruise "
                              "crowds, ride the cable car up Mount Srđ for sunset, and kayak or take a boat to "
                              "Lokrum Island. Add a day trip to Kotor in Montenegro or the Elaphiti Islands."},
    "reykjavik": {"duration": "One or two days is enough for Reykjavik itself: Hallgrímskirkja, the harbor and "
                              "Harpa, and the Sky Lagoon or the Blue Lagoon. Use it as a base for a Golden Circle day "
                              "trip, and spend the rest of the trip out on the South Coast or the Ring Road."},
    "cairo": {"duration": "Two or three days covers Cairo: the Pyramids of Giza and the Sphinx on day one, the Grand "
                          "Egyptian Museum on day two, and Islamic Cairo, the Khan el-Khalili bazaar and Saqqara on "
                          "day three, before heading south to Luxor and Aswan."},
}

# Other spellings the place tables accept for these cities.
ALIASES = {"marrakesh": "marrakech", "cuzco": "cusco", "reykjav k": "reykjavik"}
