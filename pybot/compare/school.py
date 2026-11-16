"""School subject pairs: maths, shapes, numbers, time, grammar and writing, literature,
history, government and communication."""

PAIRS = [
    {"id": "math.area_perimeter",
     "sides": [["area"], ["perimeter"]],
     "answer": "Perimeter is the distance around the outside of a shape, while area is the amount "
               "of surface inside it. For a 5 m by 3 m rectangle, the perimeter is 5 + 3 + 5 + 3 = "
               "16 m and the area is 5 × 3 = 15 square meters. You'd use perimeter to buy fencing "
               "and area to buy carpet."},
    {"id": "math.perimeter_circumference",
     "sides": [["perimeter"], ["circumference"]],
     "answer": "Circumference is simply the perimeter of a circle: the distance around it. For "
               "straight-sided shapes you add up the sides to get the perimeter; for a circle you "
               "use circumference = π × diameter, so a circle 10 cm across has a circumference of "
               "about 31.4 cm."},
    {"id": "math.radius_diameter",
     "sides": [["radius", "radii"], ["diameter", "diameters"]],
     "answer": "The radius runs from the center of a circle to its edge, and the diameter runs all "
               "the way across through the center, so the diameter is always twice the radius. A "
               "pizza 30 cm across has a radius of 15 cm."},
    {"id": "math.mean_median_mode",
     "sides": [["mean", "average"], ["median"], ["mode"], ["range"]],
     "answer": "Take the numbers 2, 3, 3, 5 and 7. The mean is the average: add them up and divide "
               "by how many there are (20 ÷ 5 = 4). The median is the middle value once they're in "
               "order (3). The mode is the value that appears most often (3). The range, biggest "
               "minus smallest, is 5. The median ignores extreme values, which is why it's used "
               "for house prices."},
    {"id": "math.mean_average",
     "sides": [["mean"], ["average"]],
     "answer": "In everyday use they're the same thing: the mean is the ordinary average, found by "
               "adding up the values and dividing by how many there are. 'Average' can also loosely "
               "mean the median or mode, the middle or most common value, which is why statistics "
               "says 'mean' to be precise."},
    {"id": "math.prime_composite",
     "sides": [["prime", "prime number", "prime numbers", "primes"],
               ["composite", "composite number", "composite numbers"]],
     "answer": "A prime number has exactly two factors, 1 and itself, like 2, 3, 5, 7 and 11. A "
               "composite number has more than two, so it can be split into smaller whole-number "
               "factors, like 4 (2 × 2), 9 or 12. The number 1 is neither, and 2 is the only even "
               "prime."},
    {"id": "math.factor_multiple",
     "sides": [["factor", "factors"], ["multiple", "multiples"]],
     "answer": "Factors divide into a number exactly, while multiples are what you get when you "
               "multiply it. The factors of 12 are 1, 2, 3, 4, 6 and 12, a short list; the "
               "multiples of 12 are 12, 24, 36, 48 and so on forever. So 3 is a factor of 12, and "
               "12 is a multiple of 3."},
    {"id": "math.numerator_denominator",
     "sides": [["numerator", "numerators"], ["denominator", "denominators"]],
     "answer": "In a fraction, the denominator (the bottom number) says how many equal parts the "
               "whole is split into, and the numerator (the top number) says how many of those "
               "parts you have. In 3/4, a pizza is cut into 4 slices and you have 3 of them."},
    {"id": "math.fraction_decimal_percent",
     "sides": [["fraction", "fractions"], ["decimal", "decimals"],
               ["percent", "percentage", "percentages", "percents"]],
     "answer": "They're three ways to write the same part of a whole: 1/2 = 0.5 = 50%. A fraction "
               "shows parts over a total, a decimal uses place value after the point, and a percent "
               "means 'out of 100'. To turn a fraction into a decimal, divide the top by the bottom "
               "(3/4 = 0.75); multiply a decimal by 100 to get the percent (75%)."},
    {"id": "math.even_odd",
     "sides": [["even", "even number", "even numbers"], ["odd", "odd number", "odd numbers"]],
     "also": [["number", "numbers", "integer", "integers"]],
     "answer": "Even numbers split into two equal whole groups, so they divide by 2 with nothing "
               "left over, and they end in 0, 2, 4, 6 or 8. Odd numbers leave a remainder of 1 and "
               "end in 1, 3, 5, 7 or 9. Even plus even, or odd plus odd, always gives an even "
               "number."},
    {"id": "math.integer_whole_natural",
     "sides": [["integer", "integers"], ["whole number", "whole numbers"],
               ["natural number", "natural numbers", "counting numbers", "counting number"]],
     "answer": "Natural (counting) numbers are 1, 2, 3 and so on. Whole numbers add 0 to those. "
               "Integers include all the whole numbers and their negatives too: ..., -2, -1, 0, 1, "
               "2, .... None of them include fractions or decimals."},
    {"id": "math.rational_irrational",
     "sides": [["rational", "rational number", "rational numbers"],
               ["irrational", "irrational number", "irrational numbers"]],
     "answer": "A rational number can be written as a fraction of two integers, like 3, -1/2 or "
               "0.75, and its decimal either stops or repeats (1/3 = 0.333...). An irrational number "
               "can't be written as a fraction, so its decimal goes on forever without repeating, "
               "like π (3.14159...) or √2 (1.41421...)."},
    {"id": "math.square_rectangle_rhombus",
     "sides": [["square", "squares"], ["rectangle", "rectangles"], ["rhombus", "rhombuses", "rhombi"]],
     "not": ["root", "roots", "feet", "meters", "footage", "dance"],
     "answer": "A rectangle is any four-sided shape with four right angles, and a square is a special "
               "rectangle whose four sides are also all equal. So every square is a rectangle, but "
               "a 4 by 6 rectangle isn't a square. A rhombus has four equal sides but its angles "
               "don't have to be right angles, like a tilted square or diamond."},
    {"id": "math.parallelogram_trapezoid",
     "sides": [["parallelogram", "parallelograms"], ["trapezoid", "trapezoids", "trapezium", "trapeziums"]],
     "answer": "A parallelogram has two pairs of parallel sides, with opposite sides equal, like a "
               "slanted rectangle. A trapezoid (trapezium in the UK) has just one pair of parallel "
               "sides, like a table seen from the side. Rectangles, squares and rhombuses are all "
               "special parallelograms."},
    {"id": "math.angle_types",
     "sides": [["acute"], ["obtuse"], ["right angle", "right angles", "right"], ["reflex"]],
     "also": [["angle", "angles", "triangle", "triangles"]],
     "answer": "An acute angle is less than 90°, sharper than the corner of a page. A right angle is "
               "exactly 90°, like the corner of a book. An obtuse angle is between 90° and 180°, "
               "wider than a corner, and angles over 180° are reflex angles. Triangles are named "
               "the same way, by their largest angle."},
    {"id": "math.triangle_types",
     "sides": [["equilateral"], ["isosceles"], ["scalene"]],
     "answer": "An equilateral triangle has all three sides equal and every angle 60°. An isosceles "
               "triangle has two equal sides and two equal angles. A scalene triangle has no equal "
               "sides and no equal angles. Whatever the type, a triangle's angles add up to 180°."},
    {"id": "math.congruent_similar",
     "sides": [["congruent"], ["similar"]],
     "also": [["shape", "shapes", "triangle", "triangles", "figure", "figures", "polygon", "polygons"]],
     "answer": "Congruent shapes are identical in both shape and size, so one fits exactly on top of "
               "the other. Similar shapes have the same shape and angles but can be different "
               "sizes, like a photo and its enlargement, with every side scaled by the same factor. "
               "Congruent shapes are always similar, but not the other way round."},
    {"id": "math.2d_3d",
     "sides": [["2d", "two dimensional", "flat"], ["3d", "three dimensional", "solid"]],
     "also": [["shape", "shapes", "figure", "figures", "object", "objects"]],
     "answer": "2D shapes are flat, with only length and width, like squares, circles and triangles "
               "drawn on paper. 3D shapes are solid, with depth as well, so they have faces, edges "
               "and volume, like cubes, spheres and pyramids. A square is 2D; a cube is the 3D shape "
               "made of six squares."},
    {"id": "math.area_volume",
     "sides": [["area"], ["volume"]],
     "answer": "Area measures the flat surface a shape covers, in square units like cm², while "
               "volume measures the space a 3D object fills, in cubic units like cm³ or liters. A "
               "2 m by 3 m floor has an area of 6 m²; a box 2 m by 3 m by 1 m has a volume of 6 m³."},
    {"id": "math.parallel_perpendicular",
     "sides": [["parallel"], ["perpendicular"]],
     "answer": "Parallel lines run side by side, always the same distance apart, and never meet, "
               "like railway tracks. Perpendicular lines cross at a right angle (90°), like the "
               "corner of a square or the two lines of a plus sign."},
    {"id": "math.line_segment_ray",
     "sides": [["line", "lines"], ["line segment", "line segments", "segment", "segments"], ["ray", "rays"]],
     "also": [["segment", "segments", "ray", "rays", "endpoint", "endpoints", "geometry"]],
     "answer": "A line goes on forever in both directions. A line segment is a piece of a line with "
               "two endpoints, so it has a length you can measure, like the edge of a ruler. A ray "
               "starts at one endpoint and goes on forever in one direction, like a beam of light."},
    {"id": "math.sum_product",
     "sides": [["sum", "sums"], ["product", "products"], ["quotient", "quotients"]],
     "also": [["math", "maths", "numbers", "number", "add", "adding", "addition", "multiply",
               "multiplying", "multiplication", "divide", "division", "sum", "quotient"]],
     "answer": "The sum is the result of adding, and the product is the result of multiplying: for "
               "3 and 4 the sum is 7 and the product is 12. The quotient is the result of dividing "
               "(12 ÷ 4 = 3), and the 'difference' is the result of subtracting (7 - 4 = 3)."},
    {"id": "time.am_pm",
     "sides": [["am", "a m"], ["pm", "p m"]],
     "tight": True,
     "answer": "AM (ante meridiem, 'before midday') covers midnight to noon, and PM (post meridiem, "
               "'after midday') covers noon to midnight. So 7 AM is morning and 7 PM is evening. "
               "The tricky part: midnight is 12 AM and noon is 12 PM. The 24-hour clock avoids the "
               "confusion entirely."},
    {"id": "time.12_24_hour",
     "sides": [["12 hour", "twelve hour"], ["24 hour", "twenty four hour", "military time", "military"]],
     "also": [["clock", "clocks", "time", "format"]],
     "answer": "The 12-hour clock counts 1 to 12 twice a day and adds AM or PM, while the 24-hour "
               "clock runs from 00:00 at midnight to 23:59, so it needs no AM or PM. For afternoon "
               "times, add 12: 3:00 PM is 15:00. The 24-hour clock is standard in most countries, "
               "the military and timetables."},
    {"id": "time.leap_common_year",
     "sides": [["leap year", "leap years"], ["common year", "regular year", "normal year",
               "common years", "regular years", "normal years"]],
     "answer": "A common year has 365 days and a leap year has 366, with February 29 added. Leap "
               "years come every four years because Earth's orbit takes about 365¼ days, except "
               "century years not divisible by 400, so 2000 was a leap year but 1900 wasn't."},
    {"id": "time.decade_century_millennium",
     "sides": [["decade", "decades"], ["century", "centuries"], ["millennium", "millennia", "millenniums"]],
     "answer": "A decade is 10 years, a century is 100 years, and a millennium is 1,000 years. So the "
               "1990s were a decade, the 20th century ran from 1901 to 2000, and the second "
               "millennium ended at the close of 2000."},
    {"id": "time.gmt_utc",
     "sides": [["gmt", "greenwich mean time"], ["utc", "coordinated universal time"]],
     "answer": "For everyday purposes they show the same time. GMT (Greenwich Mean Time) is a time "
               "zone, London's in winter, originally based on the sun at Greenwich, while UTC "
               "(Coordinated Universal Time) is the precise atomic-clock standard the world sets "
               "its clocks by. Neither shifts for daylight saving; the UK moves to BST in summer."},
    {"id": "history.bc_ad",
     "sides": [["bc", "bce", "b c", "b c e", "before christ", "because"],
               ["ad", "ce", "a d", "c e", "anno domini", "common era"]],
     "tight": True,
     "answer": "Both count years from the traditional birth year of Jesus. BC (before Christ) counts "
               "backward from it, so 500 BC came before 100 BC, and AD (anno domini, 'in the year of "
               "the Lord') counts forward, as in AD 2024. BCE and CE (before the Common Era, Common "
               "Era) are the same dates with religion-neutral names. There's no year zero: 1 BC is "
               "followed by AD 1."},
    {"id": "grammar.noun_verb",
     "sides": [["noun", "nouns"], ["verb", "verbs"]],
     "answer": "A noun names a person, place, thing or idea, like teacher, Paris, apple or "
               "happiness, while a verb shows an action or a state of being, like run, think or is. "
               "Some words can be both: in 'I went for a run', run is a noun; in 'I run every day', "
               "it's a verb."},
    {"id": "grammar.adjective_adverb",
     "sides": [["adjective", "adjectives"], ["adverb", "adverbs"]],
     "answer": "An adjective describes a noun (a quick runner, the red car), while an adverb "
               "describes a verb, an adjective or another adverb (she ran quickly, very tall, quite "
               "slowly). Many adverbs are adjectives plus -ly, but not all: fast, well and often "
               "are adverbs too."},
    {"id": "grammar.simile_metaphor",
     "sides": [["simile", "similes"], ["metaphor", "metaphors"]],
     "answer": "Both compare two different things, but a simile says one is like or as the other "
               "('her smile was like sunshine', 'brave as a lion'), while a metaphor says one simply "
               "is the other ('her smile was sunshine', 'time is money'). Metaphors are more direct; "
               "similes flag the comparison with like or as."},
    {"id": "grammar.synonym_antonym",
     "sides": [["synonym", "synonyms"], ["antonym", "antonyms"]],
     "answer": "Synonyms are words with the same or nearly the same meaning, like big and large or "
               "happy and joyful. Antonyms are words with opposite meanings, like hot and cold or "
               "up and down. A thesaurus lists both."},
    {"id": "grammar.homophone_homonym_homograph",
     "sides": [["homophone", "homophones"], ["homonym", "homonyms"], ["homograph", "homographs"]],
     "answer": "Homophones sound the same but differ in meaning and often spelling, like to, too and "
               "two. Homographs are spelled the same but differ in meaning and sometimes sound, like "
               "lead (the metal) and lead (to guide). Homonyms, strictly, are both: same spelling "
               "and sound, different meanings, like bat (the animal) and bat (for baseball)."},
    {"id": "grammar.its_it_is",
     "sides": [["its"], ["it is", "it s"]],
     "tight": True,
     "answer": "It's is always short for 'it is' or 'it has' ('it's raining', 'it's been ages'), "
               "while its shows belonging, like his or her ('the dog wagged its tail'). Test it by "
               "saying 'it is' out loud: if the sentence still works, use it's; if not, use its."},
    {"id": "grammar.affect_effect",
     "sides": [["affect", "affects", "affected", "affecting"], ["effect", "effects"]],
     "tight": True,
     "answer": "Affect is usually a verb meaning to influence ('the rain affected the game'), and "
               "effect is usually a noun meaning the result ('the rain had a big effect'). A handy "
               "memory trick is RAVEN: Remember, Affect is a Verb, Effect is a Noun. The rare "
               "exception is 'to effect change', meaning to bring it about."},
    {"id": "grammar.then_than",
     "sides": [["then"], ["than"]],
     "tight": True,
     "answer": "Than is for comparisons ('she's taller than me', 'more than ten'), and then is about "
               "time or sequence ('we ate, then we left', 'back then'). A quick check: if you're "
               "comparing, use than, which has an a like compare."},
    {"id": "grammar.your_you_are",
     "sides": [["your"], ["you are", "youre"]],
     "tight": True,
     "answer": "Your shows that something belongs to you ('your phone'), while you're is short for "
               "'you are' ('you're late'). Test it by swapping in 'you are': if the sentence still "
               "makes sense, write you're; otherwise, your."},
    {"id": "grammar.there_their_they_are",
     "sides": [["there"], ["their"], ["they are", "theyre"]],
     "tight": True,
     "answer": "There is a place or introduces something ('over there', 'there is a cat'), their "
               "shows belonging ('their house'), and they're is short for 'they are' ('they're "
               "coming'). Tips: there contains 'here', their contains 'heir' (an owner), and if "
               "'they are' fits, use they're."},
    {"id": "grammar.to_too_two",
     "sides": [["to"], ["too"], ["two"]],
     "tight": True,
     "answer": "To is a preposition or part of a verb ('go to school', 'I want to eat'), too means "
               "also or excessively ('me too', 'too hot'), and two is the number 2. A memory trick: "
               "too has one more o than it needs, just like 'too much'."},
    {"id": "grammar.fewer_less",
     "sides": [["fewer"], ["less"]],
     "tight": True,
     "answer": "Use fewer for things you can count one by one ('fewer cars', 'fewer than ten "
               "people') and less for amounts you measure rather than count ('less traffic', 'less "
               "water', 'less time'). So the supermarket sign '10 items or less' should strictly "
               "say 'fewer'."},
    {"id": "grammar.who_whom",
     "sides": [["who"], ["whom"]],
     "tight": True,
     "answer": "Use who for the subject, the one doing the action ('Who called?'), and whom for the "
               "object, the one receiving it ('Whom did you call?', 'to whom'). The trick: if you'd "
               "answer with he, use who; if you'd answer with him, use whom. In casual speech, who "
               "is fine almost everywhere."},
    {"id": "grammar.lay_lie",
     "sides": [["lay", "laying", "laid"], ["lie", "lying"]],
     "tight": True,
     "answer": "Lay needs an object, something you put down ('lay the book on the table'), while lie "
               "means to recline and takes no object ('I need to lie down'). The confusing bit: the "
               "past tense of lie is lay ('yesterday I lay in bed'), and the past of lay is laid."},
    {"id": "grammar.a_an",
     "sides": [["a"], ["an"]],
     "tight": True,
     "answer": "Use 'an' before a vowel sound and 'a' before a consonant sound. It's the sound that "
               "counts, not the letter: an apple, an hour (silent h), an MRI, but a university and "
               "a one-off, because those start with a 'y' or 'w' sound."},
    {"id": "grammar.prefix_suffix",
     "sides": [["prefix", "prefixes"], ["suffix", "suffixes"]],
     "answer": "A prefix is added to the start of a word to change its meaning, like un- in unhappy "
               "or re- in redo. A suffix is added to the end, often changing the word's type or "
               "tense, like -ness in kindness, -ful in helpful or -ed in jumped."},
    {"id": "grammar.vowel_consonant",
     "sides": [["vowel", "vowels"], ["consonant", "consonants"]],
     "answer": "Vowels are the letters a, e, i, o and u (and sometimes y), sounds made with an open "
               "mouth and air flowing freely. Consonants are all the other letters, like b, t and "
               "s, made by partly blocking the air with your lips, teeth or tongue. Every English "
               "syllable needs a vowel sound."},
    {"id": "grammar.active_passive",
     "sides": [["active", "active voice"], ["passive", "passive voice"]],
     "also": [["voice", "sentence", "sentences", "verb", "verbs", "writing", "grammar"]],
     "answer": "In the active voice the subject does the action ('The dog chased the ball'); in the "
               "passive voice the subject receives it ('The ball was chased by the dog'). Active is "
               "usually clearer and shorter. Passive is useful when the doer is unknown or "
               "unimportant ('My bike was stolen')."},
    {"id": "grammar.first_third_person",
     "sides": [["first person"], ["second person"], ["third person"]],
     "not": ["shooter", "game", "games", "camera"],
     "answer": "First person tells the story from the narrator's own view, using I and we ('I opened "
               "the door'). Second person speaks to the reader as you. Third person describes "
               "characters from outside with he, she and they ('She opened the door'), either "
               "following one character's thoughts or knowing everyone's (omniscient)."},
    {"id": "language.british_american",
     "sides": [["british english", "british", "uk english", "english english"],
               ["american english", "american", "us english"]],
     "also": [["english", "spelling", "spellings", "spell", "words", "accent", "accents", "word",
               "vocabulary", "language"]],
     "answer": "The biggest differences are spelling (colour/color, centre/center, organise/"
               "organize), vocabulary (flat/apartment, lorry/truck, biscuit/cookie) and "
               "pronunciation, such as Americans sounding the r in 'car'. Grammar is nearly "
               "identical, and speakers of each understand the other easily."},
    {"id": "language.dialect_accent",
     "sides": [["dialect", "dialects"], ["accent", "accents"]],
     "answer": "An accent is just how words are pronounced, so two people can say the same sentence "
               "in different accents. A dialect goes further, with its own vocabulary and grammar "
               "as well as pronunciation, like Scots saying 'wee bairn' for 'small child'. Everyone "
               "has an accent, and many people speak a dialect."},
    {"id": "language.formal_informal",
     "sides": [["formal", "formal language"], ["informal", "casual", "informal language", "slang"]],
     "also": [["language", "writing", "english", "email", "emails", "letter", "letters", "speech",
               "tone", "speaking", "words"]],
     "answer": "Formal language avoids slang and contractions and uses complete sentences, for job "
               "applications, essays and people you don't know well ('I would appreciate your "
               "help'). Informal language is relaxed and personal, with contractions, slang and "
               "short sentences, for friends and family ('Can you give me a hand?')."},
    {"id": "reading.fact_opinion",
     "sides": [["fact", "facts"], ["opinion", "opinions"]],
     "answer": "A fact can be proven true or false with evidence, like 'Paris is the capital of "
               "France' or 'water boils at 100°C at sea level'. An opinion is a personal belief or "
               "judgment that can't be proven, like 'Paris is the most beautiful city'. Words like "
               "best, should, beautiful and I think are good clues to an opinion."},
    {"id": "reading.fiction_nonfiction",
     "sides": [["fiction"], ["nonfiction", "non fiction"]],
     "answer": "Fiction is made-up storytelling from the author's imagination, like novels, fairy "
               "tales and most films, even when set in real places. Nonfiction is about real "
               "people, events and facts, like biographies, history books, cookbooks and news. A "
               "historical novel is fiction; a history textbook is nonfiction."},
    {"id": "reading.biography_autobiography_memoir",
     "sides": [["biography", "biographies"], ["autobiography", "autobiographies"], ["memoir", "memoirs"]],
     "answer": "A biography is someone's life story written by another person, while an "
               "autobiography is written by the person themselves and covers their whole life. A "
               "memoir is also written by the subject but focuses on one theme or period, like "
               "childhood or a career, and leans more on feelings and memories."},
    {"id": "reading.myth_legend_fable",
     "sides": [["myth", "myths", "mythology"], ["legend", "legends"], ["fable", "fables"],
               ["folktale", "folktales", "folk tale", "folk tales", "fairy tale", "fairy tales"]],
     "answer": "A myth explains how the world or a custom came to be, usually with gods, like Greek "
               "myths about Zeus. A legend is said to be based on a real person or event but "
               "exaggerated over time, like King Arthur or Robin Hood. A fable is a short tale, "
               "often with talking animals, that ends with a moral, like the tortoise and the hare. "
               "Fairy tales add magic and happy endings."},
    {"id": "reading.plot_theme",
     "sides": [["plot", "plots"], ["theme", "themes"]],
     "also": [["story", "stories", "book", "books", "novel", "movie", "film", "reading", "english",
               "literature", "plot"]],
     "not": ["garden", "land", "party", "wedding", "decor", "decoration"],
     "answer": "The plot is what happens in a story: the chain of events from beginning to end. The "
               "theme is the deeper message or idea underneath, like friendship, courage or growing "
               "up. In 'The Tortoise and the Hare', the plot is the race; the theme is that slow and "
               "steady wins."},
    {"id": "reading.novel_novella_short_story",
     "sides": [["novel", "novels"], ["novella", "novellas"], ["short story", "short stories"]],
     "answer": "It mostly comes down to length. A short story usually runs under about 7,500 words "
               "and centers on a single event; a novella runs roughly 20,000 to 40,000 words, like "
               "'Of Mice and Men'; and a novel is longer, usually 50,000 words or more, with room "
               "for subplots and many characters."},
    {"id": "reading.prose_poetry",
     "sides": [["prose"], ["poetry", "poem", "poems", "verse"]],
     "answer": "Prose is ordinary written language in sentences and paragraphs, like novels, essays "
               "and articles. Poetry is arranged in lines and often stanzas, and leans on rhythm, "
               "sound, imagery and sometimes rhyme to pack meaning into fewer words. In poetry, "
               "where a line breaks is a choice; in prose, the text just wraps."},
    {"id": "gov.democracy_monarchy_dictatorship",
     "sides": [["democracy", "democracies", "democratic"], ["monarchy", "monarchies"],
               ["dictatorship", "dictatorships", "autocracy", "dictator"]],
     "answer": "In a democracy citizens choose their leaders in regular, free elections. In a "
               "monarchy a king or queen reigns, usually by inheritance; many today, like the UK, "
               "Japan and Sweden, are constitutional monarchies where the monarch is mostly "
               "symbolic and an elected parliament governs. A dictatorship is rule by one person or "
               "group with no free elections."},
    {"id": "gov.democracy_republic",
     "sides": [["democracy", "democracies"], ["republic", "republics"]],
     "answer": "A democracy is any system where the people hold power, either voting on laws "
               "directly or electing representatives. A republic is a country with no monarch, "
               "where leaders are elected and power is limited by a constitution. Most modern "
               "states mix the two: the US is a democratic republic, while the UK is a democracy "
               "but not a republic, since it has a king."},
    {"id": "gov.socialism_communism_capitalism",
     "sides": [["socialism", "socialist"], ["communism", "communist"], ["capitalism", "capitalist"]],
     "answer": "Under capitalism, businesses are privately owned and prices are set by markets. "
               "Socialism puts major industries and services under public or state ownership to "
               "share wealth more evenly, and can coexist with democracy and private business. "
               "Communism, as Marx described it, goes further: a classless society with no private "
               "property; in practice, communist states were run by a single party."},
    {"id": "gov.senate_house",
     "sides": [["senate", "senator", "senators"], ["house of representatives", "house", "congressman",
               "congresswoman", "representatives", "representative"]],
     "also": [["senate", "senator", "senators", "congress"]],
     "answer": "Both make up the US Congress and must pass every federal law. The House has 435 "
               "members, allocated by state population, who serve two-year terms and start tax and "
               "spending bills. The Senate has 100 members, two per state, serving six-year terms, "
               "and it confirms judges and approves treaties."},
    {"id": "history.ww1_ww2",
     "sides": [["world war 1", "world war i", "world war one", "first world war", "ww1", "wwi"],
               ["world war 2", "world war ii", "world war two", "second world war", "ww2", "wwii"]],
     "answer": "World War I (1914 to 1918) was fought mainly in Europe, largely in trenches, between "
               "the Allies (Britain, France, Russia, later the US) and the Central Powers (Germany, "
               "Austria-Hungary, the Ottomans). World War II (1939 to 1945) was bigger and truly "
               "global, pitting the Allies against Germany, Italy and Japan, and included the "
               "Holocaust and the first atomic bombs."},
    {"id": "history.middle_ages_renaissance",
     "sides": [["middle ages", "medieval", "dark ages"], ["renaissance"]],
     "answer": "The Middle Ages ran from about 500 to 1500 AD in Europe, shaped by feudal lords, the "
               "Church, castles and knights. The Renaissance, from about the 1300s to the 1600s and "
               "starting in Italy, revived ancient Greek and Roman learning, bringing realistic art "
               "from Leonardo and Michelangelo, new science, and the printing press."},
    {"id": "history.stone_bronze_iron_age",
     "sides": [["stone age"], ["bronze age"], ["iron age"]],
     "answer": "They're named after the main material for tools. In the Stone Age, by far the "
               "longest, people used stone, bone and wood and mostly lived as hunter-gatherers. The "
               "Bronze Age, from about 3300 BC, brought metal tools of copper and tin, plus the "
               "first cities and writing. The Iron Age, from about 1200 BC, used harder, more "
               "plentiful iron."},
    {"id": "history.greece_rome",
     "sides": [["greece", "greek", "greeks"], ["rome", "roman", "romans"]],
     "also": [["ancient", "empire", "mythology", "gods", "civilization", "civilizations", "history",
               "civilisation"]],
     "answer": "Ancient Greece was a collection of independent city-states like Athens and Sparta, "
               "famous for democracy, philosophy (Socrates, Plato, Aristotle), the Olympics and "
               "theater. Rome grew from one city into a vast empire that borrowed heavily from Greek "
               "culture but excelled at law, engineering, roads and aqueducts. Many Greek gods have "
               "Roman twins, like Zeus and Jupiter."},
    {"id": "history.primary_secondary_source",
     "sides": [["primary"], ["secondary"]],
     "also": [["source", "sources"]],
     "answer": "A primary source comes from the time or person being studied: a diary, letter, "
               "photo, speech or original research. A secondary source analyzes or explains "
               "primary sources afterward, like a textbook, biography or documentary. A WWII "
               "soldier's letter is primary; a history book about the war is secondary."},
    {"id": "comm.verbal_nonverbal",
     "sides": [["verbal", "verbal communication", "spoken"],
               ["nonverbal", "non verbal", "body language", "nonverbal communication",
                "non verbal communication"]],
     "answer": "Verbal communication is the words you use, spoken or written; nonverbal is everything "
               "else, like facial expressions, eye contact, gestures, posture and tone of voice. "
               "Both matter and work best together: when they clash, as when someone says 'I'm "
               "fine' with crossed arms, people usually believe the body language."},
    {"id": "comm.sympathy_empathy",
     "sides": [["sympathy", "sympathetic"], ["empathy", "empathetic", "empathic"]],
     "answer": "Sympathy is feeling sorry for someone ('I'm sorry you're going through this'), while "
               "empathy is putting yourself in their shoes and feeling it with them ('I can imagine "
               "how hard that is'). Empathy usually makes people feel more understood, because it "
               "connects rather than looks on from outside."},
    {"id": "comm.assertive_aggressive",
     "sides": [["assertive", "assertiveness"], ["aggressive", "aggression"], ["passive"]],
     "answer": "Being assertive means stating your needs and opinions clearly and calmly while "
               "respecting the other person ('I need this by Friday'). Aggressive means pushing your "
               "view at their expense, with blame, raised voices or threats. Passive is the other "
               "extreme, staying quiet to avoid conflict. Assertiveness is the healthy middle."},
    {"id": "comm.introvert_extrovert",
     "sides": [["introvert", "introverts", "introverted", "introversion"],
               ["extrovert", "extroverts", "extroverted", "extravert", "extraverts", "extroversion"],
               ["ambivert", "ambiverts"]],
     "answer": "Introverts recharge by spending time alone and usually prefer small groups and deep "
               "one-on-one talks, while extroverts get energized by being around people and enjoy "
               "busy social settings. It's about energy, not shyness: an introvert can be confident "
               "and outgoing, just drained afterward. Many people fall in between as ambiverts."},
    {"id": "shapes.geometric_organic",
     "sides": [["geometric", "geometric shapes", "geometric shape"], ["organic", "organic shapes", "organic shape",
                                                                       "freeform", "free form"]],
     "also": [["shape", "shapes", "art", "design", "pattern", "patterns", "drawing"]],
     "answer": "Geometric shapes are precise and regular, with straight lines, exact angles or "
               "perfect curves that can be measured, like squares, triangles and circles; they feel "
               "orderly and man-made. Organic shapes are irregular and flowing, like leaves, "
               "clouds, puddles or the outline of an animal; they feel natural and relaxed. Artists "
               "often mix the two for contrast."},
    {"id": "math.arithmetic_geometric_sequence",
     "sides": [["arithmetic", "arithmetic sequence", "arithmetic sequences", "arithmetic progression"],
               ["geometric", "geometric sequence", "geometric sequences", "geometric progression"]],
     "also": [["sequence", "sequences", "series", "progression", "progressions", "pattern", "patterns"]],
     "answer": "In an arithmetic sequence you add the same number each time, like 3, 7, 11, 15 "
               "(add 4), so it grows in a straight line. In a geometric sequence you multiply by the "
               "same number each time, like 3, 6, 12, 24 (times 2), so it grows faster and faster. "
               "Check the gaps: equal differences mean arithmetic, equal ratios mean geometric."},
    {"id": "math.sequence_series",
     "sides": [["sequence", "sequences"], ["series"]],
     "also": [["math", "maths", "number", "numbers", "terms", "term", "sum", "pattern", "arithmetic",
               "geometric", "sequence", "sequences"]],
     "answer": "A sequence is an ordered list of numbers following a rule, like 2, 4, 6, 8. A series "
               "is what you get when you add the terms of a sequence together: 2 + 4 + 6 + 8 = 20. "
               "So the sequence is the list, and the series is its sum."},
    {"id": "graphs.bar_line_pie",
     "sides": [["bar graph", "bar graphs", "bar chart", "bar charts"], ["line graph", "line graphs", "line chart",
                                                                         "line charts"],
               ["pie chart", "pie charts", "pie graph", "circle graph"], ["pictograph", "pictographs"]],
     "answer": "A bar graph compares amounts across categories, like votes for each favorite fruit. A "
               "line graph shows how something changes over time, like temperature through a week, "
               "so you can spot trends. A pie chart shows parts of a whole as slices of a circle, "
               "like how you spend a day, and works only when the parts add up to 100%."},
    {"id": "graphs.bar_histogram",
     "sides": [["bar graph", "bar graphs", "bar chart", "bar charts"], ["histogram", "histograms"]],
     "answer": "A bar graph compares separate categories, like pets owned by a class, with gaps "
               "between the bars, and the order of bars doesn't matter. A histogram shows how "
               "numerical data is spread across ranges, like test scores grouped 60 to 69, 70 to "
               "79 and so on, so the bars touch and their order follows the number line."},
    {"id": "gov.local_state_federal",
     "sides": [["local", "local government", "city government", "city council", "county"],
               ["state", "state government"], ["federal", "federal government", "national", "national government"]],
     "also": [["government", "governments", "council", "laws", "law", "services", "taxes"]],
     "answer": "Local government, the city or county council and mayor, runs everyday services like "
               "trash pickup, parks, police, libraries and local roads. State government handles "
               "things like schools, driver's licenses, state highways and most criminal law. The "
               "federal government covers the whole country: the military, foreign policy, money, "
               "national parks and interstate trade."},
    {"id": "gov.mayor_governor",
     "sides": [["mayor", "mayors"], ["governor", "governors"], ["president"]],
     "answer": "A mayor leads a city or town government, overseeing local services like police, "
               "parks and roads. A governor leads a state (or province) and signs or vetoes state "
               "laws and runs state agencies. A president leads the national government. Each is "
               "elected by the voters in their own city, state or country."},
    {"id": "grammar.preposition_conjunction",
     "sides": [["preposition", "prepositions"], ["conjunction", "conjunctions"]],
     "answer": "A preposition links a noun or pronoun to the rest of the sentence, usually showing "
               "place or time: in, on, under, after, with ('the cat sat under the table'). A "
               "conjunction joins words, phrases or whole clauses: and, but, or, because, although "
               "('I was tired, but I kept going'). Some words, like 'before' and 'after', can be "
               "either."},
    {"id": "grammar.pronoun_noun",
     "sides": [["pronoun", "pronouns"], ["noun", "nouns"]],
     "answer": "A noun names a person, place, thing or idea, like Maria, school or kindness. A pronoun "
               "stands in for a noun so you don't have to repeat it, like she, it, they, we or him: "
               "'Maria lost her bag, so she looked for it.' Pronouns only make sense when it's clear "
               "which noun they replace."},
    {"id": "grammar.common_proper_noun",
     "sides": [["common noun", "common nouns", "common"], ["proper noun", "proper nouns", "proper"]],
     "also": [["noun", "nouns"]],
     "answer": "A common noun is a general word for a person, place or thing, like city, river or "
               "teacher, written in lowercase. A proper noun names a specific one and starts with a "
               "capital letter, like Paris, the Nile or Mr. Lee."},
    {"id": "writing.paraphrase_summary_quote",
     "sides": [["paraphrase", "paraphrasing", "paraphrased"], ["summary", "summarize", "summarizing", "summarise",
                                                                "summarising"],
               ["quote", "quoting", "quotation", "quotations", "direct quote"]],
     "answer": "Quoting copies the author's exact words inside quotation marks. Paraphrasing restates "
               "one specific passage in your own words, at about the same length. Summarizing "
               "condenses the main ideas of a whole text or section into a much shorter version. "
               "All three need a citation, because the ideas still belong to the source."},
    {"id": "reading.main_idea_theme",
     "sides": [["main idea", "main ideas", "central idea"], ["theme", "themes"]],
     "also": [["story", "stories", "book", "text", "passage", "reading", "article", "paragraph", "main idea"]],
     "answer": "The main idea is what a text is mostly about, usually stated or easy to sum up in a "
               "sentence: 'Bees are vital pollinators.' A theme is the deeper life lesson or message "
               "a story conveys, which the reader has to infer, like 'kindness is worth more than "
               "wealth'. Informational texts have main ideas; stories have themes."},
    {"id": "reading.inference_prediction",
     "sides": [["inference", "inferences", "infer", "inferring"], ["prediction", "predictions", "predict", "predicting"]],
     "answer": "An inference is a conclusion about what's happening now, drawn from clues plus what "
               "you already know: a character with a wet umbrella has probably been out in the rain. "
               "A prediction is a guess about what will happen next, which you can check later as "
               "you keep reading."},
    {"id": "dance.styles",
     "sides": [["ballet"], ["contemporary", "contemporary dance", "modern dance", "modern"], ["jazz", "jazz dance"],
               ["hip hop", "hip hop dance", "street dance"], ["tap", "tap dance", "tap dancing"]],
     "also": [["dance", "dances", "dancing", "dancer", "dancers", "ballet"]],
     "answer": "Ballet is the classical style, with strict technique, turned-out legs, pointe shoes "
               "and graceful, upright lines. Contemporary dance grew out of ballet and modern dance "
               "and is freer and more expressive, often barefoot and using the floor. Jazz is "
               "energetic and showy, as in musicals; hip-hop is street-born and rhythmic; and tap "
               "uses metal-tipped shoes to make the rhythm."},
    {"id": "dance.salsa_bachata_tango",
     "sides": [["salsa"], ["bachata"], ["merengue"], ["tango"]],
     "also": [["dance", "dances", "dancing", "class", "classes", "music", "salsa", "bachata", "tango", "merengue"]],
     "not": ["recipe", "chips", "sauce", "tomato", "tomatoes", "verde"],
     "answer": "Salsa is fast and spinny, with quick footwork and lots of turns on an eight-count "
               "beat, rooted in Cuba and New York. Bachata, from the Dominican Republic, is slower "
               "and closer, a side-to-side step with a hip tap on the fourth beat. Merengue is the "
               "easiest to start: a simple marching step. Tango, from Argentina, is dramatic, with "
               "sharp, gliding walks in a close embrace."},
    {"id": "art.impressionism_expressionism",
     "sides": [["impressionism", "impressionist", "impressionists"], ["expressionism", "expressionist",
                                                                      "expressionists"],
               ["realism", "realist"], ["abstract", "abstract art", "abstraction", "abstract expressionism"],
               ["surrealism", "surrealist"]],
     "answer": "Realism paints the world as it looks. Impressionism, like Monet, captures fleeting "
               "light and color with quick, visible brushstrokes, usually outdoors. Expressionism, "
               "like Munch's The Scream, distorts color and form to show feelings rather than "
               "reality. Surrealism, like Dalí, paints dreamlike scenes, and abstract art drops "
               "recognizable subjects altogether, using shape and color alone."},
    {"id": "art.drawing_painting",
     "sides": [["drawing", "drawings", "sketching", "sketch"], ["painting", "paintings"]],
     "also": [["art", "artist", "learn", "learning", "beginner", "beginners", "hobby", "class", "classes",
               "pencil", "canvas"]],
     "not": ["walls", "wall", "house", "room", "nails"],
     "answer": "Drawing uses dry tools like pencil, charcoal, pen or pastel to make lines and shading, "
               "so it's cheap, portable and the best way to learn shape, proportion and light. "
               "Painting uses wet paint and brushes to build up color and texture across a surface, "
               "with more mess and gear. Many artists sketch first, then paint."},
    {"id": "history.revolution_rebellion",
     "sides": [["revolution", "revolutions"], ["rebellion", "rebellions", "revolt", "revolts", "uprising", "uprisings"],
               ["coup", "coups"]],
     "not": ["rotation", "rotate", "orbit", "earth", "sun", "planet"],
     "answer": "A rebellion or revolt is an uprising against those in power, which may be put down "
               "and change nothing, like many peasant revolts. A revolution is one that succeeds in "
               "transforming the system itself, like the American and French Revolutions. A coup is "
               "a sudden seizure of power by a small group, often the military, without a broad "
               "popular movement."},
    {"id": "history.empire_kingdom",
     "sides": [["empire", "empires"], ["kingdom", "kingdoms"], ["country", "nation", "republic"]],
     "also": [["empire", "empires", "kingdom", "kingdoms", "history", "ancient", "ruler", "rulers", "king", "emperor"]],
     "answer": "A kingdom is a single state ruled by a king or queen. An empire is a much larger "
               "realm where one power rules over many different peoples and lands, often conquered, "
               "under an emperor, like the Roman, Ottoman or British Empires. So an empire can "
               "contain several kingdoms."},
    {"id": "comm.listening_hearing",
     "sides": [["listening", "listen", "active listening"], ["hearing", "hear"]],
     "answer": "Hearing is passive: your ears pick up sound whether you try or not. Listening is "
               "active: paying attention to the words, tone and meaning, then showing it by asking "
               "questions, nodding or summing up what the other person said. Good listeners make "
               "people feel understood, which is why it's one of the most valued communication "
               "skills."},
]
