# Hobbies

`pybot/modules/hobby_talk.py` answers creative-hobby asks from tables in `pybot/knowledge/hobbies/`
(formats in its `__init__.py`). Intents, in the order tried:

| intent | example | table | score |
|---|---|---|---|
| collect | "My coin collection is a mess / what is it worth / where do I find more?" | COLLECTIONS (store, value, find, start) | 0.66 |
| skill | "How do I take portraits?", "How do I mix colors?", "How do I cast on?" | SKILLS | 0.82 |
| gear | "What's the best paint for beginners?", "Do I need an easel?" | GEAR | 0.70 |
| facet | "What do I need to start candle making?", "Is pottery hard?", "Should I take a class?" | HOBBIES cells | 0.68 |
| likes | "I want a creative pastime, and I adore fashion." | INTERESTS | 0.66 |
| take | "What do you think about pottery?", "Is woodworking a good hobby?" | HOBBIES `take` | 0.72 |
| kinds | "I want a creative hobby. Something relaxing / cheap / at home?", "a hobby that keeps me active" | KINDS | 0.66 |

Tables by file: crafts.py (needlework, clay, candles, soap, jewelry, paper, wood, leather, models),
arts.py (painting, drawing, photography, music making, writing, game dev, the catch-all creative
row), instruments.py (guitar to trumpet, DJing, music theory), pastimes.py and sports_takes.py
(takes only, names loose), gear.py, skills.py, interests.py, kinds.py, collections.py.

Notes for the next agent:

- Prompts open with a context sentence (wanting a creative hobby, having taken up painting or
  photography, collecting stamps) and then ask one thing. The subtopics seen on dev are creative
  hobbies, collecting, photography, painting, playing music, game development, gardening and
  books. Probe the asks people make inside each subtopic, not more subtopics.
- `loose` names (cooking, writing, painting, music, running) need a hobby word in the message,
  so house painting, cover letters and fitness asks stay with their areas. Skill and gear rows
  list the hobbies they belong to; `alone` rows ("sewing machine", "read sheet music") match
  without one.
- The first facet that matches decides. Facets a row lacks return nothing so other modules
  answer (examples has good painting, drawing, sewing and woodworking supply lists).
- Camera and lens asks belong to devices (0.74 to 0.82); skills beat its general photo tips only
  when the subject is named (portraits, night, pets).
- First round (takes, likes, crafts, stamps) moved 6 dev replies and no val reply. Adding gear,
  techniques and facets inside the painting, photography, music and game dev subtopics moved val
  (+0.10 to +0.21). Sport takes and the sporty, challenging and family needs moved one more val
  reply (+0.09). Instrument rows and takes on 20 more crafts moved nothing on dev or val: dev Music
  is mostly listening, concerts and streaming, so learning asks there are rare.
- A loose sport name is a take only in a hobby context, so the sports module keeps rules, players
  and injuries. The sports module reads "spare time" as a bowling spare (bowling.skill, 0.82).
