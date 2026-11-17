"""Sunrise, sunset and day length by month and season, for modules/daylight.py. Times are local
clock times around the middle of the month, rounded, with daylight saving time where it applies:
New York, Los Angeles and London stand for the northern US East, the US West and Britain."""

MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December")

# month: (New York sunrise, sunset, Los Angeles sunrise, sunset, London sunrise, sunset)
SUN = {
    1: ("7:15 am", "4:50 pm", "7 am", "5:05 pm", "8 am", "4:20 pm"),
    2: ("6:50 am", "5:30 pm", "6:40 am", "5:35 pm", "7:15 am", "5:15 pm"),
    3: ("7:10 am", "7 pm", "7:05 am", "7 pm", "6:15 am", "6 pm"),
    4: ("6:20 am", "7:35 pm", "6:25 am", "7:25 pm", "6:05 am", "7:55 pm"),
    5: ("5:40 am", "8:05 pm", "5:50 am", "7:45 pm", "5:10 am", "8:45 pm"),
    6: ("5:25 am", "8:30 pm", "5:40 am", "8:05 pm", "4:45 am", "9:20 pm"),
    7: ("5:35 am", "8:25 pm", "5:50 am", "8:05 pm", "5 am", "9:10 pm"),
    8: ("6:05 am", "7:55 pm", "6:15 am", "7:40 pm", "5:45 am", "8:25 pm"),
    9: ("6:35 am", "7:05 pm", "6:35 am", "7 pm", "6:35 am", "7:20 pm"),
    10: ("7:05 am", "6:15 pm", "6:55 am", "6:20 pm", "7:20 am", "6:10 pm"),
    11: ("6:40 am", "4:40 pm", "6:25 am", "4:50 pm", "7:15 am", "4:15 pm"),
    12: ("7:10 am", "4:30 pm", "6:50 am", "4:45 pm", "8 am", "3:50 pm"),
}

# What a month's times leave out.
MONTH_NOTES = {
    3: " Daylight saving time starts in the US in early March and in the UK at the end of the month, so "
       "evenings get an hour lighter overnight.",
    11: " Daylight saving time ends in the US in early November, so sunsets jump an hour earlier.",
    12: " The earliest sunsets of the year come in early December, a couple of weeks before the solstice.",
    6: " The longest day is the June solstice, around June 21.",
}

SEASONS = {
    "winter": {
        "sunset": "In winter, the sun sets between about 4 and 6 pm across most of the US and Europe: around 4:30 "
                  "pm in New York and 4:45 pm in Los Angeles in December, just before 4 pm in London and near 6 pm "
                  "in Madrid. The earliest sunsets come in early December, and evenings get lighter from there.",
        "sunrise": "In winter, the sun rises between about 7 and 8 am in most of the US and Europe: around 7:15 am "
                   "in New York, 6:55 am in Los Angeles and 8 am in London in late December, and the latest "
                   "sunrises come in early January.",
        "length": "Around the winter solstice in late December, New York gets about 9 hours 15 minutes of daylight, "
                  "Los Angeles about 10 hours and London under 8, while places near the equator keep about 12 "
                  "hours all year.",
    },
    "summer": {
        "sunset": "In summer, the sun sets between about 8 and 10 pm in most of the US and Europe: around 8:30 pm "
                  "in New York, 8 pm in Los Angeles, after 9 pm in London and close to 10 pm in Paris and Madrid "
                  "in late June, helped by daylight saving time.",
        "sunrise": "In summer, the sun rises between about 4:45 and 6 am: around 5:25 am in New York, 5:40 am in "
                   "Los Angeles and 4:45 am in London in late June, with the earliest sunrises in mid-June.",
        "length": "Around the summer solstice in late June, New York gets about 15 hours of daylight, Los Angeles "
                  "about 14.5 and London about 16.5, while places near the equator keep about 12 hours all year.",
    },
    "spring": {
        "sunset": "In spring, sunsets in most of the US move from about 6 pm in early March to after 8 pm by late "
                  "May, jumping an hour later when daylight saving time starts in March; in April the sun sets "
                  "around 7:30 pm in New York and 8 pm in London.",
        "sunrise": "In spring, sunrise in most of the US moves from about 6:30 am in early March, to about 7 am "
                   "after the clocks change, to around 5:30 am by late May.",
        "length": "Around the March equinox, day and night are each about 12 hours long almost everywhere, and the "
                  "days grow fastest then, by 2 to 4 minutes a day.",
    },
    "fall": {
        "sunset": "In fall, sunsets in most of the US move from about 7:30 pm in early September to under 5 pm by "
                  "late November, jumping an hour earlier when daylight saving time ends in early November; in "
                  "October the sun sets around 6:15 pm in New York and London.",
        "sunrise": "In fall, sunrise in most of the US moves from about 6:30 am in early September to around 7:20 "
                   "am by late October, then back to about 6:30 am when the clocks fall back in early November.",
        "length": "Around the September equinox, day and night are each about 12 hours long almost everywhere, and "
                  "the days shrink fastest then, by 2 to 4 minutes a day.",
    },
}

