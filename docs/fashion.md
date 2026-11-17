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
  - `culture.py`: fashion weeks and capitals, the Met Gala, jeans history, what people wore in
    each decade (1920s to Y2K, Victorian), origins of classic pieces, fast fashion, national
    styles (Korean, Japanese, French, Italian, Scandinavian).
  - Also in `styling.py`: "how do I style X" for about 25 pieces (`_STYLE_PIECES`); in `fit.py`:
    frames for a face shape, maternity clothes; in `occasions.py`: cruises, golf, court, games,
    theme parks, family gatherings and meeting a partner's parents.
  - Dress codes answer for the gender asked: `fashion.occasion.business_gendered` (business,
    professional, business casual, smart casual "for men/women", beating the two-gender glossary
    definition) and men's and women's variants in the black tie, formal and cocktail answers.
- `fashion.item_brands` (lists): "what are some popular X brands" for 19 kinds of items gets
  brands, not the item's style list; it wins on its `also` group of brand words.
- `pybot/knowledge/lists/fashion.py` (examples module, 0.62 to 0.72): "popular X" lists of
  styles, brands and colors. The general and seasonal trend rows step aside when a message names
  an item that has its own row (`ITEM_ROWS`), so "a new backpack, any stylish options?" never gets
  a list of trending trousers.
- Glossary and compare tables: dress-code definitions, blazer vs suit.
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
