"""Numbers, measuring and time asked from everyday life: how long a million or a billion
seconds is, counting that high, whether infinity is a number, what primes are for, judging
a teaspoon or an inch with no tools, precise versus accurate readings, astronauts aging
slower, and whether time travel is possible."""

ENTRIES = [
    # ---- big numbers ----
    {"id": "school.numbers.big_seconds",
     "any": ["million seconds", "billion seconds", "trillion seconds", "million minutes", "billion minutes",
             "million hours", "billion hours", "million days"],
     "answers": ["A million seconds is about 11 and a half days. A billion seconds is nearly 32 years, and a "
                 "trillion seconds is around 31,700 years, longer than people have been farming. In bigger "
                 "units, a million minutes is about 1.9 years and a million hours roughly 114 years: each step "
                 "from million to billion to trillion is a thousand times longer."]},
    {"id": "school.numbers.count_that_high",
     "any": ["count to a million", "count to one million", "count to 1 million", "count to a billion",
             "count to one billion", "count to 1 billion", "count to a trillion", "counting to a million",
             "counting to a billion", "count up to a million", "count up to a billion"],
     "answers": ["Saying one number every second without a break, you'd reach a million in about 11 and a half "
                 "days and a billion in about 32 years. Real counting is much slower, since a number like "
                 "'seven hundred eighty-three thousand, four hundred twelve' takes several seconds to say and "
                 "you need to sleep: when Jeremy Harper counted aloud to a million in 2007, it took him 89 "
                 "days."]},
    {"id": "school.numbers.infinity",
     "any": ["infinity"],
     "also": [["number", "numbers", "is infinity", "what is infinity", "bigger than infinity", "infinity plus",
               "real", "count", "end", "biggest"]],
     "not": ["pool", "pools", "scarf", "infinity war", "avengers", "infinity stone*", "mirror", "tattoo",
             "ring", "car", "nissan", "loop"],
     "answers": ["Not really: infinity isn't a number you can reach or count to, it's the idea of something "
                 "going on forever with no end. Mathematicians handle it with special rules, so infinity plus "
                 "one is still infinity, and there are even different sizes of it: there are infinitely many "
                 "whole numbers, but even more numbers with decimals squeezed between them."]},
    {"id": "school.numbers.prime_uses",
     "any": ["prime number", "prime numbers", "primes"],
     "also": [["used for", "use them", "useful", "real life", "everyday life", "point of", "why do we need",
               "why are they important", "important", "encryption", "matter"]],
     "answers": ["Their biggest everyday job is keeping the internet secure. The encryption behind online "
                 "banking and shopping relies on the fact that multiplying two huge primes is easy, while "
                 "splitting the answer back into those two primes would take computers thousands of years. "
                 "Primes also help computers spread data evenly, and cicadas that come out every 13 or 17 "
                 "years may use those prime cycles to dodge predators."]},
    # ---- measuring without tools ----
    {"id": "school.measure.spoon_by_hand",
     "any": ["teaspoon", "teaspoons", "tablespoon", "tablespoons", "tsp", "tbsp"],
     "also": [["without", "no measuring", "lost my", "do not have", "estimate", "eyeball", "guess", "by hand",
               "palm", "by eye", "lost the"]],
     "not": ["cup", "cups", "milliliter*", "ml", "how many teaspoons", "how many tablespoons"],
     "answers": ["Your hand works as a measure. Pour salt into your cupped palm: a mound roughly as wide as a US "
                 "quarter, or as big as your thumb from the tip down to the first knuckle, is close to a teaspoon, "
                 "and three of those make a tablespoon, about the size of your whole thumb. An ordinary dinner "
                 "teaspoon holds a little less than a measuring one, so heap it slightly. With salt, add a bit "
                 "less than you think, then taste and adjust."]},
    {"id": "school.measure.length_by_hand",
     "any": ["an inch", "inches", "a centimeter", "centimeters", "a centimetre", "centimetres", "a foot",
             "small things"],
     "also": [["without a ruler", "no ruler", "without a tape", "without a measuring tape", "do not have a ruler",
               "lost my ruler", "without measuring", "without any tools", "no tape measure"]],
     "answers": ["Use things of a known size. The top joint of an adult thumb is about 1 inch (2.5 cm), a US "
                 "dollar bill is 6.1 inches (15.6 cm) long, a credit card is 3.4 by 2.1 inches (85.6 by 54 mm), "
                 "and letter paper is 8.5 by 11 inches (A4 is 21 by 29.7 cm). Measure your own hand span and "
                 "foot once with a real ruler, and you'll always carry a rough one with you."]},
    {"id": "school.measure.precise_or_accurate",
     "any": ["precise", "precision", "accurate", "accuracy"],
     "also": [["scale", "scales", "thermometer", "thermometers", "reads", "reading", "readings", "same number",
               "every time", "consistent", "consistently", "off by", "too heavy", "heavy", "always shows",
               "always says", "darts", "dartboard", "target"]],
     "not": ["difference between accuracy", "difference between precision", "accuracy and precision",
             "precision and accuracy", "accuracy vs", "precision vs", "accuracy versus", "precision versus"],
     "answers": ["Precision means a tool gives the same reading again and again; accuracy means the reading is "
                 "close to the true value. A scale that always shows a few grams too much is precise but not "
                 "accurate, while one whose readings jump around the right weight is accurate on average but "
                 "not precise. A steady error is the easy kind to live with: calibrate or tare it, or just "
                 "subtract the difference."]},
    # ---- time ----
    {"id": "school.time.dilation",
     "any": ["age slower", "age more slowly", "aging slower", "ageing slower", "age less", "time slows",
             "time slow down", "time passes differently", "time pass differently", "time dilation",
             "time goes slower", "time runs slower", "twin paradox", "clocks run slower", "clocks tick slower"],
     "not": ["feel", "feels", "seem", "seems", "boring", "flies", "retirement", "kids"],
     "answers": ["Yes, it's true, just by a tiny amount. Einstein's relativity says a moving clock ticks slower, "
                 "and the space station races along at about 28,000 km/h, so its crew ages roughly five "
                 "thousandths of a second less than we do over six months. Weaker gravity up there nudges "
                 "their clocks the other way, but the speed effect wins. GPS satellites have to correct for "
                 "both every day, or your phone's map would drift by about 10 km a day."]},
    {"id": "school.time.travel",
     "any": ["time travel", "time traveling", "time travelling", "travel in time", "travel back in time",
             "travel through time", "go back in time", "travel to the future", "time machine", "time machines"],
     "not": ["movie", "movies", "film", "films", "show", "shows", "book", "books", "novel", "novels", "game",
             "games", "series", "watch", "episode*", "anime"],
     "answers": ["Into the future, yes, a little: moving very fast or sitting in strong gravity slows your clock, "
                 "so astronauts come home a few thousandths of a second younger than they'd otherwise be, and "
                 "a trip near the speed of light could skip you years ahead. Going back in time is another "
                 "story: nothing in tested physics allows it, and paradoxes like stopping your own birth "
                 "suggest it may be impossible."]},
]
