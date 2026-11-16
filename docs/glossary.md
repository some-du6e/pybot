# Glossary: "what is X?" definitions

`pybot/modules/glossary.py` answers definition asks from the tables in `pybot/glossary/`
(one file per subject: physical_science, earth_space, life_science, maths, language,
society_arts, body_health, technology, fitness_sports, music_arts, study_work, home_life,
food_cooking, travel_transport). It scores 0.78 on an exact name, 0.74 when a qualifier or a
generic last word was dropped, and 0.72 when "it" pointed back to a name. On a miss it
returns nothing.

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

Near misses stay quiet because the name must match exactly: "what is the best X", "what is X
like", "what is the matter/time/weather", "what's a good X", "what is the capital of Y".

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
- Do not copy dev prompts or references; write the definition in your own words.
