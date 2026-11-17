"""Word origins for pybot/modules/word_origins.py: where a common word comes from, source word and its
meaning first. Keys are normalized (lowercase, no punctuation); ALIASES map other spellings to a key.
No ENTRIES list, so the knowledge module skips this file. Popular myths (salary paid in salt,
kangaroo meaning "I don't understand") are corrected rather than repeated."""

ORIGINS = {
    # Health, history and everyday words
    "quarantine": "Quarantine comes from the Italian quaranta giorni, 'forty days'. During the plague outbreaks of "
                  "the 1300s, ships arriving in Venice had to wait 40 days before anyone could come ashore, to make "
                  "sure no one aboard was sick.",
    "ok": "OK is short for 'oll korrect', a jokey way of spelling 'all correct'. Boston newspapers loved silly "
          "abbreviations in 1839, and this one spread nationwide in 1840, when backers of Martin Van Buren, whose "
          "nickname was Old Kinderhook, formed OK Clubs for his campaign.",
    "salary": "Salary comes from the Latin salarium, which is linked to sal, 'salt'. It probably meant an allowance "
              "paid to Roman soldiers or officials, perhaps for buying salt, though the popular story that they "
              "were paid in actual salt isn't proven.",
    "disaster": "Disaster comes from the Italian disastro, 'ill-starred': dis- means bad and astro means star. People "
                "once blamed great misfortunes on an unlucky position of the stars and planets.",
    "robot": "Robot comes from the Czech robota, 'forced labor'. Karel Capek used it for the artificial workers in "
             "his 1920 play R.U.R., on a suggestion from his brother Josef, and the word spread worldwide.",
    "alphabet": "Alphabet comes from alpha and beta, the first two letters of the Greek alphabet. The Greeks took "
                "them from the Phoenician letters aleph, 'ox', and beth, 'house'.",
    "hello": "Hello grew out of older shouts like 'hallo' and 'holla' used to get someone's attention, and appeared "
             "in print in the 1820s. It became the standard greeting thanks to the telephone: Thomas Edison pushed "
             "'hello' in 1877, while Alexander Graham Bell preferred 'ahoy'.",
    "goodbye": "Goodbye is a squeezed-together form of 'God be with ye', a farewell from the 1500s. Over time 'God' "
               "changed to 'good', to match greetings like 'good day' and 'good night'.",
    "nice": "Nice comes from the Latin nescius, 'not knowing' or 'ignorant'. In the 1300s it meant foolish, then "
            "fussy or precise, and only by the 1700s did it settle into today's 'pleasant' or 'kind'.",
    "clue": "Clue comes from clew, an old word for a ball of thread. In the Greek myth, Theseus unwound a ball of "
            "thread to find his way out of the Minotaur's labyrinth, so a clew came to mean anything that guides "
            "you to an answer.",
    "muscle": "Muscle comes from the Latin musculus, 'little mouse'. A muscle rippling under the skin reminded the "
              "Romans of a mouse moving.",
    "companion": "Companion comes from the Latin com, 'with', and panis, 'bread': a companion was someone you "
                 "shared your bread with.",
    "breakfast": "Breakfast means exactly what it says: the meal that breaks your overnight fast. English speakers "
                 "have used it since the 1400s.",
    "trivia": "Trivia comes from the Latin trivium, 'a place where three roads meet'. Crossroads were where people "
              "stopped to chat about everyday things, so trivial came to mean ordinary or unimportant.",
    "alarm": "Alarm comes from the Italian all'arme, 'to arms!', the cry soldiers used to call each other to "
             "grab their weapons.",
    "bankrupt": "Bankrupt comes from the Italian banca rotta, 'broken bench'. Moneylenders in Renaissance Italy did "
                "business at benches, and one who couldn't pay his debts was said to have a broken bench.",
    "lunatic": "Lunatic comes from the Latin luna, 'moon'. People once believed the changing phases of the moon "
               "could make someone mad.",
    "sinister": "Sinister is the Latin word for 'left'. The left side was thought unlucky by the Romans, so the word "
                "drifted toward meaning threatening or evil.",
    "silly": "Silly comes from the Old English saelig, which meant happy, blessed or lucky. It slid to innocent, "
             "then to pitiable, and by the 1500s to foolish.",
    "awful": "Awful originally meant 'full of awe': something so impressive it filled you with wonder or fear. "
             "Only later did it come to mean very bad.",
    "girl": "Girl first appeared in English around 1300, when it meant a child of either sex. Its earlier roots "
            "are unknown, and only later did it narrow to mean a young female.",
    "window": "Window comes from the Old Norse vindauga, 'wind eye': early houses had a hole in the roof or wall to "
              "let out smoke and let in air.",
    "school": "School comes from the Greek skhole, which meant 'leisure' or spare time. Free time was when people "
              "could discuss ideas and learn, so the word came to mean a place of learning.",
    "gymnasium": "Gymnasium comes from the Greek gymnazein, 'to train naked', from gymnos, 'naked', because athletes "
                 "in ancient Greece exercised without clothes.",
    "democracy": "Democracy comes from the Greek demos, 'the people', and kratos, 'power' or 'rule': rule by the "
                 "people. Athens set up the first known democracy around 508 BC.",
    "marathon": "Marathon is named after the Battle of Marathon in 490 BC. Legend says a messenger ran about 40 km "
                "(25 miles) from Marathon to Athens to announce the Greek victory, and the 1896 Olympics turned the "
                "story into a race, now 42.195 km (26.2 miles).",
    "trophy": "Trophy comes from the Greek tropaion, a monument of captured armor set up where the enemy had turned "
              "and fled; trope means 'a turning'.",
    "atlas": "Atlas comes from the Titan in Greek myth who held up the sky. The mapmaker Gerardus Mercator used the "
             "name for his 1595 book of maps, and since then any bound collection of maps has been an atlas.",
    "museum": "Museum comes from the Greek mouseion, a shrine to the Muses, the goddesses of the arts and learning.",
    "music": "Music comes from the Greek mousike, 'the art of the Muses', the goddesses who inspired poetry, song "
             "and learning.",
    "panic": "Panic comes from Pan, the Greek god of the wild. People believed his sudden shouts in lonely places "
             "caused the wild, groundless fear that took his name.",
    "echo": "Echo comes from a nymph in Greek myth who was cursed so she could only repeat the last words spoken to "
            "her.",
    "cereal": "Cereal comes from Ceres, the Roman goddess of farming and grain. Breakfast cereals took the name in "
              "the 1890s.",
    "volcano": "Volcano comes from Vulcan, the Roman god of fire and blacksmiths. Vulcano, a volcanic island near "
               "Sicily, was thought to be his forge.",
    "holiday": "Holiday comes from the Old English haligdaeg, 'holy day', because the first days off work were "
               "religious feast days.",
    "christmas": "Christmas comes from the Old English Cristes maesse, 'Christ's mass', the church service celebrating "
                 "the birth of Jesus. It was first written down in 1038.",
    "halloween": "Halloween is short for All Hallows' Eve, the evening before All Saints' Day on November 1; hallow "
                 "is an old word for a saint.",
    "easter": "Easter comes from the Old English Eastre. The monk Bede wrote in the 700s that the spring month was "
              "named after a goddess called Eostre, though historians still debate it.",
    "nickname": "Nickname began as 'an eke name', meaning an extra name (eke meant also). People heard 'a neke name', "
                "and the n moved over.",
    "apron": "Apron was originally 'a napron', from the French naperon, a small cloth. People heard 'an apron', and "
             "the n moved to the article.",
    "umpire": "Umpire was originally 'a noumpere', from the French nonper, 'not equal': a third person who wasn't on "
              "either side and could settle a dispute. 'A noumpere' was heard as 'an oumpere'.",
    "kindergarten": "Kindergarten is German for 'children's garden'. Friedrich Froebel coined it in 1840 for his "
                    "school, where he believed young children should grow like plants in a garden.",
    "computer": "Computer comes from the Latin computare, 'to count up'. From the 1600s it meant a person who did "
                "calculations, and only in the 1940s did it come to mean a machine.",

    # Science, nature and animals
    "astronaut": "Astronaut comes from the Greek astron, 'star', and nautes, 'sailor', so it means 'star sailor'.",
    "dinosaur": "Dinosaur was coined in 1842 by the British scientist Richard Owen, from the Greek deinos, 'terribly "
                "great', and sauros, 'lizard'.",
    "tsunami": "Tsunami is Japanese for 'harbor wave', from tsu, 'harbor', and nami, 'wave'. Fishermen far out at "
               "sea barely noticed the wave pass under them, then came home to find their harbor wrecked.",
    "typhoon": "Typhoon comes partly from the Cantonese tai fung, 'big wind', and partly from Typhon, a monster of "
               "storms in Greek myth, whose name reached Europe through Arabic and Persian.",
    "hurricane": "Hurricane comes from the Spanish huracan, borrowed from the Taino people of the Caribbean, whose "
                 "word for these storms was linked to a storm spirit.",
    "tornado": "Tornado probably comes from the Spanish tronada, 'thunderstorm', changed under the influence of "
               "tornar, 'to turn', because of the twisting wind.",
    "safari": "Safari is the Swahili word for 'journey', from the Arabic safar, 'travel'.",
    "jungle": "Jungle comes from the Hindi jangal, from the Sanskrit jangala, which meant dry, rough land. The "
              "British in India used it for wild, overgrown land, and it came to mean dense tropical forest.",
    "hippopotamus": "Hippopotamus comes from the Greek hippos, 'horse', and potamos, 'river': a 'river horse'.",
    "rhinoceros": "Rhinoceros comes from the Greek rhinos, 'nose', and keras, 'horn': a 'nose horn'.",
    "octopus": "Octopus comes from the Greek okto, 'eight', and pous, 'foot': 'eight-foot'. Because the word is "
               "Greek, the usual plural is octopuses rather than octopi.",
    "kangaroo": "Kangaroo comes from gangurru, a word in Guugu Yimithirr, an Aboriginal language of northern "
                "Queensland, recorded by Captain Cook's crew in 1770. The story that it means 'I don't understand' "
                "is a myth.",
    "penguin": "Penguin's origin is uncertain. It was first used in the 1500s for the great auk, a black-and-white "
               "North Atlantic bird, and may come from the Welsh pen gwyn, 'white head'.",
    "aardvark": "Aardvark is Afrikaans for 'earth pig', from aarde, 'earth', and vark, 'pig', because it digs burrows.",
    "porcupine": "Porcupine comes from the Old French porc espin, 'spiny pig'.",
    "giraffe": "Giraffe comes from the Arabic zarafa. Before that, English speakers called it a camelopard, as if it "
               "were part camel and part leopard.",
    "hamster": "Hamster comes from the German Hamster. In German it also became a verb, hamstern, 'to hoard', "
               "because hamsters stuff food into their cheek pouches to store it.",
    "poodle": "Poodle comes from the German Pudelhund, 'puddle dog', because poodles were bred to fetch ducks from "
              "the water.",
    "dachshund": "Dachshund is German for 'badger dog': its long, low body was bred to follow badgers into their "
                 "burrows.",
    "dandelion": "Dandelion comes from the French dent de lion, 'lion's tooth', after its jagged leaves.",
    "daisy": "Daisy comes from the Old English daeges eage, 'day's eye', because the flower opens at dawn and closes "
             "at night.",
    "pineapple": "Pineapple first meant a pine cone. When Europeans met the tropical fruit in the 1600s, it looked "
                 "like a giant pine cone, so the name moved over.",
    "alcohol": "Alcohol comes from the Arabic al-kuhl, the fine black powder used as eyeliner. Alchemists used it "
               "for any fine essence, and by the 1700s it meant the spirit in wine and beer.",
    "algebra": "Algebra comes from the Arabic al-jabr, 'the reunion of broken parts', from the title of a book the "
               "Persian mathematician al-Khwarizmi wrote around 820.",
    "algorithm": "Algorithm comes from the name of al-Khwarizmi, a Persian mathematician of the 800s, which was "
                 "written Algoritmi in Latin translations of his work.",
    "zero": "Zero comes from the Arabic sifr, 'empty', through the Italian zefiro. The idea of zero as a number came "
            "from Indian mathematicians, and sifr also gave English the word cipher.",

    # Food and drink
    "sandwich": "Sandwich is named after John Montagu, the 4th Earl of Sandwich, an English nobleman of the 1700s. "
                "The story goes that he asked for meat between two slices of bread so he could eat without leaving "
                "his card game.",
    "ketchup": "Ketchup probably comes from the Hokkien Chinese ke-tsiap, a fermented fish sauce. British traders "
               "brought the idea home in the 1600s and made it with mushrooms or walnuts, and tomato ketchup took "
               "over in the US in the 1800s.",
    "pizza": "Pizza is an Italian word first written down in 997 in Gaeta, southern Italy. Its roots aren't certain: "
             "it may come from a Germanic word for a bite or mouthful, or from the Latin pinsa, a pressed flatbread.",
    "hamburger": "Hamburger comes from Hamburg, Germany, not from ham: German immigrants brought the 'Hamburg steak' "
                 "of seasoned ground beef to the US in the 1800s. Burger was later clipped off and used for any kind.",
    "hot dog": "Hot dog was American college slang by the 1890s, a joke that cheap sausages might be made of dog "
               "meat. The sausages themselves are called frankfurters after Frankfurt, and wieners after Vienna "
               "(Wien).",
    "avocado": "Avocado comes from the Aztec Nahuatl word ahuacatl. The Spanish turned it into aguacate, and English "
               "speakers changed it to avocado, which sounded like the Spanish word for a lawyer.",
    "chocolate": "Chocolate comes from Nahuatl, the language of the Aztecs, through the Spanish chocolate. It's often "
                 "traced to xocolatl, 'bitter water', though linguists still debate the exact source.",
    "tomato": "Tomato comes from the Aztec Nahuatl word tomatl, which the Spanish turned into tomate in the 1500s.",
    "banana": "Banana came into English through Spanish and Portuguese from a West African language, probably Wolof, "
              "in the late 1500s.",
    "orange": "Orange comes from the Sanskrit naranga, through Persian narang, Arabic naranj and Spanish naranja. In "
              "English 'a norange' became 'an orange', and the fruit gave its name to the color around 1500.",
    "coffee": "Coffee comes from the Arabic qahwa, which became kahve in Turkish and koffie in Dutch before reaching "
              "English around 1600.",
    "tea": "Tea comes from Chinese. Te, from the Min dialect of the Fujian coast, spread by sea with Dutch traders to "
           "give tea, while cha, from Mandarin and Cantonese, spread over land to give chai.",
    "sugar": "Sugar comes from the Sanskrit sharkara, 'gravel' or 'ground sugar', which passed through Persian "
             "shakar, Arabic sukkar and medieval Latin before reaching English.",
    "candy": "Candy comes from the Arabic qandi, from the Persian qand, 'cane sugar', and before that the Sanskrit "
             "khanda, 'a piece of sugar'.",
    "cappuccino": "Cappuccino is named after the Capuchin friars, whose brown hooded robes matched the color of "
                  "coffee mixed with milk; cappuccio is Italian for hood.",
    "espresso": "Espresso is Italian for 'pressed out', because hot water is forced through tightly packed coffee; "
                "it also hints at 'made expressly', just for you.",
    "broccoli": "Broccoli is the Italian plural of broccolo, 'little shoot' or 'cabbage sprout', from brocco, a "
                "shoot or stalk.",
    "spaghetti": "Spaghetti is Italian for 'little strings', from spago, 'string' or 'twine'.",
    "vanilla": "Vanilla comes from the Spanish vainilla, 'little pod', from vaina, 'sheath', after the long seed pods "
               "of the vanilla orchid.",
    "sushi": "Sushi comes from an old Japanese word meaning 'sour-tasting', because of the vinegared rice. Sushi "
             "began as fish preserved in fermented rice.",
    "cookie": "Cookie comes from the Dutch koekje, 'little cake'. Dutch settlers brought the word to New Amsterdam, "
              "now New York.",
    "biscuit": "Biscuit comes from the Old French bescuit, from the Latin bis coctus, 'twice cooked', because early "
               "biscuits were baked twice to keep them dry and long-lasting.",
    "pretzel": "Pretzel comes from the German Brezel, from the Latin bracchium, 'arm', because the twisted shape "
               "looks like folded arms.",
    "noodle": "Noodle comes from the German Nudel, and has been used in English since the 1770s.",

    # Clothing, objects and named after people
    "jeans": "Jeans are named after Genoa, Italy, called Genes in French, where a sturdy cotton cloth for sailors "
             "was made. Denim comes from serge de Nimes, a fabric from Nimes, France, and Levi Strauss and Jacob "
             "Davis patented riveted jeans in 1873.",
    "denim": "Denim comes from the French serge de Nimes, a sturdy fabric from the town of Nimes in southern France.",
    "shampoo": "Shampoo comes from the Hindi champo, 'press' or 'massage', a head massage with oils. Sake Dean "
               "Mahomed brought shampooing to England when he opened a bath house in Brighton in 1814.",
    "pajamas": "Pajamas comes from the Hindi and Urdu pajama, from the Persian pay, 'leg', and jama, 'garment': loose "
               "trousers that British people in India adopted for sleeping.",
    "bungalow": "Bungalow comes from the Hindi bangla, 'in the Bengal style', a low, one-story house with a veranda.",
    "cardigan": "Cardigan is named after the 7th Earl of Cardigan, the British officer who led the Charge of the "
                "Light Brigade in 1854 and wore a knitted wool waistcoat.",
    "sideburns": "Sideburns come from Ambrose Burnside, a Union general in the American Civil War known for his huge "
                 "side whiskers. People called them burnsides, later flipped to sideburns.",
    "teddy bear": "The teddy bear is named after President Theodore 'Teddy' Roosevelt, who refused to shoot a tied-up "
                  "bear on a hunting trip in 1902. A cartoon of the story inspired a toy maker to sell 'Teddy's bear'.",
    "jumbo": "Jumbo comes from Jumbo, a huge African elephant at the London Zoo who was sold to P. T. Barnum's "
             "circus in 1882 and became so famous that his name came to mean anything extra large.",
    "boycott": "Boycott comes from Captain Charles Boycott, a land agent in Ireland whom the whole community refused "
               "to work for or trade with in 1880, during protests over high rents.",
    "saxophone": "The saxophone is named after Adolphe Sax, the Belgian instrument maker who invented it in the 1840s.",
    "diesel": "Diesel is named after Rudolf Diesel, the German engineer who invented the diesel engine in the 1890s.",
    "braille": "Braille is named after Louis Braille, a French boy blinded in an accident, who invented the raised-dot "
               "reading system in 1824, when he was only 15.",
    "bluetooth": "Bluetooth is named after Harald 'Bluetooth' Gormsson, a Danish king of the 900s who united Denmark "
                 "and Norway, just as the technology unites devices. Its logo combines the runes for his initials, H "
                 "and B.",
    "piano": "Piano is short for pianoforte, Italian for 'soft-loud', because, unlike the harpsichord, it could play "
             "both quietly and loudly. Bartolomeo Cristofori invented it in Italy around 1700.",
    "guitar": "Guitar comes from the Spanish guitarra, from the Arabic qitara, from the Greek kithara, a kind of lyre.",
    "karaoke": "Karaoke is Japanese for 'empty orchestra', from kara, 'empty', and okesutora, 'orchestra': the music "
               "plays without a singer.",
    "karate": "Karate is Japanese for 'empty hand', from kara, 'empty', and te, 'hand', because it's fought without "
              "weapons.",
    "origami": "Origami is Japanese for 'folding paper', from ori, 'folding', and kami, 'paper'.",
    "tycoon": "Tycoon comes from the Japanese taikun, 'great lord', a title foreigners used for the shogun. Abraham "
              "Lincoln's aides jokingly called him the Tycoon, and it came to mean a powerful business leader.",
    "emoji": "Emoji comes from the Japanese e, 'picture', and moji, 'character'; it isn't related to 'emotion'. "
             "Shigetaka Kurita designed the first popular set for Japanese phones in 1999.",

    # Technology
    "telephone": "Telephone comes from the Greek tele, 'far', and phone, 'voice' or 'sound': a voice from far away.",
    "television": "Television mixes the Greek tele, 'far', with the Latin visio, 'sight': seeing from far away. The "
                  "word was coined in 1900, before working TVs existed.",
    "photograph": "Photograph comes from the Greek phos, 'light', and graphe, 'drawing': drawing with light. The "
                  "scientist John Herschel popularized it in 1839.",
    "internet": "Internet is short for internetwork, inter- meaning 'between', because it links many separate "
                "computer networks. The word first appeared in a 1974 paper by Vint Cerf and his colleagues.",
    "wifi": "Wi-Fi doesn't really stand for anything. A branding firm coined it in 1999 as a catchy name that echoes "
            "hi-fi, and the 'wireless fidelity' explanation came later.",
    "google": "Google comes from googol, the number 1 followed by 100 zeros, a name invented in 1920 by the 9-year-old "
              "nephew of the mathematician Edward Kasner. Google's founders misspelled it when naming the company in "
              "1997.",
    "laser": "Laser started as an acronym for Light Amplification by Stimulated Emission of Radiation, coined in the "
             "late 1950s; the first working laser was built in 1960.",
    "radar": "Radar is an acronym for RAdio Detection And Ranging, coined by the US Navy in 1940. It reads the same "
             "backwards, as a palindrome.",
    "scuba": "Scuba is an acronym for Self-Contained Underwater Breathing Apparatus, coined in 1952.",
    "bug": "Calling a glitch a bug is older than computers: Thomas Edison wrote about bugs in his inventions in "
           "the 1870s. The famous moth came later, in 1947, when operators of the Harvard Mark II pulled one "
           "out of a relay and taped it into their logbook as the first actual bug found.",
    "spam": "Spam for junk messages comes from a 1970 Monty Python sketch in which a group of Vikings sing 'Spam, "
            "Spam, Spam' until no one can hear anything else. Early internet users borrowed it for messages that "
            "drown out everything.",
    "podcast": "Podcast blends iPod and broadcast. The journalist Ben Hammersley coined it in The Guardian in 2004.",
    "blog": "Blog is short for weblog, a 'log' or diary kept on the web. In 1999 Peter Merholz jokingly split weblog "
            "into 'we blog', and the short form stuck.",
    "selfie": "Selfie is Australian slang, first seen on an Australian online forum in 2002, and it was the Oxford "
              "Dictionaries word of the year in 2013.",
    "hashtag": "Hashtag joins hash, a name for the # sign, and tag, a label. Chris Messina suggested using # to group "
               "posts on Twitter in 2007.",
    "meme": "Meme was coined by the biologist Richard Dawkins in his 1976 book The Selfish Gene, from the Greek "
            "mimema, 'something imitated', shortened to rhyme with gene.",
    "nerd": "Nerd first appeared in Dr. Seuss's 1950 book If I Ran the Zoo as the name of a creature, and by 1951 it "
            "was slang for a dull or studious person.",
    "zombie": "Zombie comes from the Haitian Creole zonbi, which probably goes back to nzambi, 'spirit' or 'god', in "
              "the Kongo languages of Central Africa.",

    # Days and months
    "days of the week": "The English days are named after the Sun, the Moon and gods: Sunday is the Sun's day, "
                        "Monday the Moon's, Tuesday Tiw's (a Germanic war god), Wednesday Woden's (Odin), Thursday "
                        "Thor's, Friday Frigg's (Odin's wife), and Saturday Saturn's, the Roman god.",
    "sunday": "Sunday is the 'Sun's day', from the Old English sunnandaeg, a translation of the Latin dies solis.",
    "monday": "Monday is the 'Moon's day', from the Old English monandaeg, a translation of the Latin dies lunae.",
    "tuesday": "Tuesday is named after Tiw, or Tyr, the Germanic and Norse god of war; the Romans gave the same day "
               "to Mars, their war god.",
    "wednesday": "Wednesday is 'Woden's day', named after Woden, or Odin, the chief god in Germanic and Norse myth. "
                 "The d is left over from the old pronunciation.",
    "thursday": "Thursday is 'Thor's day', named after the Norse god of thunder.",
    "friday": "Friday is named after Frigg, the wife of Odin in Norse myth, a goddess of love and marriage.",
    "saturday": "Saturday is 'Saturn's day', named after the Roman god Saturn, the only English weekday that keeps a "
                "Roman name.",
    "months": "The month names come from Rome: January from Janus, god of doorways; February from Februa, a "
              "purification festival; March from Mars; May from the goddess Maia; June from Juno; July from Julius "
              "Caesar; August from Augustus. September to December mean seventh to tenth, from when the year began "
              "in March.",
    "january": "January is named after Janus, the two-faced Roman god of doorways and beginnings, who looks back at "
               "the old year and forward to the new.",
    "february": "February comes from Februa, a Roman festival of purification held in the middle of the month.",
    "march": "March is named after Mars, the Roman god of war; it was the first month of the early Roman year, when "
             "armies set out on campaigns.",
    "april": "April comes from the Latin Aprilis. Its origin isn't certain, but it's often linked to aperire, 'to "
             "open', for the spring buds opening.",
    "may": "May is named after Maia, a Roman goddess of growth and spring.",
    "june": "June is named after Juno, the Roman queen of the gods and goddess of marriage.",
    "july": "July is named after Julius Caesar, who was born in that month and reformed the Roman calendar.",
    "august": "August is named after Augustus, the first Roman emperor, in 8 BC.",
    "september": "September comes from the Latin septem, 'seven': it was the seventh month when the Roman year began "
                 "in March. October, November and December likewise mean eighth, ninth and tenth.",
    "october": "October comes from the Latin octo, 'eight': it was the eighth month when the Roman year began in "
               "March.",
    "november": "November comes from the Latin novem, 'nine': it was the ninth month when the Roman year began in "
                "March.",
    "december": "December comes from the Latin decem, 'ten': it was the tenth month when the Roman year began in "
                "March.",
}

