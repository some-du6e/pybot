"""Olympic and Paralympic facts that fans and parents ask about beyond records and medals: the flame
(has it gone out, how it travels, who lights the cauldron, how long the relay runs, its 1936 start),
the boycotts, Russia's ban, Munich 1972, Paralympic classes, wheelchair rugby,
how figure skating is judged and why tennis players grunt.

Rows are (regexes, answer), matched on the ask clause, or on the whole message when the ask only
points back at the context ("My friend said Russia was banned. Why did that happen?"). They are
appended after each sport's own facts; see pybot/modules/sports.py."""

_FLAME = r"(flame|torch|torches|cauldron)"

SPORTS = [
    {"id": "olympics",
     # "the torch relay" and "the Olympic flame" mean the Olympics even when the word is missing
     "aka": ["olympic flame", "olympic torch", "torch relay", "olympic cauldron", "lights the cauldron",
             "light the cauldron", "lit the cauldron", "lighting the cauldron"],
     "facts": [
         ([_FLAME + r" (\w+ ){0,5}(gone out|go out|goes out|went out|blown out|blew out|blow out|extinguish\w*"
           r"|relit|relight\w*)", r"(relit|relight\w*|extinguish\w*|blown out|blew out) (\w+ ){0,4}" + _FLAME],
          "Yes, a few times. A rainstorm put out the cauldron at Montreal 1976, and an official relit it with a "
          "cigarette lighter before it was lit again from a backup of the Olympia flame, and a torch went out at "
          "the Kremlin during the relay for Sochi 2014. Backup flames lit at Olympia travel in miner's lanterns, so "
          "it can always be relit from the original."),
         ([_FLAME + r" (\w+ ){0,6}(at night|overnight|sleep\w*|on (a |the )?plane|plane|planes|fly|flies|flew|"
           r"flown|airplane|ocean|oceans|sea|underwater|space|transport\w*)",
           r"(at night|overnight|on (a |the )?plane|underwater|in space) (\w+ ){0,5}" + _FLAME,
           _FLAME + r" (\w+ ){0,2}(get|gets|got|go|goes|travel\w*|cross\w*|carried|moved|kept|stay\w*) (\w+ ){0,4}"
           r"(greece|olympia|host|country|city|world|ocean|stadium)"],
          "Between relay legs and overnight the flame rests in miner's safety lanterns, and it flies to the host "
          "country in those lanterns on a chartered plane. Backup lanterns lit from the same Olympia flame go with "
          "it, and over the years it has crossed water by canoe, gone underwater on the Great Barrier Reef in 2000 "
          "and even been taken into space, unlit, as a torch."),
         ([r"(who|which person|what person|which athlete|whoever) (\w+ ){0,4}(light|lights|lit|lighting|lighted) "
           r"(\w+ ){0,3}(cauldron|flame)", r"(light|lights|lit|lighting) (\w+ ){0,2}cauldron",
           r"(final|last) (torch ?bearer|torch ?bearers)", r"(pick|picks|picked|choose|chooses|chosen|chose) "
           r"(\w+ ){0,3}(person|athlete|torch ?bearer|one) (\w+ ){0,4}(light|lights|lit|cauldron)"],
          "The final torchbearer is kept secret until the opening ceremony and is usually one of the host "
          "country's sporting heroes, chosen by the organizers: Muhammad Ali lit the cauldron at Atlanta 1996, "
          "Cathy Freeman at Sydney 2000, and judoka Teddy Riner and sprinter Marie-Jose Perec lit it together at "
          "Paris 2024."),
         ([r"(flame|cauldron) (\w+ ){0,4}(burn|burns|burning|burned|stay lit|stays lit|kept lit|keep burning|"
           r"after the games|end of the games|closing ceremon\w*)", r"how long (\w+ ){0,3}(flame|cauldron) (\w+ ){0,2}"
           r"(burn|burns|lit|stay|stays|last|lasts)"],
          "The flame burns in the cauldron day and night for the whole Games and is put out at the closing "
          "ceremony. It isn't kept between Games: a new flame is lit from the sun at Olympia for each one."),
         ([r"how (long|far|many (miles|km|kilometers|kilometres|days|weeks|months|people|torch ?bearers|runners)) "
           r"(do|does|did|is|was|will) (the )?(olympic )?(torch )?(relay|torch|flame)",
           r"how (long|far) (\w+ ){0,3}(torch relay|flame travel\w*|torch travel\w*)",
           r"(torch relay|olympic relay|flame) (\w+ ){0,3}(last|lasts|take|takes|run|runs|cover|covers) (\w+ ){0,2}"
           r"(long|days|weeks|months)",
           r"how many (people|torch ?bearers|runners) (\w+ ){0,3}(carry|carries|carried|run|ran) (\w+ ){0,2}" + _FLAME],
          "Usually two to four months. The flame is lit at Olympia, spends about a week touring Greece, then "
          "crosses the host country in the hands of thousands of torchbearers: Paris 2024's relay lasted about 80 "
          "days and Tokyo 2020's ran for 121, each with around 10,000 runners."),
         ([r"(nazis?|nazi germany|hitler|third reich)"],
          "It's true. The torch relay began at the Berlin 1936 Games, the idea of organizer Carl Diem, and the Nazi "
          "regime used it as propaganda as the flame was carried from Olympia through southeastern Europe. The "
          "flame itself is older, first burning at Amsterdam 1928, and the relay was kept after the war as a link "
          "to ancient Olympia."),
         ([r"(when|who|how) (\w+ ){0,3}(invent\w*|start\w*|began|begin|came up with|create\w*|first) (\w+ ){0,3}"
           r"(torch|relay|flame)", r"(torch|relay|flame) (\w+ ){0,4}(invent\w*|start|started|began|begin|origin\w*|"
           r"come from|came from|history|tradition|first)"],
          "The torch relay began at the Berlin 1936 Games, the idea of organizer Carl Diem, carrying the flame "
          "from Olympia to the stadium, and the Nazi regime made it a propaganda show. The flame itself first "
          "burned at Amsterdam 1928, and the relay has run before every Games since as a link to ancient "
          "Olympia."),
         ([r"\b(russia|russian|russians|roc)\b (\w+ ){0,6}(ban|bans|banned|barred|suspended|neutral|flag|anthem|"
           r"not allowed|excluded|kicked out|disqualified)", r"(ban|banned|barred|suspended|excluded|kicked out|"
           r"disqualified) (\w+ ){0,3}\b(russia|russian|russians)\b", r"(why|how come) (\w+ ){0,4}\b(russia|russian|"
           r"russians)\b (\w+ ){0,3}(compete|competing|allowed|flag)", r"(can not|cannot|could not|not allowed to|unable to) "
           r"(\w+ ){0,2}\b(russia|russians)\b", r"\b(roc|olympic athletes from russia)\b"],
          "Russia was punished for a state-backed doping program: at Sochi 2014 its anti-doping lab secretly "
          "swapped tainted urine samples for clean ones, so its clean athletes had to compete without their flag "
          "or anthem, as Olympic Athletes from Russia in 2018 and as ROC at Tokyo and Beijing. After the 2022 "
          "invasion of Ukraine, only a handful were let into Paris 2024, as neutral athletes."),
         ([r"boycott\w*", r"(1980|moscow) (olympics|olympic games|games)", r"(olympics|games) in moscow"],
          "The US led a boycott of the 1980 Moscow Olympics to protest the Soviet invasion of Afghanistan in late "
          "1979, and about 65 countries stayed home. The Soviet Union and most of its allies hit back by skipping "
          "Los Angeles 1984, and in 1976 more than 20 African countries boycotted Montreal over New Zealand's rugby "
          "tour of apartheid South Africa."),
         ([r"munich (1972 )?(olympics |games )?(massacre|attack|hostage\w*|tragedy|terror\w*)",
           r"(what happened|happened|attack\w*) (\w+ ){0,4}(munich|1972)", r"(hostage|hostages|terroris\w*|massacre|"
           r"black september)"],
          "At Munich 1972, Palestinian militants from the Black September group broke into the Olympic Village "
          "and took members of Israel's team hostage. Eleven Israeli athletes and coaches were killed, along with "
          "a West German police officer, after a failed rescue at an airfield, and the Games paused for a day of "
          "mourning before going on."),
     ]},
    {"id": "paralympics",
     "facts": [
         ([r"classif\w*", r"(class|classes|categories|category|groups|grouped|divided|sorted) (\w+ ){0,4}(athletes|"
           r"competitors|compete|disabilit\w*|impairment\w*)", r"(fair|fairly|fairness|level playing field) ",
           r"(how|what) (\w+ ){0,4}(t11|t12|t13|t54|s1|s10)\b", r"different (disabilities|impairments)"],
          "Athletes are sorted into classes by how much their impairment affects their sport, so they compete "
          "against people with similar function. Each class has a code: T11 to T13 are visually impaired runners, "
          "with T11 the least sight, racing blindfolded beside a guide, and in swimming S1 to S10 cover physical "
          "impairments, where a lower number means a greater impairment."),
     ]},
    {"id": "rugby",
     "aka": ["murderball", "murder ball"],
     "facts": [
         ([r"wheelchair rugby", r"murder ?ball"],
          "Wheelchair rugby, first called murderball, is played four a side on an indoor basketball court in "
          "armored wheelchairs, by athletes with impairments in both their arms and legs. You score by crossing "
          "the goal line in your chair while holding the ball, which you must bounce or pass every 10 seconds, "
          "and chairs are allowed to crash into each other, which is what makes it so fun to watch."),
     ]},
    {"id": "figure_skating",
     "facts": [
         ([r"(judge|judges|judging|judged)", r"how (is|are|do|does) (\w+ ){0,3}(scored|score|scores|scoring|marked|"
           r"points work)", r"(score|scores|scoring|points|marks) (\w+ ){0,3}(work|works|calculated|decided|given)"],
          "Each program earns a technical score and a program components score. Every jump, spin and step "
          "sequence has a base value that a panel of nine judges raises or lowers for quality, the components "
          "mark skating skills, composition and presentation, and each fall costs at least a point; the short "
          "program and free skate are added up for the final total."),
     ]},
    {"id": "tennis",
     "facts": [
         ([r"grunt\w*", r"(scream|screams|screaming|shriek\w*|yell|yells|yelling|noise|noises|loud) (\w+ ){0,4}"
           r"(hit|hits|hitting|shot|shots|swing|point|points)"],
          "Grunting is mostly breathing: exhaling hard as you hit keeps your core tight, adds a little power and "
          "steadies your rhythm, the way weightlifters breathe out on a lift. Very loud grunts are controversial, "
          "since the noise can hide the sound of the ball off the racket, but it's allowed unless the umpire calls "
          "it a hindrance."),
     ]},
]
