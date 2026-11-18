"""Shapes beyond their definitions: why buildings are mostly rectangles, why builders use
arches, triangles and domes, organic shapes, shape versus form and negative space in art,
which shapes tessellate, and M. C. Escher. Plain definitions ("What is a hexagon?") stay
in the glossary (pybot/glossary/maths.py)."""

_BUILD = ["building", "buildings", "architecture", "architect", "architects", "construction", "houses",
          "skyscraper", "skyscrapers", "builders", "builder", "bridge", "bridges", "cathedral", "cathedrals",
          "structure", "structures", "built"]
_BODY_NOT = ["body shape", "in shape", "get in shape", "stay in shape", "shape up", "out of shape", "good shape",
             "bad shape", "face shape", "my shape"]

ENTRIES = [
    {"id": "school.shapes.buildings_common",
     "any": ["shape", "shapes", "rectangle", "rectangles", "rectangular", "boxy", "box shaped"],
     "also": [_BUILD + ["rooms", "room"]],
     "not": _BODY_NOT + ["arch", "arches", "triangle*", "dome", "domes", "hexagon*", "tessellat*", "cake", "pool",
                         "rug", "table", "garden", "tile*", "roof", "roofs", "pentagon", "what shape is",
                         "which shape is", "best shape for", "what shape should"],
     "answers": ["Rectangles, by a long way. Walls, rooms, doors, windows and bricks with square corners fit "
                 "side by side and stack floor on floor with no wasted space, and they're the easiest to build, "
                 "measure and furnish. Triangles come next, hidden inside roof trusses and bridges because "
                 "they don't bend out of shape, and arches and domes let stone or concrete span wide open "
                 "spaces."]},
    {"id": "school.shapes.arches",
     "any": ["arch", "arches", "archway", "archways", "arched"],
     "also": [_BUILD + ["why", "strong", "strength", "stone", "weight", "hold up", "support", "roman", "romans",
                        "gothic", "doorway", "doorways"]],
     "not": ["foot", "feet", "fallen arches", "arch support*", "shoe", "shoes", "insole*", "golden arches",
             "mcdonald*", "eyebrow*", "brow", "brows", "my back", "your back", "yoga", "cat", "flat feet"],
     "answers": ["An arch turns the weight bearing down on it into a squeeze that runs around the curve and "
                 "down into its two supports, so every stone is pressed against its neighbors instead of "
                 "being bent. Stone and brick shrug off squeezing but crack when stretched, which is why an "
                 "arch can span a doorway, a bridge or a cathedral where a flat stone beam would snap. The "
                 "Romans used round arches everywhere, and the pointed Gothic arch sends even more of the load "
                 "straight down, letting walls rise higher around bigger windows."]},
    {"id": "school.shapes.triangles",
     "any": ["triangle", "triangles", "triangular", "truss", "trusses"],
     "also": [_BUILD + ["roof", "roofs", "strong", "strongest", "strength", "rigid", "sturdy", "tower", "towers",
                        "crane", "cranes", "engineer*", "bike frame*", "eiffel"]],
     "not": ["love triangle", "bermuda", "instrument", "pizza", "sandwich*", "warning", "yoga", "pose",
             "tessellat*", "tile*"],
     "answers": ["A triangle is the one simple shape you can't push out of shape without changing the length "
                 "of a side. Press on the corner of a square frame and it folds flat into a diamond, but a "
                 "triangle stays put. That rigidity is why bridges, roof trusses, cranes, power-line towers, "
                 "bike frames and the Eiffel Tower are built from triangles: they give a lot of strength for "
                 "very little material."]},
    {"id": "school.shapes.domes",
     "any": ["dome", "domes", "domed"],
     "also": [_BUILD + ["strong", "strength", "why", "hold up", "stand", "last", "weight", "pantheon", "igloo*"]],
     "not": ["tent*", "camera*", "dome light", "thunderdome", "stadium", "snow globe", "terrarium"],
     "answers": ["A dome is an arch spun all the way around, so the load spreads evenly down and outward in "
                 "every direction and the whole shell is squeezed together, which stone and concrete handle "
                 "superbly. That's how a dome can roof a huge hall with no columns inside: Rome's Pantheon, "
                 "made of unreinforced concrete almost 1,900 years ago, is still the biggest of its kind. "
                 "Igloos and eggshells are strong for the same reason."]},
    {"id": "school.shapes.organic",
     "any": ["organic shape", "organic shapes", "organic form", "organic forms", "freeform shape*",
             "free form shape*", "biomorphic", "natural shapes", "shapes in nature", "shape in nature",
             "shapes found in nature", "shapes from nature", "nature shapes"],
     "weight": 0.15,
     "answers": ["Organic shapes are the irregular, flowing shapes of nature: leaves, clouds, puddles, pebbles, "
                 "animals and people, with curvy, uneven edges and no exact measurements. Geometric shapes, "
                 "like circles, squares and triangles, are regular and precise. So 'more organic shapes' means "
                 "looser, more natural outlines: draw from real plants and objects, and let your lines wobble "
                 "and curve instead of using a ruler."]},
    {"id": "school.shapes.shape_vs_form",
     "any": ["shape and form", "form and shape", "shape vs form", "shape versus form", "form vs shape",
             "shapes and forms", "forms and shapes"],
     "weight": 0.15,
     "answers": ["In art, a shape is flat: it has only height and width, like a circle drawn on paper. A form is "
                 "three-dimensional, with depth and volume, like a sphere, a cube or a sculpture. In a drawing "
                 "you turn a shape into a form with light, shadow and perspective, so a circle with shading "
                 "on one side becomes a ball."]},
    {"id": "school.shapes.negative_space",
     "any": ["negative space", "positive space", "negative shapes", "positive and negative space"],
     "weight": 0.15,
     "answers": ["Negative space is the empty area around and between the subjects of a picture, and positive "
                 "space is the subjects themselves. Artists use the empty part on purpose: the gaps make shapes "
                 "of their own, like the classic vase that also looks like two faces, or the arrow tucked "
                 "between the E and x of the FedEx logo, and leaving plenty of it makes a design feel calm "
                 "and uncluttered."]},
    {"id": "school.shapes.which_tessellate",
     "any": ["tessellate", "tessellates", "tessellating", "tessellation", "tessellations", "tile a floor", "tile the floor", "tile a plane",
             "tile without gaps", "fit together without gaps", "fit together with no gaps", "no gaps"],
     "also": [["shape", "shapes", "which", "polygon", "polygons", "hexagon*", "pentagon*", "circle", "circles",
               "octagon*", "triangle*", "squares", "what else", "by themselves", "on their own"]],
     "not": ["grout", "tiler", "contractor", "cost", "bathroom", "kitchen", "backsplash", "puzzle piece*"],
     "answers": ["Only three regular shapes tile a flat surface all by themselves: equilateral triangles, "
                 "squares and regular hexagons, because their corner angles (60, 90 and 120 degrees) add up to "
                 "exactly 360 where they meet. Any triangle or any four-sided shape will tessellate too, and so "
                 "will 15 known kinds of pentagon, but regular pentagons, octagons and circles leave gaps; "
                 "octagons only work with small squares filling the holes, as on many bathroom floors."]},
    {"id": "school.shapes.escher",
     "any": ["escher", "m c escher", "mc escher"],
     "weight": 0.15,
     "answers": ["M. C. Escher (1898 to 1972) was a Dutch artist famous for mind-bending prints: tessellations of "
                 "interlocking lizards, birds and fish that morph into one another, impossible buildings like "
                 "the never-ending staircases of Relativity and Ascending and Descending, and Drawing Hands, "
                 "where two hands draw each other. He had no maths training, but worked out the geometry of "
                 "tiling by studying the Moorish tiles of the Alhambra in Spain."]},
]
