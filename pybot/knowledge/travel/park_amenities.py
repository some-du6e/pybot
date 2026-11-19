"""Picnic spots in a park as the next question after picking a park or a hike ("Are there any picnic
areas in the park?", "Do state parks have picnic tables?"), which fell back for want of an entry.
What to pack, picnic food and keeping it cold are in food/meals.py and family/aspects.py."""

ENTRIES = [
    {"id": "travel.park.picnic_areas",
     "any": ["picnic area*", "picnic table*", "picnic spot*", "picnic site*", "picnic shelter*", "picnic pavilion*",
             "picnic ground*", "picnic place*", "pavilion*", "shelters", "place to picnic", "places to picnic",
             "somewhere to picnic", "have a picnic", "picnic"],
     "also": [["park", "parks", "state park*", "national park*", "trail", "trails", "trailhead*", "lake", "beach",
               "forest", "campground*", "preserve", "nature reserve", "garden*", "there"],
              ["are there", "is there", "any", "do they have", "does it have", "do parks have", "does the park have",
               "do state parks have", "do national parks have", "can we", "can i", "allowed", "reserve",
               "book", "where"]],
     "not": ["food", "foods", "recipe*", "menu", "eat", "pack", "packing", "spoil*", "cold", "cooler", "ice",
             "ideas", "games", "basket*", "blanket*", "what to bring", "what should i bring", "sandwich*", "salad*",
             "snack*", "dessert*", "drink*", "theme park", "amusement park", "water park", "car park", "parking",
             "skate park", "dog park", "rain", "weather", "wedding", "birthday", "party"],
     "answers": ["Most city, state and national parks have picnic areas, usually tables near the parking lots, "
                 "lakeshores and trailheads, often with grills, trash cans and restrooms close by. Tables are "
                 "first come, first served, while covered shelters or pavilions for bigger groups can usually be "
                 "reserved on the park's website for a small fee, so check the park map before you go."],
     "ask": ""},
]
