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
- `pybot/knowledge/lists/fashion.py` (examples module, 0.62 to 0.72): "popular X" lists of
  styles, brands and colors.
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
