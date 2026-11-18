"""Which drawing styles to try: "my digital art needs inspiration, what are some popular styles?",
"What kinds of drawing styles are there?". Painting styles and movements stay with
lists/hobbies.py (hobby.art_styles) and asks that name a painter with art_styles.py; asks about
what to wear stay with fashion (understanding/senses.py)."""

ENTRIES = [
    {"id": "hobbies.art_style_list.drawing",
     "any": ["style", "styles", "art style*", "drawing style*", "kinds of art", "types of art"],
     "also": [["digital", "procreate", "ipad", "photoshop", "krita", "clip studio", "drawing tablet", "wacom",
               "pixel*", "anime", "manga", "illustration*", "illustrate", "illustrating", "concept art",
               "character design*", "fan art", "comic", "comics", "cartoon*", "drawing", "drawings", "sketch*",
               "doodl*"],
              ["popular", "common", "different", "some", "main", "try", "types", "kinds", "which", "what are",
               "examples", "inspiration", "inspire*", "ideas", "list", "explore", "experiment*"]],
     "not": ["wear", "wearing", "outfit*", "clothes", "clothing", "dress", "dresses", "hair*", "makeup", "nail*",
             "tattoo*", "paint", "painting", "paintings", "painter*", "monet*", "van gogh*", "picasso*", "dali*",
             "bob ross*", "warhol*", "frida*", "rembrandt*", "movement", "movements", "history", "who drew",
             "kitchen", "living room", "bedroom", "decor", "furniture", "garden", "cooking", "parenting",
             "learning style*", "writing", "dance", "swimming", "music", "band", "fighting", "font*"],
     "answers": ["Popular styles to try are realism, anime and manga, cartoon and comic styles, chibi, pixel art, "
                 "low-poly and flat vector illustration, line art, and painterly concept art. For inspiration, "
                 "browse ArtStation, Pinterest or Instagram, save pieces you love and copy two or three artists "
                 "for practice; your own style grows out of that mix."],
     "ask": ""},
]
