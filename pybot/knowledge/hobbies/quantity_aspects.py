"""How much yarn a first knitting or crochet project takes (task #942), asked on its own ("How many
skeins do I need for a scarf?") or after a first answer about knitting a scarf ("How much do I
need?", "How many skeins?"), which the contextual layer reads with the earlier message in front."""

YARN = ["yarn", "yarns", "skein", "skeins", "ball of yarn", "balls of yarn", "balls", "wool", "yards", "metres",
        "meters"]
PROJECT = ["scarf", "scarves", "cowl", "infinity scarf"]
NOT_MONEY = ["cost", "costs", "price", "spend", "budget", "expensive", "cheap", "pay", "charge", "sell", "selling"]

ENTRIES = [
    {"id": "hobbies.knitting.scarf_yarn_amount",
     "any": YARN + ["how much do i need", "how much will i need", "how much should i buy", "how much should i get",
                    "how much of it", "how many do i need"],
     "also": [["how much", "how many", "enough", "amount"], PROJECT,
              ["knit", "knits", "knitting", "knitted", "crochet", "crocheting", "crocheted", "yarn", "skein", "skeins",
               "make", "making"]],
     "not": NOT_MONEY + ["how many rows", "how many stitches", "cast on", "wear",
                         "wearing", "tie", "tying", "outfit"],
     "weight": 0.15,
     "ask": "",
     "answers": ["A simple adult scarf takes about 300 to 400 yards (275 to 365 m) of worsted-weight yarn, which is "
                 "usually 2 to 3 standard skeins, while a chunky scarf on big needles needs about 200 to 300 yards. "
                 "Check the yardage on the label, buy every skein from the same dye lot, and get one extra for a "
                 "long scarf or fringe."]},
]
