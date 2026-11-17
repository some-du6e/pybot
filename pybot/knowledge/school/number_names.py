"""How the big-number names relate: "How many millions are in a billion?", "Which is bigger, a
billion or a trillion?". What each name means is in pybot/glossary/number_names.py."""

_NAMES = ["thousand", "thousands", "million", "millions", "billion", "billions", "trillion", "trillions"]

ENTRIES = [
    {"id": "school.numbers.names_steps",
     "any": ["thousands in a million", "thousand in a million", "millions in a billion", "million in a billion",
             "billions in a trillion", "billion in a trillion", "millions in a trillion", "million in a trillion",
             "thousands in a billion", "thousand in a billion", "millions make a billion", "million make a billion",
             "thousands make a million", "thousand make a million", "billions make a trillion",
             "billion make a trillion", "thousands are in a million", "millions are in a billion",
             "billions are in a trillion", "millions are in a trillion", "thousands are in a billion",
             "thousands are there in a million", "millions are there in a billion", "billions are there in a trillion"],
     "also": [["how many", "how much", "number of", "what"]],
     "answers": ["Each name is 1,000 times the one before: 1,000 thousands make a million, 1,000 millions make a "
                 "billion and 1,000 billions make a trillion, so a trillion is also a million millions."],
     "ask": ""},
    {"id": "school.numbers.names_bigger",
     "any": ["billion or a trillion", "trillion or a billion", "billion or trillion", "trillion or billion",
             "million or a billion", "billion or a million", "million or billion", "billion or million",
             "million or a trillion", "trillion or a million", "billion and a trillion", "million and a billion",
             "billion and trillion", "million and billion"],
     "also": [["bigger", "larger", "more", "greater", "biggest", "largest", "which", "difference"]],
     "not": ["dollar*", "pound*", "euro*", "money", "budget", "debt"],
     "answers": ["A trillion is the biggest of the three: a million is 1,000,000 (six zeros), a billion is a "
                 "thousand millions (nine zeros), and a trillion is a thousand billions (twelve zeros)."],
     "ask": ""},
]
