"""Examples for language, maths and everyday concepts."""

EXAMPLES = [
    {"id": "lang.simile", "any": ["simile", "similes"],
     "examples": [
         ("as busy as a bee", "\"As busy as a bee\" is a classic simile: it compares a busy person to a bee using "
                              "\"as\"."),
         ("slept like a log", "\"She slept like a log\" is another, comparing deep sleep to a log that never moves."),
         ("as strong as an ox", "\"as strong as an ox\""), ("as cold as ice", "\"as cold as ice\"")]},
    {"id": "lang.metaphor", "any": ["metaphor", "metaphors"],
     "examples": [
         ("the classroom was a zoo", "\"The classroom was a zoo\" is a good example: it says the room was a zoo, "
                                     "without \"like\" or \"as\", to show how wild it was."),
         ("time is money", "\"Time is money\" is another."), ("a heart of gold", "\"she has a heart of gold\"")]},
    {"id": "lang.personification", "any": ["personification", "personify"],
     "examples": [
         ("the wind whispered", "\"The wind whispered through the trees\" is a good example: wind can't whisper, "
                                "but giving it a human action paints a quiet, gentle scene."),
         ("the sun smiled", "\"The sun smiled down on us\" is another.")]},
    {"id": "lang.hyperbole", "any": ["hyperbole", "exaggeration"],
     "examples": [
         ("i could eat a horse", "\"I'm so hungry I could eat a horse\" is the classic example: nobody means it "
                                 "literally, it just stresses how hungry they are."),
         ("a million times", "\"I've told you a million times\" is another.")]},
    {"id": "lang.onomatopoeia", "any": ["onomatopoeia"],
     "examples": [
         ("buzz", "\"Buzz\" is a good example: the word sounds like the noise a bee makes."),
         ("sizzle", "\"Sizzle\", \"boom\", \"splash\" and \"meow\" work the same way.")]},
    {"id": "lang.alliteration", "any": ["alliteration"],
     "examples": [
         ("peter piper", "\"Peter Piper picked a peck of pickled peppers\" is the classic example: almost every "
                         "word starts with the same p sound."),
         ("sally sells seashells", "\"Sally sells seashells by the seashore\" is another.")]},
    {"id": "lang.idiom", "any": ["idiom", "idioms"],
     "examples": [
         ("break a leg", "\"Break a leg\" is a good example: it means \"good luck\", not anything about legs."),
         ("a piece of cake", "\"It's a piece of cake\", meaning something is easy, is another."),
         ("raining cats and dogs", "\"it's raining cats and dogs\"")]},
    {"id": "lang.oxymoron", "any": ["oxymoron", "oxymorons"],
     "examples": [
         ("jumbo shrimp", "\"Jumbo shrimp\" is a classic example: two words with opposite meanings side by side."),
         ("deafening silence", "\"Deafening silence\" is another.")]},
    {"id": "lang.homophone", "any": ["homophone", "homophones"],
     "examples": [
         ("there their they're", "\"There\", \"their\" and \"they're\" are the classic example: they sound the "
                                 "same but mean different things."),
         ("to too two", "\"To\", \"too\" and \"two\" are another set.")]},
    {"id": "lang.compound_word", "any": ["compound word*"],
     "examples": [
         ("sunflower", "\"Sunflower\" is a good example: \"sun\" plus \"flower\" make one new word."),
         ("toothbrush", "\"Toothbrush\", \"rainbow\" and \"football\" are compound words too.")]},
    {"id": "lang.noun_verb", "any": ["noun and a verb", "noun and verb", "nouns and verbs"],
     "examples": [
         ("the dog barked", "In \"The dog barked loudly\", \"dog\" is the noun, the thing doing something, and "
                            "\"barked\" is the verb, the action."),
         ("maria sings", "In \"Maria sings\", \"Maria\" is the noun and \"sings\" is the verb.")]},
    {"id": "lang.noun", "any": ["noun", "nouns", "proper noun*", "common noun*"],
     "not": ["verb", "verbs", "pronoun*"],
     "examples": [
         ("dog", "\"Dog\" is a simple example: a noun names a person, place, thing or idea, like \"teacher\", "
                 "\"Paris\" or \"happiness\"."),
         ("london", "\"London\" and \"Maria\" are proper nouns, so they start with a capital letter.")]},
    {"id": "lang.verb", "any": ["verb", "verbs", "action verb*"],
     "not": ["noun", "nouns"],
     "examples": [
         ("run", "\"Run\" is a simple example: a verb is an action or state, like \"jump\", \"think\" or \"is\"."),
         ("she laughed", "In \"She laughed\", \"laughed\" is the verb.")]},
    {"id": "lang.adjective", "any": ["adjective", "adjectives"],
     "examples": [
         ("blue", "In \"the tall, blue house\", \"tall\" and \"blue\" are adjectives: they describe the noun."),
         ("happy", "\"Happy\", \"soft\" and \"noisy\" are adjectives too.")]},
    {"id": "lang.adverb", "any": ["adverb", "adverbs"],
     "examples": [
         ("quickly", "In \"She ran quickly\", \"quickly\" is the adverb: it tells how she ran."),
         ("yesterday", "\"Yesterday\", \"very\" and \"often\" are adverbs too.")]},
    {"id": "lang.pronoun", "any": ["pronoun", "pronouns"],
     "examples": [
         ("she", "In \"Maya lost her keys, so she looked everywhere\", \"her\" and \"she\" are pronouns standing in "
                 "for Maya."),
         ("they", "\"I\", \"you\", \"it\", \"we\" and \"they\" are pronouns too.")]},
    {"id": "lang.preposition", "any": ["preposition", "prepositions"],
     "examples": [
         ("under", "In \"The cat hid under the bed\", \"under\" is the preposition: it shows where the cat is."),
         ("on", "\"On\", \"behind\", \"between\" and \"after\" are prepositions too.")]},
    {"id": "lang.conjunction", "any": ["conjunction", "conjunctions"],
     "examples": [
         ("and", "In \"I wanted to go, but it rained\", \"but\" is the conjunction joining the two parts."),
         ("because", "\"And\", \"or\", \"so\" and \"because\" are conjunctions too.")]},
    {"id": "lang.prefix", "any": ["prefix", "prefixes"],
     "examples": [
         ("un", "\"Un-\" is a good example: add it to \"happy\" and you get \"unhappy\", meaning not happy."),
         ("re", "\"Re-\", as in \"redo\" (do again), is another.")]},
    {"id": "lang.suffix", "any": ["suffix", "suffixes"],
     "examples": [
         ("ful", "\"-ful\" is a good example: \"help\" becomes \"helpful\", full of help."),
         ("less", "\"-less\", as in \"fearless\", is another.")]},
    {"id": "lang.palindrome", "any": ["palindrome", "palindromes"],
     "examples": [
         ("racecar", "\"Racecar\" is the classic example: it reads the same forward and backward."),
         ("level", "\"Level\", \"noon\" and \"kayak\" are palindromes too.")]},
    {"id": "lang.synonym", "any": ["synonym", "synonyms"],
     "examples": [
         ("happy and joyful", "\"Happy\" and \"joyful\" are a good example: different words with nearly the same "
                              "meaning."),
         ("big and large", "\"Big\" and \"large\" are another pair.")]},
    {"id": "lang.antonym", "any": ["antonym", "antonyms", "opposites"],
     "examples": [
         ("hot and cold", "\"Hot\" and \"cold\" are a classic example: words with opposite meanings."),
         ("up and down", "\"Up\" and \"down\" are another pair.")]},
    {"id": "lang.mnemonic", "any": ["mnemonic", "mnemonics", "memory trick*", "memory device*"],
     "examples": [
         ("pemdas", "\"Please Excuse My Dear Aunt Sally\" (PEMDAS) is a famous one: the first letters give the "
                    "order of operations, parentheses, exponents, multiply, divide, add, subtract."),
         ("roy g biv", "\"ROY G BIV\" for the rainbow's colors is another: red, orange, yellow, green, blue, "
                       "indigo, violet."),
         ("never eat soggy waffles", "\"Never Eat Soggy Waffles\" for north, east, south, west")]},
    {"id": "math.prime", "any": ["prime number*", "prime"],
     "not": ["minister*", "amazon", "time", "rib", "video", "day", "days", "member*", "location"],
     "examples": [
         ("7", "7 is a good example: it can only be divided evenly by 1 and itself."),
         ("2", "2 is the only even prime, and 3, 5, 11 and 13 are primes too.")]},
    {"id": "math.composite", "any": ["composite number*"],
     "examples": [
         ("6", "6 is a simple example: it can be divided evenly by 1, 2, 3 and 6, so it has more than two "
               "factors."),
         ("9", "4, 8, 9 and 10 are composite too.")]},
    {"id": "math.fraction", "any": ["fraction", "fractions", "equivalent fraction*"],
     "examples": [
         ("1/2", "1/2 is the simplest example: one of two equal parts, like half a pizza."),
         ("2/4", "2/4 and 4/8 are equivalent to 1/2, because they name the same amount.")]},
    {"id": "math.linear_equation", "any": ["linear equation*", "slope and y intercept", "slope intercept",
                                           "slope and intercept"],
     "examples": [
         ("y = 2x + 3", "y = 2x + 3 is a simple one: the slope is 2, so the line rises 2 for every 1 step to the "
                        "right, and the y-intercept is 3, where it crosses the y-axis."),
         ("y = -x + 1", "In y = -x + 1 the slope is -1, so the line goes down, and it crosses the y-axis at 1.")]},
    {"id": "math.angle", "any": ["right angle*", "acute angle*", "obtuse angle*"],
     "examples": [
         ("the corner of a book", "The corner of a book is a right angle, exactly 90 degrees."),
         ("a slice of pizza", "The tip of a pizza slice is an acute angle, less than 90 degrees, and a reclining "
                              "chair leaned back makes an obtuse one, more than 90.")]},
    {"id": "math.symmetry", "any": ["symmetry", "symmetrical", "line of symmetry"],
     "examples": [
         ("a butterfly", "A butterfly is a classic example: draw a line down its middle and the two wings match "
                         "like mirror images."),
         ("the letter a", "The letter A, a heart shape and a human face are symmetrical too.")]},
    {"id": "math.parallel", "any": ["parallel lines", "perpendicular lines", "parallel line", "perpendicular line"],
     "examples": [
         ("railroad tracks", "Railroad tracks are the classic example of parallel lines: they run side by side and "
                             "never meet."),
         ("a plus sign", "The two lines of a plus sign are perpendicular: they cross at a right angle.")]},
    {"id": "math.shape_building", "any": ["building that uses triangles", "buildings that use triangles",
                                          "triangles in architecture", "triangle in architecture"],
     "examples": [
         ("the louvre pyramid", "The Louvre Pyramid in Paris is a famous example: glass triangles form its "
                                "pyramid shape."),
         ("the eiffel tower", "The Eiffel Tower is another: its iron frame is full of triangles, the strongest "
                              "shape for holding weight.")]},
    {"id": "econ.goods_services", "any": ["goods and services", "goods or services", "a good and a service",
                                         "good and a service"],
     "examples": [
         ("apples", "Apples at the grocery store are a good example of goods, things you can touch and buy."),
         ("a haircut", "A haircut is a service: someone does work for you rather than selling you an object.")]},
    {"id": "econ.needs_wants", "any": ["needs and wants", "a need and a want", "need and want"],
     "examples": [
         ("food", "Food is a need, something you must have to live, while a video game is a want, nice to have."),
         ("a coat", "A warm coat is a need in winter; a designer coat is a want.")]},
    {"id": "hist.primary_source", "any": ["primary source*"],
     "examples": [
         ("a diary", "A diary is a classic example: Anne Frank's diary was written by someone living through the "
                     "events."),
         ("photographs", "Letters, photographs and speeches from the time are primary sources too.")]},
    {"id": "hist.secondary_source", "any": ["secondary source*"],
     "examples": [
         ("a textbook", "A history textbook is a good example: it explains events using other people's accounts."),
         ("an encyclopedia", "Encyclopedias and biographies are secondary sources too.")]},
    {"id": "comm.nonverbal", "any": ["non verbal communication", "nonverbal communication", "body language",
                                     "non verbal", "nonverbal"],
     "examples": [
         ("a smile", "A smile is a good example: it shows warmth and friendliness before you say a word."),
         ("crossed arms", "Crossed arms are another: they can read as closed off or defensive."),
         ("eye contact", "eye contact")]},
    {"id": "culture.tradition", "any": ["tradition", "traditions", "cultural tradition*"],
     "not": ["family", "families", "start", "our", "my", "we", "in"],
     "examples": [
         ("thanksgiving", "Thanksgiving dinner in the United States is a good example: families gather each "
                          "November for turkey and give thanks."),
         ("lunar new year", "Lunar New Year is another: families clean house, share big meals and give red "
                            "envelopes of money for luck.")]},
]
