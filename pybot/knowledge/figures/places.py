"""Areas and ages of countries, states and cities, for pybot/modules/thing_figures.py. Keys are the
display names of pybot/knowledge/geography/capitals.py (countries, states) and populations.py
(cities), so the names and aliases people type come from there.

AREAS continue "<place> covers ..." and the module adds the population from populations.py, so
"How big is it?" after a country gets both. OLD cells are whole replies. Figures are rounded."""

AREAS = {
    "Russia": "about 17.1 million square km (6.6 million square miles), the largest country in the world, "
              "spanning 11 time zones",
    "Canada": "about 10 million square km (3.9 million square miles), the second-largest country in the world",
    "China": "about 9.6 million square km (3.7 million square miles), about the same as the United States",
    "the United States": "about 9.8 million square km (3.8 million square miles), the third or fourth largest "
                         "country depending on how coastal waters are counted",
    "Brazil": "about 8.5 million square km (3.3 million square miles), nearly half of South America",
    "Australia": "about 7.7 million square km (3 million square miles), almost as big as the 48 mainland US "
                 "states",
    "India": "about 3.3 million square km (1.3 million square miles), the seventh-largest country",
    "Argentina": "about 2.8 million square km (1.1 million square miles), the eighth-largest country",
    "Kazakhstan": "about 2.7 million square km (1 million square miles), the largest landlocked country",
    "Algeria": "about 2.4 million square km (920,000 square miles), the largest country in Africa",
    "the Democratic Republic of the Congo": "about 2.3 million square km (905,000 square miles), the "
                                            "second-largest country in Africa",
    "Greenland": "about 2.17 million square km (836,000 square miles), the largest island in the world, about "
                 "80% of it under ice",
    "Saudi Arabia": "about 2.15 million square km (830,000 square miles), most of the Arabian Peninsula",
    "Mexico": "about 1.96 million square km (760,000 square miles)",
    "Indonesia": "about 1.9 million square km (735,000 square miles) spread over more than 17,000 islands",
    "Iran": "about 1.65 million square km (636,000 square miles)",
    "Mongolia": "about 1.56 million square km (604,000 square miles), the most thinly populated country",
    "Peru": "about 1.29 million square km (496,000 square miles)",
    "South Africa": "about 1.22 million square km (471,000 square miles)",
    "Colombia": "about 1.14 million square km (440,000 square miles)",
    "Ethiopia": "about 1.1 million square km (426,000 square miles)",
    "Egypt": "about 1 million square km (387,000 square miles), though almost everyone lives on the 5% along "
             "the Nile",
    "Nigeria": "about 924,000 square km (357,000 square miles)",
    "Turkey": "about 784,000 square km (303,000 square miles), mostly in Asia with a small part in Europe",
    "Chile": "about 756,000 square km (292,000 square miles), about 4,300 km (2,700 miles) long but on average "
             "only about 175 km (110 miles) wide",
    "Kenya": "about 580,000 square km (224,000 square miles)",
    "France": "about 551,000 square km (213,000 square miles) in Europe, the largest country in the European "
              "Union",
    "Ukraine": "about 604,000 square km (233,000 square miles), the largest country entirely in Europe",
    "Thailand": "about 513,000 square km (198,000 square miles)",
    "Spain": "about 506,000 square km (195,000 square miles)",
    "Sweden": "about 450,000 square km (174,000 square miles)",
    "Morocco": "about 447,000 square km (172,000 square miles)",
    "Japan": "about 378,000 square km (146,000 square miles), on more than 14,000 islands",
    "Germany": "about 357,000 square km (138,000 square miles)",
    "Finland": "about 338,000 square km (130,000 square miles)",
    "Norway": "about 385,000 square km (149,000 square miles) including Svalbard",
    "Vietnam": "about 331,000 square km (128,000 square miles)",
    "Poland": "about 313,000 square km (121,000 square miles)",
    "Italy": "about 301,000 square km (116,000 square miles)",
    "the Philippines": "about 300,000 square km (116,000 square miles) over more than 7,600 islands",
    "New Zealand": "about 268,000 square km (103,000 square miles), a bit bigger than the United Kingdom",
    "the United Kingdom": "about 244,000 square km (94,000 square miles)",
    "Greece": "about 132,000 square km (51,000 square miles), with about 6,000 islands, of which some 200 are "
              "inhabited",
    "Nepal": "about 147,000 square km (57,000 square miles)",
    "Bangladesh": "about 148,000 square km (57,000 square miles)",
    "Cuba": "about 110,000 square km (42,000 square miles)",
    "Iceland": "about 103,000 square km (40,000 square miles)",
    "South Korea": "about 100,000 square km (39,000 square miles)",
    "Portugal": "about 92,000 square km (36,000 square miles)",
    "Austria": "about 84,000 square km (32,000 square miles)",
    "Ireland": "about 70,000 square km (27,000 square miles)",
    "Sri Lanka": "about 66,000 square km (25,000 square miles)",
    "Croatia": "about 57,000 square km (22,000 square miles)",
    "Costa Rica": "about 51,000 square km (20,000 square miles)",
    "the Netherlands": "about 42,000 square km (16,000 square miles), about a quarter of it below sea level",
    "Denmark": "about 43,000 square km (16,600 square miles), not counting Greenland",
    "Switzerland": "about 41,000 square km (16,000 square miles)",
    "Belgium": "about 30,700 square km (11,800 square miles)",
    "Jamaica": "about 11,000 square km (4,200 square miles)",
    "Luxembourg": "about 2,590 square km (1,000 square miles)",
    "Singapore": "about 735 square km (284 square miles), and it keeps growing with reclaimed land",
    "Malta": "about 316 square km (122 square miles)",
    "the Maldives": "only about 300 square km (115 square miles) of land, spread over about 1,200 coral islands",
    "Monaco": "about 2 square km (0.8 square miles), the second-smallest country in the world",
    "Vatican City": "about 0.44 square km (0.17 square miles), the smallest country in the world",
    "San Marino": "about 61 square km (24 square miles)",
    "Liechtenstein": "about 160 square km (62 square miles)",
    "the United Arab Emirates": "about 84,000 square km (32,000 square miles)",
    "England": "about 130,000 square km (50,000 square miles), more than half of the United Kingdom",
    "Scotland": "about 78,000 square km (30,000 square miles), about a third of the United Kingdom",
    "Wales": "about 21,000 square km (8,000 square miles)",
    # States and provinces
    "Alaska": "about 1.72 million square km (665,000 square miles), the largest US state, more than twice the "
              "size of Texas",
    "Texas": "about 696,000 square km (269,000 square miles), the largest state in the lower 48",
    "California": "about 424,000 square km (164,000 square miles), the third-largest US state",
    "Montana": "about 381,000 square km (147,000 square miles)",
    "Florida": "about 170,000 square km (66,000 square miles)",
    "New York": "about 141,000 square km (55,000 square miles)",
    "Rhode Island": "about 4,000 square km (1,500 square miles), the smallest US state",
    "Quebec": "about 1.5 million square km (595,000 square miles), the largest Canadian province",
    "Ontario": "about 1.08 million square km (415,000 square miles)",
}

