# School

About a fifth of every set is grade-school questions, filed under ~45 small categories (3 per set
each), so val per category is noise; read it as a check, never a target.

## Where answers come from

- `pybot/glossary/` answers "what is X", "what is X used for" (`use` text) and "what does X do"
  (the `use` text again). `everyday_objects.py` and `everyday_objects_more.py` hold ~200
  household, kitchen, school, clothing and outdoor objects;
  `community_helpers.py` holds jobs; `school_extra.py` holds UV and infrared light, meteor
  showers, kinds of community, city council and a plain `mineral`.
- `pybot/knowledge/school/*_basics.py` answer the why, how, when, which and how-many asks a
  definition can't: sound and light, heat, electricity and magnets, forces, planets, the Moon,
  the Sun and stars, earth and weather, history events, civics, health and hygiene, how things
  work, time and measurement, body language.
- `pybot/modules/units.py` computes "how many X in a Y" for time, length, mass and volume, with
  special wording for months, leap years and days in a named month.
- `pybot/topics/school.py` primers are the fallback: right topic, but often not the fact asked.

## What the evals showed (task #140)

- Dev school rows are saturated; the sets' school asks are mostly definitions after a context
  sentence ("I'm learning about X in school. What is Y?"), types, differences, functions and
  practical asks filed under school names ("health and hygiene" holds "ways to relax").
- An entry that leads with the fact beats a primer that holds it later: "why do we have
  seasons" went from 0.23 to 0.96 and "what do crossed arms mean" from 0.20 to 0.92.
  "I'm interested in astronauts. What do they do?" reached 0.90 once the glossary answered
  "<context>. What do they do?" with the use text; that change waits on task #174.
- Dense trivia can lose to a plain reference: a number-heavy Jupiter reply scored 0.11 on one
  biggest-planet ask and 0.90 on another; the plainer rewrite won both.
- Invented probes (`tests/probes_school.py`, 276 messages): the first 159 went from 50 generic
  replies to 0 and the next 117 from 32 to 2, but batches 2 and 3 moved only one val reply.
  Most val misses are answered-but-off-facet replies, not generic ones (task #176).

## Near misses worth keeping in tests

Live weather ("windy tomorrow", "high tide today"), kitchen sinks for floating, cloud storage
for clouds, party balloons for static, thunder-scared pets, tax filing for why-taxes, Titanic
the movie, "how many hours a week should I study" for the units module, "what is a match in
tennis" and "the key to happiness" for object terms.
