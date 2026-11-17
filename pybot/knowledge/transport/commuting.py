"""Commuting facts (task #57): how long the average commute is, and apps or services that match
carpoolers.

The carpool row in modes_hired.py answers carpool aspects (cost, rules, worth, how it works, finding
riders); work/commute entries answer commute stress and cost. These answer what neither covers."""

ENTRIES = [
    {"id": "transport.commute.average_time",
     "any": ["average commute", "typical commute", "normal commute", "average commuting time", "average commute time",
             "commute times", "reasonable commute", "acceptable commute", "how long do people commute",
             "how long do most people commute", "how long does the average person commute", "how long is too long",
             "too long of a commute", "commute too long", "commute is too long", "is that too long", "is it too long",
             "is this too long"],
     "also": [["commute", "commutes", "commuting", "to work", "drive to work"],
              ["how long", "minutes", "minute", "hour", "hours", "average", "typical", "normal", "most people"]],
     "not": ["dog", "dogs", "puppy", "cat", "cats", "pet", "pets", "baby", "nap", "naps", "sleep", "shower", "screen",
             "workout", "music", "podcast", "podcasts"],
     "answers": ["The average one-way commute in the US is about 27 minutes, according to the Census Bureau, and roughly "
                 "one in ten workers travels an hour or more each way; UK and European averages are similar. Most people "
                 "find up to about 30 minutes each way easy to live with, and studies link commutes over an hour to "
                 "lower well-being."],
     "ask": ""},
    {"id": "transport.commute.carpool_apps",
     "any": ["app", "apps", "website", "websites", "platform", "platforms", "service that", "services that", "match me",
             "matching service", "ride matching", "ride-matching", "find a carpool", "find carpool partners",
             "find a carpool partner", "find riders", "carpool partners", "carpool partner", "carpool buddy",
             "carpool buddies", "someone to carpool with", "people to carpool with", "join a carpool",
             "looking for a carpool", "need a carpool", "find me a carpool", "help me find", "find one"],
     "also": [["carpool", "carpools", "carpooling", "car pool", "car pooling", "carpoolers", "share a ride", "share rides",
               "ride share with", "rideshare with", "vanpool", "vanpools"]],
     "not": ["uber", "lyft", "taxi", "taxis", "bolt", "grab", "near me"],
     "answers": ["Start with your region's free ride-matching service, often reached through 511 or your transit agency, "
                 "and your employer's commuter program, which match people by home and work address. For longer trips, "
                 "BlaBlaCar is popular in Europe and Poparide in Canada, and neighborhood groups on Facebook or Nextdoor "
                 "work well for school runs."],
     "ask": "Is it for your daily commute?"},
]
