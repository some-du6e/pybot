"""More sleep aspect rows (format in aspects.py's docstring). They load after aspects.py's rows, so
the general rows there ("Is narcolepsy a sleep disorder?") answer first: a condition told by its
symptoms, and who needs how much sleep."""

ASPECTS = [
    # Falling asleep without warning in the day ("My brother nods off mid-conversation. Could that be narcolepsy?")
    {"id": "sleep.narcolepsy", "kind": "harm",
     "ask": r"narcolep\w*|cataplex\w*|sleep attacks?|(?:fall\w*|fell|nod\w* off|doz\w* off) (?:asleep )?(?:\w+ ){0,3}"
            r"(?:randomly|suddenly|without warning|at random|mid conversation|in the middle of (?:a |the )?"
            r"(?:conversation|sentence|meal)s?)",
     "yes": "It could be: narcolepsy causes overwhelming daytime sleepiness and sudden sleep attacks, sometimes with "
            "brief muscle weakness when laughing or surprised (cataplexy). It's rare, about 1 in 2,000 people, so a "
            "doctor will first rule out short sleep and sleep apnea, then a sleep specialist can test for it.",
     "what": "Narcolepsy is a brain condition that blurs the line between sleep and waking: people feel "
             "overwhelmingly sleepy in the day, can fall asleep suddenly, and some get brief muscle weakness when "
             "they laugh. It's rare and lifelong, but medicines, scheduled naps and a regular bedtime control it well.",
     "tip": "See a doctor, who can refer you to a sleep specialist for an overnight study and a daytime nap test. "
            "Meanwhile, keep a regular bedtime, take short planned naps and don't drive when drowsy; medicines "
            "control the sleepiness well for most people."},

    # "Do women need more sleep than men?"
    {"id": "sleep.sex_differences", "kind": "help",
     "ask": r"(?:women|men|females?|males?|girls|guys|wives|husbands) (?:\w+ ){0,3}(?:more|less|longer|extra) sleep"
            r"|(?:more|less) sleep than (?:men|women|guys|girls|males|females|my husband|my wife)"
            r"|(?:gender|sex) differences? (?:in|with) sleep",
     "yes": "A little, on average: women tend to sleep about 10 to 20 minutes longer and report insomnia more often, "
            "partly from hormone shifts around periods, pregnancy and menopause. The guideline is the same for "
            "both, though: 7 to 9 hours for adults, and individual needs vary more than the gap between the sexes.",
     "why": "Hormones play the biggest part: shifts in estrogen and progesterone around periods, pregnancy and "
            "menopause disturb sleep, and women have higher rates of insomnia and anxiety, so they may need a bit "
            "more time in bed to get the same rest."},
]
