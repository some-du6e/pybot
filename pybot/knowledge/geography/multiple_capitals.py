"""Countries with more than one capital ("Does any country have two capitals?", "Which country has three
capital cities?"). Single capitals are pybot/modules/capitals.py."""

_CAPITAL = ["capital", "capitals", "capital city", "capital cities"]

ENTRIES = [
    {"id": "geo.capitals.more_than_one",
     "any": ["more than one capital", "multiple capital*", "several capital*", "two capital*", "three capital*",
             "most capital*", "many capital*", "2 capital*", "3 capital*", "extra capital*", "second capital",
             "more capitals", "different capitals", "split capital*", "only one capital"],
     "also": [_CAPITAL],
     "not": ["venture", "capital letter*", "capital gain*", "capitalize", "capital punishment"],
     "answers": ["South Africa has the most, with three capitals: Pretoria is the seat of government, Cape Town hosts "
                 "parliament and Bloemfontein is home to the top appeals court. A few countries have two, such as "
                 "Bolivia (Sucre and La Paz) and the Netherlands (Amsterdam and The Hague)."]},
]
