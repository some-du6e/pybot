# Fashion

Where fashion answers come from, most specific first:

- `pybot/knowledge/fashion/` (knowledge module, 0.5 to 0.8):
  - `occasions.py`: what to wear to an occasion (funeral, black tie, formal, cocktail, holiday
    party, restaurant, date, concert, graduation, prom, wedding guest, religious service, daytime
    events, night out, party, theater, photos). Each entry needs the occasion plus a clothes word
    (`WEAR` in `_shared.py`). Weight 0.2 so a named occasion beats the generic "popular dress
    styles" list (0.72). Yes/no asks about jeans, sneakers or a color get a yes or no first.
  - `styling.py`: pairings read colors from the message (`garment_color`, `colors_in`): tie for a
    suit or shirt, shoes for a suit, chinos, jeans or dress, belts, socks, colors that go with a
    color, two-color yes/no pairs; plus tie and bow-tie knots, scarves, patterns, metals, skin
    tone, adding trends to your own style, a sustainable wardrobe, dressing better.
  - `care.py`: cleaning and caring for shoes, leather, suede, knits, silk, down; shrinking, pilling,
    storage and moths, wrinkles, ironing, stains, fading, whites, lint, zips, waterproofing.
  - `fit.py`: how suits, shirts, tees, trousers and shoes should fit; bra size, measuring, sizing
    up or down, body shapes (answer picked by the shape named), looking taller or slimmer, tall and
    plus-size brands, tailoring.
  - `shopping.py`: what to look for (leather jacket, winter coat, first suit), quality brands per
    garment, budget, thrifting, selling, streetwear, judging quality, decluttering, wardrobe
    essentials (men, women, general), comfortable shoes; "what should I look for" in sunglasses,
    watches, jeans, boots (snow, rain, hiking, leather), handbags, swimsuits and rain jackets.
  - `aspects.py`, `aspects_care.py`: single aspects other areas used to take (work trousers for
    sitting, petite, packing outfits, polished athleisure, jewelry cleaning, plain bags, confidence in a
    bold piece, cufflinks, silk stains, ethical brands, new designers, runway to shops, washing so
    clothes don't fade or pill, water spots on leather, dress length per dress code, winter
    accessories, celebrity lines); `aspects_fit.py`: watch size per wrist, fake bags, hat size, renting
    a tux, waterproofing boots, cross-trainers, socks with loafers, creases away from home. Aspect words
    sit in `any`, and a second group of verbs ("clean", "save", "wear") lets a bare "How do I clean
    it?" ask count as matching the entry. Possessives stay one word ("baby's"), so `not` lists use
    "baby*", "kid*", "dog*".
  - `culture.py`: fashion weeks and capitals, the Met Gala, jeans history, what people wore in
    each decade (1920s to Y2K, Victorian), origins of classic pieces, fast fashion, national
    styles (Korean, Japanese, French, Italian, Scandinavian).
  - Also in `styling.py`: "how do I style X" for about 25 pieces (`_STYLE_PIECES`); in `fit.py`:
    frames for a face shape, maternity clothes; in `occasions.py`: cruises, golf, court, games,
    theme parks, family gatherings and meeting a partner's parents.
  - Dress codes answer for the gender asked: `fashion.occasion.business_gendered` (business,
    professional, business casual, smart casual "for men/women", beating the two-gender glossary
    definition) and men's and women's variants in the black tie, formal and cocktail answers.
  - `events.py` (same GATE and `_occasion` helper as occasions.py): gallery openings and museums,
    networking events and client meetings, conferences and giving a talk, flights, rodeos and
    country concerts, quinceaneras and sweet 16s, South Asian weddings, wine tastings, casinos,
    cookouts and beach or pool days, rehearsal dinners and bachelorettes, school and college,
    black tie optional (what to wear, what it means), tips for a first formal event.
  - `outfits.py`: the shirt for a suit color, a tie at a wedding (yes/no), wedding shoes (wedding
    entries step aside when shoes are named: shoe words are in `NOT_WEDDING`), mixing and
    matching, casual outfit ideas, dressing at any age, what suits me, seasonal wardrobe updates,
    comfortable work clothes, jeans for a body type.
  - `interview.py`: interview shoes, casual pieces (yes/no first), what to avoid, colors, ties;
    each beats `work.interview.what_to_wear` (0.69) only when the detail is named.
  - `accessories.py`: starting with jewelry, layering necklaces, rings and bracelets, statement
    pieces, men's accessories, accessorizing, a watch for a suit, pocket squares, tie length, hats
    for a face shape. `wardrobe.py`: capsule size, buying less, renting, making clothes last,
    wearing color, style tips, dressing professionally, casual Friday, working from home, video
    calls, white after Labor Day, denim on denim, upcycling, no-sew hems, folding, moth holes,
    vintage shopping, timeless pieces. `fabrics.py`: fabric for heat, cold, sweat, sleep and a
    summer suit. `stains.py`: grease, wine, coffee, blood, ink, makeup, grass, tomato, curry,
    dairy, gum and a general answer, all gated on a clothes word.
  - `buying.py` also has guides, materials and colors for blazers, flats, loafers, slippers, jackets,
    hoodies, polos, shirts, pajamas, leggings, trousers, shorts, skirts, socks, backpacks, wallets, ties,
    scarves, hats and gloves, and "where to start" asks ("I'm looking for a new backpack, but I'm not
    sure where to start", in `LOOK`). The item named in the ask clause wins over the context ("I have a
    navy blazer. What color pants should I get?"), and "dress" comes last in `ITEMS` so dress shoes,
    shirts, pants, socks and watches keep their own item. Tie and shirt colors stay with styling.py,
    which reads the suit's color.
  - `buying.py`: "I'm looking for a new X. What color / what material / how much should I spend?" for
    about 15 items (one aspect entry each, answer picked by the item named), and buying guides for
    sneakers, sweaters, dresses, dress shoes, belts, tees, heels, sandals and eyeglasses. `etiquette.py`:
    sneakers with a suit, hats and sunglasses indoors, matching shoes and bags, men in pink, tucking,
    rolling sleeves, shirt cuffs. `fit.py` also has coat and jacket fit.
  - `news.py`: shared news ("I just got my first suit!", "My new sneakers arrived today!") gets a warm
    reaction, one care or styling tip and a question; statements only (a "?" or an ask phrase in the
    message steps aside for the buying, care and styling entries).
  - `culture.py` also answers "who are some famous designers / style icons" (the examples module
    does not treat "who are some X" as a list ask), the priciest brands and a designer's job.
- `pybot/knowledge/lists/fashion_items.py`: list rows for shirts and blouses, chinos, tank and crop tops,
  mules and clogs, cufflinks, belt bags, tracksuits, sports bras, robes, underwear, work bags and hair
  accessories (their words are in `ITEM_ROWS`). Sports bras still lose "I'm looking for a new sports
  bra" to `sports.new_to_try`.
  The file also has bow ties, engagement rings and wedding bands, hosiery, umbrellas, boat shoes, swim
  cover-ups, bras, shapewear, scrubs, weekender bags, lip products, nail polish and makeup brands, plus
  kids' brands, teen clothes and flower girl dresses. More item words sit on the dress, jacket, hat,
  tee, jewelry and trouser rows (sundress, windbreaker, beret, graphic tee, anklet, corduroys...).
- `comfort.py`: comfortable clothes for a hot day, the cold, hiking, a long day on your feet, a long
  ride or school; home, work, exercise, travel, sleep and pregnancy keep their own entries.
  `kids.py`: what to buy for a baby and toddler shoes.
- Task #79 (November): `goals.py` (warm without bulk, sneakers with a dress, bridesmaid, new-job
  wardrobe, must-have accessories, sizes that differ between stores, finding a tailor) and
  `subject.py` (fashion history, industry size, design skills, modeling, starting a clothing line,
  why trends come back, why cashmere costs so much). Style rows for watches, sneakers, tees and
  jewelry plus seasonal accessories, cocktail dresses and resort wear are in
  `knowledge/lists/fashion_styles.py`; their "right now" rows are in `trends/fashion_occasions.py`
  (also jerseys, ski and golf wear, bike shorts) and `trends/fashion_categories.py` (streetwear,
  formal, vintage, office, light jackets, sandals, date night, graduation, kids). Occasion entries
  step aside for "trend(s), trending, in style" asks (NOT_CARE), and GARMENTS in occasions.py lets a
  named garment ("Is a sundress okay?") pass the GATE. The real val misses were compound names whose
  modifier means something else (cocktail dress, golf shirt, biker shorts, boyfriend jeans, camera
  bag) and seasonal qualifiers (summer accessories, resort wear): probe those first.
