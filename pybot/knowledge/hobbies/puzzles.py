"""Puzzles and tabletop skills as hobbies: jigsaws, crosswords, sudoku, the Rubik's cube and
juggling (format in __init__.py). A `solve` cell answers "How do I solve it?", "best strategy"
and "when I'm stuck" asks; rows without one leave those asks to the later facets."""

HOBBIES = [
    {"id": "jigsaw",
     "names": ["jigsaw puzzles", "jigsaw puzzle", "jigsaws", "jigsaw", "1000 piece puzzle", "1000 piece puzzles",
               "500 piece puzzle", "500 piece puzzles"],
     "take": "Jigsaw puzzles are a great relaxing hobby: they focus your mind, give you a break from screens, and you "
             "can do them alone or with family. Start with a 500-piece puzzle with a bold, busy picture, then move up "
             "to 1,000 pieces.",
     "start": "Sort out the edge pieces first and build the frame, then group the rest by color, pattern and shape "
              "on trays or box lids. Do the most distinctive areas, like text, faces or bright objects, before skies "
              "and solid colors, and work in good light.",
     "solve": "Build the frame from the edge pieces first, then sort the rest by color and pattern and finish the "
              "distinctive areas before the plain ones. For skies and solid colors, sort by shape (how many knobs "
              "and holes) and test pieces row by row. Taking a break often makes stuck spots click.",
     "first": "Good first jigsaws are 300 to 500 pieces with a bold, busy picture, like a colorful street, a "
              "bookshelf or a collage, from brands like Ravensburger or Buffalo Games, whose pieces fit snugly. Save "
              "big skies, oceans and gradients for later.",
     "supplies": "All you really need is a puzzle and a flat table, but a roll-up puzzle mat or a puzzle board with "
                 "sorting trays lets you pause and put it away, and a good lamp helps. Puzzle glue and a frame let you "
                 "hang a finished favorite.",
     "time": "A 500-piece puzzle takes most people about 2 to 5 hours, and a 1,000-piece puzzle about 6 to 15 hours, "
             "depending on the picture: skies, water and solid colors take far longer than busy, colorful scenes.",
     "hard": "Not hard, just patient: anyone can finish one with the edges-first, sort-by-color method. Difficulty "
             "grows with the piece count and with plain areas like skies, so start at 300 to 500 pieces.",
     "ask": ""},
    {"id": "crosswords",
     "names": ["crosswords", "crossword", "crossword puzzles", "crossword puzzle", "cryptic crosswords",
               "cryptic crossword", "cryptics"],
     "take": "Crosswords are a great hobby for the mind: they build your vocabulary and general knowledge, and a daily "
             "puzzle is a nice ritual. Start with Monday New York Times or USA Today puzzles, the easiest, and work up "
             "through the week.",
     "start": "Start with easy puzzles, like the Monday New York Times crossword (they get harder through the week), "
              "USA Today or the NYT Mini. Fill in the answers you're sure of first, especially fill-in-the-blank "
              "clues, then use those letters to crack the crossing words.",
     "solve": "Fill in the answers you're sure of first, especially fill-in-the-blanks and short clues, and let the "
              "crossing letters do the rest. Match the clue's tense and number, since the answer always does, and "
              "read a question mark as a hint of wordplay. If you're stuck, step away and come back with fresh eyes.",
     "improve": "Solve one every day at Monday or Tuesday level, then look up what you missed: crosswords reuse a set "
                "of short words like ERA, ALOE and OREO. Learn the clue signals too: a question mark means wordplay, "
                "and 'Abbr.' means the answer is an abbreviation.",
     "time": "With a puzzle a day, most people can finish Monday and Tuesday New York Times crosswords within a few "
             "weeks and Thursdays within several months, as you learn the common crossword words and the tricks "
             "behind themed clues.",
     "hard": "They can be, but you can start easy: Monday NYT, USA Today and mini crosswords are made for beginners, "
             "and you'll pick up the common crossword words fast. Cryptic crosswords are the hardest kind, since "
             "every clue is a word puzzle.",
     "ask": ""},
    {"id": "sudoku",
     "names": ["sudoku", "sudokus", "sudoku puzzles", "sudoku puzzle", "killer sudoku"],
     "take": "Sudoku is a great quiet hobby: it's pure logic with no math, and a puzzle a day keeps your mind sharp. "
             "Start with easy puzzles in a newspaper or a free app like Sudoku.com, and use pencil marks.",
     "start": "Every row, column and 3x3 box must hold the digits 1 to 9 exactly once. Start with easy puzzles: for "
              "each digit, scan the rows and columns to find the one cell in a box where it can go. When you get "
              "stuck, pencil in the possible digits for each empty cell.",
     "solve": "Start by scanning: for each digit, look along the rows and columns to find the only cell in a box "
              "where it fits. Then look for cells that can hold just one digit. When that stalls, pencil in every "
              "cell's candidates and look for pairs, two cells in a row, column or box that share the same two "
              "options. Never guess.",
     "improve": "Do a puzzle a day at the level just above comfortable, and learn one technique at a time: hidden "
                "singles, naked pairs, pointing pairs, then X-wings. Keep your pencil marks tidy and avoid guessing, "
                "since a well-made sudoku always has a logical next step.",
     "time": "An easy sudoku takes most beginners about 10 to 20 minutes and a hard one 30 minutes to an hour or "
             "more. With daily practice you'll be noticeably faster within a few weeks.",
     "hard": "Not if you start easy: sudoku takes logic, not math, and easy puzzles only need scanning for where each "
             "digit can go. Hard and expert puzzles need techniques like pairs and X-wings, which you'll pick up "
             "over a few weeks.",
     "ask": ""},
    {"id": "rubiks_cube",
     "names": ["rubik's cube", "rubik's cubes", "rubiks cube", "rubiks cubes", "rubik cube", "rubix cube",
               "rubix cubes", "speedcubing", "speed cubing", "speedcube", "speedcubes", "speedcuber"],
     "loose": ["cubing"],
     "take": "Learning the Rubik's cube is a fun, satisfying skill: anyone can solve it with the beginner's method, "
             "and it's cheap and fits in a pocket. Learn the layer-by-layer method from a free tutorial, then speed "
             "up with a smooth speedcube.",
     "start": "Learn the beginner's layer-by-layer method: make a white cross, fill in the white corners, solve the "
              "middle-layer edges, make a yellow cross on top, then place and twist the last corners. Each step needs "
              "one short move sequence, and free guides like J Perm's on YouTube walk you through it.",
     "solve": "Use the beginner's layer-by-layer method: make a white cross, fill in the white corners, solve the "
              "middle-layer edges, make a yellow cross on top, then place and twist the last corners. Each step uses "
              "one short move sequence, and free guides like J Perm's on YouTube or the official Rubik's guide show "
              "them.",
     "supplies": "All you need is a cube, but a magnetic 3x3 speedcube, like a MoYu RS3 M or a GAN, turns much more "
                 "smoothly than the original Rubik's brand and costs about $10 to $40.",
     "improve": "Switch to a smooth magnetic speedcube and learn the CFOP method: solve a cross on the bottom, pair "
                "corners and edges for the first two layers (F2L), then learn the last-layer algorithms (OLL and "
                "PLL) a few at a time. Time your solves with an app like csTimer to track progress.",
     "time": "Most people learn to solve a Rubik's cube with the beginner's method in a few days to a week, practicing "
             "an hour or so a day. Getting under a minute takes a few weeks to months, and under 20 seconds means "
             "learning the CFOP method.",
     "hard": "Not as hard as it looks: the beginner's method needs only a handful of short move sequences, and most "
             "people can solve it within a week. Solving it fast is the hard part, which is where speedcubing "
             "methods like CFOP come in.",
     "ask": ""},
    {"id": "juggling",
     "names": ["learn to juggle", "learning to juggle", "learn juggling", "learning juggling", "how to juggle",
               "juggling balls", "juggling clubs", "juggle three balls", "juggle 3 balls", "juggling three balls",
               "juggling 3 balls", "juggling as a hobby", "start juggling", "teach myself to juggle"],
     "loose": ["juggling", "juggle"],
     "not": ["work and", "school and", "jobs", "responsibilities", "schedule", "schedules", "deadlines", "priorities",
             "two kids", "family and", "finances"],
     "take": "Juggling is a fun, quirky hobby: it sharpens coordination and focus, and you can practice for a few "
             "minutes a day almost anywhere. Start with three soft beanbag balls, which don't roll away when you "
             "drop them.",
     "start": "Start with one beanbag ball, tossing it in an arc from hand to hand at about eye level. Then use two: "
              "throw the first, and when it peaks, throw the second under it. Once that's smooth, add the third, "
              "always throwing the next ball as the last one peaks. Practice over a bed to save bending down.",
     "supplies": "All you need are three beanbag juggling balls, about 120 to 130 g (4 to 4.5 oz) each, which cost "
                 "about $10 and stay where they land. Scarves are great for kids and slow learners because they fall "
                 "slowly; clubs and rings come later.",
     "time": "Most people can juggle three balls in a basic cascade after a week or two of practice, 10 to 15 "
             "minutes a day. Tricks and four or five balls take months.",
     "hard": "Not as hard as it looks: most people learn the basic three-ball cascade in a week or two of short daily "
             "practice. The secret is building up from one ball and throwing to the same height every time.",
     "ask": ""},
]
