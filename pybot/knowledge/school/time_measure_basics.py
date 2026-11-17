"""Grade-school time and measurement: daylight saving time, reading a clock, why February is short,
why we have time zones, and which units and tools measure temperature, weight, length and volume.

"How many X in a Y" conversions are computed by pybot/modules/units.py."""

ENTRIES = [
    {"id": "school.time.daylight_saving",
     "any": ["daylight saving*", "daylight savings", "dst", "clocks go forward", "clocks go back", "clocks change",
             "change the clocks", "spring forward", "fall back"],
     "also": [["why", "what is", "what's", "how", "when", "purpose", "point", "reason", "explain", "start", "end"]],
     "not": ["sleep", "tired", "baby", "toddler", "kid", "kids", "dog", "cat", "adjust to"],
     "answers": ["Daylight saving time moves clocks forward one hour in spring and back one hour in fall, so summer "
                 "evenings stay light longer; it was meant to make better use of daylight and save energy. In the US "
                 "it starts on the second Sunday in March and ends on the first Sunday in November, and Hawaii and "
                 "most of Arizona don't use it."]},
    {"id": "school.time.read_clock",
     "any": ["read a clock", "read an analog clock", "read analog clock*", "read the clock", "tell time", "tell the time",
             "read a watch", "reading a clock", "reading an analog clock", "telling time", "telling the time",
             "read time on", "read clocks"],
     "also": [["how", "learn", "learning", "teach", "teaching", "help", "explain"]],
     "answers": ["On an analog clock, the short hand points to the hour and the long hand shows the minutes. Each number "
                 "the long hand points to stands for 5 minutes, so on the 3 it's quarter past, on the 6 half past and "
                 "on the 9 quarter to the next hour; a thin third hand, if there is one, counts the seconds."]},
    {"id": "school.time.february_short",
     "any": ["february"],
     "also": [["why", "how come", "reason"], ["28", "short", "shorter", "shortest", "fewer", "less", "only", "29"]],
     "answers": ["February is short because of the ancient Roman calendar: when January and February were added at the "
                 "end of the year around 713 BC, February got the fewest days, and it stayed that way when Julius "
                 "Caesar reformed the calendar in 46 BC. It gains a 29th day every leap year to keep the calendar in "
                 "step with Earth's orbit."]},
    {"id": "school.time.why_time_zones",
     "any": ["time zone", "time zones", "timezones"],
     "also": [["why", "reason", "purpose", "how come", "need", "invented", "created", "how do", "how many", "what are"]],
     "not": ["convert", "difference between", "what time", "meeting", "call", "jet lag", "flight", "travel*", "trip",
             "new york", "california", "london", "tokyo", "now"],
     "answers": ["We have time zones because Earth turns 360 degrees in 24 hours, so the Sun is overhead at different "
                 "times in different places. The world is split into 24 zones about 15 degrees wide, each roughly an "
                 "hour apart, so that noon is around midday everywhere; they were set up in the 1880s, when railroads "
                 "needed shared timetables."]},
    {"id": "school.measure.temperature",
     "any": ["measure", "measured", "measures", "measuring", "unit", "units", "measurement", "measurements"],
     "also": [["temperature", "temperatures", "how hot", "how cold"]],
     "not": ["oven", "meat", "baby", "body", "fever", "forehead", "pool", "tonight", "today", "outside", "grill",
             "candy", "oil"],
     "answers": ["Temperature is measured in degrees with a thermometer: degrees Celsius (C) in most of the world and "
                 "in science, degrees Fahrenheit (F) in the US, and kelvins (K) in physics. Water freezes at 0 C "
                 "(32 F) and boils at 100 C (212 F)."]},
    {"id": "school.measure.weight",
     "any": ["measure", "measured", "measures", "measuring", "unit", "units", "measurement", "measurements"],
     "also": [["weight", "weights", "mass", "how heavy", "weigh"]],
     "not": ["body", "myself", "lose weight", "how much do i", "my", "scale is", "losing weight", "my weight", "gain", "bmi", "baby", "dog", "cat", "pet",
             "luggage", "suitcase", "food", "portion*", "flour", "sugar"],
     "answers": ["Weight is measured with a scale, in grams and kilograms in the metric system or ounces and pounds in "
                 "the US; 1 kilogram is about 2.2 pounds. In science, mass is measured with a balance, which compares "
                 "an object with known masses."]},
    {"id": "school.measure.length",
     "any": ["measure", "measured", "measures", "measuring", "unit", "units", "measurement", "measurements"],
     "also": [["length", "lengths", "distance", "distances", "how long", "how far", "height"]],
     "not": ["room", "wall", "walls", "floor", "house", "without", "do not have", "tape measure", "run", "running",
             "how long does", "how long will", "how long is", "how long should", "inseam", "waist", "ring", "feet",
             "foot size", "shoe", "child", "baby", "kid", "my height", "how tall",
             "walk", "walking", "drive", "driving", "phone", "app", "map"],
     "answers": ["Length is measured with a ruler, a meter stick or a tape measure, in millimeters, centimeters, meters "
                 "and kilometers in the metric system or inches, feet, yards and miles in the US. There are 100 "
                 "centimeters in a meter, and 12 inches in a foot."]},
    {"id": "school.measure.volume",
     "any": ["measure", "measured", "measures", "measuring", "unit", "units", "measurement", "measurements"],
     "also": [["volume", "liquid", "liquids", "capacity"]],
     "not": ["cube", "box", "prism", "cylinder", "sphere", "shape", "formula", "math", "sound", "music", "tv",
             "speaker*", "hearing"],
     "answers": ["Liquid volume is measured with measuring cups, jugs or, in science, a graduated cylinder, in "
                 "milliliters and liters in the metric system or teaspoons, cups, pints, quarts and gallons in the US; "
                 "1 liter is 1,000 milliliters, a little more than a US quart."]},

    # ---- odds and ends from space and earth ----
    {"id": "school.space.rockets",
     "any": ["rocket", "rockets"],
     "also": [["how", "why"], ["work", "works", "fly", "flies", "launch", "launches", "take off", "lift off", "get to space",
                               "reach space", "go up", "move"]],
     "not": ["salad", "arugula", "league", "game", "stove", "fireworks", "bottle rocket*", "model rocket kit*"],
     "answers": ["A rocket works by Newton's third law: it burns fuel with oxygen it carries along, and the hot gas "
                 "blasts out of the nozzle at the bottom so fast that it pushes the rocket upward. Because it brings "
                 "its own oxygen, a rocket can keep pushing in space, where there's no air, and to reach orbit it must "
                 "go about 28,000 km/h."]},
    {"id": "school.space.moon_craters",
     "any": ["crater", "craters"],
     "also": [["moon", "mercury", "mars", "planet", "planets"]],
     "answers": ["The Moon is covered in craters because asteroids, meteoroids and comets have been crashing into it for "
                 "billions of years. It has no air to burn them up on the way down, and no wind, rain or volcanoes "
                 "today to wear the craters away, so even ancient ones survive; the biggest is over 2,000 km across."]},
    {"id": "school.space.astronaut_training",
     "any": ["astronaut", "astronauts"],
     "also": [["train", "trains", "training", "trained", "become", "prepare", "practice"]],
     "answers": ["Astronauts train for about two years before they're assigned to a mission. They practice spacewalks "
                 "in a giant swimming pool that mimics weightlessness, learn every system of their spacecraft, fly jets, "
                 "do survival training in case they land off course, study science experiments and learn Russian for "
                 "the space station."]},
    {"id": "school.chemistry.rust",
     "any": ["rust", "rusts", "rusting", "rusty"],
     "also": [["why", "how", "what makes", "what causes", "cause", "causes", "what is"]],
     "not": ["remove", "removing", "get rid", "clean", "prevent", "stop", "car", "bike", "tools", "pan", "skillet",
             "grill", "colour", "color", "hair", "plant", "leaves"],
     "answers": ["Iron rusts when it reacts with oxygen and water, slowly turning into a flaky reddish-brown substance "
                 "called iron oxide. It's a chemical change: salt speeds it up, which is why cars rust faster near the "
                 "sea or salted roads, while paint, oil or a coating of zinc keep air and water away and stop it."]},
    {"id": "school.colors.mixing",
     "any": ["mix", "mixing", "mixed", "combine", "combining", "make", "makes"],
     "also": [["red", "blue", "yellow", "white", "black", "green", "orange", "purple"],
              ["red", "blue", "yellow", "white", "black", "green", "orange", "purple", "color", "colors", "colour",
               "colours", "paint", "paints"],
              ["what happens", "what color", "what colour", "what do you get", "what does", "what do", "which color",
               "which colour", "how do you make", "how do i make", "how to make", "how can i make", "what makes"]],
     "not": ["wear", "outfit", "clothes", "shirt", "dress", "pants", "jeans", "jacket", "shoes", "match", "matches",
             "go with", "goes with", "hair", "room", "wall", "walls", "bedroom", "kitchen", "decor*", "food coloring",
             "icing", "frosting", "sky", "sea", "ocean", "eyes", "grass", "leaves", "plants", "blood", "sunset*",
             "fire", "flame", "mood", "feel"],
     "answers": ["Mixing paint follows the color wheel: blue and yellow make green, red and yellow make orange, and red "
                 "and blue make purple. These are the secondary colors; adding white makes a lighter tint, adding black "
                 "a darker shade, and mixing all three primaries gives a muddy brown."]},
]
