"""Names of numbers and counting words: thousand to quintillion, googol and googolplex, dozen, baker's
dozen, gross, four score, myriad, plus number words school asks about (numeral, number line, ordinal and
cardinal numbers, real and imaginary numbers, scientific notation, the Fibonacci sequence, perfect
numbers). Asking what a big number name means reached the ask-for-details reply. Other number terms
are in maths.py."""

# "Gross" is also disgusting or before-tax pay, so only a counting word in the message picks this sense.
_COUNT = ["dozen", "dozens", "144", "number", "numbers", "count", "counting", "pencils", "buttons", "items",
          "quantity", "units", "unit", "math", "maths"]

TERMS = [
    {"term": "thousand",
     "def": "A thousand is 1,000, ten hundreds, written with three zeros. The prefix kilo- means a thousand, so a "
            "kilometer is 1,000 meters and a kilogram is 1,000 grams."},
    {"term": "million",
     "def": "A million is 1,000,000, a thousand thousands, written with six zeros. Counting to a million at one "
            "number a second, without stopping, would take about 11 and a half days."},
    {"term": "billion",
     "def": "A billion is 1,000,000,000, a thousand millions, written with nine zeros. Counting to a billion at one "
            "number a second would take almost 32 years. In old British usage a billion meant a million millions, "
            "but the 1,000,000,000 meaning is now standard everywhere."},
    {"term": "trillion",
     "def": "A trillion is 1,000,000,000,000, a thousand billions or a million millions, written with 12 zeros. "
            "It's the scale of national budgets: the US federal debt is over 30 trillion dollars."},
    {"term": "quadrillion",
     "def": "A quadrillion is 1 followed by 15 zeros, a thousand trillions. Scientists estimate that about 20 "
            "quadrillion ants live on Earth."},
    {"term": "quintillion",
     "def": "A quintillion is 1 followed by 18 zeros, a thousand quadrillions. One popular estimate puts the grains "
            "of sand on all of Earth's beaches at about 7.5 quintillion."},
    {"term": "googol",
     "def": "A googol is 1 followed by 100 zeros, or 10 to the power of 100. Nine-year-old Milton Sirotta named it "
            "in 1920 for his uncle, the mathematician Edward Kasner, and it's far bigger than the number of atoms in "
            "the observable universe, about 10 to the power of 80."},
    {"term": "googolplex",
     "def": "A googolplex is 1 followed by a googol of zeros, 10 to the power of a googol. It's so big that there "
            "isn't enough room in the whole universe to write it out in full."},
    {"term": "dozen",
     "def": "A dozen is 12 of something, like a dozen eggs or a dozen roses. Half a dozen is 6, and a baker's dozen "
            "is 13."},
    {"term": "baker's dozen", "aka": ["bakers dozen", "baker s dozen"], "no_plural": True,
     "def": "A baker's dozen is 13, one more than a dozen. Medieval English bakers added an extra loaf to every 12 "
            "so they could never be accused of selling short, which was punished by law."},
    {"term": "gross", "sense": _COUNT, "no_plural": True,
     "def": "A gross is 144, a dozen dozens (12 × 12). Pencils, buttons and screws were often sold by the gross, "
            "and a great gross is 1,728, a dozen gross."},
    {"term": "four score", "aka": ["fourscore", "four score and seven years", "four score and seven years ago"],
     "no_plural": True,
     "def": "Four score means 80, because a score is 20. Lincoln's Gettysburg Address opens 'Four score and seven "
            "years ago', meaning 87 years before 1863, when the Declaration of Independence was signed in 1776."},
    {"term": "myriad",
     "def": "Myriad comes from the Greek word for 10,000, and today it usually just means a huge, countless number, "
            "as in 'a myriad of stars' or 'myriad ideas'."},
    {"term": "numeral", "aka": ["numerals"],
     "def": "A numeral is a symbol or group of symbols that stands for a number, like 7 in the Hindu-Arabic "
            "numerals most of the world uses, or VII in Roman numerals. The ten digits 0 to 9 can write any "
            "number."},
    {"term": "number line", "aka": ["numberline"],
     "def": "A number line is a straight line with numbers marked at equal steps, zero in the middle, positive "
            "numbers to the right and negative ones to the left. Adding means moving right and subtracting moving "
            "left, which makes it a great tool for learning both."},
    {"term": "ordinal number", "aka": ["ordinal numbers", "ordinal"],
     "def": "An ordinal number tells a position or order: first, second, third, 10th. Cardinal numbers like one, two "
            "and three tell how many instead."},
    {"term": "cardinal number", "aka": ["cardinal numbers"],
     "def": "A cardinal number tells how many: one, two, three, 100. Ordinal numbers like first, second and third "
            "tell a position instead."},
    {"term": "real number", "aka": ["real numbers"],
     "def": "A real number is any number that fits on the number line: whole numbers, negative numbers, fractions, "
            "decimals and irrational numbers like pi or the square root of 2. The square root of -1 isn't real, so "
            "it's called an imaginary number."},
    {"term": "imaginary number", "aka": ["imaginary numbers"],
     "def": "An imaginary number is a multiple of i, the square root of -1, a number no real number can be since "
            "any real number squared is positive or zero. Engineers use them to describe waves and electric "
            "circuits."},
    {"term": "scientific notation", "no_plural": True,
     "def": "Scientific notation writes very big or very small numbers as a number between 1 and 10 times a power of "
            "10: 3,000,000 is 3 × 10⁶, and 0.0004 is 4 × 10⁻⁴. The power tells you how many places to move the "
            "decimal point."},
    {"term": "fibonacci sequence", "aka": ["fibonacci numbers", "fibonacci series", "fibonacci"], "no_plural": True,
     "def": "The Fibonacci sequence goes 0, 1, 1, 2, 3, 5, 8, 13, 21, with each number the sum of the two before it. "
            "It's named after the Italian mathematician Fibonacci, who wrote about it in 1202, and it shows up in "
            "nature, in the spirals of sunflower heads, pinecones and pineapples."},
    {"term": "perfect number", "aka": ["perfect numbers"],
     "def": "A perfect number equals the sum of its factors other than itself: 6 = 1 + 2 + 3, and 28 = 1 + 2 + 4 + "
            "7 + 14. The next are 496 and 8,128, and nobody knows whether an odd perfect number exists."},
]
