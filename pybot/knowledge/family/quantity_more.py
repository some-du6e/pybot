"""How long a movie night or a kids' movie should be (task #977), asked on their own or after planning
tips ("We're having a family movie night Friday." -> "How long should it last?")."""

ENTRIES = [
    {"id": "family.movie_night.length",
     "any": ["movie night", "movie nights", "film night", "film nights"],
     "also": [["how long", "how many hours", "what time should it end", "what time should it start", "last"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["Block out around three hours: the film itself takes about two, and the rest goes to snacks, getting "
                 "comfy and talking about it afterward. With young kids, choose a 90-minute film and start early so it "
                 "ends before bedtime."]},

    {"id": "family.kids_movie.length",
     "any": ["movie", "movies", "film", "films"],
     "also": [["how long should the movie", "how long should a movie", "how long should the film", "movie length",
               "length of the movie", "runtime", "run time", "how long a movie", "how many minutes long"],
              ["son", "daughter", "kid", "kids", "child", "children", "toddler", "year old", "boy", "girl", "he",
               "she"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["For children under about 8, keep it to an hour and a half at most, the length of most animated "
                 "films; older kids usually manage two hours, especially with a snack break in the middle."]},
]
