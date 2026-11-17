"""Space news: "any news from Perseverance lately?", "what is NASA up to these days?". These move
slowly enough to answer
without live data, so the rows are timely: any time cue is enough."""

TRENDS = [
    {"id": "space.mars", "rank": 3, "timely": True,
     "any": ["mars rover*", "rover*", "perseverance", "curiosity rover", "mars mission*", "mars", "red planet"],
     "not": ["bruno mars", "mars bar*", "land rover*", "range rover*"],
     "answer": "NASA's Perseverance rover is still exploring Jezero Crater, an ancient lake bed, collecting "
               "rock samples for a future return to Earth, and one rock it found shows possible chemical "
               "signs of ancient microbial life. The older Curiosity rover is still climbing Mount Sharp in "
               "Gale Crater."},
    {"id": "space.news", "rank": 2, "timely": True,
     "any": ["space exploration", "space news", "space mission*", "space program*", "nasa", "spacex", "space",
             "artemis", "moon mission*", "james webb", "webb telescope", "space telescope*", "astronaut*",
             "space station", "iss", "rocket launch*", "rockets"],
     "not": ["space heater*", "storage space", "outer space movie*", "personal space", "parking space*",
             "space saving", "small space*", "living space*", "work space*", "workspace*", "office space",
             # "can regular people go to space now?" is a yes/no about space tourism, not the news
             "regular people", "normal people", "ordinary people", "civilians", "space tourism", "space tourist*",
             "ticket to space", "pay to go"],
     "answer": "Lately the big space stories are NASA's Artemis program to send astronauts back to the "
               "Moon, SpaceX's giant Starship test flights, the James Webb Space Telescope's images of the "
               "earliest galaxies, and the Perseverance rover gathering rock samples on Mars. NASA's "
               "website and app post every launch and discovery."},
]
