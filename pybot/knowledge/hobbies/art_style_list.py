"""Which art styles to try: "my digital art needs inspiration, what are some popular styles?",
"What kinds of drawing styles are there?". Asks that name a painter or a movement go to
art_styles.py; asks about what to wear stay with fashion (understanding/senses.py)."""

ENTRIES = [
    {"id": "hobbies.art_style_list.popular",
     "any": ["style", "styles", "art style*", "drawing style*", "painting style*", "kinds of art", "types of art"],
     "also": [["art", "artwork", "digital art", "drawing", "drawings", "draw", "painting", "paintings", "paint",
               "illustration*", "illustrate", "sketch*", "artist", "artists", "procreate"],
              ["popular", "common", "different", "some", "main", "try", "types", "kinds", "which", "what are",
               "examples", "inspiration", "inspire*", "ideas", "list", "explore", "experiment*"]],
     "not": ["wear", "wearing", "outfit*", "clothes", "clothing", "dress", "dresses", "hair*", "makeup", "nail*",
             "tattoo*", "van gogh", "picasso", "monet", "dali", "bob ross", "warhol", "frida", "rembrandt",
             "impressionis*", "cubis*", "surreal*", "movement", "movements", "history", "who painted",
             "kitchen", "living room", "bedroom", "decor", "furniture", "house", "home", "garden", "cooking",
             "parenting", "learning style*", "writing", "dance", "swimming", "music", "band", "fighting"],
     "answers": ["Popular styles to try are realism, impressionism with loose, visible brushstrokes, pop art, anime "
                 "and manga, cartoon and comic styles, watercolor looks, pixel art, low-poly and flat vector "
                 "illustration, and painterly concept art. For inspiration, browse ArtStation, Pinterest or "
                 "Instagram, save pieces you love and copy two or three artists for practice; your own style "
                 "grows out of that mix."],
     "ask": ""},
]
