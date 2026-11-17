"""Shoe and accessory pairs that fashion.py and leisure.py lack: boots and booties, shawls and
scarves."""

PAIRS = [
    {"id": "clothes.boots_booties",
     "sides": [["boots", "boot", "regular boots", "tall boots"], ["booties", "bootie", "ankle booties"]],
     "not": ["baby", "babies", "newborn*", "infant*", "knit*", "crochet*"],
     "answer": "Booties are short boots that stop at or just above the ankle, usually dressier, often heeled and "
               "made for outfits, while boots covers every height from ankle to knee and beyond, including sturdy "
               "work, hiking and snow boots. Booties suit cropped jeans, skirts and dresses; taller boots add "
               "warmth and cover more leg."},
    {"id": "clothes.shawl_scarf",
     "sides": [["shawl", "shawls", "pashmina", "pashminas", "wrap", "wraps"], ["scarf", "scarves"]],
     "answer": "A scarf is a long, fairly narrow strip worn around the neck for warmth or style, while a shawl or "
               "pashmina is wider, often square or a broad rectangle, and drapes over the shoulders and arms. A "
               "shawl dresses up a sleeveless outfit at a wedding or dinner; a scarf is the everyday choice."},
]
