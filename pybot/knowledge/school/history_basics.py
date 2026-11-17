"""Grade-school history events: when, why and what happened, for the events school asks about most.

"What was X?" definitions live in the glossary (pybot/glossary/society_arts.py); the fallback
primers (pybot/topics/school.py) give overviews. These entries answer the dates, causes and
outcomes directly. People who made or wrote things belong to the makers table (task #136)."""

_WW2 = ["world war ii", "world war 2", "world war two", "second world war", "ww2", "wwii", "ww ii", "ww 2"]
_WW1 = ["world war i", "world war 1", "world war one", "first world war", "ww1", "wwi", "ww i", "ww 1", "great war"]
_MEDIA_NOT = ["movie", "movies", "film", "films", "show", "documentary", "game", "games", "book", "books", "novel",
              "watch", "song"]

ENTRIES = [
    # ---- world wars ----
    {"id": "school.history.ww2_when",
     "any": _WW2,
     "also": [["when", "what year", "how long", "start", "started", "starts", "end", "ended", "ends", "begin", "began",
               "last", "lasted", "over", "dates", "finish", "finished"]],
     "not": _MEDIA_NOT + ["why", "cause", "causes", "caused", "reason", "who won", "win", "won"],
     "answers": ["World War II lasted from 1939 to 1945. It began on September 1, 1939, when Germany invaded Poland, "
                 "and ended in Europe on May 8, 1945 (V-E Day) and in the Pacific on September 2, 1945, when Japan "
                 "formally surrendered after the atomic bombings of Hiroshima and Nagasaki."]},
    {"id": "school.history.ww2_why",
     "any": _WW2,
     "also": [["why", "cause", "causes", "caused", "reason", "reasons", "what led", "how did", "start", "started",
               "begin", "began", "happen"]],
     "not": _MEDIA_NOT + ["who won", "end", "ended", "when"],
     "answers": ["World War II started mainly because of the aggression of Nazi Germany under Adolf Hitler, who wanted "
                 "to expand Germany's territory. Anger over the harsh Treaty of Versailles after World War I and the "
                 "Great Depression helped him rise to power, and when Germany invaded Poland on September 1, 1939, "
                 "Britain and France declared war."]},
    {"id": "school.history.ww2_who_won",
     "any": _WW2,
     "also": [["who won", "won", "win", "winner", "winners", "victory", "who lost", "sides", "axis", "allies",
               "who fought", "countries", "who was in"]],
     "not": _MEDIA_NOT,
     "answers": ["The Allies won World War II, led by the United States, the Soviet Union, the United Kingdom and "
                 "China, against the Axis powers of Germany, Italy and Japan. Germany surrendered in May 1945 and Japan "
                 "in September 1945, and the United Nations was founded that October to help keep the peace."]},
    {"id": "school.history.ww1_why",
     "any": _WW1,
     "also": [["why", "cause", "causes", "caused", "reason", "reasons", "what led", "how did", "start", "started",
               "begin", "began", "spark*", "trigger*"]],
     "not": _MEDIA_NOT + ["who won", "when", "end", "ended"],
     "answers": ["World War I was sparked by the assassination of Archduke Franz Ferdinand of Austria-Hungary in "
                 "Sarajevo in June 1914. Deeper causes, often remembered as MAIN, were militarism, alliances that "
                 "pulled one country in after another, imperialism and nationalism."]},
    {"id": "school.history.ww1_when",
     "any": _WW1,
     "also": [["when", "what year", "how long", "end", "ended", "begin", "began", "last", "lasted", "over", "dates",
               "armistice", "finish", "finished", "start", "started"]],
     "not": _MEDIA_NOT + ["why", "cause", "causes", "caused", "reason", "who won"],
     "answers": ["World War I lasted from July 28, 1914, to November 11, 1918, when an armistice stopped the fighting "
                 "at the eleventh hour of the eleventh day of the eleventh month. About 20 million people died, and "
                 "the peace treaty, the Treaty of Versailles, was signed in 1919."]},
    {"id": "school.history.ww1_who_won",
     "any": _WW1,
     "also": [["who won", "won", "win", "winner", "victory", "who lost", "sides", "allies", "central powers",
               "who fought", "countries"]],
     "not": _MEDIA_NOT,
     "answers": ["The Allies won World War I, led by France, Britain, Russia, Italy and, from 1917, the United States, "
                 "against the Central Powers: Germany, Austria-Hungary, the Ottoman Empire and Bulgaria. Germany "
                 "signed the armistice on November 11, 1918."]},

    # ---- ancient and medieval ----
    {"id": "school.history.rome_fall",
     "any": ["rome fall", "fall of rome", "fall of the roman empire", "roman empire fall", "rome collapse",
             "rome collapsed", "roman empire collapse", "roman empire collapsed", "end of the roman empire", "rome end",
             "romans fall", "rome fell", "roman empire fell", "roman empire end", "collapse of the roman empire",
             "decline of rome", "decline of the roman empire", "roman empire decline"],
     "answers": ["The Western Roman Empire fell in AD 476, when the Germanic leader Odoacer removed the last emperor, "
                 "Romulus Augustulus. It had been weakened for centuries by civil wars, weak leaders, money troubles, "
                 "an empire too big to defend, and invasions by groups like the Goths and Vandals; the Eastern half "
                 "lasted until 1453."]},
    {"id": "school.history.pyramids",
     "any": ["pyramid", "pyramids"],
     "also": [["why", "how", "who", "when", "old", "built", "build", "made", "make", "purpose", "for"]],
     "not": ["food pyramid", "pyramid scheme*", "pyramid training", "pyramid set*", "workout", "maya*", "mexico",
             "louvre", "volume", "area", "surface", "math*", "shape", "square based", "triangular", "faces", "edges",
             "vertices", "visit*", "trip", "travel*", "tour*", "tickets", "cairo hotel*"],
     "answers": ["The Egyptian pyramids were built as giant tombs for pharaohs, to protect their bodies and treasures "
                 "for the afterlife. The Great Pyramid of Giza was built for King Khufu about 4,500 years ago by "
                 "thousands of skilled, paid workers, who cut huge limestone blocks with copper tools and hauled them "
                 "up ramps on sledges."]},
    {"id": "school.history.great_wall",
     "any": ["great wall"],
     "also": [["why", "how", "when", "who", "built", "build", "long", "old", "purpose", "for"]],
     "not": ["visit*", "trip", "travel*", "tour*", "hike", "hiking", "tickets", "from beijing", "section to"],
     "answers": ["The Great Wall of China was built over about 2,000 years, from the 7th century BC to the Ming dynasty "
                 "(1368 to 1644), to protect Chinese states from raids by nomadic peoples from the north. All its "
                 "sections add up to about 21,000 km (13,000 miles), and most of what visitors see today is Ming-era "
                 "brick and stone."]},
    {"id": "school.history.vikings",
     "any": ["viking", "vikings"],
     "not": ["minnesota", "football", "nfl", "game", "tv", "series", "show", "cruise", "river cruise", "stove",
             "range", "oven"],
     "answers": ["The Vikings were seafaring Norse people from Scandinavia, today's Norway, Sweden and Denmark, who "
                 "raided, traded and settled across Europe from about AD 793 to 1066. In fast wooden longships they "
                 "reached as far as North America, about 500 years before Columbus, and settled Iceland and "
                 "Greenland."]},
    {"id": "school.history.stone_age",
     "any": ["stone age", "bronze age", "iron age", "cavemen", "caveman", "cave people", "prehistoric people",
             "early humans", "first humans"],
     "not": ["diet", "paleo", "workout", "movie", "film"],
     "answers": ["The Stone Age is the long prehistoric period, from about 3.3 million years ago to around 3000 BC, "
                 "when people made their tools from stone. They hunted and gathered food, learned to use fire, painted "
                 "caves and, near its end, began farming and building villages; working copper and tin then started "
                 "the Bronze Age, and iron tools the Iron Age."]},

    # ---- early modern and American history ----
    {"id": "school.history.columbus",
     "any": ["columbus", "discovered america", "discover america", "found america", "discovered the americas",
             "discovered north america", "discovered the new world", "first to discover america",
             "first europeans in america", "first european to reach america"],
     "not": ["ohio", "day", "circle", "georgia", "indiana", "blue jackets", "crew", "flight*", "hotel*", "visit*",
             "restaurant*", "zoo", "nebraska", "mississippi"],
     "answers": ["Christopher Columbus first reached the Americas on October 12, 1492, landing in the Bahamas after "
                 "sailing west from Spain with three ships, the Nina, the Pinta and the Santa Maria, though he believed "
                 "he had reached Asia. Vikings led by Leif Erikson had reached North America about 500 years earlier, "
                 "and Indigenous peoples had lived there for thousands of years."]},
    {"id": "school.history.boston_tea_party",
     "any": ["boston tea party"],
     "answers": ["At the Boston Tea Party on December 16, 1773, American colonists protesting a British tax on tea, some "
                 "disguised as Mohawk warriors, boarded three ships in Boston Harbor and dumped 342 chests of tea into "
                 "the water. Their cry was \"no taxation without representation,\" and Britain's harsh punishment "
                 "helped lead to the American Revolution."]},
    {"id": "school.history.declaration",
     "any": ["declaration of independence"],
     "answers": ["The Declaration of Independence was adopted on July 4, 1776, which is why Americans celebrate that "
                 "day, and most delegates signed it on August 2, 1776. Written mainly by Thomas Jefferson, it announced "
                 "that the 13 American colonies were free from British rule and declared that \"all men are created "
                 "equal.\""]},
    {"id": "school.history.american_revolution",
     "any": ["american revolution", "revolutionary war", "war of independence", "american war of independence",
             "revolutionary war's"],
     "answers": ["The American Revolution (1775 to 1783) was the war in which the 13 American colonies won their "
                 "independence from Britain. Colonists angry about taxes passed without their say declared independence "
                 "in 1776, and with help from France, George Washington's Continental Army won, creating the United "
                 "States."]},
    {"id": "school.history.first_president",
     "any": ["first president", "1st president", "first american president", "first us president",
             "first u s president"],
     "not": ["france", "french", "india", "mexico", "russia", "china", "germany", "brazil", "kenya", "nigeria",
             "south africa", "ireland", "israel", "philippines", "indonesia", "korea", "egypt", "turkey", "argentina",
             "college", "university", "club", "company", "black", "woman", "female", "catholic"],
     "answers": ["George Washington was the first president of the United States, serving two terms from 1789 to 1797. "
                 "He had led the Continental Army to victory in the Revolutionary War, and his decision to step down "
                 "after two terms set an example later presidents followed."]},
    {"id": "school.history.civil_war",
     "any": ["civil war", "the union and the confederacy", "confederacy", "confederate states"],
     "not": ["spanish", "english", "syria*", "russian", "marvel", "captain america", "movie", "film", "game",
             "rwanda", "sri lanka", "irish", "greek", "chinese", "roman"],
     "answers": ["The American Civil War (1861 to 1865) was fought between the Northern states, the Union, and 11 "
                 "Southern states that broke away as the Confederacy, mainly over slavery. The Union, led by President "
                 "Abraham Lincoln, won; about 620,000 soldiers died, and the 13th Amendment abolished slavery in "
                 "1865."]},
    {"id": "school.history.slavery_end",
     "any": ["slavery", "slaves", "enslaved"],
     "also": [["abolish*", "end", "ended", "end of", "when", "free", "freed", "emancipation", "outlaw*", "stop",
               "stopped"]],
     "answers": ["In the United States, slavery was abolished by the 13th Amendment in December 1865, after the Civil "
                 "War; President Lincoln's Emancipation Proclamation of 1863 had already declared enslaved people in "
                 "the Confederate states free. Britain abolished slavery across most of its empire in 1833."]},
    {"id": "school.history.civil_rights",
     "any": ["civil rights", "civil rights movement", "segregation", "i have a dream"],
     "not": ["lawyer", "attorney", "violation", "violated", "my civil rights", "file", "sue"],
     "answers": ["The civil rights movement was the struggle, mainly in the 1950s and 1960s, by Black Americans and "
                 "their allies to end racial segregation and discrimination in the United States. Leaders like Martin "
                 "Luther King Jr. and Rosa Parks used peaceful protests, boycotts and marches, winning the Civil Rights "
                 "Act of 1964 and the Voting Rights Act of 1965."]},
    {"id": "school.history.mlk",
     "any": ["martin luther king", "martin luther king jr", "mlk"],
     "not": ["day off", "holiday", "boulevard", "street", "avenue", "mlk day", "martin luther king day", "closed",
             "open on", "protestant", "reformation", "95 theses"],
     "answers": ["Martin Luther King Jr. (1929 to 1968) was a Baptist minister who led the American civil rights "
                 "movement through peaceful protest. He helped lead the Montgomery bus boycott, gave his famous \"I "
                 "Have a Dream\" speech at the 1963 March on Washington, won the Nobel Peace Prize in 1964, and was "
                 "assassinated in 1968."]},
    {"id": "school.history.rosa_parks",
     "any": ["rosa parks"],
     "answers": ["Rosa Parks was a Black civil rights activist who, on December 1, 1955, refused to give up her bus "
                 "seat to a white passenger in Montgomery, Alabama. Her arrest sparked the Montgomery bus boycott, a "
                 "381-day protest that led to the end of segregated buses there, and she became known as the mother "
                 "of the civil rights movement."]},

    # ---- modern events ----
    {"id": "school.history.titanic",
     "any": ["titanic"],
     "not": ["movie", "film", "leonardo", "dicaprio", "kate winslet", "celine", "my heart will go on", "musical",
             "watch", "exhibit*", "museum", "belfast", "replica", "lego", "model", "titanic 2", "titanic ii"],
     "answers": ["The Titanic sank in the early hours of April 15, 1912, after hitting an iceberg on its first voyage, "
                 "from Southampton to New York. The iceberg opened up several of its watertight compartments, more "
                 "than the ship could survive, and with lifeboats for only about half the people aboard, around 1,500 "
                 "of the roughly 2,200 passengers and crew died."]},
    {"id": "school.history.great_depression",
     "any": ["great depression"],
     "answers": ["The Great Depression was the worst economic crisis of modern times, lasting from 1929 to about 1939. "
                 "It began with the Wall Street stock market crash of October 1929; banks failed, factories closed and "
                 "about a quarter of American workers lost their jobs, until President Franklin D. Roosevelt's New "
                 "Deal and then World War II spending helped the economy recover."]},
    {"id": "school.history.berlin_wall",
     "any": ["berlin wall"],
     "not": ["visit*", "trip", "tour*", "see the", "remains", "where is"],
     "answers": ["The Berlin Wall was built in 1961 by communist East Germany to stop its people from escaping to West "
                 "Berlin, and it split the city for 28 years. It fell on November 9, 1989, when the border was suddenly "
                 "opened and crowds began tearing it down, and Germany was reunited in 1990."]},
    {"id": "school.history.french_revolution",
     "any": ["french revolution"],
     "answers": ["The French Revolution (1789 to 1799) overthrew France's king and its old system of nobles and church "
                 "privilege. It began with the storming of the Bastille prison on July 14, 1789, now France's national "
                 "day; King Louis XVI was executed in 1793, and its ideals of liberty, equality and fraternity spread "
                 "across Europe before Napoleon seized power in 1799."]},
    {"id": "school.history.holocaust",
     "any": ["holocaust"],
     "not": ["museum", "visit*", "denial"],
     "answers": ["The Holocaust was the murder of about six million Jewish people, along with millions of others, "
                 "including Roma, disabled people and political prisoners, by Nazi Germany and its collaborators "
                 "between 1941 and 1945. Victims were persecuted, forced into ghettos and killed in mass shootings and "
                 "death camps such as Auschwitz, and it's remembered each year on January 27."]},
]
