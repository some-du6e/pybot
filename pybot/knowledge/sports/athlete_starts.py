"""How famous athletes got started: "How did Serena get into tennis as a kid?", "Was Michael Jordan
really cut from his high school team?", "How old was Tiger Woods when he started golf?"

The athlete's bio (modules/sports.py, 0.84) answers "Tell me about Serena"; these answer only when
the ask is about their start, so each needs the name and a start phrase, and a start phrase also
counts as a trigger so the pair outranks the bio. A bare "start" is left out: "My daughter wants
to start tennis like Serena" is about the daughter.
"""

_START = ["get started", "got started", "getting started", "how did he start", "how did she start",
          "when did he start", "when did she start", "start out", "started out", "begin playing", "began playing",
          "begin", "began", "beginnings", "childhood", "as a kid", "as a child", "as a boy", "as a girl",
          "when he was young", "when she was young", "when he was little", "when she was little", "grew up",
          "growing up", "early life", "early years", "first picked up", "first pick up", "how old was",
          "learn to play", "learned to play", "first learned", "discovered", "get into", "got into",
          "get his start", "get her start", "got his start", "got her start",
          "how did he become", "how did she become", "how did he get", "how did she get"]

_NOT = ["retire*", "retirement", "currently", "nowadays", "this season", "his kids", "her kids", "her daughter",
        "his son", "movie", "film", "documentary", "biopic"]


def _entry(key, names, answer, extra_also=(), not_=()):
    return {"id": "sports.athlete_start.%s" % key,
            "any": names + _START + list(extra_also),
            "also": [names, _START + list(extra_also)],
            "focus": [_START + list(extra_also)],  # the start is what the ask is about, not the context
            "not": _NOT + list(not_),
            "weight": 0.2,
            "answers": [answer]}


ENTRIES = [
    _entry("serena_williams", ["serena", "serena williams", "williams sisters", "venus and serena", "serena and venus",
                               "serena's"],
           "Her father, Richard Williams, taught Serena and her older sister Venus on cracked public courts in "
           "Compton, California, putting a racket in Serena's hands when she was about three. When she was nine "
           "the family moved to Florida so the girls could train at Rick Macci's academy, and Serena turned pro at "
           "14 in 1995."),
    _entry("michael_jordan", ["michael jordan", "mj", "michael jordan's", "mj's"],
           "Jordan grew up in Wilmington, North Carolina, playing backyard games against his older brother Larry. "
           "As a sophomore at Laney High School he was left off varsity and put on the junior varsity team, and the "
           "snub drove him to practice harder; he grew four inches, made varsity, and hit the winning shot in the "
           "1982 college title game as a freshman at North Carolina.",
           extra_also=["cut", "cut from", "varsity"],
           not_=["music", "singer", "song", "songs", "moonwalk", "thriller", "jackson"]),
    _entry("lebron_james", ["lebron", "lebron james", "lebron's"],
           "LeBron grew up in Akron, Ohio, raised by his mother, Gloria, who had him at 16, and they moved often "
           "until a youth football coach, Frank Walker, took him in and got him into basketball at about nine. At "
           "St. Vincent-St. Mary High School he became a national star, on the cover of Sports Illustrated as a "
           "junior, and went straight to the NBA as the top pick in 2003."),
    _entry("tiger_woods", ["tiger woods"],
           "His father, Earl, put a club in Tiger's hands before he was two, and at two he putted against Bob Hope "
           "on The Mike Douglas Show. He shot 48 for nine holes at three, won three straight US Junior Amateurs and "
           "then three straight US Amateurs, and turned pro in 1996."),
    _entry("lionel_messi", ["messi", "lionel messi", "leo messi", "messi's", "lionel messi's",
                            "leo messi's"],
           "Messi started at the local club Grandoli in Rosario, Argentina, at about five, then joined Newell's Old "
           "Boys. At ten he was diagnosed with a growth hormone deficiency, and when Barcelona offered to pay for "
           "his treatment, he moved to Spain at 13, after a first contract famously written on a paper napkin.",
           extra_also=["growth hormone", "hormone", "too small", "moved to barcelona", "napkin"]),
    _entry("cristiano_ronaldo", ["cristiano ronaldo", "cristiano", "cr7", "cristiano ronaldo's", "cristiano's", "cr7's"],
           "Cristiano grew up poor on the Portuguese island of Madeira, playing for Andorinha, where his father was "
           "the kit man, and then Nacional. At 12 he moved alone to Lisbon for Sporting's academy, had surgery at "
           "15 for a racing heart, and Manchester United signed him at 18 in 2003 after he tore them apart in a "
           "friendly."),
    _entry("simone_biles", ["biles", "simone biles", "biles's", "simone biles's", "biles'"],
           "Biles first tried gymnastics at six, on a daycare field trip to a gym in Houston, where coaches saw her "
           "copying the gymnasts and sent a letter home inviting her to join. She was raised by her grandparents, "
           "who adopted her and her sister, and trained with coach Aimee Boorman from the age of eight."),
    _entry("michael_phelps", ["michael phelps", "phelps"],
           "Phelps started swimming at seven in Baltimore, partly to burn off energy, and was diagnosed with ADHD "
           "at nine; at first he hated putting his face in the water, so he began with backstroke. At 11 he started "
           "training with coach Bob Bowman at the North Baltimore Aquatic Club, and at 15 he swam at the Sydney "
           "2000 Olympics.",
           extra_also=["adhd"]),
    _entry("usain_bolt", ["usain bolt", "usain", "usain bolt's", "usain's"],
           "Bolt grew up in Sherwood Content, a village in Trelawny, Jamaica, where he mostly loved cricket and "
           "football until his cricket coach saw his speed and steered him to sprinting. At 15 he won the 200 m at "
           "the 2002 World Junior Championships in front of a home crowd in Kingston."),
    _entry("wayne_gretzky", ["gretzky", "wayne gretzky", "gretzky's", "wayne gretzky's"],
           "Gretzky learned on a backyard rink his father, Walter, flooded every winter in Brantford, Ontario, "
           "skating from the age of two and drilling for hours. At ten he scored 378 goals in one season of youth "
           "hockey, and he turned pro at 17 before joining the Edmonton Oilers."),
]
