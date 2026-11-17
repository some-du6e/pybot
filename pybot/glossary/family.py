"""Family terms: relatives, heraldry, family life and leave. (Step- and half-siblings, cousins, in-laws
and other relationship words are in home_life.py; birth order and sandwich generation in lifestyle.py.)"""

TERMS = [
    {"term": "family",
     "def": "A family is a group of people connected by birth, marriage or adoption who care for and support each "
            "other. It can be parents and children living together, a wider circle of grandparents, aunts, uncles "
            "and cousins, or close friends who feel like family.",
     "use": "A family gives people love, security and a sense of belonging: it's where most of us learn our values, "
            "get support through hard times and share the traditions that connect generations."},
    # relatives
    {"term": "aunt", "aka": ["auntie", "aunty"],
     "def": "An aunt is the sister of your mother or father, or the wife of your uncle. Her children are your first "
            "cousins, and you are her niece or nephew.",
     "use": "An aunt is often a child's first close grown-up friend outside the parents: she shares family stories, "
            "plans fun outings, listens without the pressure of a parent, and steps in with babysitting, advice or "
            "support when times are hard. Close aunts often become lifelong mentors."},
    {"term": "uncle",
     "def": "An uncle is the brother of your mother or father, or the husband of your aunt. His children are your "
            "first cousins, and you are his niece or nephew.",
     "use": "An uncle is often a child's first close grown-up friend outside the parents: he shares family stories, "
            "teaches skills, plans fun outings, gives advice without the pressure of a parent, and steps in to help "
            "when times are hard. Close uncles often become lifelong mentors."},
    {"term": "niece",
     "def": "A niece is the daughter of your brother or sister, or of your spouse's sibling. You are her aunt or "
            "uncle, and her children would be your great-nieces and great-nephews."},
    {"term": "nephew",
     "def": "A nephew is the son of your brother or sister, or of your spouse's sibling. You are his aunt or uncle, "
            "and his children would be your great-nephews and great-nieces."},
    {"term": "great aunt", "aka": ["grandaunt", "grand aunt"],
     "def": "A great-aunt is the sister of one of your grandparents, so she's your parent's aunt. Her husband is your "
            "great-uncle, and her children are your parent's first cousins, which makes them your first cousins "
            "once removed."},
    {"term": "great uncle", "aka": ["granduncle", "grand uncle"],
     "def": "A great-uncle is the brother of one of your grandparents, so he's your parent's uncle. His children are "
            "your parent's first cousins and your first cousins once removed."},
    {"term": "first cousin once removed", "aka": ["cousin once removed", "once removed"],
     "def": "A first cousin once removed is your first cousin's child, or your parent's first cousin: you're one "
            "generation apart. 'Removed' counts the generations between you, while 'first' or 'second' says how far "
            "back your shared ancestors are."},
    {"term": "matriarch",
     "def": "A matriarch is the woman who heads a family, usually its oldest and most respected member, like a "
            "grandmother everyone turns to for advice and who hosts the holidays. The male equivalent is a "
            "patriarch."},
    {"term": "patriarch",
     "def": "A patriarch is the man who heads a family, usually its oldest and most respected member, like a "
            "grandfather the family looks to for guidance. The female equivalent is a matriarch."},
    {"term": "next of kin",
     "def": "Your next of kin is your closest living relative, usually a spouse, then adult children, then parents "
            "and siblings. Hospitals and authorities contact them in an emergency, and they may make decisions or "
            "inherit if there's no will."},
    {"term": "legal guardian", "aka": ["legal guardianship", "guardianship"],
     "def": "A legal guardian is an adult a court appoints to care for a child, or for an adult who can't look after "
            "themselves, with the right to make decisions about their home, school and health. Parents can name a "
            "guardian for their kids in their will."},
    {"term": "identical twins", "aka": ["identical twin", "monozygotic twins"], "no_plural": True,
     "def": "Identical twins come from one fertilized egg that splits in two, so they share almost all their DNA and "
            "are always the same sex. About 1 in 250 births are identical twins, and even they have different "
            "fingerprints."},
    {"term": "fraternal twins", "aka": ["fraternal twin", "dizygotic twins", "non identical twins"], "no_plural": True,
     "def": "Fraternal twins come from two separate eggs fertilized at the same time, so they're as alike as any "
            "brothers or sisters, sharing about half their DNA, and can be a boy and a girl. They're about twice as "
            "common as identical twins and tend to run in families."},

    # heraldry and family identity
    {"term": "family crest",
     "def": "A family crest is the emblem that sits on top of a coat of arms, like a lion or a helmet, though people "
            "often use the name for the whole design. Coats of arms were granted to one person and passed to their "
            "heirs, so a surname doesn't automatically come with one."},
    {"term": "coat of arms", "aka": ["coats of arms"], "no_plural": True,
     "def": "A coat of arms is a design on a shield, often with a crest, a motto and supporters like lions, that "
            "identified a knight or family in medieval Europe. It was granted to one person and inherited by their "
            "descendants; the study of them is called heraldry."},
    {"term": "family motto",
     "def": "A family motto is a short phrase that sums up what a family stands for, like 'We stick together' or "
            "'Be kind, work hard.' Historic mottos sit on a ribbon under a coat of arms, and many families today "
            "pick their own and hang it at home."},
    {"term": "family dynamics", "aka": ["family dynamic"], "no_plural": True,
     "def": "Family dynamics are the patterns in how family members relate: who makes decisions, how conflict is "
            "handled, the roles people take on, like the peacemaker or the responsible one, and how close everyone "
            "is. Healthy dynamics have open communication, respect and support."},

    # family life
    {"term": "family therapy", "aka": ["family counseling", "family counselling", "family therapist"],
     "def": "Family therapy is counseling where several family members meet with a therapist to work through "
            "problems like conflict, divorce, grief or a child's behavior. It looks at patterns in how the family "
            "communicates rather than blaming one person, and often runs weekly for a few months.",
     "use": "A family therapist helps relatives talk and solve problems together, like conflict, divorce, a blended "
            "family, grief or a child's behavior, by spotting unhelpful patterns and teaching better ways to "
            "communicate. Look for a licensed marriage and family therapist (LMFT)."},
    # wedding party
    {"term": "best man",
     "def": "The best man is the groom's right-hand person at a wedding, usually his brother or closest friend. He "
            "helps plan the bachelor party, keeps the rings safe until the ceremony, stands beside the groom and "
            "gives a toast at the reception."},
    {"term": "maid of honor", "aka": ["matron of honor", "maid of honour", "matron of honour"],
     "def": "The maid of honor is the bride's right-hand person at a wedding, usually her sister or closest friend "
            "(a matron of honor if she's married). She helps plan the bridal shower and bachelorette party, helps "
            "the bride get ready, holds her bouquet during the vows and often gives a toast."},
    {"term": "bridesmaid",
     "def": "A bridesmaid is one of the bride's close friends or relatives chosen to stand with her at the wedding. "
            "Bridesmaids help with the shower and bachelorette party, wear matching or coordinated dresses, and "
            "walk down the aisle before the bride."},
    {"term": "groomsman", "aka": ["groomsmen"],
     "def": "A groomsman is one of the groom's close friends or relatives chosen to stand with him at the wedding. "
            "Groomsmen often help seat guests as ushers, wear matching suits, and walk the bridesmaids down the "
            "aisle."},
    {"term": "ring bearer",
     "def": "The ring bearer is usually a young boy, often a nephew or little cousin, who walks down the aisle "
            "before the bride carrying a pillow with the rings (often fake ones, with the best man keeping the real "
            "rings)."},
    {"term": "flower girl",
     "def": "The flower girl is usually a young girl, often a niece or little cousin, who walks down the aisle just "
            "before the bride, scattering petals or carrying a small bouquet."},
    {"term": "officiant", "aka": ["wedding officiant"],
     "def": "An officiant is the person who leads a wedding ceremony and makes the marriage official, like a "
            "priest, rabbi, judge or a friend who gets ordained online. They guide the vows and ring exchange and "
            "sign the marriage license."},
    {"term": "vow renewal", "aka": ["renewal of vows", "vow renewal ceremony"],
     "def": "A vow renewal is a ceremony where a married couple repeat or rewrite their wedding vows, often on a big "
            "anniversary like the 10th, 25th or 50th. It can be a simple backyard gathering or a second wedding, "
            "often with their kids or grandkids taking part."},
    {"term": "maternity leave",
     "def": "Maternity leave is time off work for a mother around the birth or adoption of a baby. In the US, the "
            "FMLA gives eligible workers up to 12 weeks of unpaid, job-protected leave, and some states and "
            "employers add pay; in the UK it's up to 52 weeks, 39 of them paid."},
    {"term": "paternity leave",
     "def": "Paternity leave is time off work for a father or partner after a baby is born or adopted. US workers "
            "who qualify for the FMLA get up to 12 weeks unpaid with job protection, some states pay for it, and in "
            "the UK partners get up to two weeks of statutory paternity pay."},
    {"term": "parental leave",
     "def": "Parental leave is time off work for either parent to care for a new baby or adopted child. In the US, "
            "the FMLA gives eligible workers up to 12 weeks unpaid with job protection, states like California and "
            "New York add paid leave, and many European countries offer a year or more."},
    {"term": "family leave", "aka": ["family and medical leave", "fmla", "family medical leave"],
     "def": "Family leave is time off work to care for a new baby, an adopted or foster child, or a seriously ill "
            "family member. In the US, the Family and Medical Leave Act (FMLA) gives eligible employees up to 12 "
            "weeks of unpaid, job-protected leave a year, and some states and employers add paid leave."},
    # custody and support after a separation
    {"term": "child support",
     "def": "Child support is money one parent pays the other after a separation or divorce to help cover a child's "
            "everyday costs, like food, housing, clothes and school. It's usually set by a court or a state formula "
            "based on both parents' incomes and how much time the child spends with each, and it typically lasts "
            "until the child turns 18."},
    {"term": "joint custody", "aka": ["shared custody", "joint physical custody", "joint legal custody"],
     "def": "Joint custody means separated or divorced parents share responsibility for their child. Joint legal "
            "custody means both make the big decisions about school, health and religion; joint physical custody "
            "means the child lives with each parent part of the time, like alternating weeks."},
    {"term": "sole custody", "aka": ["full custody"],
     "def": "Sole or full custody means one parent has the child living with them and makes the major decisions, "
            "while the other parent often still has visitation. Courts usually grant it when sharing custody "
            "wouldn't be in the child's best interest."},
]
