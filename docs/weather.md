# Weather

Weather is about 4% of the pool (22 to 23 prompts per 599). Its leaves, as dev shows them: appropriate
clothing, climate change, rain, seasons, snow, storms, sunshine, temperature and wind. About a third
of the prompts are live asks ("What's the weather like today?"), which `pybot/live/weather.py`
answers at 0.85.

## Where answers come from

- `pybot/knowledge/weather/` (task #313): answer-first entries by subtopic. `storms.py` (names,
  lightning indoors and out, thunder fear, tornado, blizzard, flood, hurricane season, evacuation,
  categories, hail), `rain.py` (driving, smell, chance of rain, aching joints, farming, rainiest
  place, rain gauges, outdoor plans and event gear in rain), `cold_snow.py` (shoveling, driving on
  snow and ice, winter car kit, frost on plants, snow on roofs, coldest place, why snow is white),
  `heat_sun.py` (heat illness, hottest place, cloudy sunburn, vitamin D, sun and mood, sun and plants,
  solar in dull weather, the sun's energy), `wind_air.py` (humidity, kites, sailing and paddling
  wind, fog driving, windiest place, swimming in strong wind), `forecasts.py`, `seasons.py`
  (winter mood, favorite season), `climate.py` (is it real, effects, what I can do, too late, sea
  level), `temperature.py` (C/F formula, why the US uses Fahrenheit, feels-like, heat-wave safety,
  why cities are hotter), `clothing.py` (wind, humidity, kids in snow, snow walks, cotton in the cold,
  colors in the sun; yes/no asks about one piece are `fashion.weather.should_i_wear`, and sports'
  `hiking.wear` answers hiking outfits).
