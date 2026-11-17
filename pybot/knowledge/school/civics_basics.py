"""Grade-school civics: why we have taxes and laws, how voting and elections work, and what
Congress, the Supreme Court and the president do (US, the government school asks assume).

"What is democracy/a citizen/a tax?" are glossary definitions (pybot/glossary/society_arts.py).
Personal tax filing, local officials by name and current news belong elsewhere, so those words
are excluded."""

_PERSONAL_TAX = ["file", "filing", "return", "returns", "refund", "deduct*", "irs", "accountant", "bracket*", "w2",
                 "w 2", "1099", "self employed", "freelanc*", "how much", "rate", "rates", "software", "turbotax",
                 "owe", "audit", "extension", "my taxes", "property tax", "on tips", "crypto", "side hustle"]
_NEWS_NOT = ["today", "this week", "latest", "news", "recent", "recently", "current", "right now", "this year",
             "my senator", "my representative", "my congressman", "my congresswoman", "who is my", "contact", "call",
             "write to", "email"]

ENTRIES = [
    {"id": "school.civics.why_taxes",
     "any": ["tax", "taxes", "taxpayers", "taxpayer"],
     "also": [["why", "what do", "what does", "where do", "where does", "pay for", "used for", "go to", "goes to",
               "important", "purpose", "point of", "need"]],
     "not": _PERSONAL_TAX,
     "answers": ["Taxes are money people and businesses pay to the government so it can provide things everyone "
                 "shares: schools, roads, police and fire departments, parks, clean water, the military, and help "
                 "for people who are older, sick or out of work. The main kinds are income tax on what you earn and "
                 "sales tax on what you buy."]},
    {"id": "school.civics.why_laws",
     "any": ["laws", "law"],
     "also": [["why", "important", "importance", "purpose", "point of", "need", "what would happen", "without"]],
     "not": ["lawyer*", "attorney*", "law school", "law firm", "sue", "suing", "lawsuit", "legal advice", "in laws",
             "in law", "mother in law", "father in law", "sister in law", "brother in law", "son in law",
             "daughter in law", "physics", "newton", "motion", "thermodynamics", "kepler", "murphy's law",
             "law of attraction", "ohm's law", "boyle's law", "conservation", "cosine", "sines", "exponent*",
             "tenant", "landlord", "employer", "my boss", "fired", "visa", "immigration", "speeding ticket"],
     "answers": ["We have laws to keep people safe, protect their rights and property, and settle disagreements "
                 "fairly. Laws set rules everyone has to follow, like traffic laws that prevent crashes, and police "
                 "and courts make sure people who break them face consequences, so a community can live together "
                 "peacefully."]},
    {"id": "school.civics.how_laws_made",
     "any": ["make laws", "makes laws", "make the laws", "makes the laws", "laws made", "laws are made", "law is made",
             "law made", "pass laws", "passes laws", "bill become*", "becomes a law", "become a law", "becomes law",
             "bill becomes", "who writes laws", "write laws", "writes laws", "create laws", "creates laws",
             "laws created", "laws are created", "laws passed", "laws are passed"],
     "not": _NEWS_NOT,
     "answers": ["In the United States, federal laws are made by Congress: a bill has to pass both the House of "
                 "Representatives and the Senate and then be signed by the president, who can also veto it. States "
                 "make their own laws through state legislatures, and city councils pass local laws called "
                 "ordinances."]},
    {"id": "school.civics.voting",
     "any": ["vote", "voting", "votes", "voter", "voters"],
     "also": [["how", "why", "who can", "what age", "how old", "important", "work", "works", "mean", "secret",
               "allowed"]],
     "not": _NEWS_NOT + ["poll", "survey", "contest", "competition", "favorite", "favourite", "oscar*", "award*",
                         "reality show*", "idol", "app", "vote for me", "class president", "student council",
                         "club", "team", "company", "board", "shareholder*", "proxy", "register to vote online",
                         "who should i vote", "who to vote", "vote for"],
     "answers": ["In an election, citizens choose their leaders or decide questions by voting, usually by secret "
                 "ballot so no one can pressure them. In the US you have to be a citizen, at least 18 and registered; "
                 "you vote at a polling place or by mail, the votes are counted, and the candidate with the most "
                 "votes usually wins. Voting is how people get a say in who makes the laws."]},
    {"id": "school.civics.president_elected",
     "any": ["electoral college", "elected", "elect", "election", "elections", "chosen", "choose", "picked",
             "become president", "becomes president", "vote for president", "electors"],
     "also": [["president", "presidents", "presidential", "president's"]],
     "not": _NEWS_NOT + ["class", "student", "club", "company", "college president", "university", "who won",
                         "who will win", "next", "polls", "predict*", "candidate*", "vice president"],
     "answers": ["US presidents are elected every four years, on the first Tuesday after the first Monday in November. "
                 "Voters in each state really choose electors for their candidate, and the Electoral College's 538 "
                 "electors then cast the official votes; a candidate needs 270 to win. A president can serve at most "
                 "two terms."]},
    {"id": "school.civics.electoral_college",
     "any": ["electoral college", "electoral votes", "electoral vote"],
     "not": _NEWS_NOT + ["who won", "who will win", "next", "polls", "predict*"],
     "answers": ["The Electoral College is how the United States elects its president. Each state gets electors equal "
                 "to its number of senators and representatives, 538 in all; in almost every state the candidate who "
                 "wins the popular vote gets all its electors, and whoever reaches 270 electoral votes becomes "
                 "president."]},
    {"id": "school.civics.congress",
     "any": ["congress", "senate", "house of representatives", "senators", "senator", "congressman", "congresswoman",
             "legislative branch"],
     "also": [["what", "how many", "who", "why", "job", "role", "work", "works", "difference", "explain"]],
     "not": _NEWS_NOT + ["congress street", "congress avenue", "library of congress", "congress of"],
     "answers": ["Congress is the legislative branch of the US government: it writes and passes federal laws, sets "
                 "taxes and the budget, can declare war, and approves treaties and judges. It has two parts, the "
                 "Senate with 100 senators, two per state, and the House of Representatives with 435 members, shared "
                 "out by state population."]},
    {"id": "school.civics.supreme_court",
     "any": ["supreme court", "judicial branch", "supreme court justices", "the justices"],
     "not": _NEWS_NOT + ["case", "cases", "ruling", "rulings", "decision on", "decided", "overturn*", "nominee",
                         "nomination", "state supreme court"],
     "answers": ["The Supreme Court is the highest court in the United States and the head of the judicial branch. Its "
                 "nine justices, appointed for life by the president and confirmed by the Senate, hear the most "
                 "important appeals and decide what the Constitution means, and they can strike down laws that go "
                 "against it."]},
    {"id": "school.civics.president_job",
     "any": ["president do", "president does", "president's job", "job of the president", "role of the president",
             "executive branch", "powers of the president", "president's role", "president in charge",
             "president responsible", "president's powers", "duties of the president", "president's duties"],
     "not": _NEWS_NOT + ["company", "club", "class", "student", "college", "university", "bank", "vice president",
                         "board", "hoa", "council", "pta"],
     "answers": ["The US president heads the executive branch: they carry out and enforce the laws Congress passes, "
                 "can sign or veto bills, command the armed forces, make treaties with other countries, and appoint "
                 "judges and cabinet members. Presidents serve four-year terms, two at most."]},
    {"id": "school.civics.constitution_facts",
     "any": ["constitution", "bill of rights", "first amendment", "second amendment", "amendments", "amendment"],
     "also": [["when", "who wrote", "written", "signed", "how many", "why", "what does", "what do", "important",
               "purpose", "say", "says", "protect", "protects", "rights"]],
     "not": _NEWS_NOT + ["physical", "body type", "strong constitution", "weak constitution", "health", "apartment",
                         "lease", "hoa", "club", "company", "student", "case", "lawsuit", "violat*"],
     "answers": ["The US Constitution, written in 1787 in Philadelphia and in effect since 1789, is the country's "
                 "highest law. It sets up the three branches of government and divides power between them and the "
                 "states, and its first ten amendments, the Bill of Rights (1791), protect freedoms like speech, "
                 "religion, the press and a fair trial; there are 27 amendments in all."]},
    {"id": "school.civics.good_citizen",
     "any": ["good citizen", "good citizens", "responsible citizen", "responsibilities of a citizen",
             "responsibilities of citizens", "duties of a citizen", "citizen's responsibilities", "citizenship",
             "role of a citizen", "be a citizen", "being a citizen", "civic duty", "civic duties",
             "civic responsibility", "rights and responsibilities"],
     "not": ["dual citizenship", "apply", "application", "passport", "visa", "senior citizen*", "become a citizen",
             "naturaliz*", "test", "green card", "interview", "lawyer", "fee", "fees", "how long", "renounce",
             "digital citizenship", "corporate citizenship"],
     "answers": ["A good citizen follows the laws, pays taxes, votes in elections and serves on a jury when asked. "
                 "It also means respecting other people and their rights, staying informed about what's happening, "
                 "and helping your community, for example by volunteering, picking up litter or helping a neighbor."]},
]
