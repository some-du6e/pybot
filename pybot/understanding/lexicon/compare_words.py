"""Chat-speak and misspellings of comparison words, so "whats the diff btwn X and Y" reads as
"what is the difference between X and Y" (used by the ask parser and modules/compare.py)."""

REPLACE = {
    "diff": "difference", "dif": "difference", "diffs": "differences", "difs": "differences",
    "difrence": "difference", "differance": "difference", "diffrences": "differences",
    "differnces": "differences", "diferences": "differences", "differances": "differences",
    "btwn": "between", "btwen": "between", "betwen": "between", "bewteen": "between",
    "betweem": "between", "beetween": "between", "betwee": "between",
    "comparision": "comparison", "comparsion": "comparison", "compair": "compare",
    "similiar": "similar", "simmilar": "similar", "similer": "similar",
    "vrs": "versus", "verus": "versus", "vesus": "versus",
}
