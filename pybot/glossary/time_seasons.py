"""Glossary: units of time, clocks and calendars, and the seasons ("what is a year", "what does BC
mean", "what is military time", "what is spring"). Units and seasons set "exact", so "a day on
Mars", "spring training" or "summer programs" never get them. Format in docs/glossary.md."""

HISTORY = ["history", "historical", "year", "years", "date", "dates", "century", "centuries", "ancient", "calendar",
           "jesus", "christ", "timeline", "rome", "roman", "romans", "egypt", "egyptian", "greece", "greek",
           "pyramids", "empire", "born", "era"]

TERMS = [
    # ---- Units of time ----
    {"term": "minute", "exact": True, "no_plural": True,
     "def": "A minute is 60 seconds, and 60 minutes make an hour. The split into sixties comes from the ancient "
            "Babylonians, who counted in base 60. Pronounced my-NOOT, minute also means tiny."},
    {"term": "minutes", "sense": ["meeting", "meetings", "board", "committee", "secretary", "agenda", "club", "council"],
     "def": "Minutes are the written record of a meeting: who attended, what was discussed and decided, and who will "
            "do what next. A secretary or note-taker writes them and shares them afterward for approval."},
    {"term": "hour", "exact": True,
     "def": "An hour is 60 minutes, or 3,600 seconds, and there are 24 hours in a day. The ancient Egyptians first "
            "split daytime and nighttime into 12 parts each."},
    {"term": "day", "exact": True,
     "def": "A day is the 24 hours it takes Earth to spin once on its axis, from one midnight to the next. Your side "
            "of Earth has daytime while it faces the Sun and nighttime while it faces away."},
    {"term": "week", "exact": True,
     "def": "A week is seven days, and there are 52 weeks plus a day or two in a year. The seven-day week goes back "
            "thousands of years to ancient Babylon, where it roughly matched each phase of the Moon."},
    {"term": "month", "exact": True,
     "def": "A month is one of the 12 parts of the year, lasting 28 to 31 days. Months were first based on the Moon, "
            "which takes about 29.5 days to go through its phases, and the word month comes from moon."},
    {"term": "year", "exact": True,
     "def": "A year is the time Earth takes to orbit the Sun once, about 365 and a quarter days. Calendars use 365 "
            "days and add a leap day, February 29, almost every fourth year to keep up."},
    {"term": "noon", "aka": ["midday", "12 noon"],
     "def": "Noon is 12 o'clock in the middle of the day, written 12:00 p.m., when the Sun is close to its highest "
            "point in the sky. It's also called midday."},
    {"term": "midnight",
     "def": "Midnight is 12 o'clock at night, written 12:00 a.m., the moment one day ends and the next begins. It's "
            "roughly halfway between sunset and sunrise."},
    {"term": "military time", "aka": ["24 hour clock", "24 hour time", "twenty four hour clock"],
     "def": "Military time, or the 24-hour clock, counts the hours from 0 to 23 instead of 1 to 12 twice, so 1:00 "
            "p.m. is 1300 and 11:30 p.m. is 2330. For an afternoon time, add 12 to the hour."},
    {"term": "atomic clock",
     "def": "An atomic clock keeps time by counting the vibrations of atoms, usually cesium, which tick 9,192,631,770 "
            "times a second. They're accurate to under a second in millions of years and keep GPS and phone clocks "
            "in sync."},
    # ---- Calendars and dates ----
    {"term": "bc and ad", "aka": ["ad and bc", "bc ad", "bc or ad", "b c and a d", "bce and ce", "ce and bce", "bce",
                                  "b c e", "bce and bc", "bc and bce", "bc and ce"], "no_plural": True,
     "def": "BC means \"before Christ\" and AD stands for anno Domini, Latin for \"in the year of the Lord\": years "
            "counted before and after the traditional birth year of Jesus, so 500 BC was 500 years before AD 1. "
            "Many historians write BCE and CE (Before Common Era, Common Era) for the same years."},
    {"term": "bc", "aka": ["b c"], "sense": HISTORY, "no_plural": True,
     "def": "BC means \"before Christ\": years counted backward from the traditional birth year of Jesus, so 500 BC "
            "was 500 years before AD 1. Many historians write BCE (Before Common Era) for the same years."},
    {"term": "gregorian calendar",
     "def": "The Gregorian calendar is the calendar most of the world uses, with 12 months, 365 days and a leap year "
            "almost every four years. Pope Gregory XIII introduced it in 1582 to fix the drift of the older Julian "
            "calendar."},
    {"term": "lunar month",
     "def": "A lunar month is the time the Moon takes to go through all its phases, from one new moon to the next, "
            "about 29.5 days. The Islamic and Chinese calendars are built on lunar months."},
    {"term": "international date line", "aka": ["date line"],
     "def": "The International Date Line is an imaginary line running from pole to pole through the Pacific Ocean, "
            "roughly along 180 degrees longitude, where the date changes. Cross it going west and you skip ahead a "
            "day; going east, you go back one."},
    # ---- Seasons ----
    {"term": "spring", "exact": True,
     "def": "Spring is the season between winter and summer, roughly March to May in the Northern Hemisphere, when "
            "days grow longer and warmer and plants start to grow and bloom. A spring is also a metal coil that "
            "bounces back when pressed, or a place where water flows out of the ground."},
    {"term": "summer", "exact": True,
     "def": "Summer is the warmest season, with the longest days, between spring and autumn: roughly June to August "
            "in the Northern Hemisphere and December to February in the Southern. It's warm because your half of "
            "Earth tilts toward the Sun."},
    {"term": "autumn", "aka": ["fall", "fall season", "autumn season"], "exact": True, "no_plural": True,
     "def": "Autumn, or fall, is the season between summer and winter, roughly September to November in the Northern "
            "Hemisphere, when days get shorter and cooler and many trees' leaves turn red, orange and yellow before "
            "they drop."},
    {"term": "winter", "exact": True,
     "def": "Winter is the coldest season, with the shortest days, between autumn and spring: roughly December to "
            "February in the Northern Hemisphere and June to August in the Southern. It's cold because your half of "
            "Earth tilts away from the Sun, so sunlight hits it at a low angle."},
    {"term": "dry season",
     "def": "The dry season is the part of the year with little or no rain in tropical places like India, East "
            "Africa and northern Australia. It alternates with the rainy season instead of the four seasons."},
    {"term": "northern hemisphere",
     "def": "The Northern Hemisphere is the half of Earth north of the equator, home to almost 90% of the world's "
            "people, including all of Europe and North America and most of Asia. Its seasons are the opposite of "
            "the Southern Hemisphere's."},
    {"term": "southern hemisphere",
     "def": "The Southern Hemisphere is the half of Earth south of the equator, with Australia, Antarctica, most of "
            "South America and southern Africa. It's mostly ocean, and its seasons are the opposite of the north's, "
            "so Christmas falls in summer."},
    {"term": "dormancy", "aka": ["dormant"],
     "def": "Dormancy is a resting state where a plant, seed or animal slows down to survive harsh conditions, like "
            "trees dropping their leaves for winter or seeds waiting for rain. A dormant volcano hasn't erupted in "
            "a long time but could again."},
]
