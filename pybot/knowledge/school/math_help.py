"""Help with one of the four basic operations ("I'm having trouble with basic addition. Can you help
me?"), which reached the ask-for-details reply: what the operation means, one strategy that makes it
easier, a way to check, and a question about the problem. Sums to work out go to the arithmetic module."""

_HELP = ["help", "trouble", "struggl*", "hard", "difficult", "confus*", "explain", "understand*", "learn*", "tips",
         "practice", "practise", "teach*", "stuck", "get better", "good at", "bad at"]
_NOT = ["house", "home addition", "room addition", "extension", "build*", "contractor", "permit*", "garage",
        "new addition", "baby", "puppy", "kitten", "team", "family", "excel", "spreadsheet", "python", "code",
        "coding", "long division", "fraction*", "decimal*", "polynomial*", "matri*", "vector*", "cell division",
        "mitosis", "meiosis", "football", "soccer", "league", "army", "company"]

ENTRIES = [
    {"id": "school.math.help_addition",
     "any": ["basic addition", "addition", "adding numbers", "adding up numbers", "simple addition", "addition facts",
             "add numbers", "adding"],
     "also": [_HELP],
     "not": _NOT + ["subtract*", "multipl*", "divid*", "division"],
     "answers": ["Sure! Addition is putting groups together: 3 + 4 means 3 things and 4 more, 7 in all. Start from the "
                 "bigger number and count on the smaller one (for 7 + 2, say 8, 9), and learn the pairs that make 10, "
                 "like 3 + 7 and 4 + 6, since they make bigger sums easy. What problem are you working on?"]},
    {"id": "school.math.help_subtraction",
     "any": ["basic subtraction", "subtraction", "subtracting", "simple subtraction", "subtraction facts",
             "taking away numbers", "subtract numbers"],
     "also": [_HELP],
     "not": _NOT + ["multipl*", "divid*", "division"],
     "answers": ["Sure! Subtraction is taking away: 9 - 4 means start with 9 and remove 4, leaving 5. You can also count "
                 "up from the smaller number to the bigger one (5, 6, 7, 8, 9 is 5 steps), and check by adding back: "
                 "5 + 4 = 9. What problem are you working on?"]},
    {"id": "school.math.help_multiplication",
     "any": ["basic multiplication", "multiplication", "multiplying", "simple multiplication", "multiplication facts",
             "times tables", "times table", "multiply numbers"],
     "also": [_HELP],
     "not": _NOT + ["divid*", "division", "cell*", "bacteria", "rabbits"],
     "answers": ["Sure! Multiplication is repeated adding: 4 × 3 means 3 groups of 4, or 4 + 4 + 4 = 12. Learn the times "
                 "tables a row at a time, starting with the 2s, 5s and 10s, and remember the order doesn't matter, so "
                 "3 × 4 is the same as 4 × 3. What problem are you working on?"]},
    {"id": "school.math.help_division",
     "any": ["basic division", "division", "dividing", "simple division", "division facts", "divide numbers"],
     "also": [_HELP],
     "not": _NOT + ["cell*", "divisional", "divided highway", "divorce*", "property", "chores", "inheritance"],
     "answers": ["Sure! Division is sharing equally: 12 ÷ 3 asks how many each gets when 12 things are split among 3, "
                 "which is 4. It's multiplication backwards, so think 'what times 3 makes 12?', and check by "
                 "multiplying: 4 × 3 = 12. What problem are you working on?"]},
]