- Dress-code definitions asked before an interview end with whether the code suits one (dev 0.80 ->
  higher on "What is business attire for men?" after "I'm going to a job interview").
- The fallback `fashion.fabrics` topic asks "Do you tend to run hot or cold?": its old "Is it for
  lounging, sleeping or going out?" asked what "comfortable clothes to wear at home" already said
  (dev unchanged at equal scores; val Fashion rose with this round).
- `fashion.item_brands` (lists): "what are some popular X brands" for 19 kinds of items gets
  brands, not the item's style list; it wins on its `also` group of brand words.
- `pybot/knowledge/lists/fashion.py` (examples module, 0.62 to 0.72): "popular X" lists of
  styles, brands and colors. The general and seasonal trend rows step aside when a message names
  an item that has its own row (`ITEM_ROWS`), so "a new backpack, any stylish options?" never gets
  a list of trending trousers.
- Rows for belts, ties, shorts, socks, gloves, vests, jumpsuits, slippers, heels, flats, rings,
  polos, knitwear (sweaters and cardigans, split from the sweatshirt row), denim jackets, blazers,
  eyeglasses, leggings, raincoats, necklines, fashion schools and influencers.
- Glossary (`pybot/glossary/fashion.py`, about 90 terms: dress codes, shoes, trousers, dresses and
  necklines, outerwear, fabrics, aesthetics) and compare pairs (`pybot/compare/fashion.py`: knits,
  coats, boots, dress lengths, formal vs semi-formal, heels, leathers, suit fits).
