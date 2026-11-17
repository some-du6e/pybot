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

## Task #52 (2026-11-17)

- `tests/probes_education.py` holds 177 invented asks (platforms, kids' apps, teaching, fundraisers,
  holidays, graduation, senior photos, career subjects, admissions, study skills, writing terms,
  school life). On main before this task 35 got a fallback and about 20 a wrong-topic answer.
- Hijacks found and fixed: "dream school" went to `sleep.dreams` and "substitute teacher" to
  `food.swaps` (sense rows in `understanding/senses.py`); a teacher's first-day icebreakers went to
  `work.team.building` and college recommendation letters to `work.search.references` (their `not`
  lists now carry school words); "valedictorian vs salutatorian" said "They're the same thing"
  because salutatorian was an alias (now its own term plus a pair in `compare/education.py`).
- `school_holidays.py`: one entry per named holiday (Halloween, Thanksgiving, Christmas and winter
  parties, Valentine's, St. Patrick's, Easter and spring, Earth Day, Black History Month), each
  needing a school word and an ideas word. A plain "the holidays" ask keeps the lists row.
- `fundraisers.py`: bake sales, club/team/class-trip, elementary/PTA, a teacher's classroom, and
  running one. A plain "school fundraiser ideas" ask keeps the `edu.fundraiser` topic list.
- Batch 1 eval after rebasing: dev 0 changed, val 1 better and 0 worse (+0.14 val).
- `admissions.py`: what colleges look for, how many to apply to, whether activities and grades
  matter, what a good SAT/ACT/PSAT score is (a function picks the test), test-optional, early
  decision, "why this college" essays, interviews, waitlisted, deferred, rejected (parents get their
  own answer), transferring and grad school. `senior_year.py`: the ceremony, what to wear under the
  gown, regalia colors, cords, why "commencement", senior traditions, yearbook messages, senior
  quotes, photo spots, decorating the cap and announcements. `glossary/education_more.py`: about 50
  admissions, graduation, fundraiser, teaching and classroom-tool terms.
- Traps: `live/shopping.py` `shop.admission` answered "rolling admission" with ticket prices (its
  `not` now has college words); "do my grades matter" got the physics primer on matter (sense row);
  an entry whose `any` phrase also satisfies its own `also` group ("how many colleges" + "colleges")
  fires on "How many colleges are there in the US?".
- Batch 2 eval after rebasing: dev 0 changed, val 1 better and 0 worse (+0.10 val).
- Batch 3: `platform_verdicts.py` ("is Coursera/Udemy/Duolingo... worth it, any good, good for", +0.03
  so a name-plus-verdict beats one-phrase topical entries but not lists that name the platform),
  `classroom_ideas.py` (gamification, math fun with a parent version, assessment, vocabulary, ADHD,
  parent communication, word walls, substitutes, teacher burnout), `student_skills.py`, `school_days.py`
  (picture day, career day, awards, concerts), `majors.py` (major for a career, table by field),
  `coding_resources.py` (resources by language), `glossary/education_methods.py` (about 30 named study,
  note-taking, teaching, reading and math methods). The `edu.teaching` fallback's fact slot defined the
  flipped classroom for every unknown method; it now names common approaches instead.
- The glossary drops a leading "word" ("the word X"), so "word wall" became "wall": that one is a
  knowledge entry.
- Batch 3 breadth (about 70 entries and 30 terms) changed no dev or val reply; a class-presentation
  entry changed one val reply for the worse (bisected; removed, since `work.presentations` already
  says the same plus nerves advice). Evals compare against main at that moment: rebase before every
  bisect step or main's own merges show up as your changes. What moved dev were two general fixes
  for answers that missed the asked facet: language-specific coding resources (0.72 -> 0.93) and
  senior class portrait attire (0.72 -> 0.95).
