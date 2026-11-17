"""First-ever records: the first person and woman in space, the first satellite, the first people
to climb Everest, reach the South Pole or sail around the world, the first female prime minister,
the first Roman and Chinese emperors, the first photograph and printed book.

Format: pybot/knowledge/records/__init__.py. "first" is a rank like "oldest", and a row answers it
only when its dims list "first" (rows in other files where the first is the oldest list both).
Left to other files: the first US president, the first person on the Moon, the first car,
computer, video game, website, film and airplane flight, the first modern Olympics."""


def _phrases(whos, verbs, things):
    """Every "<who> <verb> <thing>" noun phrase; an empty who gives "to climb everest" for
    "Who was the first to climb Everest?"."""
    return tuple(" ".join(p for p in (w, v, t) if p) for w in whos for v in verbs for t in things)


# Women have their own firsts ("the first woman to climb Everest" was Junko Tabei), so _WHO leaves them out.
_WHO = ("", "person", "people", "man", "men", "human", "humans", "explorer", "explorers", "climber", "climbers",
        "team", "expedition")
_WOMAN = ("woman", "women", "female", "lady", "female climber", "female swimmer")
_EVEREST = ("everest", "mount everest", "mt everest", "the tallest mountain", "the highest mountain",
            "the world's tallest mountain", "the world's highest mountain")

NOUNS = {
    "american": ("americans",),
    "american astronaut": ("american astronauts", "us astronaut", "us astronauts", "nasa astronaut",
                           "american in space"),
    "astronaut": ("astronauts", "cosmonaut", "cosmonauts", "spaceman", "space traveler", "space traveller"),
    "female astronaut": ("female astronauts", "woman astronaut", "women astronauts", "female cosmonaut",
                         "woman cosmonaut", "woman in space", "female in space"),
    "woman everest climb": _phrases(_WOMAN, ("to climb", "to reach the top of", "to reach the summit of",
                                             "to summit", "to stand on top of", "to scale"), _EVEREST),
    "woman channel swim": _phrases(_WOMAN, ("to swim", "to swim across"), ("the english channel", "the channel")),
    "woman nobel": _phrases(_WOMAN, ("to win", "to receive", "to get", "to be awarded"),
                            ("a nobel prize", "the nobel prize", "a nobel", "the nobel")),
    "satellite": ("satellites", "artificial satellite", "man made satellite", "human made satellite",
                  "satellite launched", "satellite in orbit"),
    "everest climb": _phrases(_WHO, ("to climb", "to reach the top of", "to reach the summit of", "to summit",
                                     "to conquer", "to stand on top of", "on top of", "to scale", "up"),
                              _EVEREST),
    "south pole trip": _phrases(_WHO, ("to reach", "to get to", "to go to", "to travel to", "to walk to",
                                       "at", "to arrive at", "to set foot on", "to set foot at"),
                                ("the south pole",)),
    "circumnavigation": _phrases(_WHO + ("ship", "sailor", "sailors", "voyage"),
                                 ("to sail around", "to circumnavigate", "to go around", "to travel around",
                                  "to sail round", "to go all the way around"),
                                 ("the world", "the globe", "the earth")) + (
        "circumnavigation", "circumnavigation of the world", "circumnavigation of the globe",
        "voyage around the world", "trip around the world"),
    "four minute mile": _phrases(("", "person", "man", "runner", "human", "athlete"),
                                 ("to run", "to break"),
                                 ("a four minute mile", "the four minute mile", "a mile in under four minutes",
                                  "a sub four minute mile", "a mile under four minutes", "a 4 minute mile",
                                  "the 4 minute mile", "a mile in under 4 minutes", "a sub 4 minute mile")) + (
        "four minute mile", "sub four minute mile", "4 minute mile", "sub 4 minute mile"),
    "channel swim": _phrases(("", "person", "man", "human", "swimmer"),
                             ("to swim", "to swim across"), ("the english channel", "the channel")),
    "women's vote": _phrases(("", "country", "nation", "place"),
                             ("to give women", "to grant women", "to let women", "to allow women to",
                              "to give women the right to"),
                             ("the vote", "the right to vote", "voting rights", "vote", "suffrage")) + (
        "country where women could vote", "country with women's suffrage", "country for women to vote"),
    "female prime minister": ("female prime minister", "female prime ministers", "woman prime minister",
                              "women prime minister", "woman to be prime minister", "woman to become prime minister",
                              "female pm", "woman pm", "lady prime minister", "female head of government"),
    "roman emperor": ("roman emperor", "roman emperors", "emperor of rome", "emperor of the roman empire",
                      "emperor of ancient rome"),
    "chinese emperor": ("chinese emperor", "emperor of china", "emperor of all china", "emperor of a united china"),
    "black president": ("black president", "african american president", "black us president",
                        "black american president"),
    "photograph": ("photographs", "photo", "photos"),
    "printed book": ("printed books", "book to be printed", "book printed", "book printed with movable type",
                     "book ever printed", "book ever to be printed", "book to ever be printed"),
    "powered flight": _phrases(("", "person", "people", "man", "men", "human", "humans"),
                               ("to fly", "to pilot", "to build and fly"),
                               ("", "a plane", "an airplane", "an aeroplane", "a powered plane", "an aircraft",
                                "a powered aircraft", "in a plane", "in an airplane")),
    "telescope planet": ("planet discovered with a telescope", "planet discovered by telescope",
                         "planet found with a telescope", "planet discovered using a telescope",
                         "planet to be discovered with a telescope", "planet discovered through a telescope",
                         "planet discovered by a telescope"),
}