ALIASES = {
    "okay": "ok", "o k": "ok", "o.k": "ok",
    "wi fi": "wifi", "wi-fi": "wifi",
    "pyjamas": "pajamas", "pjs": "pajamas",
    "hotdog": "hot dog", "hot dogs": "hot dog", "hotdogs": "hot dog",
    "burger": "hamburger", "burgers": "hamburger", "hamburgers": "hamburger",
    "teddy": "teddy bear", "teddy bears": "teddy bear",
    "sandwiches": "sandwich", "robots": "robot", "dinosaurs": "dinosaur", "astronauts": "astronaut",
    "cookies": "cookie", "biscuits": "biscuit", "pretzels": "pretzel", "noodles": "noodle",
    "tomatoes": "tomato", "bananas": "banana", "oranges": "orange", "avocados": "avocado",
    "hurricanes": "hurricane", "tornadoes": "tornado", "tornados": "tornado", "typhoons": "typhoon",
    "tsunamis": "tsunami", "volcanoes": "volcano", "volcanos": "volcano", "kangaroos": "kangaroo",
    "penguins": "penguin", "giraffes": "giraffe", "hamsters": "hamster", "poodles": "poodle",
    "dandelions": "dandelion", "daisies": "daisy", "pineapples": "pineapple", "octopuses": "octopus",
    "octopi": "octopus", "hippo": "hippopotamus", "hippos": "hippopotamus", "rhino": "rhinoceros",
    "rhinos": "rhinoceros", "muscles": "muscle", "emojis": "emoji", "memes": "meme", "nerds": "nerd",
    "zombies": "zombie", "podcasts": "podcast", "blogs": "blog", "selfies": "selfie", "hashtags": "hashtag",
    "lasers": "laser", "computers": "computer", "pianos": "piano", "guitars": "guitar",
    "the days of the week": "days of the week", "weekdays": "days of the week", "week days": "days of the week",
    "the months": "months", "months of the year": "months", "the months of the year": "months",
    "month names": "months",
}
