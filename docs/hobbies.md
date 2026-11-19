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

## Sub-asks and first questions (task #56)

Knowledge files in `pybot/knowledge/hobbies/` (ENTRIES, read by the knowledge module): gardening.py
(when to plant, pests, easy plants, zones, getting started, benefits, time, cost, seasons), compost.py
(keep out, how long, turning, smell, pests, worms, indoors, bins, greens and browns, using it, common
items), cooking_hobby.py (presentation, recipe development, core techniques), upcycling.py,
photography.py (printing, golden hour, harsh light, flash, RAW, selling), sporty.py (common injuries,
after an injury, sports psychology), reading.py (library e-books, holds, loans, what libraries offer,
finding books, authors, best-sellers, one pick per genre), gamedev.py, arts_facts.py and hobby_life.py
(finding time, motivation, selling crafts, earning money, introverts, choosing a hobby). Hobby terms
for "I'm interested in X. What is it?" are in `pybot/glossary/hobbies.py`.

- "interested in" and "curious about" count as a hobby context, so loose rows (gaming, cooking,
  sewing) answer "I'm interested in X. <ask>". A take in a hobby context scores 0.81, over the
  sports module's fan takes (0.76 to 0.80), which talk about watching the sport.
- A plan stated last ("I'm looking for a new hobby. I'm thinking about trying pottery.") gets the
  take; a bare "Any tips?" after "I want to start collecting X" gets the collection's start cell.
- Singular genre asks ("What's a good mystery?") get one pick and why; a list lost there
  (docs/generalization.md). Plural asks stay with the examples rows in lists/hobbies.py.
- What moved val: sub-asks ("muddy watercolors", "turn my compost") changed almost nothing; val
  prompts ask the first question of a conversation ("What do you think about X?", "How do I get
  started?", "What do I need?"), so cells for those facets on more rows paid off.
- Rows now carry cost, hard, time and improve cells for the creative catch-all, painting, drawing,
  instruments, guitar, piano, cooking, baking, sewing, woodworking, writing and video games, and start,
  supplies and first cells for cooking, baking, reading, chess, board games, video games and LEGO.
  A bare "What are the benefits?" gets the take. gaming.py and favorites.py ("What's your favorite
  book?": one pick, why, and a question back) are knowledge files too.
- The devices module reads "What kind of camera should I get?" as a pick (its `choose` cell), not a
  list of types: +0.08 on dev. These follow-up cells and favorites moved no val reply; keep them for
  unseen prompts, but expect val to move only on first questions.
- Pre-existing test failures to know about: tests/test_home_garden.py squirrels and bulbs
  (school.animals.squirrels_garden wins), tests/test_devices.py "pictures of my kids with my phone"
  (hobby.skill.photo.kids wins, arguably rightly).

## Sweep of invented asks (task #204)

`tests/probes_hobbies.py` holds 109 invented messages (crafts, art, collecting, reading, puzzles,
outdoor, models, brewing, first questions on pastimes); `tests/test_hobby_probes.py` pins 40 of them
plus unseen variants and near misses. Generic plus wrong-topic replies on the first 99 went 22 -> 7.

- New rows: brewing.py (homebrewing, winemaking), puzzles.py (jigsaw, crosswords, sudoku, Rubik's
  cube, juggling), model_hobbies.py (model trains, model aircraft), book_club and metal_detecting in
  pastimes.py; the old puzzles row keeps only loose "puzzles". Entries in pastime_facts.py: chess
  piece moves and openings, bird ID, pottery without a kiln, craft and yarn storage, collectibles as
  investments, paddling what-to-bring, book club picks, candle safety, staying focused while reading.
- Facets: `solve` (strategy, "how do I solve", "when I'm stuck") is soft (`_SOFT`): rows without the
  cell let later facets try. `sell` has no cells on purpose, so selling asks go to hobby_life.py's
  selling entry instead of the start cell. A bare ask ("What should I do?", "What's next?", "Any
  tips?") borrows `improve` from the context ("I'm not improving", "take it more seriously") only
  where the row has an improve cell.
- Skills: an ask of up to 12 tokens with it/them/these/those reads skill names from the context
  ("My acrylic brushes keep getting stiff. How should I be cleaning and storing them?").
- What moved: first-question sweeps moved no dev or val reply; the 2026-11-17 synthetic dev items
  (`syn-*`) are specific sub-asks (washes, brush care, yarn storage, reading focus), and skill rows
  and narrow entries for those moved 5 dev replies. Probe the sub-asks inside each hobby next.

## Sub-asks inside a hobby (task #589)

The 2026-11-17 twins ask one specific thing inside a hobby, and val twins ask another thing about the
same topic, so these files cover the common asks per subtopic, not the dev wording (knowledge
ENTRIES, tests in `tests/test_hobby_subasks.py`, which indexes only these files and their knowledge
rivals: the full-bot version went over the gate's 120 s test limit under load):

- art_styles.py: painter or movement plus a style ask ("Monet's look", "paint like Bob Ross") names
  the movement first, then paint and technique; 22 movements. Bare "who painted X" asks stay out.
- art_paints.py (student vs artist grade), art_how.py (starting abstract, wet-on-wet vs wet-on-dry).
- game_picks.py: beginner engine pick, no-code tools, trusting Steam reviews, C# or C++, how long a
  game takes. Explicit "Unity or Godot" asks stay with compare.
- collection_care.py: sun fading, finding other collectors (communities per collection type),
  ordering records, dusting displays, boxed or loose, showing off Lego and cards. music_making.py:
  remote collaboration, home recording rooms (mic tip per instrument), chord progressions.
  garden_tools.py (care, spade vs shovel), garden_asks.py (planting before frost, community plots),
  book_prizes.py (winners per prize, eligibility), photo_asks.py (phone-only genres, blurry photos,
  prime lenses), recipe_log.py, sport_nerves.py (choking on penalties and free throws, what a sports
  psychologist does), library_asks.py (what to bring for a card), craft_glue.py.
- art_how.py also has acrylics drying too fast; game_picks.py also has getting better at a
  competitive game.

## Sub-asks, round 2 (task #690)

Probed about 60 invented twin-shaped asks across the 31 dev Hobbies topics; half fell back or hit the
wrong topic. Skill rows in skills.py match exact phrases ("blend acrylic paint" misses "blend acrylic
paints"), so new asks go into knowledge files with `*` stems: paint_asks.py (buckling paper, blending,
first brushes, acrylic surfaces), photo_more.py (street nerves, night sky, composition, used gear).
phone_genres now takes a bare "phone" but needs a photo word too. sport_nerves.py: choking takes
close-game wording ("when it counts", "game is close"); `reset` covers spiraling after one mistake. Both
need weight or several hits to beat the sports module's generic.mental (0.76) and hobby_talk's facet
cells (0.68). Tests: tests/test_hobby_subasks2.py.
