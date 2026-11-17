"""Usual meal times by country, for modules/meal_times.py. A country with a "meals" cell in the
travel tables (pybot/knowledge/travel/practical_*.py) answers from that cell, so its row here
only lists the names; the rest carry their own text."""

COUNTRIES = [
    {"id": "france", "cell": "france",
     "names": [r"france", r"(?:the )?french(?: people)?", r"paris", r"parisians"]},
    {"id": "italy", "cell": "italy",
     "names": [r"italy", r"italians", r"italian people", r"(?:the )?italians", r"rome", r"florence", r"milan",
               r"venice", r"naples"]},
    {"id": "spain", "cell": "spain",
     "names": [r"spain", r"spaniards", r"spanish people", r"the spanish", r"madrid", r"barcelona", r"seville"]},
    {"id": "portugal", "cell": "portugal",
     "names": [r"portugal", r"(?:the )?portuguese(?: people)?", r"lisbon", r"porto"]},
    {"id": "greece", "cell": "greece",
     "names": [r"greece", r"greeks", r"greek people", r"athens"]},
    {"id": "japan", "cell": "japan",
     "names": [r"japan", r"(?:the )?japanese(?: people)?", r"tokyo", r"kyoto", r"osaka"]},
    {"id": "mexico", "cell": "mexico",
     "names": [r"mexico", r"mexicans", r"mexican people", r"mexico city", r"cancun"]},
    {"id": "germany",
     "names": [r"germany", r"germans", r"german people", r"berlin", r"munich", r"hamburg"],
     "text": "Germans traditionally eat their main hot meal at lunch, from about noon to 1:30 pm, and a lighter "
             "dinner of bread, cheese and cold cuts, called Abendbrot, around 6 to 7 pm; restaurants serve "
             "dinner from about 6 pm."},
    {"id": "uk",
     "names": [r"(?:the )?uk", r"britain", r"great britain", r"(?:the )?british(?: people)?", r"brits", r"england",
               r"english people", r"london", r"scotland", r"wales"],
     "text": "In the UK, lunch is usually a light meal around noon to 2 pm and dinner, which many people call "
             "tea, is around 6 to 8 pm, while the traditional Sunday roast is served around 1 to 3 pm."},
    {"id": "us",
     "names": [r"the us", r"the u s", r"the you s", r"(?:the )?usa", r"(?:the )?united states", r"america",
               r"americans", r"american people"],
     "text": "Americans usually eat lunch around noon to 1 pm and dinner around 6 to 7 pm, earlier than much of "
             "Europe, and restaurants are busiest from about 6 to 8 pm."},
    {"id": "argentina",
     "names": [r"argentina", r"argentines", r"argentinians", r"argentinean people", r"buenos aires"],
     "text": "Argentines eat very late: lunch around 1 to 3 pm and dinner from about 9 pm to midnight, with an "
             "afternoon merienda of coffee and pastries around 5 pm to bridge the gap."},
    {"id": "netherlands",
     "names": [r"(?:the )?netherlands", r"(?:the )?dutch(?: people)?", r"holland", r"amsterdam"],
     "text": "The Dutch eat early: a light lunch, often sandwiches, around noon to 1 pm, and a hot dinner around "
             "6 pm, so many restaurant kitchens close by about 10 pm."},
    {"id": "scandinavia",
     "names": [r"scandinavia", r"scandinavians", r"sweden", r"swedes", r"swedish people", r"norway",
               r"norwegians", r"denmark", r"danes", r"finland", r"finns", r"stockholm", r"oslo", r"copenhagen"],
     "text": "In Scandinavia people eat early: lunch around 11:30 am to 1 pm and dinner around 5:30 to 7 pm, with "
             "an afternoon coffee-and-pastry break, which Swedes call fika."},
    {"id": "china",
     "names": [r"china", r"(?:the )?chinese people", r"beijing", r"shanghai"],
     "text": "In China, meals are early and regular: breakfast around 7 am, lunch from about 11:30 am to 1 pm, "
             "often followed by a short rest, and dinner around 6 to 7 pm."},
    {"id": "india",
     "names": [r"india", r"indians", r"indian people", r"delhi", r"mumbai"],
     "text": "In India, lunch is usually around 1 to 2 pm and dinner is late, around 8 to 10 pm, with evening "
             "tea and snacks around 5 pm in between."},
    {"id": "brazil",
     "names": [r"brazil", r"brazilians", r"brazilian people", r"rio", r"sao paulo"],
     "text": "Brazilians eat their big meal at lunch, from about noon to 2 pm, and a lighter dinner around 8 to "
             "10 pm, later in big cities and on weekends."},
]
