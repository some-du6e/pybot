"""How much a sport's ball (or puck) weighs, and a few one-line facts the aspect cells miss
("Why do golfers yell fore?"). Extension rows: "facts" regexes run on the ask once the sport is
named, and the weight asks need a weigh word next to the ball, so "Is bowling good for weight
loss?" and "How much does a golf ball cost?" stay with the cells."""

# "ball", "basketball", "softballs": any word ending in ball, or a puck.
_BALL = r"(\w*balls?|pucks?)"
_W = [r"how (much|heavy) (does|do) (a |an |the |my |your |one )?(\w+ ){0,2}" + _BALL + r" weigh",
      r"what (does|do) (a |an |the |my |your |one )?(\w+ ){0,2}" + _BALL + r" weigh",
      r"how heavy (is|are|should) (a |an |the |my |your |one )?(\w+ ){0,2}" + _BALL + r"\b",
      r"\b" + _BALL + r" (weigh|weighs|weight|weights)\b(?! (training|lifting|loss|gain|room|class|classes|program))",
      r"weight of (a |an |the |one )?(\w+ ){0,2}" + _BALL + r"\b",
      r"what (weight|pound|size and weight) (\w+ ){0,2}" + _BALL + r"\b",
      r"how (many|much) (grams|ounces|pounds|oz|kg) (is|are|does|do) (a |an |the )?(\w+ ){0,2}" + _BALL + r"\b"]

SPORTS = [
    {"id": "bowling", "facts": [
        (_W + [r"(what|which) (\w+ ){0,2}ball (should|do) i (use|get|pick|buy)"],
         "Bowling balls weigh from 6 to 16 pounds, and 16 is the most allowed. A good rule of thumb is about 10% of "
         "your body weight, so many adults bowl with 12 to 16 pounds, as long as you can swing it smoothly without "
         "straining your wrist.")]},
    {"id": "basketball", "facts": [
        (_W, "A regulation men's basketball, size 7, weighs about 22 ounces (620 g), and the women's size 6 is about "
             "20 ounces. Youth balls are smaller and lighter still.")]},
    {"id": "soccer", "facts": [
        (_W, "A full-size soccer ball, size 5, weighs 410 to 450 g (about 14 to 16 ounces) at kickoff. The size 4 and "
             "size 3 balls younger kids use are lighter.")]},
    {"id": "golf", "facts": [
        (_W, "A golf ball may weigh no more than 1.62 ounces (45.93 g) and must be at least 1.68 inches (42.67 mm) "
             "across under the rules of golf."),
        ([r"\bfore\b"],
         "Golfers shout \"Fore!\" to warn anyone in the path of a wayward shot to cover their head. The word most "
         "likely comes from \"before\" or from the forecaddie, who once walked ahead to watch where balls landed.")]},
    {"id": "baseball", "facts": [
        (_W, "A regulation baseball weighs 5 to 5.25 ounces (142 to 149 g) and measures 9 to 9.25 inches around, with "
             "a cork and rubber center under the stitched leather.")]},
    {"id": "softball", "facts": [
        (_W, "A standard 12-inch softball weighs about 6.25 to 7 ounces (177 to 198 g), and the 11-inch ball some youth "
             "leagues use is a little lighter.")]},
    {"id": "tennis", "facts": [
        (_W, "A tennis ball weighs 56 to 59.4 g, about 2 ounces, and is about 6.7 cm (2.6 inches) across.")]},
    {"id": "american_football", "facts": [
        (_W, "An NFL football weighs 14 to 15 ounces (about 400 to 425 g) and is about 11 inches long, and youth balls "
             "are smaller and lighter.")]},
    {"id": "hockey", "facts": [
        (_W, "An ice hockey puck weighs 5.5 to 6 ounces (156 to 170 g) and is 1 inch thick and 3 inches across. It's "
             "vulcanized rubber, frozen before games so it bounces less.")]},
    {"id": "volleyball", "facts": [
        (_W, "A volleyball weighs 260 to 280 g, about 9 to 10 ounces, and is 65 to 67 cm around. Beach volleyballs "
             "weigh the same but are slightly bigger and softer.")]},
    {"id": "cricket", "facts": [
        (_W, "A men's cricket ball weighs 155.9 to 163 g, about 5.5 to 5.75 ounces, and the women's ball is a little "
             "lighter at 140 to 151 g.")]},
    {"id": "table_tennis", "facts": [
        (_W, "A table tennis ball weighs just 2.7 g and is 40 mm across, made of hollow plastic.")]},
    {"id": "pool", "facts": [
        (_W, "A standard pool ball weighs about 5.5 to 6 ounces (156 to 170 g) and is 2.25 inches across, and the cue "
             "ball is usually the same size.")]},
    {"id": "rugby", "facts": [
        (_W, "A size 5 rugby ball weighs 410 to 460 g (about 14.5 to 16 ounces) and is 28 to 30 cm long.")]},
]
