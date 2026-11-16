# Travel

## Destinations (modules/travel_destinations.py)

"I'm planning a trip to Japan. What souvenirs are popular?" is answered from a place x aspect
table in `pybot/knowledge/travel/places_*.py` (`PLACES` lists, one file per region, imported in
the module's `TABLES`). To add a place or a cell, edit the table, not the module.

- Place: found anywhere in the message by its `names` (longest match wins, so "south africa"
  is not "africa"). `adj` forms ("japanese") count only with a trip word or before a place
  noun ("Greek island"). `ambiguous` names (Paris, Sydney, Safari, China, India) need a trip
  cue. `not` phrases veto the place ("new york times", "paris hilton").
- Aspect: from the ask clause (`turn.focus`); when the ask is bare ("What are my options?")
  it comes from the rest of the message. The earliest match wins. Aspects: attractions,
  best_time, transport, transit (system facts: name, biggest station), stay, hotels,
  souvenirs, crafts, food, culture, etiquette, money, language, safety, packing, photo,
  islands, beaches, daytrips, duration, budget, car, plus overview for generic asks.
- A missing cell falls back to the parent place (kyoto -> japan) and along `FALLBACK`
  (crafts -> souvenirs, etiquette -> culture, car -> transport, hotels -> stay). With no cell
  the module stays silent: an answer about another aspect loses.
- Skipped on purpose: live and booking asks (flights, tickets, prices, tonight), visas and
  vaccines, comparisons of two places, and the user's home town ("I live in London").

Lessons from the gate:

- A cell must answer the ask it is used for. Opening the NYC getting-around cell with
  subway trivia (station count, biggest hub) helped "what is the subway called" asks but made
  a val reply win only in one judge position, which fails the gate. Fact asks now have their
  own `transit` aspect and no fallback.
- Ties at the same score go to devices (higher priority), which now covers cameras and photo
  tips; the `photo` cells win only for destination-specific asks.

Still open: trip planning, packing, solo travel and vacation types (no place named).
