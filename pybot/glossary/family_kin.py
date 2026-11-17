"""Kin terms: each in-law, half- and step-siblings, grandparents to great-grandchildren, great-nieces,
cousins by degree, twins and triplets, family names, ancestors, descendants and generations.
(Aunts, uncles, nieces and once-removed cousins are in family.py; stepparents, cousins and in-laws as a
group in home_life.py.)"""

TERMS = [
    {"term": "half sibling", "aka": ["half siblings", "halfsibling"],
     "def": "A half-sibling is a brother or sister who shares one parent with you, the same mother or the same "
            "father, but not both. Half-siblings are blood relatives, unlike step-siblings, who are related only "
            "through a parent's marriage."},
    {"term": "step sibling", "aka": ["step siblings", "stepsibling", "stepsiblings"],
     "def": "A step-sibling is the child of your stepparent from an earlier relationship, so you're related through "
            "your parents' marriage rather than by blood. A half-sibling, by contrast, shares one parent with you."},
    {"term": "sister in law", "aka": ["sisters in law"],
     "def": "A sister-in-law is your spouse's sister or your brother's wife, and many people also use it for the "
            "wife of a spouse's brother. You're related through marriage rather than by blood."},
    {"term": "brother in law", "aka": ["brothers in law"],
     "def": "A brother-in-law is your spouse's brother or your sister's husband, and many people also use it for the "
            "husband of a spouse's sister. You're related through marriage rather than by blood."},
    {"term": "mother in law", "aka": ["mothers in law"],
     "def": "A mother-in-law is your spouse's mother. When you marry her son or daughter, you become her son-in-law "
            "or daughter-in-law, and her husband becomes your father-in-law."},
    {"term": "father in law", "aka": ["fathers in law"],
     "def": "A father-in-law is your spouse's father. When you marry his son or daughter, you become his son-in-law "
            "or daughter-in-law, and his wife becomes your mother-in-law."},
    {"term": "son in law", "aka": ["sons in law"],
     "def": "A son-in-law is the husband of your daughter or son. He joins your family through marriage, and you "
            "become his mother-in-law or father-in-law."},
    {"term": "daughter in law", "aka": ["daughters in law"],
     "def": "A daughter-in-law is the wife of your son or daughter. She joins your family through marriage, and you "
            "become her mother-in-law or father-in-law."},
    {"term": "grandparent", "aka": ["grandparents", "grandmother", "grandfather", "grandma", "grandpa"],
     "def": "A grandparent is the mother or father of one of your parents. Most people have four: two on their "
            "mom's side and two on their dad's side.",
     "use": "Grandparents often help care for the grandkids, pass down family stories, recipes and traditions, and "
            "give children extra love and a sense of where they come from."},
    {"term": "grandchild", "aka": ["grandchildren", "grandson", "granddaughter", "grandkid", "grandkids"],
     "def": "A grandchild is the child of your son or daughter. You're their grandparent, and their children would "
            "be your great-grandchildren."},
    {"term": "great grandparent", "aka": ["great grandparents", "great grandmother", "great grandfather",
                                          "great grandma", "great grandpa"],
     "def": "A great-grandparent is a parent of one of your grandparents, three generations above you. Everyone has "
            "eight great-grandparents, four on each side of the family, and their parents are your "
            "great-great-grandparents."},
    {"term": "great grandchild", "aka": ["great grandchildren", "great grandson", "great granddaughter",
                                         "great grandkids"],
     "def": "A great-grandchild is the child of your grandchild, three generations below you, and you're their "
            "great-grandparent."},
    {"term": "great niece", "aka": ["grandniece", "grand niece"],
     "def": "A great-niece, or grandniece, is the daughter of your niece or nephew, so your brother's or sister's "
            "granddaughter. You're her great-aunt or great-uncle."},
    {"term": "great nephew", "aka": ["grandnephew", "grand nephew"],
     "def": "A great-nephew, or grandnephew, is the son of your niece or nephew, so your brother's or sister's "
            "grandson. You're his great-aunt or great-uncle."},
    {"term": "first cousin", "aka": ["first cousins", "full cousin", "full cousins"],
     "def": "A first cousin is the child of your aunt or uncle, so the two of you share a set of grandparents. When "
            "people just say 'cousin', this is who they mean."},
    {"term": "third cousin", "aka": ["third cousins"],
     "def": "A third cousin shares a set of great-great-grandparents with you: they're the child of your parent's "
            "second cousin. Most people have dozens of third cousins and have never met most of them."},
    {"term": "distant relative", "aka": ["distant relatives", "distant cousin", "distant cousins"],
     "def": "A distant relative is someone you share ancestors with far back in the family tree, like a third cousin "
            "or a grandparent's cousin. You may share a surname or family stories but rarely see each other."},
    {"term": "relative", "aka": ["relatives"],
     "def": "A relative is anyone connected to you by blood, marriage or adoption: parents, siblings, grandparents, "
            "aunts, uncles, cousins and in-laws. Close relatives are your immediate family; distant ones might be "
            "third cousins you've never met."},
    {"term": "kinship", "aka": ["kin"],
     "def": "Kinship is the web of relationships between people related by blood, marriage or adoption, like "
            "parents, siblings, cousins and in-laws. Many cultures also count godparents or close family friends as "
            "kin."},
    {"term": "twin", "aka": ["twins"],
     "def": "Twins are two babies born from the same pregnancy. Identical twins come from one fertilized egg that "
            "splits, so they share the same DNA, while fraternal twins come from two separate eggs and are no more "
            "alike than other siblings."},
    {"term": "triplets", "aka": ["triplet"],
     "def": "Triplets are three babies born from the same pregnancy. They can be identical, fraternal or a mix, like "
            "an identical pair plus one fraternal sibling, and they usually arrive several weeks early."},
    {"term": "stepchild", "aka": ["stepchildren", "stepson", "stepdaughter", "step child", "step children",
                                  "step son", "step daughter", "stepkid", "stepkids", "step kid", "step kids"],
     "def": "A stepchild is your spouse's or partner's child from an earlier relationship: a stepson or "
            "stepdaughter. You become their stepparent when you marry their mom or dad."},
    {"term": "single parent", "aka": ["single parents", "single mom", "single mother", "single mum", "single dad",
                                      "single father", "solo parent", "lone parent"],
     "def": "A single parent is a mom or dad raising their children without a spouse or partner at home, after a "
            "divorce or separation, a partner's death, or by choice. Almost a quarter of US children live with one."},
    {"term": "single parent family", "aka": ["single parent families", "single parent household",
                                             "single parent households", "one parent family", "lone parent family"],
     "def": "A single-parent family is a household where one parent raises the children without a partner living "
            "there, after a divorce or separation, a partner's death, or by choice. Almost a quarter of US children "
            "live in one."},
    {"term": "ancestor", "aka": ["ancestors", "forebears", "forefathers"],
     "def": "An ancestor is anyone you're descended from: your parents, grandparents, great-grandparents and "
            "everyone further back in your family line. Researching them is called genealogy."},
    {"term": "descendant", "aka": ["descendants", "descendent", "descendents"],
     "def": "A descendant is someone who comes after you in your family line: your children, grandchildren, "
            "great-grandchildren and so on. In the same way, you're a descendant of all your ancestors."},
    {"term": "generation", "aka": ["generations"],
     "def": "A generation is one step in a family line: you, your siblings and cousins are one generation, your "
            "parents another and your grandparents a third, usually about 25 to 30 years apart. The word also means "
            "everyone born in the same span, like baby boomers, millennials or Gen Z."},
    {"term": "surname", "aka": ["surnames", "family name", "family names", "last name", "last names"],
     "def": "A surname, or family name, is the name family members share, like Smith or Garcia, usually passed down "
            "from a parent. In most Western countries it comes last, so it's also called a last name, while in "
            "China, Japan and Korea it comes first."},
    {"term": "maiden name", "aka": ["maiden names"],
     "def": "A maiden name is the surname someone had before marriage, usually their parents' family name. Many "
            "women take a spouse's surname when they marry, while others keep their maiden name or hyphenate the "
            "two."},
    {"term": "middle name", "aka": ["middle names"],
     "def": "A middle name is a name between your first name and your surname, like Marie in Anna Marie Smith. "
            "Parents often choose one to honor a relative or keep a family name going."},
    {"term": "nickname", "aka": ["nicknames"],
     "def": "A nickname is an informal name used instead of someone's real name: a short form like Liz for "
            "Elizabeth, or a playful one that comes from a trait or a funny story. Family nicknames often stick for "
            "life."},
    {"term": "family friend", "aka": ["family friends", "friend of the family"],
     "def": "A family friend is someone close to the whole family rather than to just one person, often a parent's "
            "old friend or a longtime neighbor. Kids sometimes call them 'aunt' or 'uncle' even though they're not "
            "related."},
    {"term": "clan", "aka": ["clans"],
     "def": "A clan is a large group of families who trace their roots to a shared ancestor and often share a "
            "surname, like the Scottish clans MacDonald and Campbell, each with its own tartan and crest."},
    {"term": "household", "aka": ["households"],
     "def": "A household is everyone who lives together in one home, whether a family, roommates or a person "
            "living alone. The average US household has about 2.5 people."},
]
