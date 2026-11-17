"""Transport firsts that are not a mode's record cell: the Model T and the traffic light (task #147).

The first car, airplane flight, bicycle, subway and locomotive are history and records cells of
their rows in transport_modes, so they are not repeated here."""

ENTRIES = [
    {"id": "transport.history.model_t",
     "any": ["model t", "model ts", "tin lizzie"],
     "answers": ["The Model T was Henry Ford's car from 1908 to 1927, the first one most families could afford. Ford's "
                 "moving assembly line, introduced in 1913, cut the time to build one from about 12 hours to 90 minutes "
                 "and the price from $850 to under $300, and more than 15 million were sold."]},
    {"id": "transport.history.traffic_light",
     "any": ["traffic light", "traffic lights", "traffic signal", "traffic signals", "stoplight", "stop light"],
     "also": [["invent*", "first", "history", "who made", "who created", "when was", "came up with"]],
     "answers": ["The first traffic signal was a gas-lit semaphore outside London's Houses of Parliament in 1868, which "
                 "exploded a few weeks later. The first electric traffic light went up in Cleveland, Ohio, in 1914, and "
                 "in 1923 Garrett Morgan patented a signal with a warning position between stop and go, a forerunner of "
                 "today's yellow light."]},
]
