# Education

Where Education answers come from, in the order the arbiter usually prefers them:

- `pybot/glossary/education_school.py`, `education_tools.py`, `education_writing.py` (plus the older
  terms in `study_work.py`): named methods, platforms, school events, admissions and tests, and
  school writing terms. They answer "what is X", "have you heard of X" and "<sentence about X>. What
  is it / How does it work?" at 0.72 to 0.78.
- `pybot/knowledge/education/`: how-to asks, one file per sub-topic (exams, study habits, school
  life, college, teaching, writing, careers, parents). Shared trigger lists are in `words.py`.
  Entries end with their own follow-up question where the topic fallback's question would not fit
  (a dorm list used to close with "are you checking a bag?").
- `pybot/topics/work_tech.py` `edu.*`: the fallback tips for study, homework, notes, memory,
  reading, online courses, teaching, graduation, essays and school fun.
- Kids' homework, kids' reading and starting kindergarten are family entries
  (`knowledge/family/parenting.py`); "resources to learn X" by subject is
  `knowledge/technology/apps.py`.

Notes:

- Glossary pronoun asks need the name at the end of the earlier sentence after an intro word;
  "write", "writing", "wrote" and "uses" are intro words, a trailing "for taking notes / for
  studying / for exams" is dropped, and the part before a trailing "for ..." is tried too.
- "How does it work?" only counts as a pronoun ask when it is its own sentence, so "what is a VPN
  and how does it work" stays a definition ask for VPN.
- A sense list must not contain the term's own plural: `note` (music) listed "notes", so every
  "taking notes" sentence passed its gate.
- A multi-word name with a single entry ignores `sense`; give the other meaning its own plain entry
  (`open house` has a real-estate default and a school sense).
- Glossary statement asks: a closing "I'm interested in learning more about X." or "I'm curious about
  X." gets X's definition at 0.70, only when it is the last sentence and X is an exact name.
- Evals on 2026-11-16: batch 1 (about 45 entries and 100 terms) changed 2 dev and 3 val replies,
  batch 2 (graduation, memorizing, planning, events, reading, student life) changed 1 dev and 3 val,
  batch 3 (classroom, class life, writing, parents) changed 1 dev and 0 val. More how-to rows have
  stopped moving val; the remaining val misses are probably answer quality on paths that already fire.
