"""Family life terms: parents and children by age (newborn to teenager), family roles at home
(stay-at-home parent, au pair, babysitter, daycare), house rules (curfew, time-out), parenting labels,
and family occasions (Mother's and Father's Day, christenings, sweet sixteens, wedding anniversaries,
honeymoons). (Other parenting styles, nannies and vow renewals are in family.py and home_life.py.)"""

_KID_SENSE = ["kid", "kids", "child", "children", "toddler", "toddlers", "son", "daughter", "discipline", "parenting",
              "parent", "parents", "behavior", "behaviour", "naughty", "punish", "punishment", "family", "tantrum",
              "tantrums", "preschooler", "misbehaves", "misbehaving"]

TERMS = [
    {"term": "parent", "aka": ["parents"],
     "def": "A parent is a mother or father: someone who has, adopts or raises a child and is responsible for their "
            "care, safety and upbringing until they're grown."},
    {"term": "newborn", "aka": ["newborns", "neonate", "neonates"],
     "def": "A newborn is a baby in its first few weeks of life, usually the first 28 days. Newborns sleep 14 to 17 "
            "hours a day in short stretches and feed every 2 to 3 hours."},
    {"term": "infant", "aka": ["infants"],
     "def": "An infant is a baby in the first year of life. Infants grow fast: most double their birth weight by "
            "about 5 months, sit up around 6 months and take their first steps near their first birthday."},
    {"term": "toddler", "aka": ["toddlers"],
     "def": "A toddler is a young child from about 1 to 3 years old, named for the wobbly way they walk. It's the age "
            "of first words, big curiosity and tantrums, as they learn to handle their feelings."},
    {"term": "preschooler", "aka": ["preschoolers"],
     "def": "A preschooler is a child of about 3 to 5, the years before kindergarten. Preschoolers love pretend play, "
            "ask endless 'why' questions and are learning to share, take turns and follow simple rules."},
    {"term": "tween", "aka": ["tweens", "preteen", "preteens", "pre teen", "pre teens"],
     "def": "A tween, or preteen, is a child of about 9 to 12, 'in between' being a little kid and a teenager. It's "
            "when friends start to matter more, puberty begins and kids want more independence."},
    {"term": "teenager", "aka": ["teenagers"],
     "def": "A teenager is someone aged 13 to 19, the years whose names end in '-teen'. It's a time of puberty, "
            "growing independence and figuring out who you are, while the brain keeps maturing into the mid-20s."},
    {"term": "stay at home parent", "aka": ["stay at home parents", "stay at home mom", "stay at home moms",
                                            "stay at home mum", "stay at home mother", "stay at home dad",
                                            "stay at home dads", "stay at home father"],
     "def": "A stay-at-home parent is a mom or dad who doesn't work for pay outside the home and instead looks after "
            "the kids and the household full time. About one in five US parents is one, and a growing share of them "
            "are dads."},
    {"term": "homemaker", "aka": ["homemakers", "housewife", "housewives", "househusband", "house husband"],
     "def": "A homemaker is someone whose main job is running the home, cooking, cleaning, managing the budget and "
            "often raising the children, instead of working for pay outside it. A man in that role is sometimes "
            "called a househusband."},
    {"term": "au pair", "aka": ["au pairs"],
     "def": "An au pair is a young person from abroad, usually 18 to 26, who lives with a host family and helps with "
            "childcare in exchange for a room, meals and a weekly stipend, while learning the language and culture. "
            "In the US they can work up to 45 hours a week."},
    {"term": "babysitter", "aka": ["babysitters", "baby sitter", "baby sitters", "babysitting", "baby sitting"],
     "def": "A babysitter is someone who looks after children for a few hours while the parents are out, often a "
            "teen, a college student or a neighbor, usually paid by the hour. Many take a babysitting or first-aid "
            "course first."},
    {"term": "daycare", "aka": ["day care", "daycares", "daycare center", "daycare centers", "day care center",
                                "childcare center", "child care center"],
     "def": "Daycare is a place where trained staff look after babies and young children during the workday, from a "
            "few months old until they start school, with play, meals and naps on a set schedule."},
    {"term": "curfew", "aka": ["curfews"],
     "def": "A curfew is a time you have to be home by, like a teen's 10 p.m. rule on school nights. Cities sometimes "
            "set one too, ordering everyone, or just minors, off the streets after a certain hour."},
    {"term": "time out", "aka": ["time outs", "timeout", "timeouts"], "sense": _KID_SENSE,
     "def": "A time-out is a short, calm break a child takes away from the fun after misbehaving, often about one "
            "minute per year of age in a quiet spot. It works best used the same way every time, explained simply "
            "and without yelling."},
    {"term": "tiger parenting", "aka": ["tiger mom", "tiger moms", "tiger mother", "tiger parent", "tiger parents"],
     "def": "Tiger parenting is a strict, demanding style that pushes kids hard toward top grades and achievements "
            "like music, with little free play. The term comes from Amy Chua's 2011 book 'Battle Hymn of the Tiger "
            "Mother'; research suggests warmth plus high standards works better."},
    {"term": "family mission statement", "aka": ["family mission statements", "family mission"],
     "def": "A family mission statement is a few lines on what your family values and wants to be, like 'We are "
            "kind, honest and always there for each other.' Families write it together and put it where everyone "
            "sees it."},
    {"term": "family business", "aka": ["family businesses", "family owned business", "family run business",
                                        "family firm"],
     "def": "A family business is a company owned and run by members of one family and often passed down through "
            "generations, from a corner bakery or farm to giants like Walmart and Mars."},
    {"term": "family doctor", "aka": ["family doctors", "family physician", "family physicians",
                                      "family practitioner"],
     "def": "A family doctor, or family physician, is a primary care doctor who treats patients of every age, from "
            "babies to grandparents, for checkups, everyday illnesses and long-term conditions, and refers you to "
            "specialists when needed."},
    {"term": "family recipe", "aka": ["family recipes"],
     "def": "A family recipe is a dish passed down through generations, like grandma's lasagna or a holiday cookie, "
            "often handwritten on a well-worn card. Many families collect theirs in a cookbook with the stories "
            "behind them."},
    {"term": "family portrait", "aka": ["family portraits"],
     "def": "A family portrait is a posed photo or painting of a family together, often taken by a professional for "
            "holidays, reunions or milestones. Coordinated rather than matching outfits and soft evening light give "
            "the best results."},
    {"term": "reunion", "aka": ["reunions"],
     "def": "A reunion is a gathering of people who haven't been together for a while, like a family reunion of "
            "relatives from near and far or a class reunion of old schoolmates, usually with food, photos and "
            "catching up."},
    {"term": "mother's day", "aka": ["mothers day", "mother day"], "exact": True,
     "def": "Mother's Day is a holiday honoring mothers and mother figures. In the US and Canada it's the second "
            "Sunday in May, celebrated with cards, flowers, brunch and gifts, while the UK's Mothering Sunday falls "
            "in March or early April."},
    {"term": "father's day", "aka": ["fathers day", "father day"], "exact": True,
     "def": "Father's Day is a holiday honoring fathers and father figures. In the US, Canada and the UK it's the "
            "third Sunday in June, usually marked with cards, a favorite meal, gifts or an outing he loves."},
    {"term": "siblings day", "aka": ["national siblings day", "sibling day", "national sibling day"], "exact": True,
     "def": "National Siblings Day, on April 10, celebrates brothers and sisters. It started in the US in the 1990s, "
            "and people mark it by calling or texting a sibling, sharing old photos or getting together."},
    {"term": "christening", "aka": ["christenings"],
     "def": "A christening is a Christian ceremony, usually for a baby, where the child is baptized with water and "
            "formally given their name, often with godparents promising to support them. Family and friends usually "
            "gather for a meal afterwards."},
    {"term": "baptism", "aka": ["baptisms"],
     "def": "Baptism is a Christian ceremony that welcomes someone into the church, with water poured on the head or "
            "full immersion as a sign of a new start. Many churches baptize babies, while others baptize believers "
            "old enough to choose."},
    {"term": "sweet sixteen", "aka": ["sweet 16", "sweet sixteens"],
     "def": "A sweet sixteen is a big birthday party for someone turning 16, especially popular for girls in the US "
            "and Canada as a coming-of-age milestone. It can be anything from a sleepover with friends to a formal "
            "party with a DJ and a special dress."},
    {"term": "pearl anniversary", "aka": ["pearl wedding anniversary", "pearl wedding"],
     "def": "A pearl anniversary marks 30 years of marriage, and pearls are the traditional gift theme. Couples often "
            "celebrate with a family dinner or party, a trip, or pearl jewelry."},
    {"term": "silver anniversary", "aka": ["silver wedding anniversary", "silver wedding", "silver jubilee"],
     "def": "A silver anniversary marks 25 years of marriage, and silver is the traditional gift theme. Couples often "
            "celebrate with a party, a vow renewal or a special trip."},
    {"term": "ruby anniversary", "aka": ["ruby wedding anniversary", "ruby wedding"],
     "def": "A ruby anniversary marks 40 years of marriage, and rubies are the traditional gift theme, standing for "
            "lasting passion. Families often throw a party or plan a trip for the couple."},
    {"term": "golden anniversary", "aka": ["golden wedding anniversary", "golden wedding"],
     "def": "A golden anniversary marks 50 years of marriage, and gold is the traditional gift theme. Families often "
            "throw a party, make a photo book of the couple's life together, or help them renew their vows."},
    {"term": "diamond anniversary", "aka": ["diamond wedding anniversary", "diamond wedding"],
     "def": "A diamond anniversary marks 60 years of marriage, and diamonds are the traditional gift. It's rare "
            "enough that in the UK the couple can get a card from the King."},
    {"term": "honeymoon", "aka": ["honeymoons"],
     "def": "A honeymoon is the trip a couple takes right after their wedding to relax and celebrate, often somewhere "
            "romantic like a beach resort. The 'honeymoon phase' also means the happy early stage of anything new."},
    {"term": "elopement", "aka": ["elopements", "eloping"],
     "def": "Eloping means getting married quickly and quietly, often without telling family beforehand or with just "
            "a couple of witnesses. Many couples now choose it on purpose to skip the cost and stress of a big "
            "wedding."},
    {"term": "newlywed", "aka": ["newlyweds", "newly weds"],
     "def": "A newlywed is someone who has just gotten married, usually within the first year or so. Newlyweds are "
            "often busy setting up a home together and getting used to each other's habits."},
    {"term": "fiance", "aka": ["fiancee", "fiances", "fiancees", "fiancé", "fiancée"],
     "def": "A fiance is the person you're engaged to marry: traditionally fiance for a man and fiancee for a woman, "
            "from the French word for 'promised'. Most engagements last about a year to 18 months."},
]
