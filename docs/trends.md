# Trends

`pybot/modules/trends.py` answers "what's popular / in style / trending lately" asks from the
tables in `pybot/trends/` (`TRENDS = [...]`, one file per area).

- Three kinds of ask, read from the ask clause: a list ("which sneakers are in right now?"), a
  still-in verdict ("are skinny jeans still in?", uses the row's `still` items) and how to keep up
  ("how do I keep up with fashion trends?", uses the row's `howto`).
- Popularity words need a time cue ("popular right now"); trend words ("trending", "in style",
  "craze") do not. "hot", "cool" and "big" count only in trend structures ("what's hot", "colors
  are big"), never "it's so hot right now".
- Live asks stay silent: weather, traffic, showtimes, stocks anywhere in the message; near me,
  this weekend, sales, prices, news, charts and releases in the ask clause.
- Rank decides between areas named in the ask: 2 items (jeans, nails, kitchens), 1 palettes and
  broad areas (music, food, decor), 0 fashion overall and per season. A rank-0 row only answers
  when the ask uses nothing but generic or fashion words, so "what's in style in teaching?" gets
  nothing. Rows matched only on "trends"/"style"/"looks" never fire.
- Answers name picks that have stayed big for a few years, worded "lately", no year (a test
  enforces this), 250 to 400 characters.