OLD = {
    # Countries
    "the United States": "The United States declared independence on July 4, 1776, so it's about 250 years "
                         "old, and its Constitution, from 1787, is the oldest written national constitution "
                         "still in use.",
    "Canada": "Canada became a country on July 1, 1867, when three British colonies joined in Confederation, "
              "and it took full control of its constitution in 1982.",
    "Australia": "Australia became a nation on January 1, 1901, when its six colonies federated, though "
                 "Aboriginal peoples have lived there for at least 65,000 years.",
    "Mexico": "Mexico declared independence from Spain in 1810 and won it in 1821, but cities like "
              "Tenochtitlan, today's Mexico City, go back to 1325.",
    "India": "Modern India became independent on August 15, 1947, but its civilization goes back about 5,000 "
             "years to the Indus Valley cities.",
    "Germany": "Germany first became one country in 1871, and today's Germany was reunified on October 3, "
               "1990.",
    "Italy": "Italy was unified as one country in 1861, though Rome itself is more than 2,700 years old.",
    "the United Kingdom": "The United Kingdom formed in stages: England and Scotland united as Great Britain in "
                          "1707, and Ireland joined in 1801; its present shape dates from 1922.",
    "Egypt": "Egypt is one of the oldest countries in the world: Upper and Lower Egypt were united under one "
             "king around 3100 BC, more than 5,000 years ago.",
    "China": "Chinese civilization goes back more than 3,500 years to the Shang dynasty, China was first "
             "unified in 221 BC, and the People's Republic was founded in 1949.",
    "Japan": "Japan's founding is traditionally dated to 660 BC, and its imperial line is the oldest continuous "
             "monarchy in the world.",
    "Brazil": "Brazil declared independence from Portugal on September 7, 1822, so it's about 200 years old.",
    "South Sudan": "South Sudan is the world's youngest country: it became independent from Sudan on July 9, "
                   "2011.",
    "Israel": "The modern State of Israel was founded on May 14, 1948.",
    "Singapore": "Singapore became an independent country on August 9, 1965, after leaving Malaysia.",
    "Ireland": "Ireland became independent from the United Kingdom in 1922, as the Irish Free State, and a "
               "republic in 1949.",
    # Cities
    "Rome": "Rome is nearly 2,800 years old: legend dates its founding to 753 BC, and it's been lived in ever "
            "since, which is why it's called the Eternal City.",
    "Paris": "Paris is more than 2,000 years old: a Celtic tribe, the Parisii, settled on the Seine around the "
             "3rd century BC, and the Romans called the town Lutetia.",
    "London": "London is nearly 2,000 years old: the Romans founded it as Londinium around AD 47 to 50.",
    "Athens": "Athens is one of the oldest cities in the world, lived in for about 5,000 years, and it was at "
              "its height around 2,500 years ago.",
    "Beijing": "Beijing is more than 3,000 years old, and it's been China's capital for most of the time since "
               "the 1200s.",
    "Cairo": "Cairo was founded in AD 969, but the pyramids at Giza on its edge are about 4,500 years old.",
    "Istanbul": "Istanbul is about 2,700 years old: it was founded as Byzantium around 660 BC and became "
                "Constantinople in AD 330.",
    "New York City": "New York City dates from 1624, when the Dutch founded New Amsterdam; the English renamed "
                     "it New York in 1664.",
    "Washington, D.C.": "Washington, D.C. was chosen as the capital in 1790 and became the seat of government "
                        "in 1800.",
    "Moscow": "Moscow is about 880 years old; it was first mentioned in records in 1147.",
    "Madrid": "Madrid grew from a Moorish fort built in the 9th century and became Spain's capital in 1561.",
    "Berlin": "Berlin was first mentioned in records in 1237, so it's nearly 800 years old.",
    "Mexico City": "Mexico City was founded as Tenochtitlan by the Aztecs in 1325, and the Spanish rebuilt it "
                   "after 1521.",
    "Tokyo": "Tokyo began as Edo, a small fishing village with a castle built in 1457, and it became the "
             "capital and took the name Tokyo in 1868.",
    "Kyoto": "Kyoto was founded in 794 and was Japan's capital for over a thousand years, until 1868.",
    "Canberra": "Canberra was founded in 1913 as a purpose-built capital, and Parliament moved there in 1927.",
    "Ottawa": "Ottawa began as Bytown in 1826 and was chosen as Canada's capital by Queen Victoria in 1857.",
    "Brasília": "Brasilia is a young capital: it was built in about four years and inaugurated in 1960.",
    "Sydney": "Sydney was founded in 1788 as a British penal colony, but Aboriginal people lived around its "
              "harbor for tens of thousands of years before that.",
    "Venice": "Venice is traditionally said to have been founded in AD 421, built on wooden piles on islands in "
              "a lagoon.",
    "Lisbon": "Lisbon is one of the oldest cities in Western Europe, older than Rome, with settlements going "
              "back about 3,000 years.",
    "Dublin": "Dublin was founded by Vikings around 841, so it's nearly 1,200 years old.",
    "Amsterdam": "Amsterdam grew from a fishing village around a dam on the Amstel River in the 1200s; it was "
                 "first mentioned in 1275.",
    "Prague": "Prague is more than 1,100 years old: Prague Castle was founded around 880.",
    "Vienna": "Vienna dates back about 2,000 years to the Roman camp of Vindobona, and it was the Habsburg "
              "capital for centuries.",
    "Edinburgh": "Edinburgh's Castle Rock has been lived on for about 3,000 years, and the city has been "
                 "Scotland's capital since the 1400s.",
    "Jerusalem": "Jerusalem is one of the oldest cities in the world, about 5,000 years old.",
    "Boston": "Boston was founded in 1630 by Puritan colonists, which makes it one of the oldest cities in the "
              "United States.",
    "Chicago": "Chicago was founded as a town in 1833 and grew into a city by 1837.",
    "Los Angeles": "Los Angeles was founded in 1781 as a Spanish settlement called El Pueblo de la Reina de los "
                   "Angeles.",
    "San Francisco": "San Francisco was founded in 1776 as a Spanish mission and fort, and it boomed with the "
                     "1849 Gold Rush.",
    "Barcelona": "Barcelona is about 2,000 years old; it was founded as the Roman colony of Barcino in the 1st "
                 "century BC.",
    "Florence": "Florence was founded by the Romans in 59 BC and became the heart of the Renaissance in the "
                "1400s.",
    "Hong Kong": "Hong Kong became a British colony in 1842 and returned to China in 1997, though people have "
                 "lived there for thousands of years.",
}
