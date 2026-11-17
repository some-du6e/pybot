"""Family law and care terms: custody, visitation, alimony, prenups, wills and heirs, divorce and
separation, kinds of marriage and partnership, adoption and fertility words, and caring for elders.
(Joint and sole custody, child support, foster care and adoption itself are in home_life.py and
family.py.)"""

_FUNERAL = ["funeral", "funerals", "wake", "died", "passed", "death", "memorial", "condolences", "viewing", "casket",
            "funeral home"]
_SPLIT = ["married", "marriage", "divorce", "divorced", "husband", "wife", "spouse", "couple", "parents", "partner",
          "family", "legal", "trial", "separated", "separating"]

TERMS = [
    {"term": "custody", "aka": ["child custody"],
     "def": "Custody is the legal right and duty to care for a child after parents separate. Legal custody covers "
            "big decisions like school and health care, physical custody is where the child lives, and either can be "
            "shared (joint) or held by one parent (sole)."},
    {"term": "visitation", "aka": ["visitation rights", "visitation schedule", "parenting time"],
     "def": "Visitation, often called parenting time, is the time a parent without primary custody spends with their "
            "child on a set schedule, like every other weekend plus some holidays. In some cases courts grant it to "
            "grandparents too."},
    {"term": "visitation", "sense": _FUNERAL,
     "def": "A visitation, or viewing, is a gathering before a funeral where friends and relatives come to the "
            "funeral home to see the family, offer condolences and share memories. Staying 15 to 30 minutes is "
            "usual."},
    {"term": "alimony", "aka": ["spousal support", "spousal maintenance"],
     "def": "Alimony, or spousal support, is money one ex-spouse pays the other after a divorce so the lower earner "
            "can get back on their feet, usually for a set number of years. It's agreed between them or ordered by a "
            "court, and it's separate from child support."},
    {"term": "prenup", "aka": ["prenups", "prenuptial agreement", "prenuptial agreements", "prenuptial"],
     "def": "A prenup, or prenuptial agreement, is a contract a couple signs before marrying that says how money, "
            "property and debts would be divided if they divorced. People often use one to protect savings, a family "
            "business or an inheritance."},
    {"term": "will",
     "def": "A will is a legal document that says who gets your money, property and belongings after you die, and "
            "who should look after your children if they're still minors. Without one, the law decides for you."},
    {"term": "last will and testament", "aka": ["last will"],
     "def": "A last will and testament is the formal name for a will: a legal document that says who gets your "
            "money, property and belongings after you die, and who should look after your children if they're still "
            "minors."},
    {"term": "heir", "aka": ["heirs", "heiress"],
     "def": "An heir is a person who inherits, or is entitled to inherit, someone's money, property or title when "
            "they die, usually a child, spouse or other close relative. The heir to the throne is the person next in "
            "line to become king or queen."},
    {"term": "family court", "aka": ["family courts"],
     "def": "Family court is the part of the court system that handles family matters: divorce, child custody and "
            "support, adoption, guardianship and protection from domestic abuse. Judges there often send parents to "
            "mediation first."},
    {"term": "mediation", "aka": ["family mediation", "divorce mediation", "mediator", "mediators"],
     "def": "Mediation is a meeting where a neutral person, the mediator, helps people in a dispute talk it through "
            "and reach their own agreement instead of a judge deciding. It's common in divorce and custody cases, "
            "and it's cheaper and faster than going to court."},
    {"term": "divorce", "aka": ["divorces"],
     "def": "A divorce is the legal end of a marriage. An agreement or a court settles how the couple divides "
            "property and debts and, if they have children, custody and child support, and afterwards each is free "
            "to remarry."},
    {"term": "separation", "aka": ["separations"], "sense": _SPLIT,
     "def": "A separation is when a married couple lives apart without divorcing. A trial separation is an informal "
            "break to decide whether to stay together, while a legal separation is a court order that settles money, "
            "property and custody but keeps them married."},
    {"term": "legal separation", "aka": ["trial separation"],
     "def": "A legal separation is a court order that lets a married couple live apart, settling money, property and "
            "custody, while they stay legally married. A trial separation is the informal version: time apart to "
            "decide whether to stay together."},
    {"term": "arranged marriage", "aka": ["arranged marriages"],
     "def": "An arranged marriage is one where families, often the parents, choose or introduce the partners, a "
            "tradition still common in parts of South Asia, the Middle East and Africa. Today the couple usually has "
            "the final say; a forced marriage, without consent, is different and illegal in many countries."},
    {"term": "dowry", "aka": ["dowries"],
     "def": "A dowry is money, goods or property that a bride's family gives the groom or his family at a wedding, a "
            "custom with a long history in South Asia, Africa and Europe. India banned it in 1961, though it still "
            "happens."},
    {"term": "common law marriage", "aka": ["common law marriages", "common law spouse", "common law partner"],
     "def": "A common-law marriage is one recognized by law without a license or ceremony, because the couple lives "
            "together and presents themselves as married. Only a handful of US states, like Colorado and Texas, "
            "still allow new ones."},
    {"term": "civil union", "aka": ["civil unions", "civil partnership", "civil partnerships"],
     "def": "A civil union, or civil partnership, is a legal relationship that gives a couple many of the rights of "
            "marriage, like inheritance and hospital visits, without being called a marriage. Several countries "
            "created them for same-sex couples before allowing same-sex marriage."},
    {"term": "domestic partnership", "aka": ["domestic partnerships", "domestic partner", "domestic partners"],
     "def": "A domestic partnership is a legally registered relationship between two people who live together as a "
            "couple without marrying, giving them some benefits like shared health insurance or hospital visiting "
            "rights. The rules vary by state, city and employer."},
    {"term": "spouse", "aka": ["spouses"],
     "def": "A spouse is the person you're married to, your husband or wife. The word is gender-neutral, so it's "
            "the one used on legal and tax forms."},
    {"term": "widow", "aka": ["widows"],
     "def": "A widow is a woman whose spouse has died and who hasn't remarried; a man in that situation is a "
            "widower."},
    {"term": "widower", "aka": ["widowers"],
     "def": "A widower is a man whose spouse has died and who hasn't remarried; a woman in that situation is a "
            "widow."},
    {"term": "orphan", "aka": ["orphans"],
     "def": "An orphan is a child whose parents have died, or more loosely one with no parent able to care for them. "
            "Today most are raised by relatives, foster families or adoptive families rather than in orphanages."},
    {"term": "guardian", "aka": ["guardians"],
     "def": "A guardian is an adult legally responsible for a child, or for an adult who can't make decisions for "
            "themselves, when the parents can't do it, deciding on care, school and health. Parents often name one "
            "in their will."},
    {"term": "birth parent", "aka": ["birth parents", "birth mother", "birth father", "birth mom", "birth dad",
                                     "biological parent", "biological parents", "biological mother",
                                     "biological father", "biological mom", "biological dad"],
     "def": "A birth parent, or biological parent, is the parent a child is genetically related to, and for a birth "
            "mother the one who gave birth to them. In adoption the term sets them apart from the adoptive parents "
            "who raise the child."},
    {"term": "adoptive parent", "aka": ["adoptive parents", "adoptive mother", "adoptive father", "adoptive mom",
                                        "adoptive dad", "adoptive family", "adoptive families"],
     "def": "An adoptive parent is someone who has legally adopted a child, with exactly the same rights and "
            "responsibilities as a birth parent. To the child they're simply mom or dad."},
    {"term": "open adoption", "aka": ["open adoptions"],
     "def": "An open adoption is one where the birth parents and the adoptive family know each other and keep in "
            "touch through letters, photos, calls or visits as the child grows up. Most US infant adoptions today "
            "are open to some degree."},
    {"term": "closed adoption", "aka": ["closed adoptions"],
     "def": "A closed adoption is one where the birth parents and the adoptive family share no identifying "
            "information and have no contact, and the records are sealed. It was the norm until the 1980s, and many "
            "adoptees now use DNA tests or registries to find birth relatives."},
    {"term": "kinship care", "aka": ["kinship carer", "kinship carers", "kinship caregiver", "kinship placement"],
     "def": "Kinship care is when grandparents, aunts, uncles, older siblings or close family friends raise a child "
            "whose parents can't, either informally or through the foster care system. It keeps children with "
            "people they already know."},
    {"term": "surrogacy", "aka": ["surrogate", "surrogates", "surrogate mother", "surrogate mothers",
                                  "gestational carrier", "gestational surrogate", "gestational surrogacy"],
     "def": "Surrogacy is when a woman, the surrogate, carries and gives birth to a baby for another person or "
            "couple, who become the child's parents. In gestational surrogacy, the most common kind, the embryo is "
            "made by IVF from the intended parents' or donors' egg and sperm, so the surrogate isn't related to the "
            "baby."},
    {"term": "ivf", "aka": ["in vitro fertilization", "in vitro fertilisation"],
     "def": "IVF, or in vitro fertilization, is a fertility treatment where eggs are collected and fertilized with "
            "sperm in a lab, then an embryo is placed in the uterus to grow into a pregnancy. Each cycle takes a few "
            "weeks, and success rates fall with age."},
    {"term": "sperm donor", "aka": ["sperm donors", "egg donor", "egg donors"],
     "def": "A sperm or egg donor gives sperm or eggs, usually through a clinic or bank, so someone else can have a "
            "baby. Donors are screened for health and genetic conditions, and the people raising the child are its "
            "legal parents."},
    {"term": "family planning",
     "def": "Family planning means deciding whether and when to have children, and how many, mainly by using "
            "contraception and spacing pregnancies. Doctors and clinics give advice on birth control, fertility and "
            "a healthy pregnancy."},
    {"term": "caregiver", "aka": ["caregivers", "carer", "carers", "family caregiver", "family caregivers"],
     "def": "A caregiver is someone who looks after a person who can't fully care for themselves, like an aging "
            "parent, a sick spouse or a disabled child, helping with meals, medicine, bathing and appointments. Most "
            "are unpaid family members."},
    {"term": "respite care",
     "def": "Respite care is short-term care for an older, sick or disabled person so their usual family caregiver "
            "can rest, from a few hours of in-home help to a short stay in a care home. Local agencies and support "
            "groups can help arrange it."},
    {"term": "elder care", "aka": ["eldercare", "senior care", "aged care"],
     "def": "Elder care is the help older people need to stay safe and well, from family support and in-home aides "
            "to adult day centers, assisted living and nursing homes. The right level depends on how much daily help "
            "they need."},
    {"term": "assisted living", "aka": ["assisted living facility", "assisted living facilities",
                                        "assisted living community", "assisted living communities"],
     "def": "Assisted living is housing for older adults who are mostly independent but need some daily help, like "
            "with medications, bathing or meals. Residents have their own apartment, with staff on hand and shared "
            "dining and activities; it's a step below a nursing home."},
    {"term": "nursing home", "aka": ["nursing homes", "care home", "care homes", "skilled nursing facility"],
     "def": "A nursing home is a residence for people, usually older adults, who need round-the-clock care and "
            "medical supervision, with nurses on staff to help with medicine, mobility, bathing and meals. It gives "
            "more care than assisted living."},
    {"term": "retirement home", "aka": ["retirement homes", "retirement community", "retirement communities",
                                        "senior living community"],
     "def": "A retirement home or community is housing for older adults, often 55 and up, who want a simpler, "
            "social life: their own apartment or cottage, with meals, activities and upkeep included. Many add "
            "assisted living or nursing care as needs grow."},
]