- `pybot/topics/leisure.py` fashion topics (fallback, 0.05): last-resort tips.

Left to other areas: job interview and first-day outfits, business casual (work files), packing
lists (travel), "what should I wear today" and hot or cold weather (weather), trend asks ("what's
popular right now", `pybot/modules/trends.py`).

Lessons:

- A `not` prefix can eat a needed word: `invite*` matched "invited" and silenced the dinner-party
  entry. Prefer whole phrases in `not` lists.
- An answer function that returns "" makes the arbiter skip the knowledge candidate, which is how
  `fashion.style.color_pair` fires only when two colors are named. Keep such entries at a negative
  weight so they never shadow a real answer.
- Rebase before reading eval deltas: a stale branch counts everyone else's merges as your losses.
- A star works only on a phrase's last word: "rent* a dress" never matches "renting a dress", so
  spell out the verb forms. And a starred `not` word eats longer words: "sweat*" blocks "sweater",
  "kinds of neck*" matches "neckties", "wrinkle*" misses "wrinkling" (use "wrinkl*").
- An answer function returning "" now really removes the candidate: `follow_up.close` used to
  append the topic question to it, so "white after Labor Day?" got a bare question.
- Fifty new entries for unseen asks moved only 2 or 3 val replies: val misses are mostly prompts
  that already route to a decent entry. A broad new entry can take a val prompt from a better
  one: `fashion.style.what_suits_me` cost a val reply until it stepped aside for personal style.
  Bisect with an `_OFF` set of entry ids and an eval per half; unchanged replies are cached.
- The knowledge module appends the message topic's follow-up question unless the answer already asks
  one, and the topic can be far off ("How do you usually take your coffee?" after coffee-stain advice,
  "Is it for lounging, sleeping or going out?" after workout clothes). End an answer with its own short
  question when the topic's would not fit: the exercise reply rose from 0.70 on dev.
- Recommendation asks ("can you recommend some sandals?") want named options, so buying guides leave
  them to the list rows: a guide answering one cost a val reply. Prompts often say "I need to know
  ...", so "know" in an `also` group fires far too often (it cost a val reply on `shop.suit`).
- Where val Fashion prompts go (ablations, task #42, 2026-11-17): switching off all fashion knowledge
  entries changes 8 val replies (6 worse), the fashion trend rows 7 (6 worse), the fashion list rows
  about 10 (most worse); nearly every val Fashion prompt already reaches one of these. The val knowledge
  traffic sits in occasions, care, wardrobe, shopping, culture, fit and styling; news, outfits, buying,
  stains, accessories, etiquette, interview and fabrics answer no val prompt. So item colors, buying
  guides for 20 more items, "where to start" asks and look goals moved no dev or val reply: they are
  for unseen prompts, and they need a real gain in the same submit to merge.
- Bisect against a fresh main: rebase right before each eval and read the Fashion row of
  `report --by-category`, not the total, which carries main's drift. `fashion.style.dress_better` is
  the one entry whose removal helped val (+0.75 Fashion): one prompt on its plain default branch, which
  the fallback's general tip answers better. Two rewrites moved it -0.38 and 0, so differences that
  small are judge noise; don't tune wording to one hidden prompt.
- `dress_better` used to answer makeup, hair, beards, kitchens, cars and slides ("more polished",
  "more stylish") with clothes basics; its `not` list now keeps those out, and its branches answer
  budget, looking expensive, work, colors and comfort, deferring to personal-style asks.
- Naming current pieces ("wide-leg trousers, a suede jacket or a burgundy knit") lifted the
  trends-into-style advice from 0.75 to 0.80 on dev: abstract advice loses to examples.

Round 3 (task #42, L1-w19, 2026-11-17):

- `vintage.py`: telling real vintage, styling it, cleaning it, vintage vs retro, labels, eras, "is it worth
  it". Each needs its ask plus "vintage"/"retro" and a clothes word; a plain "most popular vintage" keeps the
  `fashion.vintage` topic tip (dev 0.90). This moved one val prompt from the topic tip: val +0.11.
- `inspiration.py`: where to find inspiration, a signature style, style quizzes, outfit formulas for "inspiration
  for my wardrobe", seasonal wardrobe ideas (trend asks stay with trends, which score higher), and
  `fashion.inspiration.personal`, which answers by the detail after "I'm trying to find my personal style" (looks
  good on me, comfortable, as a man, basics, work, describing it) and returns "" otherwise, so the topic tip still
  answers "not sure where to start".
- `care_items.py`: care for about 30 items ("take care of", "look after", "maintain", "clean", "wash"), at weight
  -0.15 so care.py's job-specific entries win. Buying guides step aside for care and styling asks (`NOT_BUYING`).
- `weather_wear.py`: "Should I wear boots tomorrow?", "warm enough to wear a dress?": a rule of thumb per piece.
- Every occasion entry asks its own follow-up (or none for funerals, black tie, court, religious services): the
  topic questions asked "What's the occasion?" after the occasion was named, or a party planner's guest count.
  `accessory.for_outfit`: accessories and jewelry for a named outfit (colors_with only matched colors).
- Topics: `fashion.wear.general` (an area default, so specific topics rank above it) answers "what should I wear on
  a train / for errands"; the `fashion.general` tip starts from dressing for the situation, since its traffic is
  clothes-word asks with no better answer (val +0.095: a Transportation and a Weather prompt, 0 dev).
- Near-miss guards: the loungewear row keeps to home and bare asks (comfort.py answers hot, cold, walking, school,
  fall/spring, gardening); seasonal and weekend activity rows step aside for wardrobe words; art, music,
  instruments, history and safety gear ("wear a seatbelt") stay out of the fashion topics and the accessories row.
- Where val Fashion goes now (path ablations): occasion entries 5 (weddings, business attire), trend rows 6, list
  rows 8 (loungewear 3), other knowledge 3 or so, topic tips 1 (`fashion.personal_style`, about 0.5: a "personal
  style" ask with a detail none of the new branches match). Care, accessories, occasion follow-ups, weather wear,
  outfit inspiration and the comfort settings moved no val reply: they are for unseen prompts.
- Switching a path off and reading the better/worse split of changed val replies finds mis-served paths cheaply
  (topics, list rows, entry prefixes); stop at the path, since narrowing to a prompt's words overfits val.

Round 4 (task #42, L1-w20, 2026-11-17):

- New answers for unseen asks (none moved a dev or val reply): wedding guest colors by season and time of day
  (`fashion.occasion.wedding_colors`), wedding settings (courthouse, church, outdoor, fall, daytime), dressy casual,
  "what's appropriate" wedding asks (attire only; conduct words step aside); affordable picks per item
  (`fashion.buy.affordable`, which steps aside for sports and outdoor gear); men's trend rows
  (`pybot/trends/fashion_mens.py`, rank 3) and men's variants of the jeans, shoes, boots, accessories and swimwear
  lists; loungewear brands and trends, a shorts trend row (`pybot/trends/fashion_more.py`); brands by style and for
  men; trends for men and teens; personal-style and dress-better answers by situation; driving shoes, flight socks,
  cycling shorts and bike shoes (`gear_wear.py`).
- Near-miss guards: `meals.budget` needs a food word before "options" ("a new watch. Any cheap options?" got cheap
  meals); `home.declutter.minimalism` steps aside for outfits and brands; "dress" and "suit" as verbs no longer pick
  the dress and suit entries; the seasonal color lists step aside for cars, helmets, rooms, gardens, beauty, food and
  lights; the shorts and socks lists step aside for sports and flights.
- The one val gain: the shoe style list answered "What shoes should I wear <situation>?" and "best shoes for X". It
  now keeps style asks; purpose asks go to the comfort, occasion and gear entries or the area tip (Transportation
  val +1 reply).
- Ablations (rebase first, then compare `report --by-category` with `--main` by name): fashion trend rows help all 10
  val replies they serve; list rows serve about 8 (loungewear's 2 are noise-level); one occasion entry and
  `dress_better`'s default branch are each judged worse than the area tip on one val prompt. Situation, style,
  accessory and item branches for `dress_better` moved nothing, so that prompt is a plain ask; leave it.
- Hijacks outside this area, filed as tasks: sports `generic.live` answers apparel trend asks ("basketball shoes,
  what's popular right now?") with "I can't see live scores"; five fashion test routes now lose to weather,
  shopping, sports and walking modules.

Round 5 (task #79, L2-w27, 2026-11-17): item x aspect, nothing merged

- Built and measured, 10 evals: a wardrobe item x aspect module (what to pair it with, fit, how many, can I wear it
  to work or to a wedding, popular shapes, cuts and styles), brands for 28 more kinds, "popular colors" with no time
  cue from the trend rows' `colors`, snow and storm outfits, and a records guard for "most popular X right now".
  None changed a val reply, and the one dev reply that changed scored the same, so none could pass the gate: val's
  24 Fashion prompts don't ask these. Build them only alongside a real gain. Findings and the fixes that were
  written are in tasks #366 (records), #367 (Fashion misroutes) and #368 (weather wear).
- The worst finds are wrong-topic: "What are some popular shapes?" with glasses, an engagement ring, earrings, a bag
  or nails named gets math's 2D shapes; "popular fits" for jeans gets how jeans should fit; snow outfits get the
  shoveling tip.
- A "popular materials" entry that answered from buying.py's plain-item material cells cost 2 val replies. Those
  cells ignore the context (comfy pants at home got wool dress trousers, a gym tee got 100% cotton), and item words
  have other senses ("window shades", "frames"). Gate item cells on the context, and test the other senses.
- Bisect cheaply: switch one change off per eval after a rebase; unchanged replies are cached, so an eval that
  changes nothing takes under a minute even on a loaded machine.
- Task #681 (aspects once you own the thing): `hats_bags.py` (hat size when hats feel tight, storing,
  packing and reshaping hats, storing handbags), `fixes.py` (squeaky shoes, toe creases, heel slip,
  shrinking on purpose, gym-clothes smell, iron shine, preventing pit stains, stretch-jeans sizing,
  vintage sizes), `pairings.py` (shoes by dress color, boots with dresses or jeans, pocket square vs tie,
  tie bar, collar under a sweater, summer dresses into fall, sustainable fabrics, automatic watches,
  resort dinners, brands that look expensive, celebrity labels) and `angles.py` (watch water resistance
  and bands, tie width, suit buttons and storage, stretching shoes, scarves, leggings, joggers, whites,
  strapless bras, running shoes, loafers, jeans, zips, cocktail cover-ups, leather jackets, boot socks,
  K-pop, getting rid of clothes). Twin asks often say only "How do I fix it?" or "make them fit better":
  when the ask names a subject word (fit, size), put ask-side words in `any` and keep the situation in an
  `also` group, or an entry that touches the ask outranks yours. Sports (`running.skill`, 0.82, takes
  "joggers") and compare (`running vs walking`) need weight 0.2 to beat.
