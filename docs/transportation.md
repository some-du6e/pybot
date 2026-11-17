# Transportation

Where transport answers come from, most specific first:

| ask | module | data |
|-----|--------|------|
| place + getting around ("metro in Paris") | `travel_destinations` (0.8) | `knowledge/travel/places_*.py` |
| X vs Y ("Uber or taxi?") | `compare` | `compare/travel_transport.py` |
| kinds and lists ("types of bikes", "benefits of EVs") | `examples` | `knowledge/lists/travel_transport.py` |
| mode x aspect ("Is an e-scooter safe?", "tip my Uber driver?") | `transport_modes` (0.65-0.76) | `knowledge/transport/modes_*.py` |
| anything else with a transport word | `fallback` topic (0.03-0.05) | `topics/leisure.py` |

## transport_modes

`pybot/modules/transport_modes.py` finds a travel mode (regex `names` in each MODES row) and an
aspect (ASPECTS in the module, priority order), then answers from the row's cell. Rows by group:
`modes_city.py` (transit, bus, school bus, subway, tram), `modes_rail.py` (train, high-speed,
sleeper, coach), `modes_road.py` (car, EV, hybrid, motorcycle, moped), `modes_micro.py` (bicycle,
e-bike, e-scooter, walking), `modes_hired.py` (taxi, rideshare, carpool, rental car, car sharing),
`modes_air_water.py` (plane, ferry). Format in `knowledge/transport/__init__.py`.

- No cell, no answer. A specific ask without a cell ("carpool safety") stays silent instead of
  falling back to generic tips, so the tuned topic fallback answers it.
- Generic asks ("any tips?") take a situational aspect from the context: "Flying with my dog,
  any advice?" is plane x pets.
- The mode after "instead of", "rather than" or "than" is not the one asked about; a bike or
  scooter after "take my" is luggage on the other mode ("bike on the train").
- Cells may open with "Yes, ": it is dropped for asks that are not yes/no questions.
- Skips live asks (fares, timetables, next bus, delays, "which bus should I take") but not place
  words alone ("in my city"), since the replies are general advice.
- Left out on purpose because other rows answer them well: carpool benefits and safety, EV and
  hybrid benefits, cycling and walking benefits, taxi booking and alternatives, bike upkeep,
  pedestrian safety. Driving skills and car upkeep belong to the driving task, airport logistics
  and fear of flying to the airports task.