# Year-round facts, by what the ask names.
FACTS = {
    "shortest": "The shortest day of the year is the winter solstice, on December 21 or 22 in the Northern "
                "Hemisphere, with about 9 hours 15 minutes of daylight in New York and under 8 hours in London. "
                "The longest is the summer solstice, around June 21.",
    "longest": "The longest day of the year is the summer solstice, on June 20 or 21 in the Northern Hemisphere, "
               "with about 15 hours of daylight in New York and 16.5 hours in London. The shortest is the winter "
               "solstice, around December 21.",
    "longer": "The days start getting longer right after the winter solstice on December 21 or 22, slowly at first, "
              "then by 2 to 4 minutes a day by March. Sunsets start getting later in early December, though, while "
              "sunrises keep getting later until early January.",
    "shorter": "The days start getting shorter right after the summer solstice on June 20 or 21, slowly at first "
               "and fastest around the September equinox, when they lose 2 to 4 minutes a day.",
    "earliest_sunset": "The earliest sunset of the year comes in early December, about two weeks before the "
                       "solstice: around December 8 in New York, at about 4:28 pm, and December 13 in London, at "
                       "about 3:51 pm.",
    "latest_sunset": "The latest sunset of the year comes in late June, about a week after the solstice: around "
                     "June 28 in New York, at about 8:31 pm, and June 25 in London, at about 9:21 pm.",
    "latest_sunrise": "The latest sunrise of the year comes in early January, about two weeks after the "
                      "solstice: around January 4 in New York, at about 7:20 am, and December 31 in London, at "
                      "about 8:06 am.",
    "earliest_sunrise": "The earliest sunrise of the year comes in mid-June, a week before the solstice: around "
                        "June 15 in New York, at about 5:23 am, and June 18 in London, at about 4:42 am.",
}

# Places whose pattern is different enough to answer on its own: a winter and a summer
# sentence, the asked season first.
REGIONS = [
    {"id": "southern",
     "names": [r"australia", r"australian", r"sydney", r"melbourne", r"brisbane", r"perth", r"new zealand",
               r"auckland", r"south africa", r"cape town", r"argentina", r"buenos aires", r"chile", r"southern hemisphere"],
     "winter": "In the Southern Hemisphere the seasons are flipped: winter is June to August, and in Sydney the "
               "sun sets around 4:55 pm in June, with the shortest day around June 21.",
     "summer": "In Sydney's summer, December to February, the sun sets around 8 pm with daylight saving time, "
               "and the longest day is around December 21."},
    {"id": "tropics",
     "names": [r"hawaii", r"honolulu", r"maui", r"the equator", r"near the equator", r"the tropics", r"tropical",
               r"singapore", r"thailand", r"bali", r"caribbean", r"costa rica", r"kenya", r"puerto rico"],
     "winter": "Near the equator, sunrise and sunset barely change through the year, about 6 to 7 am and 6 to 7 "
               "pm, with about 12 hours of daylight; in Hawaii, which skips daylight saving time, the sun sets "
               "around 5:55 pm in December.",
     "summer": "In Hawaii the sun sets around 7:15 pm in June, only about 80 minutes later than in winter, and "
               "closer to the equator the times barely change at all."},
    {"id": "nordic",
     "names": [r"norway", r"norwegian", r"oslo", r"tromso", r"sweden", r"stockholm", r"finland", r"helsinki",
               r"lapland", r"scandinavia", r"scandinavian", r"the arctic", r"arctic circle"],
     "winter": "In Oslo the sun sets around 3:15 pm in late December, and above the Arctic Circle, in "
               "Troms\u00f8, it doesn't rise at all from late November to mid-January.",
     "summer": "In Oslo the sun sets around 10:45 pm in late June, and above the Arctic Circle, in Troms\u00f8, "
               "it doesn't set at all from late May to late July, the midnight sun."},
    {"id": "iceland",
     "names": [r"iceland", r"reykjavik"],
     "winter": "In Reykjavik the sun rises around 11:20 am and sets around 3:30 pm in late December, giving about "
               "four hours of daylight.",
     "summer": "In Reykjavik the sun sets around midnight in late June and rises again before 3 am, so it never "
               "gets fully dark from late May to late July."},
    {"id": "alaska",
     "names": [r"alaska", r"anchorage", r"fairbanks"],
     "winter": "In Anchorage the sun rises after 10 am and sets around 3:40 pm in late December, about five and a "
               "half hours of daylight.",
     "summer": "In Anchorage the sun sets around 11:40 pm in late June, and in Utqiagvik, in the far north, it "
               "doesn't set for about 80 days in summer."},
]

CHECK = "timeanddate.com shows the exact times for any city and date."
