"""Culture cells (task #606 batch 3): "What cultural experiences should I try in Morocco?", "How can I
experience the local culture in Peru?" for the places whose table had no culture cell, so those asks
got the unknown-place template. Merged by modules/travel_destinations.py (CELL_FILES); one key per
place and aspect across all cell files, each under 300 characters."""

CELLS = {
    "morocco": {"culture": "To experience Moroccan culture, watch Jemaa el-Fnaa square in Marrakech come alive at dusk, "
                           "steam and scrub in a neighborhood hammam, and share mint tea with carpet sellers in the Fes "
                           "medina. Stay in a riad, visit a Berber village in the Atlas Mountains, and catch Gnawa "
                           "music in Essaouira."},
    "peru": {"culture": "To experience Peruvian culture, visit a weaving cooperative in Chinchero to see Quechua women "
                        "dye and spin alpaca wool, spend a night with a family on Lake Titicaca's islands, and time a "
                        "trip for Inti Raymi in Cusco on June 24. In Lima, take a ceviche class and hear Afro-Peruvian "
                        "music in Barranco."},
    "portugal": {"culture": "To experience Portuguese culture, hear fado in a small tavern in Lisbon's Alfama or "
                            "Mouraria, join the June street parties for Santo António with grilled sardines, and "
                            "linger over coffee and a pastel de nata. Try a tile-painting workshop, and in Porto, tour "
                            "a port lodge in Vila Nova de Gaia."},
    "vietnam": {"culture": "To experience Vietnamese culture, pull up a plastic stool for street-side pho and bun cha, "
                           "join a cooking class with a market visit in Hoi An, and watch a water puppet show in Hanoi. "
                           "Stay with a family in the Mekong Delta or the hills around Sapa, and greet elders first."},
    "korea": {"culture": "To experience Korean culture, rent a hanbok and walk Gyeongbokgung Palace (entry is free when "
                         "you wear one), sleep in a hanok in Bukchon or Jeonju, and spend an evening at a jjimjilbang "
                         "bathhouse. Try a temple stay, share Korean barbecue, and graze Gwangjang Market."},
    "china": {"culture": "To experience Chinese culture, join the tai chi and dancing in a park at dawn, sip tea in a "
                         "Chengdu teahouse, and share dumplings or hot pot where families go. Explore Beijing's hutong "
                         "alleys by bike, see Peking opera or Sichuan face-changing, and go for the Lantern or "
                         "Mid-Autumn Festival."},
    "istanbul": {"culture": "To experience Turkish culture, scrub down in a historic hammam like Kılıç Ali Paşa, sip "
                            "tea and haggle in the Grand Bazaar, and ride the ferry across the Bosphorus to Kadıköy's "
                            "market. Watch a whirling dervish ceremony, linger over a long Turkish breakfast, and "
                            "sleep in a cave hotel in Cappadocia."},
    "germany": {"culture": "To experience German culture, sit at the long tables of a beer garden, wander a Christmas "
                           "market from late November, or go for Oktoberfest in Munich (late September into October). "
                           "Ride the train to small towns on the Romantic Road, and catch a concert or opera, which "
                           "are superb and affordable."},
    "scotland": {"culture": "To experience Scottish culture, join a ceilidh, a lively folk-dance night where a caller "
                            "teaches every step, hear live folk music in a pub, and tour a whisky distillery. Go in "
                            "August for the Edinburgh Festival Fringe or to a summer Highland Games, and try haggis, "
                            "neeps and tatties."},
    "new_orleans": {"culture": "To experience New Orleans culture, hear live jazz on Frenchmen Street, follow a Sunday "
                               "second line parade, and eat beignets, gumbo and a po'boy. Visit for Mardi Gras or Jazz "
                               "Fest (late April to early May), take a Creole cooking class, and ride the St. Charles "
                               "streetcar."},
    "costa_rica": {"culture": "To experience Costa Rican culture, eat gallo pinto and a casado at a local soda, tour a "
                              "family coffee or cacao farm, and stay at a rural community lodge or with a host family. "
                              "Visit a Bribri indigenous community near the Caribbean coast, and catch a town fiesta "
                              "if one's on."},
    "new_zealand": {"culture": "To experience New Zealand culture, spend an evening at a Māori cultural center in "
                               "Rotorua, such as Te Puia or Tamaki Māori Village, with a welcome ceremony, a haka and "
                               "a hāngī feast cooked in the ground. Catch a rugby match, eat a meat pie, and try a "
                               "farm stay."},
    "south_africa": {"culture": "To experience South African culture, take a township tour with a local guide in Soweto "
                                "or Cape Town's Langa, share a braai, and visit Robben Island and the Apartheid Museum "
                                "to understand the country's story. Eat Cape Malay curry in the Bo-Kaap and hear live "
                                "jazz in Johannesburg."},
    "switzerland": {"culture": "To experience Swiss culture, share a fondue or raclette in a mountain hut, watch the "
                               "cows come down from the high pastures at an autumn désalpe festival, and ride the "
                               "scenic trains. Visit a cheese dairy in Gruyères or the Emmental, and join a village "
                               "fête in summer."},
    "croatia": {"culture": "To experience Croatian culture, join the evening stroll along the waterfront, order peka "
                           "(meat or octopus slow-cooked under an iron bell) at a konoba, and listen for klapa a "
                           "cappella singing in Split or Dubrovnik. Visit a family olive oil or wine estate in Istria."},
    "prague": {"culture": "To experience Czech culture, drink a fresh pilsner in a neighborhood pub, see a marionette or "
                          "black-light theater show, and eat goulash with dumplings. Hear a classical concert in a "
                          "historic church, browse the Christmas or Easter markets, and ride the tram to the beer "
                          "garden at Letná."},
    "amsterdam": {"culture": "To experience Dutch culture, rent a bike and ride with the locals, browse a neighborhood "
                             "market like Albert Cuyp, and settle into a brown café for a beer and bitterballen. Go "
                             "for King's Day on April 27, when the whole city wears orange, or in spring to see the "
                             "tulip fields."},
    "canada": {"culture": "To experience Canadian culture, eat poutine and practice your French in Montreal and Quebec "
                          "City, visit an Indigenous cultural site like Wendake near Quebec City, and catch an NHL "
                          "game. Time a trip for the Calgary Stampede in July or Ottawa's Winterlude in February."},
    "singapore": {"culture": "To experience Singapore's culture, eat at hawker centres like Maxwell or Lau Pa Sat, "
                             "where a great meal costs a few dollars, and walk the shophouse streets of Chinatown, "
                             "Little India and Kampong Glam. Visit during Chinese New Year, Deepavali or Hari Raya to "
                             "see them lit up."},
    "washington_dc": {"culture": "To get a feel for Washington beyond the monuments, hear jazz or go-go on U Street, "
                                 "eat a half-smoke at Ben's Chili Bowl, browse Eastern Market on a weekend, and catch "
                                 "a free show on the Kennedy Center's Millennium Stage. Spring brings the National "
                                 "Cherry Blossom Festival."},
    "san_francisco": {"culture": "To soak up San Francisco's culture, eat dim sum in Chinatown and a burrito in the "
                                 "Mission, whose alleys are covered in murals, ride a cable car, and browse North "
                                 "Beach's cafés and City Lights bookstore. Catch a free summer concert at Stern Grove "
                                 "or a Giants game."},
    "chicago": {"culture": "To get a feel for Chicago, hear the blues at Kingston Mines or Buddy Guy's Legends, watch "
                           "improv at The Second City, eat deep-dish pizza and an Italian beef, and catch a Cubs game "
                           "at Wrigley Field. In summer, join the free concerts in Millennium Park and the "
                           "neighborhood street fests."},
    "alaska": {"culture": "To experience Alaska's culture, visit the Alaska Native Heritage Center in Anchorage, see "
                          "the totem poles in Ketchikan and Sitka, and watch the Iditarod sled dogs set off in early "
                          "March. Eat wild salmon and reindeer sausage, and chat with locals in small fishing towns."},
    "caribbean": {"culture": "To experience Caribbean culture, eat where locals do: jerk chicken in Jamaica, doubles "
                             "and roti in Trinidad, mofongo in Puerto Rico. Dance to reggae, soca or salsa, go for "
                             "Carnival (Trinidad's, before Lent, is the biggest), and join the Friday fish fry at "
                             "Oistins in Barbados."},
    "miami": {"culture": "To get a feel for Miami's culture, have a cafecito and a Cuban sandwich on Calle Ocho in "
                         "Little Havana and watch the domino games at Máximo Gómez Park, see the murals of the Wynwood "
                         "Walls, try Haitian food in Little Haiti, and dance salsa at Ball & Chain."},
    "los_angeles": {"culture": "To soak up LA's culture, eat from taco trucks and Koreatown barbecue spots, walk "
                               "Olvera Street, the city's oldest, catch a concert at the Hollywood Bowl, and visit the "
                               "Getty Center, which is free. Spend a Sunday morning at the Hollywood Farmers' Market."},
    "maldives": {"culture": "To see Maldivian life beyond the resort, take an excursion to a local island to visit the "
                            "mosque and village, try mas huni (tuna, coconut and chili) for breakfast, and watch a bodu "
                            "beru drumming show. Dress modestly on local islands, which serve no alcohol."},
}
