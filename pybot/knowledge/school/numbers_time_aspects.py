"""Numbers, measuring and time asked from everyday life: how long a million or a billion
seconds is, counting that high, whether infinity is a number, what primes are for, judging an
inch with no ruler, and whether time travel is possible. Spoons by hand, precise versus accurate
and time dilation live in measure_facets.py and time_facets.py (task #771)."""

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
    {"id": "school.measure.length_by_hand",
     "any": ["an inch", "inches", "a centimeter", "centimeters", "a centimetre", "centimetres", "a foot",
             "small things"],
     "also": [["without a ruler", "no ruler", "without a tape", "without a measuring tape", "do not have a ruler",
               "lost my ruler", "without measuring", "without any tools", "no tape measure"]],
     "answers": ["Use things of a known size. The top joint of an adult thumb is about 1 inch (2.5 cm), a US "
                 "dollar bill is 6.1 inches (15.6 cm) long, a credit card is 3.4 by 2.1 inches (85.6 by 54 mm), "
                 "and letter paper is 8.5 by 11 inches (A4 is 21 by 29.7 cm). Measure your own hand span and "
                 "foot once with a real ruler, and you'll always carry a rough one with you."]},
    # ---- time ----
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
