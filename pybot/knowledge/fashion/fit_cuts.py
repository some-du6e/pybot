"""What the fit names on labels mean (relaxed, regular, slim, straight, tapered and how they differ).
How a pair should fit you is fashion.fit.trousers; where to shop is shopping.where.clothes."""

_FITS = ["relaxed fit", "regular fit", "slim fit", "classic fit", "athletic fit", "tapered fit", "straight fit",
         "skinny fit", "loose fit", "modern fit", "tailored fit", "relaxed cut", "regular cut", "slim cut",
         "straight cut", "tapered cut", "athletic cut"]

ENTRIES = [
    {"id": "fashion.fit.cut_names",
     "any": _FITS,
     "also": [["difference", "vs", "versus", "or", "mean", "means", "meaning", "what is", "what does", "which",
               "better", "compare", "compared", "between", "should i get", "should i buy", "should i choose"]],
     "not": ["where can i", "where to", "where do i", "brand", "brands", "store", "stores", "shop", "shops"],
     "answers": ["Relaxed fit is cut roomier through the hips, seat and thighs, regular or classic fit sits close "
                 "without hugging, and slim fit is narrower all the way down, usually with a tapered leg or a "
                 "trimmer waist on shirts. Relaxed suits comfort and bigger thighs, regular is the easy everyday "
                 "middle, and slim gives a sharper, tailored look. Your size stays the same; only the cut changes."]},
]
