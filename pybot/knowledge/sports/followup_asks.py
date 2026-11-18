"""Sports facts people ask after a first answer: what tennis's Grand Slams are and which is the
oldest, which sports the Paralympics hold and how popular they are, who carries the Olympic torch,
what a high-sticking penalty is. Each also answers the same ask as a first message (task #751)."""

import re


def _grand_slams(turn, ctx):
    w = turn.wordset
    if w & {"oldest", "first", "earliest", "old", "history", "began", "start", "started", "newest", "youngest"}:
        return ("Wimbledon is the oldest Grand Slam, first played in 1877 at the All England Club in London. The US "
                "Open followed in 1881, the French Open in 1891 and the Australian Open in 1905.")
    if w & {"hardest", "toughest", "difficult", "hard", "prestigious", "biggest", "important", "best"}:
        return ("Wimbledon is usually called the most prestigious Grand Slam, for its history and grass courts, "
                "while the French Open's slow clay is often rated the hardest to win, because rallies run long and "
                "five-set men's matches become tests of endurance.")
    return ("The Grand Slams are tennis's four biggest tournaments: the Australian Open in Melbourne (January, hard "
            "courts), the French Open at Roland Garros in Paris (May to June, clay), Wimbledon in London (late June "
            "to July, grass) and the US Open in New York (late August to September, hard courts). Winning all four "
            "in one year is called a calendar Grand Slam.")


def _para_popular(turn, ctx):
    text = ("Paris 2024 sold about 2.5 million tickets, second only to London 2012's record of about 2.7 million, "
            "and the Games reach billions of TV viewers. Stars like sprinter Jonnie Peacock, wheelchair racer "
            "Tatyana McFadden and swimmer Jessica Long have become household names in their countries.")
    if re.search(r"(?:^|[.!?]\s+)(?:are|is|do|does)\b", turn.raw or "", re.I):
        return "Yes, and growing fast: " + text
    return "They're big and growing fast: " + text


ENTRIES = [
    {"id": "sports.tennis.grand_slams",
     "any": ["grand slam*", "slam tournament*", "tennis major*", "the four majors"],
     "not": ["baseball", "home run*", "softball", "bases", "golf", "golfer*", "breakfast", "denny*", "bridge",
             "rugby", "six nations", "judo", "wrestling", "swimming"],
     "answers": [_grand_slams]},

    {"id": "sports.paralympics.which_sports",
     "any": ["paralympic*", "para olympic*"],
     "also": [["which sports", "what sports", "what kind of sports", "what kinds of sports", "what events",
               "which events", "sports included", "sports are", "included", "how many sports", "list"]],
     "answers": ["The Summer Paralympics hold 22 sports, including para athletics, para swimming, wheelchair "
                 "basketball, wheelchair rugby, wheelchair tennis, para cycling, para powerlifting, sitting "
                 "volleyball, blind football, goalball and boccia, the last two found only at the Paralympics. The "
                 "Winter Games add para alpine skiing, para ice hockey, wheelchair curling and para snowboard."]},

    {"id": "sports.paralympics.popularity",
     "any": ["paralympic*", "para olympic*"],
     "also": [["popular", "popularity", "watch", "watched", "viewers", "audience", "tickets", "crowds", "fans",
               "big", "famous", "well known"]],
     "not": ["which sports", "what sports"],
     "answers": [_para_popular]},

    {"id": "sports.olympics.torch_carriers",
     "any": ["carry the torch", "carries the torch", "carrying the torch", "carry the flame", "carries the flame",
             "torchbearer*", "torch bearer*", "torch relay", "olympic torch", "olympic flame", "light the cauldron",
             "lights the cauldron", "lit the cauldron"],
     "also": [["who", "how", "when", "where", "start*", "begin*", "chosen", "pick*", "selected", "get to", "can i",
               "anyone"]],
     "answers": ["Thousands of torchbearers share the relay, each carrying the flame a few hundred meters: athletes, "
                 "local heroes and people nominated by their communities, picked by the organizers and sponsors. "
                 "The flame is lit at Olympia in Greece a few months before the Games, and the last torchbearer, "
                 "usually a famous athlete kept secret until the night, lights the cauldron at the opening "
                 "ceremony."]},

    {"id": "sports.hockey.high_sticking",
     "any": ["high stick*", "highstick*"],
     "answers": ["High-sticking is hitting an opponent with your stick above shoulder height. It's a two-minute "
                 "minor penalty, or a four-minute double minor if it draws blood, and a puck batted with a high "
                 "stick, above the crossbar, can't count as a goal."]},
]
