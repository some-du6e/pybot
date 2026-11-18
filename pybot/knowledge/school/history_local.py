"""Researching local history: how old a house is, and what a street, neighborhood or town
looked like in the past. Answers name the records that hold the facts (property records,
permits, fire insurance maps, aerial photos, historical societies)."""

_RESEARCH = ["find out", "figure out", "work out", "research", "researching", "look up", "learn more",
             "where can i", "where do i", "how can i", "how do i", "how would i", "how could i", "discover",
             "dig into", "trace", "how can i tell", "how do i tell", "how can you tell", "how do you tell"]

ENTRIES = [
    {"id": "school.history.house_age",
     "any": ["how old", "when was", "year built", "age of", "history of", "who lived", "who built", "when my house",
             "when our house", "when the house", "house was built", "home was built"],
     "also": [["my house", "my home", "our house", "our home", "this house", "my apartment building",
               "our building", "my building", "the house we", "the house i"],
              _RESEARCH],
     "not": ["mortgage", "insurance", "sell", "selling", "buy", "buying", "renovat*", "lead paint", "asbestos",
             "wiring", "worth", "value", "lead", "pipes", "plumbing", "roof", "foundation", "inspect*"],
     "answers": ["Start with your county assessor's or property records website, which usually lists the "
                 "year built. The county recorder's office keeps the chain of deeds back to the first owner, "
                 "and the city building department has old permits. For the story behind it, look at old "
                 "fire insurance maps and city directories at your library, census records for past "
                 "residents, and your local historical society, which often has photos of the street."]},
    {"id": "school.history.local_past",
     "any": ["neighborhood", "neighbourhood", "my street", "our street", "my town", "our town", "my city",
             "our city", "my hometown", "our hometown", "local history", "my area", "our area"],
     "also": [["used to look", "looked like", "years ago", "back then", "history", "historical", "in the past",
               "old photos", "old pictures", "old maps", "used to be", "farmland", "originally"],
              _RESEARCH],
     "not": ["moving", "move to", "safe", "safety", "crime", "schools", "rent", "renting", "buy a house",
             "events", "volunteer*", "museum", "tour", "tours"],
     "answers": ["The local history room of your library and the county historical society are the best "
                 "places to start: they keep old photos, newspapers and city directories. Fire insurance "
                 "maps (the Sanborn maps, many free on the Library of Congress website) show each building "
                 "from the late 1800s on, and historic aerial photos, from USGS EarthExplorer or "
                 "historicaerials.com, show what the land looked like from above. Longtime neighbors and "
                 "local history groups online often have stories and pictures too."]},
]
