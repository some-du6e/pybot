"""City-break cells: {place id: {"city_break": text}}, merged into the places tables by
modules/travel_destinations.py. They answer "I'm looking for a city break in Europe, any popular
destinations?" or "Which cities in Spain are good for a city break?" with the region's best cities
for a few days and why. A city itself ("a city break in Rome") has no cell and gets its attractions."""

CELLS = {
    "europe": {
        "city_break": "Europe's favorite city breaks are Paris, Rome, Barcelona, Amsterdam, Prague and Lisbon, "
                      "with Vienna, Budapest and Copenhagen close behind. Each is compact and walkable, so three or "
                      "four days covers the big sights, the food and the nightlife, and short flights or trains link "
                      "them.",
    },
    "uk": {
        "city_break": "The UK's best city breaks are London for its museums and West End shows, Edinburgh for the "
                      "castle and old town, York for medieval walls and the Minster, Bath for Roman baths and "
                      "Georgian streets, and Liverpool or Manchester for music and football. Trains link them in "
                      "two to four hours.",
    },
    "scotland": {
        "city_break": "Edinburgh is Scotland's classic city break, with the castle, the Royal Mile and the climb up "
                      "Arthur's Seat, while Glasgow has the liveliest food and music scene and free museums like "
                      "Kelvingrove. They're under an hour apart by train, so a long weekend fits both.",
    },
    "ireland": {
        "city_break": "Dublin is Ireland's big city break, with Trinity College, the Guinness Storehouse and the "
                      "pubs of Temple Bar, while Galway brings live trad music and Cork its English Market. Dublin "
                      "to Galway is about two and a half hours by train or bus.",
    },
    "france": {
        "city_break": "France's best city breaks are Paris, of course, plus Lyon for the food, Bordeaux for wine "
                      "and riverside walks, Nice for the Riviera and Marseille for the old port and seafood. "
                      "High-speed TGV trains link Paris to all of them in two to six hours.",
    },
    "italy": {
        "city_break": "Italy's top city breaks are Rome for ancient sites and the Vatican, Florence for Renaissance "
                      "art, Venice for its canals, Milan for fashion and the Last Supper, and Bologna or Naples for "
                      "the food. Fast trains link them, so Rome and Florence fit in one long weekend.",
    },
    "spain": {
        "city_break": "Spain's best city breaks are Barcelona for Gaudí and the beach, Madrid for the Prado and "
                      "late nights, Seville for flamenco and the Alcázar, Valencia for paella and the City of Arts "
                      "and Sciences, and Bilbao for the Guggenheim and pintxos. Fast AVE trains link most of them.",
    },
    "portugal": {
        "city_break": "Lisbon and Porto are Portugal's two great city breaks: Lisbon for its hills, trams, Belém "
                      "and a day trip to Sintra, and Porto for port wine cellars, the Ribeira riverfront and "
                      "tiled churches. They're about three hours apart by train.",
    },
    "germany": {
        "city_break": "Germany's best city breaks are Berlin for history, museums and nightlife, Munich for beer "
                      "halls and day trips to the Alps, Hamburg for its harbour and the Elbphilharmonie, and "
                      "Cologne for its cathedral and Christmas markets. ICE trains link them in two to five hours.",
    },
    "amsterdam": {
        "city_break": "Amsterdam is the classic Dutch city break for its canals, the Rijksmuseum and the Anne Frank "
                      "House, but Utrecht, Rotterdam with its modern architecture, and Delft or Haarlem are all "
                      "under an hour away by train and calmer.",
    },
}
