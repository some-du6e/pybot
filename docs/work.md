# Work

Knowledge files in `pybot/knowledge/work/`, one per sub-topic:

| file            | covers                                                                          |
|-----------------|---------------------------------------------------------------------------------|
| job_fields.py   | kinds of jobs overall and by field or interest (35 fields: retail, healthcare, tech, travel, math, kids...), skills needed by field, in-demand, high-paying, no-degree, introvert jobs |
| become.py       | how to become a nurse, teacher, electrician, pilot... (50 jobs: degrees, licenses, exams, years) |
| resumes.py      | resume contents, length, tailoring, action verbs, gaps, format, skills, mistakes, CV vs resume; cover letters |
| interviews.py   | preparation, common and tough questions, questions to ask, what to wear, follow-up, nerves, video calls, mistakes, STAR |
| job_search.py   | where to look, local search, networking, LinkedIn, job fairs, references, applications, temp agencies, rejection, job loss, new grads, no experience, mentors, hiring candidates, offers, negotiation |
| careers.py      | choosing a career path, career change, informational interviews, advancing, starting a business, returning to work, certifications by field |
| schedules.py    | full-time, part-time, the 9-to-5, hours per week, flexible schedules, overtime, night shifts |
| workplaces.py   | workplace types, coworking, open offices, remote work (ask, find, tips, setup, pros/cons), dress codes |
| pay.py          | raises, promotions, benefits, 401(k) match, vacation days, time off, paychecks, performance reviews, resigning, should I quit |
| new_job.py      | first day (general and lab), what to wear, making a good start                   |
| side_jobs.py    | student and teen jobs, part-time ideas, side hustles, freelancing, internships   |

Job titles ("what does a paralegal do?") are glossary terms in `pybot/glossary/jobs.py`; the glossary
already owns some work words (resume, cover letter, coworking space, business casual, freelancing,
data science, web development), so check `tests/test_glossary.py` passes before adding a title.

How the entries are built:

- Prompts read "I'm looking for a new job. <ask>?", so "looking for a new job" is context, not the ask.
  The generic job-search entry has `weight: -0.15` and a long `not` list so narrower entries win.
- Each sub-topic file has a shared trigger list (`RESUME`, `INTERVIEW`, `REMOTE`, `CERT`, `FIRST`) and a
  plain entry. Narrower entries reuse the list and add one `also` group (length, wear, gap...).
- Job fields come in three shapes from one `FIELDS` table: a category ask ("what jobs are in X"), an
  options ask that also needs a job noun ("a job in the medical field... what are some options?"), and
  a list ask that needs "<field> jobs" ("what are some typical office jobs?"). "What are some options?"
  alone appears in travel and shopping prompts, so it never fires without a job word.
- Ambiguous words are triggered only in safe forms: "resume" as a noun ("my resume", "a resume"),
  "raise" as "a raise"/"pay raise", "promotion" with a job word and no promo/marketing words,
  "overtime" without sports words, "first day" without school words, "cv" without "cv joint".
- become.py has no "does a X need" or "I work as a X" triggers: "does a vet need to see my dog" is a
  pet question and "I work as a nurse" already has the job.
- "it" (the pronoun) is never a field word; IT matches as "it support", "career in it", "it jobs".
- Soft skills, communication, stress, work-life balance, breaks and commuting are task #38 (below).

## Workplace people skills (task #38)

| file             | covers                                                                          |
|------------------|---------------------------------------------------------------------------------|
| _people.py       | shared gates: COWORKER, BOSS, TEAM, WORK; FAMILY, FRIENDS, SCHOOL, SPORT `not` lists; IMPROVE asks |
| relationships.py | vendors missing deadlines, vendor relations, difficult clients, scope changes, client trust, customer service skills, team / coworker / manager communication, a new boss, work friendships, professional email, email overload, speaking up in meetings, professionalism, a business partner, a mentor, former colleagues, teams across time zones |
| conflict.py      | arguments, mediating two employees, rude or undermining coworkers, slackers, credit-taking, gossip, office politics, disagreeing with the boss, micromanagers, bad bosses, interrupting, chatty coworkers |
| feedback.py      | giving feedback (SBI), taking criticism, asking for feedback, a manager with an underperformer |
| teams.py         | teamwork and trust, morale, team-building ideas, new managers, being a better manager, motivating a team, one-on-ones (both sides), recognition, feeling unappreciated, delegating, meetings |
| soft_skills.py   | getting better at leadership (and what makes a good leader), negotiation, project management, writing, problem solving, critical thinking, adaptability, teamwork, creativity, decisions, emotional intelligence, work ethic, attention to detail, organization, technical skills, motivation, confidence, SMART goals |
| productivity.py  | time management, focus, procrastination, your own deadlines, prioritizing (Eisenhower), multitasking |
| stress.py        | work stress, burnout (recovery and prevention), overwhelming workload, dreading work, a mistake at work, mindfulness at work, unwinding after work |
| balance.py       | boundaries, family time, balance in general, email after hours, saying no, taking time off, exercise, hobbies and self-care around a job |
| breaks.py        | how long and how often, relaxing, meditating, creative ideas, games with coworkers, short walks |
| commute.py       | making a commute enjoyable or productive, less stressful, cheaper; why cycle or walk to work (modes in depth are transport's) |
| environments.py  | what it's like to work in a restaurant, hospital, factory or warehouse, store, construction, call center, lab, startup; first day in each (built on new_job.py's triggers plus a setting group); what makes a good workplace; a comfortable or personal desk |
| performance.py   | improving job performance in general, quality of work, feeling stuck, job satisfaction, asking for training |
| career_growth.py | personal brand, career coaches, networking at events, going back to school while working, internship tips, overtime, seasonal jobs, part-time pros/cons and benefits, four-day weeks, a freelancer's hours |

