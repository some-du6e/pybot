# Transportation

Where transport answers come from, most specific first:

| ask | module | data |
|-----|--------|------|
| two named cities: highways, drive time, flight time ("Chicago to Denver?") | `routes` (0.82-0.86) | `knowledge/transport/routes.py` |
| two named cities by train or bus ("How long is the train from Rome to Florence?") | `routes` (0.84) | `knowledge/transport/rail_times.py` |
| place + getting around ("metro in Paris"), what its transit system is called ("main train system in Chicago?") | `travel_destinations` (0.8) | `transport` and `transit` cells in `knowledge/travel/places_*.py` |
| X vs Y ("Uber or taxi?") | `compare` | `compare/travel_transport.py` |
| kinds and lists ("types of bikes", "benefits of EVs") | `examples` | `knowledge/lists/travel_transport.py` |
| kinds the lists above lack (EVs, engines, transmissions, ships, buses, roads, fuel grades, tires, scooters, taxi services, bike lanes), famous trains, biggest airlines, motorcycle brands, family SUVs | `examples` | `knowledge/lists/transport_kinds.py` |
| mode x aspect ("Is an e-scooter safe?", "tip my Uber driver?") | `transport_modes` (0.65-0.76) | `knowledge/transport/modes_*.py` |
| bike upkeep, sizing, which bike or e-scooter ("fix a flat", "what size bike for my son?") | `knowledge` | `knowledge/vehicles/bikes.py` |
| car insurance: what each cover pays, new drivers, old cars, rates after a crash ("Do I need full coverage?") | `knowledge` | `knowledge/vehicles/insurance.py` |
| kinds of vehicle and their trade-offs (pickups, minivans, sports cars, safest cars, used EVs, train types) | `knowledge` | `knowledge/vehicles/cars.py` |
| aircraft facts (helicopters, 737/747, Boeing vs Airbus, cruising height, contrails, busiest airport) | `knowledge` | `knowledge/vehicles/aircraft.py` |
| rides for older or disabled people, Nordic walking gear and benefits | `knowledge` | `knowledge/vehicles/getting_around.py` |
| "What is X?" for vehicle types, parts and insurance cover ("gravel bike", "gap insurance") | `glossary` | `glossary/vehicles.py` |
| car upkeep intervals and parts ("How often should I rotate my tires?") | `knowledge` | `knowledge/transport/car_care.py` |
| car symptoms and what to do (battery keeps dying, check-engine light, overheating, leaks, shaking, won't start) | `knowledge` | `knowledge/transport/car_trouble.py` |
| driving skills and rules, parking, tolls, car seats, traffic, road-trip packing and breaks, scenic drives | `knowledge` | `knowledge/transport/driving.py` |
| buying, financing and selling a car, warranties, renting under 25, reliable brands, SUVs, family cars | `knowledge` | `knowledge/transport/car_buying.py` |
| saving gas, premium or regular, AC or windows, efficient speed, finding EV chargers | `knowledge` | `knowledge/transport/fuel.py` |
| flight day: cancellations, missed connections, layovers, PreCheck, seats, bag fees, liquids, biggest US airports | `knowledge` | `knowledge/transport/flight_day.py` |
| airport transfers, park and ride, light rail, electric buses, vanpools, walking pace, kids walking to school, bike commuting, US high-speed rail, travel footprint | `knowledge` | `knowledge/transport/getting_around.py` |
| why motion sickness happens, ginger, escalators, cars on ferries, cruise destinations, sailing upwind | `knowledge` | `knowledge/transport/riding.py` |
| the Model T, the first traffic light | `knowledge` | `knowledge/transport/history.py` |
| carpool lanes (who counts, solo, EVs and motorcycles, fines), school-bus stops, back-seat belts, a new state's license, why some countries drive on the left, phones at the wheel, a teen's first solo drives | `knowledge` | `knowledge/transport/road_rules.py` |
| cross-country routes and time, West and East Coast, Route 66, staying awake at the wheel | `knowledge` | `knowledge/transport/road_trips.py` |
| average commute, carpool-matching apps | `knowledge` | `knowledge/transport/commuting.py` |
| airline tickets: a bare "information about airline tickets.", cheapest day, when to book, cabin classes, upgrades, basic economy, refunds and changes, budget airlines, boarding passes, miles | `knowledge` | `knowledge/transport/air_tickets.py` |
| flight time with a country at either end ("Australia from the UK") | `routes` (0.82) | `FLIGHT_ALIASES` in `knowledge/transport/route_countries.py` |
| local asks with no other need: which bus or train, nearest stop, departure time, weekend service, trip time from here, bike rental, driving school | `live` (0.78-0.85) | `live/transit_local.py` |
| anything else with a transport word | `fallback` topic (0.03-0.05) | `topics/leisure.py` |

## transport_modes

`pybot/modules/transport_modes.py` finds a travel mode (regex `names` in each MODES row) and an
aspect (ASPECTS in the module, priority order), then answers from the row's cell. Rows by group:
`modes_city.py` (transit, bus, school bus, subway, tram), `modes_rail.py` (train, high-speed,
sleeper, coach), `modes_road.py` (car, EV, hybrid, motorcycle, moped, RV), `modes_micro.py`
(bicycle, e-bike, e-scooter, walking), `modes_hired.py` (taxi, rideshare, carpool, rental car, car
sharing), `modes_air_water.py` (plane, ferry, cruise). Format in `knowledge/transport/__init__.py`.

- No cell, no answer. A specific ask without a cell ("carpool safety") stays silent instead of
  falling back to generic tips, so the tuned topic fallback answers it.
- Generic asks ("any tips?") take a situational aspect from the context: "Flying with my dog,
  any advice?" is plane x pets. A generic ask with a destination ("flying to Rome, any tips?",
  a known place or "to <somewhere>" that is not a commute) is a trip ask and is left alone.
