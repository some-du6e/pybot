"""More fashion item rows: comfy clothes for home and shorts. "I'm looking for comfortable clothes to wear at
home. What's popular right now?" gets lounge sets, not the runway looks of fashion.overall, and "I'm looking for a
new pair of shorts. What's in style?" gets shorts."""

TRENDS = [
    {"id": "fashion.loungewear", "rank": 2,
     "any": ["loungewear", "lounge wear", "lounge set*", "comfortable clothes", "comfy clothes", "cozy clothes",
             "clothes to wear at home", "clothes for home", "clothes for lounging", "comfortable outfit*",
             "comfy outfit*", "house clothes"],
     # Workouts, work, travel and pregnancy have answers of their own (activewear, comfort.py, maternity).
     "not": ["exercis*", "workout*", "work out", "working out", "gym", "running", "yoga", "hik*", "sport*",
             "to work", "for work", "at work", "office", "job", "pregnan*", "maternity", "travel*", "flight",
             "plane", "school"],
     "answer": "Lately the big loungewear looks are matching knit and waffle-knit sets, wide-leg or straight "
               "sweatpants instead of tight joggers, oversized crewnecks and hoodies, soft ribbed tanks and tees, and "
               "cozy cardigans, in cream, oatmeal, heather gray, sage and mocha. Skims, Aerie, Lululemon and Uniqlo "
               "are popular picks.",
     "colors": "Lately the big loungewear colors are cream, oatmeal and heather gray, with soft sage, mocha, dusty "
               "blue and blush, often as a matching set in one color. A cream or gray set goes with everything."},

    {"id": "fashion.shorts", "rank": 2,
     "any": ["shorts", "jorts", "bermuda shorts", "bermudas", "chino shorts", "denim shorts", "cutoffs"],
     "not": ["youtube", "video*", "short film*", "swim shorts", "board shorts", "boxer shorts", "boxers",
             "bike shorts", "running shorts", "basketball shorts"],
     "answer": "Lately shorts are longer and looser: relaxed chino and pleated shorts, Bermudas that end just above "
               "the knee, baggy denim jorts, and linen drawstring shorts for summer, with bike shorts and nylon "
               "running shorts for a sporty look. A relaxed khaki or denim pair with a tucked-in tee looks current.",
     "colors": "Lately the big shorts colors are khaki, stone and cream, light-wash denim, olive and navy, with soft "
               "pastels and stripes for linen pairs. Khaki and light denim go with almost every top."},
]