- Every entry needs a person or setting at work (`also`) and carries `not` lists for family, school
  and sports. Bare "work" is never a gate word ("how does communication work in bees").
- The sports module answers a bare "my team" ask (team building, motivation, trust) as coaching at
  0.70, so team-gated entries carry weight 0.1 to 0.18; a sport word in the message leaves it to sports.
- Each answer ends with its own short follow-up question. Without one, `modules/follow_up.py` appends
  the fallback topic's question, which is often wrong here (a vendor answer got "What tends to eat up
  most of your time?").
- Soft-skill entries need a get-better or trouble ask (`HELP`); "What does adaptability mean in a work
  setting?" stays with the glossary, whose adaptability, critical thinking, EQ and leadership terms
  now end with one way to practice (the brief's "a definition plus one way to practice").
- The Work fallback topics `work.resume`, `work.first_day` and `work.schedule` keep out CV joints, a
  child's first day of school and "exhausted after my shifts" (tests/test_work_knowledge.py near misses).
- First round: vendor deadlines 0.08 -> 0.92, coworker and team communication 0.80/0.75 -> 0.95/0.90;
  only 2 val replies changed, so these asks are rare in val. Second round (skills, stress, balance,
  breaks): 7 better / 2 worse on val. Third round (commute, environments, performance): 3 better / 0
  worse on val, no dev change. Fourth round (career growth, hours, workplaces, new boss): first try 1
  better / 2 worse on val; keeping "benefits" asks out of part-time pros/cons, "deal with a toxic
  workplace" out of what-to-look-for, "presenting at a conference" out of networking and defining
  what a career coach does made it 1 better / 0 worse. Loose `also` words like "benefits" and
  "how do I" are where these entries go wrong. Fifth round (negotiation, project management,
  writing, satisfaction, training, partners, mentors, time zones, email overload) changed no dev or
  val reply; it merged with the walking-to-work entry, which outranks the compare row
  commute.bike_walk_drive (0.70) on "walking instead of driving... benefits?" (train leaf 0.35 -> 0.85).

What the gate showed: the first round (the dev Work asks plus their obvious variants) gained +1.17
total; later rounds of broader phrasings each changed only one hidden val reply (+0.05 to +0.06), so
most remaining Work losses are the task #38 topics above.

## Work sweep (task #551)

| file | covers |
|---|---|
| glossary/work_terms.py | 70 workplace terms: pay and benefits (W-2, 1099, COBRA, HSA, vesting), hiring and leaving (background check, notice period, furlough, layoff), unions and rights (at-will, union, strike), meetings and goals (stand-up, 360 review, OKRs), kinds of employment (contractor, temp-to-hire, white/blue collar). Schedule terms are in work_schedules.py |
| knowledge/work/situations.py | mid-job situations: adapting to a new system or reorg, time-off guilt, learning Excel, asking to stay remote, noise while focusing, kids on calls, ending a mentorship, 4/10 downsides, workweek energy, paid lunch breaks, PMP hours, supplier price rises, healthcare jobs without blood, a restaurant rush, angry callers |
| knowledge/work/rights.py | notice before quitting, might be fired, fired for a reason, harassment and discrimination, planning parental leave, employer health insurance, workplace safety and injuries, benefits to ask about |

- One-word glossary names with other meanings (union, strike, bonus, commission, cobra, contractor, cola) carry
  `sense` words; multi-word names need none.
- Knowledge scoring rewards several matched `any` phrases (+0.1 each) and `also` groups (+0.1 each), and an entry
  touching the ask beats a context-only one. A situation entry with one trigger word loses to the broad first-day
  or workload entries, so give it overlapping phrases ("excel", "learn excel", "excel fast").

## Work aspects (task #565)

| file | covers |
|---|---|
| knowledge/work/aspects.py | second angles of the dev Work topics: non-profit pay, finding non-profit jobs, which roles fit your skills; a real or productive lunch break; an unpaid client invoice; factory and retail pay, retail shifts, interviews and student hours; asking a busy coworker for help; weekday time with the kids; switching off on weekends and vacations; park and ride safety; asking for a schedule change or part-time hours; two-year healthcare programs; adaptability in interviews; critical-thinking books; team chat norms; QC inspector, assembler, forklift and maintenance roles; PMP cost; commuter benefits; more responsibility; scooter licensing; walking to work in bad weather |

- Each entry is aspect words in `any` plus the topic in `also` ("pay" needs a non-profit word and a job word),
  so an aspect alone never fires. Near misses are in tests/test_work_aspects.py.
- An aspect entry often ties or loses to the topic's general entry (vacation days vs full-time, ask for a
  compressed week vs four-day week, two-year degree vs healthcare categories). Give the aspect entry a second
  trigger or a small weight (0.05 to 0.12) rather than editing the general one.
