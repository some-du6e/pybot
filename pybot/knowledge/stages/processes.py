"""Stages of processes that aren't life cycles: the water cycle, hurricanes, the scientific method,
grief and labor. Format in __init__.py."""


def _s(name, aka, label, a, text):
    return {"name": name, "aka": tuple(aka), "label": label, "a": a, "text": text}


SEQUENCES = [
    {"id": "water cycle",
     "names": ("water cycle", "hydrologic cycle", "hydrological cycle"),
     "implied": ("evaporation", "condensation", "precipitation", "transpiration"),
     "of": "the water cycle", "cycle": True,
     "summary": "The water cycle has four main stages: evaporation, condensation, precipitation and collection. "
                "The Sun's heat drives it, lifting water as vapor that cools into clouds, falls as rain or snow and "
                "gathers again in oceans, lakes and the ground.",
     "stages": [
         _s("evaporation", ["evaporation", "evaporate", "evaporates", "transpiration", "evapotranspiration"],
            "evaporation", "water vapor",
            "The Sun heats water in oceans, lakes and rivers until it rises into the air as invisible water vapor, "
            "and plants add more vapor through their leaves, which is called transpiration."),
         _s("condensation", ["condensation", "condense", "condenses", "cloud", "clouds"], "condensation",
            "clouds",
            "High in the sky the vapor cools and condenses into tiny droplets of water or ice crystals, which "
            "gather into clouds."),
         _s("precipitation", ["precipitation", "rain", "snow", "hail", "sleet", "rainfall"], "precipitation",
            "precipitation",
            "When the droplets in a cloud join together and get too heavy, they fall as rain, snow, sleet or hail."),
         _s("collection", ["collection", "runoff", "accumulation", "groundwater", "infiltration"], "collection",
            "collected water",
            "The water gathers in oceans, lakes and rivers or soaks into the ground as groundwater, and from there "
            "it evaporates again."),
     ]},
    {"id": "hurricane",
     "names": ("hurricane", "hurricanes", "typhoon", "typhoons", "tropical cyclone", "tropical cyclones"),
     "implied": ("tropical depression", "tropical storm", "tropical disturbance"),
     "of": "a hurricane",
     "summary": "A hurricane grows through four stages: tropical disturbance, tropical depression, tropical storm "
                "and hurricane. It gets a name once its winds reach 39 mph (63 km/h) as a tropical storm, and it "
                "becomes a hurricane at 74 mph (119 km/h).",
     "stages": [
         _s("tropical disturbance", ["tropical disturbance", "disturbance", "thunderstorms"],
            "a tropical disturbance", "a tropical disturbance",
            "It's a loose cluster of thunderstorms over warm ocean water, at least about 26.5 °C (80 °F), that "
            "hasn't started spinning around a center yet."),
         _s("tropical depression", ["tropical depression", "depression"], "a tropical depression",
            "a tropical depression",
            "Once the storms start rotating around a center, with steady winds of up to 38 mph (62 km/h), "
            "forecasters call it a tropical depression and give it a number."),
         _s("tropical storm", ["tropical storm", "storm"], "a tropical storm", "a tropical storm",
            "When its steady winds reach 39 mph (63 km/h) it becomes a tropical storm and gets a name from that "
            "year's list."),
         _s("hurricane", ["hurricane", "typhoon", "category"], "the hurricane itself", "a hurricane",
            "At 74 mph (119 km/h) it's a hurricane, rated Category 1 to 5 on the Saffir-Simpson scale, and it "
            "weakens once it moves over land or cooler water."),
     ]},
    {"id": "scientific method",
     "names": ("scientific method", "scientific process", "scientific inquiry"),
     "of": "the scientific method", "unit": "step",
     "summary": "The scientific method usually has six steps: ask a question, do background research, form a "
                "hypothesis, test it with an experiment, analyze the data, and draw a conclusion and share the "
                "results.",
     "stages": [
         _s("question", ["question", "questions", "observation", "observe", "observing"],
            "making an observation and asking a question", "a question",
            "You notice something and ask a question about it, like why one plant grows taller than another."),
         _s("research", ["research", "background research"], "doing background research", "research",
            "You find out what's already known about the topic from books, articles or experts."),
         _s("hypothesis", ["hypothesis", "hypotheses", "prediction"], "forming a hypothesis", "a hypothesis",
            "You make a testable prediction, often as an if-then statement: if plants get more light, then they "
            "will grow taller."),
         _s("experiment", ["experiment", "experiments", "test", "testing"], "testing the hypothesis with an "
            "experiment", "an experiment",
            "You run a fair test that changes only one thing at a time, keeps everything else the same, and "
            "repeats the trial to be sure."),
         _s("analysis", ["analysis", "analyze", "analyzing", "data", "results"], "analyzing the data",
            "an analysis",
            "You record your results, often in a table or graph, and look for patterns in them."),
         _s("conclusion", ["conclusion", "conclusions", "conclude", "share", "sharing", "communicate"],
            "drawing a conclusion and sharing the results", "a conclusion",
            "You decide whether the results support your hypothesis and share what you found; if they don't, you "
            "form a new hypothesis and test again."),
     ]},
    {"id": "grief",
     "names": ("grief", "grieving", "mourning", "bereavement"),
     "of": "grief",
     "not": ("weight", "hair"),
     "tail": "The stages don't come in a fixed order, and it's normal to move back and forth between them.",
     "summary": "The five stages of grief, described by psychiatrist Elisabeth Kubler-Ross, are denial, anger, "
                "bargaining, depression and acceptance. Most people don't go through them in order: they move back "
                "and forth, and grief has no set timeline.",
     "stages": [
         _s("denial", ["denial", "shock", "disbelief"], "denial", "denial",
            "It's the numb, this-can't-be-real feeling that cushions the first shock of a loss."),
         _s("anger", ["anger", "angry"], "anger", "anger",
            "It can be aimed at the situation, at other people, at yourself or even at the person you lost, and "
            "it's a normal part of hurting."),
         _s("bargaining", ["bargaining"], "bargaining", "bargaining",
            "It's the stage of 'what if' and 'if only' thoughts, going over what could have gone differently or "
            "wishing you could trade anything to undo the loss."),
         _s("depression", ["depression", "sadness"], "depression", "depression",
            "It means deep sadness as the reality of the loss sinks in, often with tears, tiredness and wanting to "
            "pull away from others."),
         _s("acceptance", ["acceptance"], "acceptance", "acceptance",
            "It doesn't mean feeling fine; it means learning to live with the loss and slowly making room for life "
            "again."),
     ]},
    {"id": "labor",
     "names": ("labor", "labour", "childbirth", "giving birth"),
     "of": "labor",
     "not": ("labor day", "labour day", "labor market", "labour market", "labor union", "labour party",
             "child labor", "child labour", "labor law", "labour law", "labor force", "labour force",
             "labor costs", "labour costs", "manual labor", "manual labour"),
     "summary": "Labor has three stages: dilation, when contractions open the cervix to about 10 centimeters (the "
                "longest, often 12 hours or more with a first baby); pushing and the birth of the baby; and "
                "delivering the placenta, usually within about 30 minutes.",
     "stages": [
         _s("dilation", ["dilation", "early labor", "early labour", "active labor", "active labour",
                         "contractions"],
            "dilation of the cervix", "dilation",
            "Contractions gradually open the cervix to about 10 centimeters. It's the longest stage, often 12 hours "
            "or more with a first baby, and it covers early and active labor."),
         _s("pushing and birth", ["pushing", "birth", "delivery"], "pushing and the birth of the baby",
            "the birth",
            "Once the cervix is fully open, the mother pushes with each contraction until the baby is born, which "
            "can take from a few minutes to a few hours."),
         _s("placenta", ["placenta", "afterbirth"], "delivering the placenta", "the placenta",
            "After the birth, milder contractions push out the placenta, usually within about 30 minutes."),
     ]},
]
