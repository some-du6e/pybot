# Glossary: "what is X?" definitions

`pybot/modules/glossary.py` answers definition asks from the tables in `pybot/glossary/`
(one file per subject: physical_science, earth_space, life_science, maths, language,
society_arts, body_health, technology, fitness_sports, music_arts, study_work, home_life,
food_cooking, travel_transport, environment, pets, weather_climate and more). It scores 0.78 on an exact name, 0.74 when
a qualifier or a generic last word was dropped, 0.72 when "it" pointed back to a name and 0.70
for "tell me about / how does X work". On a miss it returns nothing.

## Shapes it understands

- `what is/are/was/were (a|an|the) X`, `what exactly is X`, `define X`, `meaning of X`,
  `what is meant by X`, `what does X mean / stand for`
- `can you tell me / do you know / I was wondering / my kid asked me what X is`
- `have you (ever) heard of X` (reply starts "Yes!"), `are you familiar with X`
- `I heard about X but I'm not sure what it is / how it works`
- `<sentence ending in X>. What is it / what was that / what does it stand for?` The name
  must end the earlier sentence after an intro word (about, in, of, called, tried, ...).
- `what is X used for`, `what do you use X for`, `what is the purpose of X` use the entry's
  `use` text, or the definition when it already says what the thing does.
- Trailing qualifiers are dropped: "in simple terms", "in school", "in a food chain",
  "and how does it work". So are generic last words: "HIIT workouts", "park and ride options".

- `what does X do`, `the function/role/purpose of X`, `what is the significance of X` answer
  with the `use` text or the definition.
- After a sentence naming X: `what do they do`, `what is its job/role`, `the purpose of it` (mode
  `it_does`) take the `use` text, else the definition; `what is it used for`, `what do you use it
  for` (mode `it_for`) take the `use` text, or a definition that says what X is for, else nothing.
  Jobs (community_helpers.py, jobs.py) lead their `use` with the work itself for this reason.
- `tell me about X`, `do you know anything about X`, `can you explain X`, `how does X work`
  score 0.70 and take the name only as written: "tell me about communication in different
  cultures" is not a definition of communication, and a generic definition scored below the
  fallback there.

Near misses stay quiet because the name must match exactly: "what is the best X", "what is X
like", "what is the matter/time/weather", "what's a good X", "what is the capital of Y".
Names in `_LIVE` (pollen count, UV index, humidity, weather forecast, exchange rate, time zone)
after "the" are asks for a current reading ("what's the pollen count?"), so they get no
definition; on val those definitions lost to the fallback's request for details.

The module parses its own shapes rather than using `turn.qtype`/`turn.subject`: as a fallback
for the shared parser's definition/explain asks it changed one val reply, for the worse.

## Adding terms

Add an entry to the table for its subject (keep files under about 50 KB, split by topic):

```python
{"term": "kettlebell", "aka": ["kettle bell"],
 "def": "A kettlebell is ... (one or two sentences, about 150 to 350 characters, with one "
        "concrete example or number)",
 "use": "optional answer for 'what is X used for?'",
 "sense": ["gym", "workout"]}   # only for names with several meanings
```

- Plurals are generated (+s, +es, -y to -ies); list irregular ones in `aka` and set
  `"no_plural": True` when the plural would collide with another word ("http" -> "https").
- Write `aka` the way people type: "wifi", "wi fi", "e bike". Accents are dropped by the
  normalizer, so check an accented alias does not collapse onto another name ("phở" -> "ph").
- Several meanings: give each entry a `sense` list of context words. The entry whose words
  appear most wins; an entry without `sense` is the default. One-word names with only
  sense-tagged entries answer nothing without context ("What is a virus?").
- `tests/test_glossary.py` checks that no name has two default entries.
- `"exact": True`: the entry answers only its name as asked, never after a qualifier or a generic
  last word was dropped. Units of time and seasons use it, so "a day on Mars", "spring training"
  and "summer programs" do not get the Earth day or the season.
- A leading "word", "term" or "phrase" is dropped only after "the" ("the word serendipity") and
  only when no name starts there ("the word processor"). Without "the" it is part of the name:
  "a word cloud", "word of mouth", "a term paper" (glossary/word_compounds.py, task #344).
- Do not copy dev prompts or references; write the definition in your own words.
- Symbol asks ("What do cherry blossoms symbolize in Japan?", "Why is Diwali so important to
  Hindus?", "asked what sakura represent") use mode `symbol`: whole names only (no qualifier
  split, so "the stars on the flag" is not "stars"), and only a definition that says what the
  thing means (`_SAYS_MEANING`: symbol, sacred, tradition, celebrate...) answers.
- Holiday definitions in textbook wording ("X is the Hindu festival of lights celebrated...") hit
  the copy check by accident: lead with your own sentence shape (the date, who keeps it, what
  people do).
- "I'm wondering what X is" (and "I've been wondering", "just curious what X is") is a definition ask
  like "I was wondering": the embedded pattern takes bare `wondering` and `curious` (task #57).
- "What's the etiquette?" after a context sentence asks for that place's manners: with "the", the
  etiquette definition scores 0.5 (`_SITUATIONAL`), below the bus, subway, carpool, gym or fine-dining
  answers and above the ask-for-details reply ("I'm going to a funeral. What's the etiquette?").

## Cause and process asks (task #93)

`what causes X`, `what is the (main) cause of X`, `what are X caused by`, `what makes X happen`,
`why do/does X happen/form/start`, `why is there X`, `why do we/people/kids (have|get|catch) X`,
`why do we X` ("why do we yawn"), `what makes us X`, `how do X form`, `how is X formed/made`,
`how do bees/they/you make X`, and embedded forms ("I want to know why landslides happen") take
the entry's `cause` text: 0.76 on an exact name, 0.74 after a qualifier was dropped. After a
sentence naming X, `what causes it`, `why does that happen`, `how do they form`, `how is it made`
(mode `cause_it`, 0.72) take it too: the name at the end of that sentence, else the only
cause-text name anywhere in it ("I saw a mirage on the highway. How does that happen?").

- Texts live in `CAUSES = [...]` tables (`pybot/glossary/causes_earth.py`, `causes_body.py`,
  `causes_made.py`): `{"term", "aka", "cause", "sense", "no_plural"}`. A row attaches to the entry
  with that headword, else the plain entry under that name (so "shooting star" fills `meteor`),
  else it makes a cause-only entry that answers cause asks and nothing else ("goosebumps").
  An inline `"cause"` key on a TERMS row works too.
- A cause ask picks only among entries that have a cause text, so one such entry needs no sense
  words ("what causes mold?"). A name without a cause text stays quiet and lets later patterns try.
- Before adding a row, ask the bot first: tides, thunder, lightning, hurricanes, tornadoes, rain,
  snow, clouds, fog, volcanoes, seasons, eclipses, sneezing, fever, headaches and others already
  have knowledge entries written for the cause ask (0.57 to 0.75), and a 0.76 row would replace them.
- "feel" is left out of the who-verbs on purpose: "why do I always feel cold" is not about colds,
  which is also why the cold row lists "a cold" and "colds" but not bare "cold".
- Whole-phrase rows (`causes_why.py`): after `why do/does/is/are/can't` or `what makes`, the rest of
  the question is the name, so a row lists the phrases people type without the article: "zebras
  have stripes", "penguins fly" (from "why can't penguins fly"), "my cat purr", "leaves to fall".