- When the ask clause names something of its own ("follow up without being rude"), the entry that touches
  the ask wins even with a lower score, so put the ask's verbs (follow up, remind) in `any` and gate them
  with a topic group (a payment word).
- First batch: val 3 better / 0 worse (+0.19); the second batch of guessed aspects changed no val reply.

## Work angles (task #611)

| file | covers |
|---|---|
| knowledge/work/angles.py | questioning the numbers, where to walk on a break with no park, full-time to part-time benefits, a first retail job, park and ride fees, lab dress, quiet people in meetings, factory safety, the afternoon dip, getting noticed, healthcare away from patients or around school hours, interview red flags, coworking prices, a first mentor meeting, burnout signs, remote loneliness, a bad review, how far back a resume goes, two part-time jobs, career quizzes, walking-commute shoes, active listening, working-parent guilt |
| knowledge/work/angles_more.py | a firm email to a late supplier, remote job boards, too many hours, a first IT cert, evenings after work, interview arrival, cafe etiquette, career-change resumes, mentor vs sponsor, partial unemployment, partner time, sick days, quick healthcare training, top healthcare pay without med school, telling a boss about burnout, sore feet on standing shifts, giving availability, moving up in a store, full park and ride lots, dropping a client |
| knowledge/entertainment/podcast_lengths.py | podcasts that fit a 10- or 15-minute slot |
| knowledge/work/lab_asks.py | eye strain at the bench or microscope |
| knowledge/work/job_details.py | repetitive factory work, CAPM, CompTIA A+ study time, certifications on a resume, non-profit benefits, big company to startup, servers keeping orders straight |
| knowledge/work/commute_more.py | walking to work in winter, train delays that make you late |

- Twin asks often end on a reason, not the question ("Are breaks paid? I'm working out my real hours."),
  and the trailing sentence becomes the ask clause. work.breaks.lunch_paid now lists hours
  phrases so it touches that clause, with a lunch group so they never fire alone.
- "My manager says..." openers knock out entries whose `not` lists manager words (work.coworkers.communication),
  so the active-listening row gates on WORK instead.
- live/places.py places.outdoors skips "no parks nearby" and work-break asks; it used to send them to AllTrails.
- Evaluate only after `git rebase main`: on a stale base the eval counts other agents' newer merges as your
  regressions (a 20-minute-old base showed 11 val replies "worse").

- Sports generics (game-day nerves, practice plans) answered work talk that shares only "team" or
  "coach" with sport. modules/sports.py now skips them when the message has work words (_WORK_TALK) and
  no game word (_GAME_WORDS). Named sports are unaffected.
- work.manufacturing.safety is val-sensitive: about 7 val asks use its broad triggers. A not-list with
  manager words, plus a manager row, made val replies worse (#728). Only device words (wearables, smart
  glasses, exoskeletons) are excluded now; the manager row waits in task #830.
- Not merged yet (parked/L3z-w1, commit dab89c3): desk rows (monitor height, chair, standing desk),
  eight workday rows (decline a meeting, loud coworker, sick kid, own bias, lab notebook, clopening,
  lunch, cafe focus), the fitness.muscle.results career not-list, introvert routing and mentor routing.
  Rows plus the muscle not-list made 2 val replies worse (-0.081) in #728's bisect; bisect them before reuse.