- `pybot/modules/weather_talk.py`: weather shared without a question ("It snowed last night! I love
  snow.", "What a gloomy day."). Reacts in kind, one tip, one question, at 0.86 so it beats the live
  module's "I can't see live conditions" reply. It stays out of anything that asks, needs, worries,
  or is about a pet, a child, a trip or an event.
- `pybot/modules/temperature.py`: converts a given number between C, F and K (0.92). The units
  module has no temperature.
- Glossary: `pybot/glossary/weather_climate.py` (instruments, winds, storms, ice, sky effects,
  climate words); older weather terms sit in `earth_space.py`.
- School entries (`school.weather.*`, `school.climate.*`, `school.seasons.*`) answer how things form
  and why we have seasons; the fallback rows `weather.*` in `pybot/topics/leisure.py` catch the rest.

## Gotchas

- `understanding/senses.py` blanks "season" in "hurricane season" and "heat" in "turn on the heat"
  for every `weather.*` id. Key such entries on other words (hurricane season keys on "hurricane"
  plus timing words) or give them another prefix (`home.climate.heating_on`).
- Entries that answer an ask in a context-first prompt must not exclude the context's words: a
  `not` of "trip" dropped "I'm planning a trip... Does rain affect agriculture?".
- "Factors that affect the climate" are causes, not effects: `weather.climate.effects` excludes
  cause words.

## What the evals showed

- Batch 1 (48 entries): dev +0.61, val 0.00 with no val reply changed. Val's weather prompts are
  other leaves; the entries are general but nobody in val asked those.
- Batch 2 (statements, conversion, climate, glossary terms): dev +0.10, val +0.09 (2 better,
  1 worse of 3 changed).
- Batch 3 (clothing.py): dev 0.00, val +0.13 (1 better). Off-facet replies to what-to-wear asks
  (wind science for "cold and windy", shoveling tips for kids in the snow) were a val gap.

## Known misses (other modules)

- Sports `swimming.safety` (0.80) answers "strong winds at the beach, is it safe to swim?", and
  `generic.spectator` (0.76) answers "what should I wear for a hike in the snow?".
- `fashion.occasion.concert` (+0.2 weight) answers rain-at-the-concert asks with a dry-weather
  outfit.

## Dressing for the weather (`pybot/modules/weather_wear.py`, task #368)

- What-to-wear asks that name the weather ("It's going to snow, what should I wear?", "50 degrees,
  do I need a jacket?") get an outfit for the condition at 0.76, and a yes/no ask about one piece
  (jacket, shorts, boots, umbrella, gloves, hat, jeans, layers) gets its verdict first at 0.80. The
  temperature comes from the raw message (minus signs survive there); a bare number is Fahrenheit
  unless it is 45 or under with hot or warm words. Bands: hot 85+, warm 75, mild 65, cool 55,
  chilly 45, cold 33, freezing 10, bitter below.
- It stays silent with no condition (the live reply and `fashion.weather.should_i_wear` answer
  those), for wind or humidity alone (`weather.wear.wind`, `weather.wear.humid`), and for sports,
  occasions, babies, pets, sleep and packing, which have their own entries.
- Plain hot and cold asks used to get the fallback's weather rows, whose second sentence leaves
  clothes (curtains, an ice scraper in the car): dev 0.78 -> 0.85 on both with clothes only.
- Still wrong on main: "Storms forecast. Should I take an umbrella?" gets the live can't-see-the-
  forecast reply, since the live rain ask reads "forecast" plus "umbrella" as "will it rain?".

## Forecasts, alerts and readings (task #198)

- `understanding/live.py` `_WX_CONCEPT` keeps how/why/what-does-it-mean asks about forecasts,
  alerts and readings off the live pointer: "How accurate are forecasts?", "What's the difference
  between a watch and a warning?", "What is a winter storm watch?", "Is a UV index of 8 bad?",
  "What AQI is unhealthy?". A reading the user gives ("the AQI is 160") is not live either.
  `_BARE_WX_PART` makes "What is the wind/rain/snow like today?" live (explain asks never were).
- `knowledge/weather/alerts.py`: one entry with a function answer that names the hazard and the
  level asked (tornado, thunderstorm, flood, hurricane, winter storm, heat, red flag, wind, cold,
  freeze, fog, small craft, tsunami, air quality; UK colors). Action asks ("what should I do in a
  tornado warning") stay with `weather.storms.*`.
- `knowledge/weather/indices.py`: UV and AQI grade the number given (yes/no lead for "is 8
  bad?"), and every reading entry answers a now-cue ("the heat index today") with "I can't see
  today's reading" plus how to read it. The glossary skips "the UV index" on purpose (`_LIVE`).
- Dev and val held almost no such asks: the merge moved dev +0.075, val +0.111 only with the
  dev-gap fixes bundled in. Expect forecast/alert work to pay off on gold, not on the gate.

## Twins (task #573)

- Weather twins ask a second aspect of each dev topic (sea breezes, thunder too close, driving
  in a downpour, no-AC nights, wind-blocking fabrics). Entries in `whys.py`, `situations.py`,
  `seasonal_prep.py` and `outdoor_gear.py` answer them; most need two `also` groups (topic word
  and ask kind) to outrank sports cells at 0.80 and the home_projects budget aspect at 0.74.
- Phrase-only triggers ("rainy days make me sleepy") missed the twins' own wording; word triggers
  with a topic group and an ask group ("tired" + rain words + why words) generalized.
- Two val replies got worse from broad groups (plants + "shade", windproof + brand asks) until
  `not` lists kept them out: run near misses for every broad `also` word.


## Second aspects (task #700)

- `knowledge/weather/aspects.py` and `aspects_more.py` answer other angles of the 34 dev Weather
  topics, found by probing invented asks (drizzle, afternoon storms, sunniest place by region,
  wind limits for bikes, flights and driving, pollen and weather, gales and wind records, lake-effect
  snow, heat-wave thresholds, cities and sea level, rip currents, ice dams). Function answers pick
  the region, city or weather named (`_sunniest`, `_ski_snow`, `_pollen_weather`, `_city_underwater`).
- `modules/temperature.py` swaps the formula for the feel and what to wear when the message names a
  forecast or a trip, opens with "Yes, that's Celsius" when asked, and gives the dial setting for oven asks.
- First merge (3754d5c3): dev +0.084 (4 better), val +0.227 (7 better, 0 worse). Val moved three
  times as much as dev: the hidden twins ask exactly these second aspects.
- Bare trigger words misfired in probes: "rip" (RIP my phone), "wind" (wind chime on a flight),
  beach or boat plus "storm" (a beach-day plan got the swim-in-thunder answer). Keep thunder words
  for lightning advice and test a near miss for every one-word trigger.
