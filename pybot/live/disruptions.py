"""Things that are down or called off right now: power cuts, internet and app outages, school
closings and delays, and transit or travel strikes. Each need says where the live status is
posted and gives one thing to do meanwhile."""

NEEDS = [
    {"id": "outage.power",
     "any": [r"power (?:outages?|cuts?|failures?|is out|out|went out|going out)", r"blackouts?", r"electricity (?:is )?(?:out|down|cut)",
             r"(?:no|lost) (?:power|electricity)", r"outages?", r"(?:is|are) (?:the )?(?:power|electricity|lights) (?:out|down)",
             r"(?:power|electricity|lights) (?:just |has |have |keeps? |kept )?(?:went|gone|go|going|goes|is|are|cut|cuts|cutting) (?:out|off)",
             r"(?:come|be|came) back on", r"(?:power|electricity) (?:be |come )?(?:back|restored)"],
     "not": [r"internet", r"wifi", r"wi fi", r"cell", r"phone service", r"network", r"website", r"app", r"server", r"down detector"]
            + [r"youtube", r"netflix", r"instagram", r"facebook", r"discord", r"gmail", r"google", r"spotify", r"verizon",
               r"at t", r"t mobile", r"comcast", r"xfinity", r"spectrum"],
     "answers": [
         "Your power company's outage map shows outages near you and when power should be back, and you can report "
         "yours there or by text. Keep the fridge and freezer closed, and unplug electronics so the surge doesn't "
         "hit them when the power comes back.",
     ]},
    {"id": "outage.service",
     "any": [r"(?:internet|wifi|wi fi|cable|cell service|phone service|network|signal|broadband) (?:outages?|down|out|not working|is down|is out)",
             r"(?:internet|wifi|wi fi|cable|signal|service) (?:just |has |keeps? |kept )?(?:went|gone|go|going|goes|cut|cuts|cutting|dropping|drops) (?:out|off|down)",
             r"(?:is|are) (?:the )?\w+(?: \w+)? (?:down|out|not working)(?= \?|$| right now| today| for| again)", r"outages?", r"down detector",
             r"(?:website|site|app|server|servers|service) (?:is )?(?:down|crashed|not working)"],
     "not": [r"power", r"electricity", r"blackouts?", r"prices?", r"market", r"stocks?", r"(?:my|the) (?:mood|knee|back|dog|cat)",
             r"going down", r"calm down", r"slow down", r"cool down", r"wind down", r"lie down", r"lying down", r"sit down",
             r"break down", r"breaking down", r"shut down", r"count down", r"tone down", r"water down"],
     "answers": [
         "Downdetector shows whether lots of people are reporting the same problem right now, and the company's "
         "status page or social accounts post official updates. If it's only you, restarting the app, your phone "
         "or your router fixes most problems.",
     ]},
    {"id": "outage.school",
     "any": [r"schools? (?:be |going to be )?(?:closed|closing|cancel\w*|delayed|open|shut)", r"school (?:closings?|closures?|delays?|cancel\w*)",
             r"snow days?", r"(?:two|2) hours? delay", r"delayed (?:opening|start)", r"class(?:es)? (?:be )?(?:cancel\w*|closed)",
             r"(?:is|are) (?:there )?(?:school|class(?:es)?) (?:today|tomorrow|on)"],
     "not": [r"summer", r"holidays?", r"break", r"why do schools?", r"how do schools?"],
     "answers": [
         "Your school district's website, app and text or email alerts announce closings and delays first, often by "
         "6 am, and local TV and radio stations post a closings list. Sign up for the district's alerts, since "
         "they often decide the night before.",
     ]},
    {"id": "transit.strike",
     "any": [r"strikes?", r"walk ?outs?", r"industrial action"],
     "also": [[r"trains?", r"rail\w*", r"bus(?:es)?", r"transit", r"subway", r"tube", r"metro", r"trams?", r"airports?",
               r"airlines?", r"flights?", r"transport\w*", r"ferr(?:y|ies)", r"underground", r"dock\w*", r"port", r"postal"]],
     "answers": [
         "Strikes are announced ahead, so the operator's website, app or social accounts list which lines or "
         "flights are affected and any replacement service, and local news covers it the day before. Leave extra "
         "time, and check whether a bus, bike share or rideshare covers your trip.",
     ]},
]
