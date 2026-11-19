"""Buildings, monuments, bridges and canals (format: pybot/knowledge/figures/__init__.py)."""

FIGURES = [
    {"name": "the Eiffel Tower", "names": ["eiffel tower", "tour eiffel"], "nouns": ["tower"],
     "tall": "The Eiffel Tower is about 330 m (1,083 ft) tall with its antennas, roughly the height of an "
             "81-story building. Its top visitor deck is at 276 m (906 ft).",
     "old": "The Eiffel Tower was finished in 1889 for the Paris World's Fair, so it's over 135 years old. It "
            "was only meant to stand for 20 years, but its use as a radio antenna saved it.",
     "took": "Building the Eiffel Tower took just over two years, from January 1887 to March 1889, with about "
             "300 workers riveting together some 18,000 iron parts.",
     "heavy": "The Eiffel Tower weighs about 10,100 tonnes, about 7,300 tonnes of it in its iron frame. It gets "
              "a fresh coat of about 60 tonnes of paint every seven years.",
     "n:step": "The Eiffel Tower has 1,665 steps from the ground to the top, but visitors can only climb the "
               "674 steps to the second floor; an elevator goes the rest of the way.",
     "visitors": "The Eiffel Tower gets about 6 to 7 million visitors a year, one of the most visited paid "
                 "monuments in the world, so book tickets online to skip the longest lines."},
    {"name": "the Statue of Liberty", "names": ["statue of liberty", "lady liberty"], "nouns": ["statue"],
     "tall": "The Statue of Liberty is 46 m (151 ft) from her feet to the tip of the torch, and 93 m (305 ft) "
             "from the ground including her pedestal. Her index finger alone is about 2.4 m (8 ft) long.",
     "old": "The Statue of Liberty was dedicated on October 28, 1886, so she's about 140 years old. France gave "
            "her to the United States to mark 100 years of American independence.",
     "took": "France built the Statue of Liberty from about 1875 to 1884, then shipped it to New York in about "
             "350 pieces in 1885, where it was put together on its pedestal by 1886.",
     "heavy": "The Statue of Liberty weighs about 225 tons (204 tonnes): 31 tons of copper skin, only about "
              "2.4 mm thick, over a 125-ton iron and steel frame designed by Gustave Eiffel's company.",
     "n:step": "It's 162 narrow spiral steps from the top of the pedestal up to the Statue of Liberty's crown, "
               "and crown tickets often sell out months ahead.",
     "visitors": "About 4 million people visit the Statue of Liberty each year, by ferry from Battery Park in "
                 "Manhattan or from Liberty State Park in New Jersey."},
    {"name": "the Taj Mahal", "names": ["taj mahal"], "nouns": ["mausoleum", "tomb", "monument"],
     "tall": "The Taj Mahal is about 73 m (240 ft) tall to the tip of its golden finial, and each of its four "
             "minarets is about 40 m (130 ft).",
     "old": "The Taj Mahal was built between about 1632 and 1653, so it's nearly 400 years old. Emperor Shah "
            "Jahan built it as a tomb for his wife Mumtaz Mahal.",
     "took": "The Taj Mahal took about 20 years to build: the main tomb was done by about 1643 and the whole "
             "complex by 1653, with some 20,000 workers and around 1,000 elephants hauling materials.",
     "visitors": "The Taj Mahal draws around 6 to 8 million visitors a year. Go at sunrise for the softest light "
                 "and smallest crowds, and remember it's closed on Fridays."},
    {"name": "the Great Wall of China", "names": ["great wall of china", "great wall", "chinese wall"],
     "nouns": ["wall"],
     "long": "All the sections of the Great Wall of China add up to about 21,000 km (13,000 miles), by a 2012 "
             "Chinese survey. The best-known Ming dynasty wall alone runs about 8,850 km (5,500 miles).",
     "tall": "The Great Wall is usually about 6 to 7 m (20 to 23 ft) high, rising to around 14 m (46 ft) in "
             "places, with watchtowers every few hundred meters along the Ming sections.",
     "wide": "Along the Ming sections, the top of the Great Wall is usually 4 to 5 m (13 to 16 ft) wide, enough "
             "for five horses or ten soldiers side by side.",
     "old": "The oldest parts of the Great Wall date from the 7th century BC, more than 2,600 years ago, but "
            "most of what visitors see today was built by the Ming dynasty between 1368 and 1644.",
     "took": "The Great Wall was built and rebuilt over about 2,000 years, from the 7th century BC to the 1600s; "
             "the Ming dynasty alone kept adding to it for some 200 years.",
     "visitors": "The Great Wall gets around 10 million visitors a year, most of them at Badaling, the section "
                 "closest to Beijing; Mutianyu is a quieter choice."},
    {"name": "Machu Picchu", "names": ["machu picchu", "machu pichu"], "nouns": ["site", "citadel", "ruins"],
     "tall": "Machu Picchu sits about 2,430 m (7,970 ft) above sea level, on a ridge high above the Urubamba "
             "River. That's lower than Cusco, at about 3,400 m, so many visitors acclimatize there first.",
     "old": "Machu Picchu was built around 1450 for the Inca emperor Pachacuti, so it's nearly 600 years old. "
            "It was abandoned about a century later and became world famous after Hiram Bingham's visit in 1911.",
     "far": "Machu Picchu is about 80 km (50 miles) northwest of Cusco. The train to Aguas Calientes takes about "
            "3 to 4 hours, then a bus climbs to the site in about 25 minutes, or you can hike the 4-day Inca Trail.",
     "visitors": "Machu Picchu gets over a million visitors a year, and Peru limits daily entry tickets, so book "
                 "weeks ahead for the dry season from May to September."},
    {"name": "the Colosseum", "names": ["colosseum", "coliseum", "roman colosseum", "flavian amphitheatre",
                                        "flavian amphitheater"], "nouns": ["amphitheater", "amphitheatre", "arena"],
     "tall": "The Colosseum stands about 48 m (157 ft) tall, about as high as a 15-story building, with three "
             "levels of arches topped by a solid upper wall.",
     "big": "The Colosseum is an oval about 189 m (620 ft) long and 156 m (513 ft) wide, the largest "
            "amphitheater ever built, around an arena floor of about 87 by 55 m.",
     "old": "The Colosseum was finished in AD 80 under Emperor Titus, so it's nearly 2,000 years old. Work began "
            "under his father Vespasian around AD 70 to 72.",
     "took": "Building the Colosseum took about 8 to 10 years, from around AD 70 to AD 80, with thousands of "
             "workers, many of them enslaved prisoners of war.",
     "capacity": "The Colosseum held about 50,000 spectators, and some estimates go up to 80,000. Its 80 "
                 "numbered entrances let the whole crowd in and out quickly.",
     "visitors": "The Colosseum gets more than 7 million visitors a year, so book a timed ticket ahead, "
                 "especially in summer."},
    {"name": "the Great Pyramid of Giza", "names": ["great pyramid of giza", "great pyramid", "pyramid of giza",
                                                    "pyramids of giza", "great pyramids", "giza pyramids",
                                                    "egyptian pyramids", "pyramids of egypt", "pyramid of khufu",
                                                    "khufu pyramid", "pyramids"],
     "nouns": ["pyramid", "pyramids"], "plural": True,
     "tall": "The Great Pyramid of Giza was about 146 m (481 ft) tall when it was built and is about 138 m "
             "(455 ft) today, after losing its tip and smooth outer casing. It was the tallest human-made "
             "structure for nearly 4,000 years.",
     "old": "The Great Pyramid was built around 2560 BC for the pharaoh Khufu, so it's about 4,500 years old, the "
            "oldest of the Seven Wonders of the Ancient World and the only one still standing.",
     "took": "The Great Pyramid probably took about 20 years to build, by a workforce of perhaps 20,000 to "
             "30,000 paid laborers, not slaves, working in rotating crews.",
     "heavy": "The Great Pyramid weighs about 6 million tonnes, built from about 2.3 million stone blocks that "
              "average around 2.5 tonnes each; some granite blocks inside weigh over 50 tonnes.",
     "big": "Each side of the Great Pyramid's base is about 230 m (756 ft) long, so it covers about 5.3 hectares "
            "(13 acres), roughly seven soccer fields.",
     "n:block": "The Great Pyramid is made of about 2.3 million stone blocks, averaging around 2.5 tonnes each."},
    {"name": "the Great Sphinx", "names": ["great sphinx", "great sphinx of giza", "sphinx of giza"],
     "nouns": ["sphinx", "statue"],
     "tall": "The Great Sphinx is about 20 m (66 ft) tall and 73 m (240 ft) long, carved out of a single ridge "
             "of limestone.",
     "old": "The Great Sphinx was most likely carved around 2500 BC for the pharaoh Khafre, so it's about 4,500 "
            "years old."},
    {"name": "Stonehenge", "names": ["stonehenge"], "nouns": ["monument", "stones", "circle"],
     "old": "Stonehenge is about 5,000 years old: building began with a circular ditch around 3000 BC, and the "
            "big sarsen stones were raised around 2500 BC.",
     "tall": "Stonehenge's tallest stones stand about 7 m (24 ft) above the ground, with more buried below; the "
             "typical sarsens are about 4 m (13 ft) tall.",
     "heavy": "The big sarsen stones at Stonehenge weigh about 25 tonnes on average, and the smaller bluestones, "
              "2 to 5 tonnes each, were hauled about 240 km (150 miles) from the Preseli Hills in Wales.",
     "took": "Stonehenge was built in stages over roughly 1,500 years, from about 3000 BC to 1500 BC."},
    {"name": "Big Ben", "names": ["big ben", "elizabeth tower"], "nouns": ["tower", "clock tower", "bell"],
     "tall": "The Elizabeth Tower, home of Big Ben, is 96 m (316 ft) tall. Big Ben itself is the great bell "
             "inside, which weighs about 13.7 tonnes.",
     "old": "Big Ben first rang in 1859, when the clock tower was finished, so it's over 165 years old. The tower "
            "was renamed Elizabeth Tower in 2012 for Queen Elizabeth II's Diamond Jubilee.",
     "heavy": "Big Ben, the great bell in the Elizabeth Tower, weighs about 13.7 tonnes, and the hammer that "
              "strikes it weighs about 200 kg.",
     "n:step": "There are 334 steps up to the belfry of the Elizabeth Tower, where Big Ben hangs."},
    {"name": "the Leaning Tower of Pisa", "names": ["leaning tower of pisa", "tower of pisa", "leaning tower",
                                                    "pisa tower"], "nouns": ["tower"],
     "tall": "The Leaning Tower of Pisa is about 56 m (183 ft) tall on its high side and 55.9 m on its low side, "
             "and it leans about 4 degrees, so its top sits about 3.9 m (13 ft) off center.",
     "old": "Work on the Leaning Tower of Pisa began in 1173 and it was finished around 1372, so its oldest part "
            "is over 850 years old. It started leaning within five years, once the third floor went up on soft ground.",
     "took": "The Leaning Tower took about 199 years to finish, from 1173 to 1372, partly because wars halted the "
             "work for nearly a century, which let the soil settle and probably kept it from toppling.",
     "n:step": "The Leaning Tower of Pisa has about 294 steps to the top, and climbing it you can feel the lean "
               "as the stairs tilt."},
    {"name": "the Acropolis", "names": ["acropolis", "acropolis of athens", "parthenon"],
     "nouns": ["temple", "hill"],
     "old": "The Parthenon on the Acropolis was built from 447 to 432 BC, so it's about 2,450 years old; people "
            "were living on the rock thousands of years before that.",
     "tall": "The Acropolis is a rocky hill about 150 m (490 ft) above sea level, rising about 70 m (230 ft) over "
             "Athens. The Parthenon's columns are about 10.4 m (34 ft) tall."},
    {"name": "the Sagrada Familia", "names": ["sagrada familia", "sagrada família", "la sagrada familia"],
     "nouns": ["church", "basilica", "cathedral"],
     "tall": "The Sagrada Familia is designed to reach 172.5 m (566 ft) with its central Tower of Jesus Christ, "
             "which makes it the tallest church in the world; Gaudi kept it just below Barcelona's Montjuic hill.",
     "old": "The Sagrada Familia was begun in 1882, and Antoni Gaudi took over in 1883 and worked on it until he "
            "died in 1926. It's still being finished more than 140 years later, paid for by visitors' tickets.",
     "took": "The Sagrada Familia has been under construction since 1882, more than 140 years; builders aimed to "
             "finish the main towers around 2026, the centenary of Gaudi's death, with decorative work into the 2030s."},
    {"name": "Christ the Redeemer", "names": ["christ the redeemer", "cristo redentor", "christ redeemer"],
     "nouns": ["statue"],
     "tall": "Christ the Redeemer is 30 m (98 ft) tall on an 8 m (26 ft) pedestal, and its arms stretch 28 m "
             "(92 ft) across. It stands on Corcovado mountain, about 700 m (2,300 ft) above Rio.",
     "old": "Christ the Redeemer was finished in 1931 after nine years of work, so it's over 90 years old.",
     "heavy": "Christ the Redeemer weighs about 635 tonnes. It's made of reinforced concrete covered in "
              "thousands of small triangular soapstone tiles.",
     "wide": "Christ the Redeemer's outstretched arms span about 28 m (92 ft), nearly as wide as the statue is "
             "tall."},
    {"name": "the Sydney Opera House", "names": ["sydney opera house"],
     "nouns": ["opera house", "building"],
     "old": "The Sydney Opera House opened in 1973 after 14 years of building, so it's over 50 years old, and "
            "it's been a UNESCO World Heritage Site since 2007.",
     "tall": "The Sydney Opera House's highest roof shell rises 67 m (220 ft) above sea level, and its roofs are "
             "covered in more than a million cream and white tiles.",
     "took": "The Sydney Opera House took 14 years to build, from 1959 to 1973, ten years longer than planned, "
             "and it cost about 102 million Australian dollars against an estimate of 7 million.",
     "cost": "The Sydney Opera House cost about 102 million Australian dollars, more than 14 times the first "
             "estimate of 7 million, and it was paid off largely by a state lottery.",
     "visitors": "The Sydney Opera House gets more than 10 million visitors a year and hosts around 1,800 "
                 "performances."},
    {"name": "the Golden Gate Bridge", "names": ["golden gate bridge", "golden gate"], "nouns": ["bridge"],
     "long": "The Golden Gate Bridge is about 2.7 km (1.7 miles) long, with a main span of 1,280 m (4,200 ft) "
             "between its towers, the longest in the world when it opened in 1937.",
     "tall": "The Golden Gate Bridge's towers rise 227 m (746 ft) above the water, and the roadway runs about "
             "67 m (220 ft) above the bay.",
     "wide": "The Golden Gate Bridge is about 27 m (90 ft) wide, with six lanes of traffic plus walkways for "
             "people and bikes.",
     "old": "The Golden Gate Bridge opened on May 27, 1937, so it's nearly 90 years old. Building it took just "
            "over four years.",
     "took": "Building the Golden Gate Bridge took just over four years, from January 1933 to April 1937, and it "
             "opened to the public in May 1937.",
     "cost": "The Golden Gate Bridge cost about $35 million to build in the 1930s, paid for with bonds that "
             "were finally paid off from tolls in 1971."},
    {"name": "Mount Rushmore", "names": ["mount rushmore", "mt rushmore", "rushmore"],
     "nouns": ["monument", "memorial", "sculpture", "carving"],
     "tall": "Each president's face on Mount Rushmore is about 18 m (60 ft) tall, and the noses alone are about "
             "6 m (20 ft) long.",
     "old": "Mount Rushmore was carved between 1927 and 1941, so it's over 80 years old. About 400 workers "
            "blasted away some 450,000 tons of rock.",
     "took": "Carving Mount Rushmore took 14 years, from 1927 to 1941; sculptor Gutzon Borglum died months "
             "before it was declared finished, and his son Lincoln completed the work."},
    {"name": "the White House", "names": ["white house"], "nouns": ["house", "building"],
     "n:room": "The White House has 132 rooms and 35 bathrooms on 6 levels, plus 412 doors, 147 windows and "
               "28 fireplaces.",
     "old": "Construction of the White House began in 1792 and John Adams moved in in 1800, so it's over 220 "
            "years old; it was rebuilt after British troops burned it in 1814.",
     "big": "The White House has about 5,100 square meters (55,000 square feet) of floor space on 6 levels, set "
            "on 18 acres of grounds."},
    {"name": "the Empire State Building", "names": ["empire state building"],
     "nouns": ["building", "skyscraper"],
     "tall": "The Empire State Building is 381 m (1,250 ft) tall to its roof and 443 m (1,454 ft) with its "
             "antenna. It was the world's tallest building for nearly 40 years, from 1931 to 1970.",
     "n:floor": "The Empire State Building has 102 floors, with an open-air observation deck on the 86th floor "
                "and another on the 102nd.",
     "n:step": "There are 1,576 steps from the lobby to the Empire State Building's 86th floor, the course of "
               "the yearly Run-Up race.",
     "old": "The Empire State Building opened on May 1, 1931, so it's over 90 years old. It went up in just "
            "13 months.",
     "took": "The Empire State Building took just 13 months to build, from March 1930 to April 1931, at times "
             "rising more than four floors a week.",
     "visitors": "About 4 million people a year visit the Empire State Building's observatories."},
    {"name": "the Burj Khalifa", "names": ["burj khalifa", "burj dubai"], "nouns": ["building", "skyscraper",
                                                                                   "tower"],
     "tall": "The Burj Khalifa is 828 m (2,717 ft) tall, the tallest building in the world since 2010. Its "
             "highest observation deck is on the 148th floor, at 555 m (1,821 ft).",
     "n:floor": "The Burj Khalifa has 163 floors above ground, topped by a spire; the highest public deck is on "
                "the 148th floor.",
     "old": "The Burj Khalifa opened on January 4, 2010, after about six years of construction.",
     "took": "The Burj Khalifa took about six years to build, from January 2004 to its opening in January 2010, "
             "with up to 12,000 workers on site at a time.",
     "cost": "The Burj Khalifa cost about $1.5 billion to build."},
    {"name": "the Petronas Towers", "names": ["petronas towers", "petronas twin towers", "petronas tower"],
     "nouns": ["towers", "building", "buildings"], "plural": True,
     "tall": "The Petronas Twin Towers are 452 m (1,483 ft) tall with 88 floors each, the tallest buildings in "
             "the world from 1998 to 2004. A skybridge links them on the 41st and 42nd floors.",
     "old": "The Petronas Towers were completed in 1998 and officially opened in 1999."},
    {"name": "Angkor Wat", "names": ["angkor wat", "angkor"], "nouns": ["temple"],
     "big": "Angkor Wat covers about 162 hectares (400 acres), making it the largest religious monument in the "
            "world, and it's ringed by a moat about 190 m (620 ft) wide.",
     "old": "Angkor Wat was built in the early 1100s by the Khmer king Suryavarman II, so it's about 900 years "
            "old. It began as a Hindu temple to Vishnu and later became Buddhist.",
     "tall": "Angkor Wat's central tower rises about 65 m (213 ft) above the ground.",
     "took": "Angkor Wat took roughly 30 to 35 years to build, in the first half of the 1100s."},
    {"name": "the Forbidden City", "names": ["forbidden city", "palace museum"], "nouns": ["palace"],
     "n:room": "The Forbidden City has about 980 buildings with close to 9,000 rooms; legend says 9,999, just "
               "short of the 10,000 rooms of heaven.",
     "big": "The Forbidden City covers about 72 hectares (180 acres), the largest palace complex in the world, "
            "inside 10 m (33 ft) walls and a 52 m (170 ft) wide moat.",
     "old": "The Forbidden City was built from 1406 to 1420, so it's over 600 years old, and it was home to 24 "
            "Ming and Qing emperors until 1912.",
     "took": "Building the Forbidden City took about 14 years, from 1406 to 1420, with some 100,000 craftsmen "
             "and up to a million laborers."},
    {"name": "the Terracotta Army", "names": ["terracotta army", "terracotta warriors", "terra cotta army",
                                              "terra cotta warriors", "terracotta soldiers"],
     "nouns": ["army", "warriors", "soldiers", "statues"], "plural": True,
     "n:soldier": "The Terracotta Army has about 8,000 soldiers, plus 130 chariots with 520 horses and 150 "
                  "cavalry horses, and no two faces are exactly alike.",
     "old": "The Terracotta Army was made around 210 BC for China's first emperor, Qin Shi Huang, so it's about "
            "2,200 years old. Farmers digging a well found it in 1974.",
     "tall": "The terracotta soldiers are life-size or a little larger, about 1.75 to 2 m (5 ft 9 in to 6 ft "
             "7 in) tall depending on their rank."},
    {"name": "Chichen Itza", "names": ["chichen itza", "chichén itzá", "chichen itzá"],
     "nouns": ["pyramid", "temple", "ruins"],
     "tall": "El Castillo, the main pyramid at Chichen Itza, is about 30 m (98 ft) tall including the temple on "
             "top.",
     "n:step": "El Castillo at Chichen Itza has 365 steps, 91 on each of its four sides plus the top platform, "
               "one for each day of the year.",
     "old": "Chichen Itza was a major Maya city from about AD 600 to 1200, so its buildings are roughly 800 to "
            "1,400 years old."},
    {"name": "the Louvre", "names": ["louvre", "louvre museum", "musee du louvre"], "nouns": ["museum"],
     "big": "The Louvre is the largest art museum in the world, with about 73,000 square meters (782,000 square "
            "feet) of galleries; seeing everything would take weeks.",
     "n:work": "The Louvre displays about 35,000 works of art out of a collection of nearly 500,000 objects.",
     "visitors": "The Louvre gets about 9 million visitors a year, the most of any museum in the world, so book "
                 "a timed ticket and arrive at opening.",
     "old": "The Louvre began as a fortress around 1190, became a royal palace, and opened as a public museum in "
            "1793. Its glass pyramid entrance was added in 1989.",
     "tall": "The Louvre's glass pyramid entrance is 21.6 m (71 ft) tall, made of 673 glass panes."},
    {"name": "the Mona Lisa", "names": ["mona lisa", "la gioconda", "la joconde"], "nouns": ["painting"],
     "big": "The Mona Lisa is surprisingly small: 77 by 53 cm (30 by 21 in), painted in oil on a poplar wood "
            "panel, and it hangs behind bulletproof glass.",
     "old": "Leonardo da Vinci began the Mona Lisa around 1503 and kept working on it for years, so it's over "
            "500 years old.",
     "cost": "The Mona Lisa is considered priceless and can't be sold; for insurance in 1962 it was valued at "
             "$100 million, close to $1 billion in today's money."},
    {"name": "Notre-Dame", "names": ["notre dame", "notre dame cathedral", "notre dame de paris"],
     "nouns": ["cathedral", "church"],
     "tall": "Notre-Dame's two towers are 69 m (226 ft) tall, and its rebuilt spire reaches 96 m (315 ft).",
     "old": "Notre-Dame was built from 1163 to about 1345, so it's over 850 years old. After the 2019 fire it "
            "reopened in December 2024.",
     "took": "Building Notre-Dame took nearly 200 years, from 1163 to about 1345; restoring it after the 2019 "
             "fire took just over five years."},
    {"name": "the Arc de Triomphe", "names": ["arc de triomphe", "arc de triumph", "arch of triumph"],
     "nouns": ["arch", "monument"],
     "tall": "The Arc de Triomphe is 50 m (164 ft) tall and 45 m (148 ft) wide, and 284 steps lead up to its "
             "rooftop terrace.",
     "old": "Napoleon ordered the Arc de Triomphe in 1806 after his victory at Austerlitz, and it was finished "
            "in 1836.",
     "n:step": "There are 284 steps up to the Arc de Triomphe's rooftop terrace, with views down the "
               "Champs-Elysees."},
    {"name": "the Brandenburg Gate", "names": ["brandenburg gate", "brandenburger tor"], "nouns": ["gate"],
     "tall": "The Brandenburg Gate is about 26 m (85 ft) tall including the Quadriga, the four-horse chariot on "
             "top, and about 65 m (213 ft) wide.",
     "old": "The Brandenburg Gate was built from 1788 to 1791."},
    {"name": "the Berlin Wall", "names": ["berlin wall"], "nouns": ["wall"],
     "long": "The Berlin Wall ran about 155 km (96 miles) around West Berlin, about 43 km (27 miles) of it "
             "through the city between East and West Berlin.",
     "tall": "The Berlin Wall was about 3.6 m (12 ft) tall, made of concrete slabs, with a guarded death strip "
             "of watchtowers and floodlights behind it.",
     "old": "The Berlin Wall went up on August 13, 1961 and fell on November 9, 1989, so it stood for 28 years."},
    {"name": "Neuschwanstein Castle", "names": ["neuschwanstein", "neuschwanstein castle"], "nouns": ["castle"],
     "old": "King Ludwig II began Neuschwanstein Castle in 1869, and it opened to the public in 1886, weeks after "
            "his death; it was never fully finished.",
     "visitors": "Neuschwanstein gets about 1.4 million visitors a year, up to 6,000 a day in summer, so book "
                 "timed tickets ahead."},
    {"name": "the Kremlin", "names": ["kremlin", "moscow kremlin"], "nouns": ["fortress"],
     "old": "The Kremlin's red brick walls and towers were built from 1485 to 1495 by Italian architects, on a "
            "site fortified since at least the 1150s.",
     "big": "The Moscow Kremlin covers about 28 hectares (68 acres), inside walls about 2.2 km (1.4 miles) long "
            "with 20 towers."},
    {"name": "the Sistine Chapel", "names": ["sistine chapel"], "nouns": ["chapel"],
     "big": "The Sistine Chapel is about 40 m (134 ft) long, 13 m (44 ft) wide and 20 m (68 ft) high, said to "
            "match the measurements of Solomon's Temple.",
     "old": "The Sistine Chapel was built from 1473 to 1481 for Pope Sixtus IV, and Michelangelo painted its "
            "ceiling from 1508 to 1512.",
     "took": "Michelangelo spent about four years, from 1508 to 1512, painting the Sistine Chapel ceiling from "
             "scaffolding, and later another five on The Last Judgment wall."},
    {"name": "the Trevi Fountain", "names": ["trevi fountain", "fontana di trevi"], "nouns": ["fountain"],
     "big": "The Trevi Fountain is about 26 m (86 ft) tall and 49 m (161 ft) wide, the largest Baroque fountain "
            "in Rome.",
     "tall": "The Trevi Fountain is about 26 m (86 ft) tall and 49 m (161 ft) wide.",
     "old": "The Trevi Fountain was finished in 1762 after 30 years of work, at the end of an aqueduct first "
            "built in 19 BC.",
     "n:coin": "About 3,000 euros in coins are thrown into the Trevi Fountain every day, over a million euros a "
               "year, and the money goes to the charity Caritas."},
    {"name": "Tower Bridge", "names": ["tower bridge"], "nouns": ["bridge"],
     "long": "Tower Bridge is 244 m (801 ft) long, and its road lifts open to let tall ships pass about 800 "
             "times a year.",
     "tall": "Tower Bridge's two towers are 65 m (213 ft) tall, joined by high-level walkways 42 m (138 ft) "
             "above the Thames.",
     "old": "Tower Bridge opened in 1894 after eight years of building, so it's over 130 years old."},
    {"name": "the London Eye", "names": ["london eye", "millennium wheel"], "nouns": ["wheel"],
     "tall": "The London Eye is 135 m (443 ft) tall, and one full turn in its 32 glass capsules takes about "
             "30 minutes.",
     "old": "The London Eye opened in 2000 for the millennium; it was meant to stay for only five years."},
    {"name": "the Space Needle", "names": ["space needle"], "nouns": ["tower"],
     "tall": "The Space Needle is 184 m (605 ft) tall, and its observation deck is at 160 m (520 ft); the "
             "elevator gets there in about 41 seconds.",
     "old": "The Space Needle was built for the 1962 Seattle World's Fair in just 400 days."},
    {"name": "the Gateway Arch", "names": ["gateway arch", "st louis arch", "saint louis arch"],
     "nouns": ["arch"],
     "tall": "The Gateway Arch is 192 m (630 ft) tall and exactly as wide at its base, the tallest arch in the "
             "world.",
     "old": "The Gateway Arch was finished in 1965 and opened to visitors in 1967."},
    {"name": "Alcatraz", "names": ["alcatraz", "alcatraz island"], "nouns": ["prison", "island"],
     "far": "Alcatraz is about 2 km (1.25 miles) off San Francisco's waterfront, a 15-minute ferry ride from "
            "Pier 33.",
     "old": "Alcatraz was a federal prison from 1934 to 1963, and an army fort and military prison before that.",
     "n:inmate": "Alcatraz held about 1,500 prisoners in its 29 years as a federal prison, rarely more than "
                 "about 300 at a time."},
    {"name": "the CN Tower", "names": ["cn tower"], "nouns": ["tower"],
     "tall": "The CN Tower is 553 m (1,815 ft) tall, the world's tallest free-standing structure from 1976 until "
             "the Burj Khalifa passed it in 2007.",
     "old": "The CN Tower was finished in 1976, so it's about 50 years old.",
     "n:step": "The CN Tower's stairs have 1,776 steps, which charity climbers race up every year."},
    {"name": "the Panama Canal", "names": ["panama canal"], "nouns": ["canal"],
     "long": "The Panama Canal is about 82 km (51 miles) long, and a ship takes about 8 to 10 hours to go "
             "through, lifted 26 m (85 ft) by locks up to Gatun Lake and back down.",
     "old": "The Panama Canal opened on August 15, 1914, so it's over 110 years old.",
     "took": "The United States built the Panama Canal in about 10 years, from 1904 to 1914, after a French "
             "attempt in the 1880s failed; tens of thousands of workers died across both efforts.",
     "n:ship": "About 13,000 to 14,000 ships pass through the Panama Canal each year."},
    {"name": "the Suez Canal", "names": ["suez canal"], "nouns": ["canal"],
     "long": "The Suez Canal is about 193 km (120 miles) long, linking the Mediterranean and the Red Sea with no "
             "locks; a crossing takes about 12 to 16 hours.",
     "old": "The Suez Canal opened on November 17, 1869, after 10 years of construction.",
     "took": "Building the Suez Canal took about 10 years, from 1859 to 1869.",
     "n:ship": "Around 20,000 ships a year normally use the Suez Canal, carrying about 12% of world trade."},
    {"name": "Hagia Sophia", "names": ["hagia sophia", "aya sofya", "ayasofya"], "nouns": ["mosque", "church"],
     "old": "Hagia Sophia was built in under six years, from 532 to 537, for the emperor Justinian, so it's "
            "nearly 1,500 years old.",
     "tall": "Hagia Sophia's dome rises about 55 m (180 ft) above the floor and is about 31 m (102 ft) across."},
    {"name": "the Blue Mosque", "names": ["blue mosque", "sultan ahmed mosque"], "nouns": ["mosque"],
     "old": "The Blue Mosque, or Sultan Ahmed Mosque, was built from 1609 to 1616.",
     "n:minaret": "The Blue Mosque has six minarets, and its interior is covered in more than 20,000 handmade "
                  "Iznik tiles."},
    {"name": "Tokyo Skytree", "names": ["tokyo skytree", "skytree", "tokyo sky tree"], "nouns": ["tower"],
     "tall": "Tokyo Skytree is 634 m (2,080 ft) tall, the tallest tower in the world, with decks at 350 m and "
             "450 m.",
     "old": "Tokyo Skytree opened in May 2012."},
    {"name": "One World Trade Center", "names": ["one world trade center", "freedom tower",
                                                 "one world trade centre", "1 world trade center"],
     "nouns": ["building", "tower", "skyscraper"],
     "tall": "One World Trade Center is 541 m (1,776 ft) tall, a height chosen for the year of American "
             "independence, the tallest building in the Western Hemisphere.",
     "old": "One World Trade Center opened in November 2014."},
    {"name": "the Danyang-Kunshan Grand Bridge", "names": ["danyang kunshan grand bridge", "danyang kunshan bridge"],
     "nouns": ["bridge", "viaduct"],
     "long": "The Danyang-Kunshan Grand Bridge is about 164 km (102 miles) long, a viaduct carrying the "
             "Beijing-Shanghai high-speed railway, and it was finished in 2010 after about four years of work.",
     "old": "The Danyang-Kunshan Grand Bridge was finished in 2010 and opened with the Beijing-Shanghai "
            "high-speed railway in 2011."},
]
