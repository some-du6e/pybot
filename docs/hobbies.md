# Hobbies

`pybot/modules/hobby_talk.py` answers creative-hobby asks from tables in `pybot/knowledge/hobbies/`
(formats in its `__init__.py`). Intents, in the order tried:

| intent | example | table | score |
|---|---|---|---|
| collect | "I'm a stamp collector. How do I keep them organized / what are they worth / where do I find more?" | COLLECTIONS (store, value, find, start) | 0.66 |
| skill | "How do I take portraits?", "How do I mix colors?", "How do I cast on?" | SKILLS | 0.82 |
| gear | "What's the best paint for beginners?", "Do I need an easel?" | GEAR | 0.70 |
| facet | "What do I need to start candle making?", "Is pottery hard?", "Should I take a class?" | HOBBIES cells | 0.68 |
| likes | "I'm looking for a new hobby. I've always liked music." | INTERESTS | 0.66 |
| take | "What do you think about pottery?", "Is woodworking a good hobby?" | HOBBIES `take` | 0.72 |
| kinds | "I want a creative hobby. Something relaxing / cheap / at home?" | KINDS | 0.66 |

Notes for the next agent:

- The pool asks "I'm <context>. <ask>?": "I'm looking for a new hobby, something creative.",
  "I'm interested in painting as a hobby.", "I'm a stamp collector." The subtopics seen on dev
  are creative hobbies, collecting, photography, painting, playing music, game development,
  gardening and books. Probe the asks people make inside each subtopic, not more subtopics.
- `loose` names (cooking, writing, painting, music, running) need a hobby word in the message,
  so house painting, cover letters and fitness asks stay with their areas. Skill and gear rows
  list the hobbies they belong to; `alone` rows ("sewing machine", "read sheet music") match
  without one.
- The first facet that matches decides. Facets a row lacks return nothing so other modules
  answer (examples has good painting, drawing, sewing and woodworking supply lists).
- Camera and lens asks belong to devices (0.74 to 0.82); skills beat its general photo tips only
  when the subject is named (portraits, night, pets).
- First round (takes, likes, crafts, stamps) moved 6 dev replies and no val reply. Adding gear,
  techniques and facets inside the painting, photography, music and game dev subtopics moved val.