- Verdict asks ("Should I get an e-bike?", "Would you recommend car sharing?") read worth, then
  pros and cons, then benefits; opinion asks ("What do you think of e-scooters?") read worth or
  benefits. Measured on val: a "Pros: ... Cons: ..." reply to an opinion ask lost 3 of 4. Both
  are taken from the ask clause only ("which kind should I get?" is a list ask).
- Records ("fastest train") answer only world-level or unscoped asks: "the oldest subway in the
  US" is not the world's oldest.
- When the best-ranked mode has no cell, the next mode named in the message may answer ("the ferry
  terminal with my car" asks about the ferry), but never a mode being dropped ("than driving").
- The mode after "instead of", "rather than" or "than" is not the one asked about; a bike or
  scooter after "take my" is luggage on the other mode ("bike on the train").
- Cells may open with "Yes, ": it is dropped for asks that are not yes/no questions.
- NO_FALLTHROUGH aspects (bike `size` and `choose`, `insurance`) end the search when the ask names them and
  no mode has a cell: "best bike for a beginner" got the first-ride cell, "what size should he get?" the
  kids cell and "worth keeping full coverage on my car?" the car's worth cell. `knowledge/vehicles/` answers. `storage` comes before `weather`, so "store my bike for
  the winter" reads the storage cell, not riding in the rain.
- Skips live asks (fares, timetables, next bus, delays, "which bus should I take") but not place
  words alone ("in my city"), since the replies are general advice.
- The car row skips kinds of car ("sports car", "classic car", "self-driving car"): its worth, benefits and cost
  cells are about owning any car. Taxi and rideshare rows skip robotaxis.
- Left out on purpose because other rows answer them well: carpool benefits and safety, EV and
  hybrid benefits, cycling and walking benefits, taxi booking and alternatives, bike upkeep,
  pedestrian safety. Driving skills and car upkeep belong to the driving task, airport logistics
  and fear of flying to the airports task.

## routes

`pybot/modules/routes.py` needs both ends ("from A to B", "between A and B", "to B from A", "how far
is A from B", "I live in A ... to B") and a route, time or distance ask (or a bare "planning a road trip
from A to B."). Drives are the shortest path over CORRIDORS (ordered waypoints per interstate, a 120 km
penalty per change of road, US highways weighted 1.2x), told as legs with the signed direction (odd
numbers north-south) and the states crossed (3 to 8) or the big cities passed. It stays quiet when the
path is over 1.45x the straight line: add the missing road rather than raising that. Flights anywhere in
CITIES use great-circle distance at airliner speeds. City keys that are also words or other places
(mobile, gary, naples, florence) carry a state suffix so only "naples florida" matches.

## Sweep #147: what the evals showed

`tests/probes_transport.py` holds 301 invented probes (car care, symptoms, buying, driving, fuel,
parking, transit, bikes, motorcycles, ferries, flight days, history, the sets' own shapes with other
facets, cities, rail and kinds); `tests/test_transport_sweep.py` pins where they land.

- 104 entries for car upkeep, car trouble, driving, buying, fuel and flight days changed no dev
  or val reply: neither set asks about them. They are breadth for unseen prompts, nothing more.
- The only reply in either set that the car, flight and city work touched was a val prompt where
  "get around" was an idiom; `transport.around.new_city` lost it (-0.083) and was removed.
- Kinds and types lists (`lists/transport_kinds.py`) were the first change to move val (+1 better).
  That matches #107's note that the remaining Transportation val misses are kinds, routes and live asks.
- A knowledge entry that matches two phrases and two `also` groups reaches 0.81 and beats a place
  answer (0.80): "a trip to Paris, how do I get around the city?" went 0.92 -> 0.15 on dev. Give
  generic entries a negative weight, and check that place + topic asks still reach `travel_destinations`.
- A second round of 20 kinds rows (travel classes, flight, ticket and license types, traffic signs, e-bike
  classes, car seat and RV types, famous bridges and roads, parts of a car, bike and plane, hybrid types,
  best-selling, iconic and luxury cars, sailboats, truck classes) changed no dev or val reply and was not
  merged: the sets' kinds asks are the ones round one covers.
- Leading transit cells with the clause the ask names (`compose/answer.py` answer_first) lost on dev:
  "the biggest subway station in NYC?" went 0.75 -> 0.60 when the answer dropped the payment tips, so
  keep the whole cell and put the fact in it instead.
- Senses: "a road trip and ..." no longer reads as tripping and falling (`understanding/senses.py`).
- transport_modes: `fees` (bag fees) is NO_FALLTHROUGH; record cells skip brands, makers and airlines;
  "over a regular car" drops the car like "than"; parking or speeding tickets are not fares.

## Task #57: what the evals showed

`tests/test_transport_rules.py`, `test_air_tickets.py`, `test_route_countries.py` and `test_transit_live.py`
pin about 100 invented phrasings and near misses.

- About 70 entries, cells and live needs for asks the probes got wrong (carpool lane rules, road rules,
  road trips, commute facts, airline-ticket facets, country flight ends, local transit) changed no dev
  reply and at most one val reply each round: the sets don't ask them. Breadth for unseen prompts only.
- A transit `benefits` cell replaced the examples list `transport.public_transit_benefits` and lost a
  val reply with nearly the same content, so transit has `worth` and `downsides` cells but no `benefits`
  (and so no composed Pros/Cons).
- The carpool row has `cost` (savings and the split), `downsides`, `pros_cons`, `worth` (also the borrowed
  verdict for "Is it a good idea?") and `rules` (no license needed; lane minimums). Still no `benefits` or
  `safety` cell: the examples list and the topic fallback answer the dev asks well.
- The one dev gain: "I'm looking for information about airline tickets." 0.60 -> 0.85 with the
  essentials plus "What would you like to know: prices, baggage or changing a ticket?". The overview entry
  carries `not: ["?"]`, so only bare statements reach it ("?" stays a token in Turn.text).
- `live/transit_local.py` needs live detection first: "Is there traffic on the highway?", "Will there be
  a lot of traffic?", "Is there a bus that goes there?", "Is it still running?" and highway construction
  are cues in `understanding/live.py`. `transit.which_line` scores 0.78 so a place's own transport cell
  (0.80) answers "I'm in Rome. Is there a bus that goes to the Vatican?".

## Twins (task #564)

- Dev twins asked one aspect each of the 45 real topics; the hidden val twins ask another. Aspect files:
  `commute_aspects.py`, `transit_aspects.py` (rescued from parked/L5x-w8), `rail_scenic.py` (region and
  named-route cells), `metro_world.py` (art, deepest and busiest stations), `air_ops.py` (ATC delays,
  holding, radio, controller pay), `ride_aspects.py`, `bike_walk_aspects.py`, `transit_more.py`,
  `commute_more.py`, `walk_ride_more.py`, `trip_more.py`.
- Twins open with a context sentence ("My parents...", "I just started a new job...", "My kids...") whose
  words fire Family, Work or Travel entries; most 0.01 scores were that, not a weak transport answer. A
  transport entry wins only when it outscores them, so put the aspect words and the mode words in `any`
  as well as in `also` groups: each extra hit adds 0.1 (see the scoring line in modules/knowledge.py).
- transport_modes scores 0.76 and travel_destinations 0.80; a one-hit entry with two groups is 0.69, so
  aspect entries carry weight 0.1 or the extra hits above.

## Rider gaps (task #643)

- `knowledge/transport/rider_gaps.py`: asks that landed in another area or on a near transport cell. Other
  areas' rows grabbed them through loose words: concert tickets ("tickets cost" with one-way/round trip),
  how a bike works ("bike ... how ... go" on a flat-tire ask), airline booking ("book in advance" with a taxi),
  password changes ("how often do I need to change" the oil). Their `not` lists now carry the transport words.
- When the ask has a twist the mode grid lacks (leasing, a roomette with kids, an overbooked flight, a car for
  a teen, bike share, a 9-year-old biking alone), `transport_modes` answers the nearest cell (car pros/cons,
  train pros/cons, plane etiquette) at 0.69-0.76. Those entries carry two groups plus weight 0.1-0.2 to win.
- Measured: the first round (one-way fares, tire air loss, winter storage, walking-group pace, Grand Central,
  late-night arrivals, carpool crash cover, taxi or airport parking) changed no val reply; the twist round
  moved one val reply (+0.066). Real-style asks ("I'm thinking of leasing...") are where these pay.