_GAGARIN = ("Yuri Gagarin of the Soviet Union was the first person in space: on April 12, 1961, he orbited "
            "Earth once aboard Vostok 1, a flight of about 108 minutes.")
_TERESHKOVA = ("Valentina Tereshkova of the Soviet Union was the first woman in space, orbiting Earth 48 times "
               "aboard Vostok 6 in June 1963; Sally Ride became the first American woman in space 20 years "
               "later.")
_SHEPARD = ("Alan Shepard was the first American in space, riding the Freedom 7 capsule on a 15-minute flight "
            "on May 5, 1961; John Glenn became the first American to orbit Earth in 1962.")

RECORDS = [
    # ---- space ----
    {"id": "first.person_in_space", "dims": ("first",), "noun": ("person", "man"), "where": ("space",),
     "holder": ("yuri gagarin", "gagarin"), "text": _GAGARIN},
    {"id": "first.astronaut", "dims": ("first",), "noun": "astronaut", "where": ("", "earth", "space"),
     "holder": ("yuri gagarin", "gagarin"), "text": _GAGARIN},
    {"id": "first.woman_in_space", "dims": ("first",), "noun": "woman", "where": ("space",),
     "holder": ("valentina tereshkova", "tereshkova"), "text": _TERESHKOVA},
    {"id": "first.female_astronaut", "dims": ("first",), "noun": "female astronaut", "where": ("", "earth", "space"),
     "holder": ("valentina tereshkova", "tereshkova"), "text": _TERESHKOVA},
    {"id": "first.american_in_space", "dims": ("first",), "noun": "american", "where": ("space",),
     "holder": ("alan shepard", "shepard"), "text": _SHEPARD},
    {"id": "first.american_astronaut", "dims": ("first",), "noun": "american astronaut",
     "where": ("", "earth", "space", "us"), "holder": ("alan shepard", "shepard"), "text": _SHEPARD},
    {"id": "first.animal_in_space", "dims": ("first",), "noun": "animal", "where": ("space",),
     "holder": ("fruit flies", "laika"),
     "text": "The first animals in space were fruit flies, sent up by the US on a captured German V-2 rocket "
             "in 1947 to test radiation. The first animal to orbit Earth was Laika, a Soviet dog, aboard "
             "Sputnik 2 in 1957."},
    {"id": "first.dog_in_space", "dims": ("first",), "noun": "dog breed", "where": ("space",),
     "holder": ("laika",),
     "text": "Laika, a stray dog from the streets of Moscow, became the first animal to orbit Earth, aboard "
             "the Soviet Sputnik 2 in November 1957; sadly she died a few hours into the flight."},
    {"id": "first.satellite", "dims": ("first",), "noun": "satellite", "where": ("", "earth", "space"),
     "holder": ("sputnik",),
     "text": "Sputnik 1, launched by the Soviet Union on October 4, 1957, was the first artificial "
             "satellite: a polished metal ball about 58 cm (23 inches) wide that beeped radio signals as it "
             "circled Earth every 96 minutes."},
    {"id": "first.telescope_planet", "dims": ("first",), "noun": "telescope planet", "holder": ("uranus",),
     "text": "Uranus was the first planet discovered with a telescope, spotted by William Herschel in England "
             "in 1781. The five planets out to Saturn had been known since ancient times, because you can "
             "see them with the naked eye."},

    # ---- exploration and sport ----
    {"id": "first.powered_flight", "dims": ("first",), "noun": "powered flight", "holder": ("wright",),
     "text": "Orville and Wilbur Wright made the first powered airplane flight on December 17, 1903, near "
             "Kitty Hawk, North Carolina: Orville flew 37 meters (120 feet) in 12 seconds."},
    {"id": "first.everest", "dims": ("first",), "noun": "everest climb", "holder": ("hillary", "tenzing"),
     "text": "Edmund Hillary of New Zealand and Tenzing Norgay, a Sherpa from Nepal, were the first people to "
             "reach the top of Mount Everest, on May 29, 1953."},
    {"id": "first.woman_everest", "dims": ("first",), "noun": "woman everest climb", "holder": ("junko tabei", "tabei"),
     "text": "Junko Tabei of Japan became the first woman to reach the top of Mount Everest, on May 16, 1975, "
             "just 12 days after surviving an avalanche that buried her team's camp."},
    {"id": "first.woman_channel_swim", "dims": ("first",), "noun": "woman channel swim",
     "holder": ("gertrude ederle", "ederle"),
     "text": "Gertrude Ederle of the US was the first woman to swim the English Channel, in August 1926, "
             "finishing in 14 hours 39 minutes, nearly two hours faster than any man before her."},
    {"id": "first.woman_nobel", "dims": ("first",), "noun": "woman nobel", "holder": ("marie curie", "curie"),
     "text": "Marie Curie was the first woman to win a Nobel Prize, in physics in 1903, and she's still the "
             "only person to win Nobel Prizes in two different sciences, adding chemistry in 1911."},
    {"id": "first.south_pole", "dims": ("first",), "noun": "south pole trip", "holder": ("amundsen",),
     "text": "Roald Amundsen of Norway led the first expedition to reach the South Pole, on December 14, "
             "1911, about five weeks before Robert Falcon Scott's British team."},
    {"id": "first.circumnavigation", "dims": ("first",), "noun": "circumnavigation",
     "holder": ("magellan", "elcano"),
     "text": "The first voyage around the world was led by Ferdinand Magellan, who set out from Spain in "
             "1519; he was killed in the Philippines, and Juan Sebastián Elcano brought the last ship home "
             "in 1522."},
    {"id": "first.four_minute_mile", "dims": ("first",), "noun": "four minute mile", "holder": ("bannister",),
     "text": "Roger Bannister of Britain was the first person to run a mile in under four minutes, finishing "
             "in 3 minutes 59.4 seconds in Oxford on May 6, 1954."},
    {"id": "first.channel_swim", "dims": ("first",), "noun": "channel swim", "holder": ("matthew webb", "webb"),
     "text": "Matthew Webb of England was the first person to swim the English Channel without help, crossing "
             "from Dover to Calais in about 21 hours and 45 minutes in August 1875."},

    # ---- history and politics ----
    {"id": "first.women_vote", "dims": ("first",), "noun": "women's vote", "holder": ("new zealand",),
     "text": "New Zealand was the first country to give all women the right to vote, in 1893. Australia "
             "followed in 1902 and Finland in 1906, where women could also run for parliament."},
    {"id": "first.female_pm", "dims": ("first",), "noun": "female prime minister", "where": ("", "earth", "asia"),
     "holder": ("bandaranaike",),
     "text": "Sirimavo Bandaranaike of Sri Lanka, then called Ceylon, became the world's first female prime "
             "minister in 1960, followed by Indira Gandhi of India in 1966 and Golda Meir of Israel in 1969."},
    {"id": "first.female_pm_uk", "dims": ("first",), "noun": "female prime minister", "where": ("uk", "england"),
     "holder": ("thatcher", "margaret thatcher"),
     "text": "Margaret Thatcher became the UK's first female prime minister in 1979 and served until 1990, "
             "the longest stretch of any British prime minister in the 20th century."},
    {"id": "first.female_pm_india", "dims": ("first",), "noun": "female prime minister", "where": ("india",),
     "holder": ("indira gandhi",),
     "text": "Indira Gandhi became India's first female prime minister in 1966 and led the country for about "
             "15 years in all, until her assassination in 1984."},
    {"id": "first.female_pm_canada", "dims": ("first",), "noun": "female prime minister", "where": ("canada",),
     "holder": ("kim campbell", "campbell"),
     "text": "Kim Campbell became Canada's first female prime minister in June 1993 and served until November "
             "of that year."},
    {"id": "first.female_pm_australia", "dims": ("first",), "noun": "female prime minister", "where": ("oceania",),
     "holder": ("julia gillard", "gillard"),
     "text": "Julia Gillard became Australia's first female prime minister in 2010 and served until 2013."},
    {"id": "first.roman_emperor", "dims": ("first",), "noun": "roman emperor", "holder": ("augustus", "octavian"),
     "text": "Augustus, born Octavian, became the first Roman emperor in 27 BC and ruled for about 40 years, "
             "beginning two centuries of relative peace known as the Pax Romana."},
    {"id": "first.chinese_emperor", "dims": ("first",), "noun": "chinese emperor", "holder": ("qin shi huang",),
     "text": "Qin Shi Huang became the first emperor of a united China in 221 BC: he standardized writing, "
             "coins and measures, began joining the walls that became the Great Wall, and was buried with "
             "the Terracotta Army."},
    {"id": "first.black_president", "dims": ("first",), "noun": "black president", "where": ("", "us"),
     "holder": ("obama", "barack obama"),
     "text": "Barack Obama became the first Black president of the United States in 2009 and served two "
             "terms, until 2017."},
    {"id": "first.photograph", "dims": ("first", "old"), "noun": "photograph", "holder": ("niepce", "le gras"),
     "text": "The oldest surviving photograph is View from the Window at Le Gras, taken by Nicéphore Niépce in "
             "France around 1826 or 1827, with an exposure that lasted hours or even days."},
    {"id": "first.printed_book", "dims": ("first", "old"), "noun": "printed book",
     "holder": ("diamond sutra", "gutenberg"),
     "text": "The oldest printed book with a date is the Diamond Sutra, printed in China in 868 from carved "
             "wooden blocks; in Europe, Johannes Gutenberg printed his famous Bible with movable metal type "
             "around 1455."},
]
