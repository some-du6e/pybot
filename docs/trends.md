# Trends

`pybot/modules/trends.py` answers "what's popular / in style / trending lately" asks from the
tables in `pybot/trends/` (`TRENDS = [...]`, one file per area).

- Three kinds of ask, read from the ask clause: a list ("which sneakers are in right now?"), a
  still-in verdict ("are skinny jeans still in?", uses the row's `still` items) and how to keep up
  ("how do I keep up with fashion trends?", uses the row's `howto`).
- Popularity words need a time cue ("popular right now"); trend words ("trending", "in style",
  "craze") do not. "hot", "cool" and "big" count only in trend structures ("what's hot", "colors
  are big"), never "it's so hot right now".
- Live and local asks stay silent: weather, traffic, showtimes, stocks, near me and "in my city"
  anywhere in the message; this weekend, tonight, sales, prices, news, charts and releases in the
  ask clause. On dev the honest fallback beat a made-up local answer ("musicals in my city").
- "What's in theaters?" is answered (recent hits plus where this week's lineup is listed): the
  reference names a few films, and the fallback lost to it.
- Rows marked `timely` (festivals, space news, TV, films, music, books, games, podcasts) answer a
  bare time cue in the ask ("anything good on TV these days?"), unless it asks what to bring,
  wear or how to do something.
- Rank decides between areas named in the ask: 2 items (jeans, nails, kitchens), 1 palettes and
  broad areas (music, food, decor), 0 fashion overall and per season. A rank-0 row only answers
  when the ask uses nothing but generic or fashion words, so "what's in style in teaching?" gets
  nothing. Rows matched only on "trends"/"style"/"looks" never fire.
- Answers name picks that have stayed big for a few years, worded "lately", no year (a test
  enforces this), 250 to 400 characters.
- What won on dev: naming current picks beat timeless lists (jeans: generic list of cuts 0.75,
  "straight and wide-leg have taken over from skinny" 0.92; "a popular show right now": classics
  0.65, recent hits 0.85). Item rows that lead with what the ask names (scarf colors) do best.
- Color asks ("what colors are popular?") answer from the item row's `colors` (fashion items, the
  suits and ties rows, makeup and nails), even when only the context names the item: "I'm looking
  for a new watch. What colors are in?" used to get the clothing palette. An item the ask names
  beats one from the context, then the first item mentioned. Rows without `colors` keep the old
  behavior, so the palettes still answer seasons and wardrobes.
- "watch" alone is TV (media.tv); "a new watch", "luxury watch", "men's watch" are wristwatches
  (fashion.watches). The suits row keeps out "suit" as a verb ("suits me") and the TV show.
