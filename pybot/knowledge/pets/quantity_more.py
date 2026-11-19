"""How often to replace all of a cat's litter (task #977), asked on its own or after scooping tips
("How often should I scoop?" -> "And how often should I change all of it?")."""

ENTRIES = [
    {"id": "pets.cat_litter.full_change",
     "any": ["litter", "litter box", "litter boxes", "litterbox", "litter tray", "litter trays"],
     "also": [["full change", "change all", "change the litter", "change the whole", "change it all", "replace all",
               "replace the litter", "dump", "dump all", "empty the whole", "empty it completely", "completely",
               "wash the box", "clean the whole box", "fresh litter", "how often should i change",
               "how often do i change", "how often to change", "new litter"]],
     "weight": 0.15,
     "ask": "",
     "answers": ["Empty the box completely and scrub it with mild soap and warm water every week or two if you use "
                 "clumping litter, or once a week with non-clumping, then refill it 2 to 3 inches deep. Scoop out "
                 "clumps daily in between."]},
]
