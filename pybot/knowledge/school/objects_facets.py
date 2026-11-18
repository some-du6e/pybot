"""Everyday objects: the second questions people ask once they know what a thing is for (which
plunger, why a microwave sparks, what pencil 'lead' and HB are, claw hammer vs mallet, Phillips
vs flathead, how a toaster knows when to stop, why egg cartons are bumpy)."""

ENTRIES = [
    {"id": "school.objects.plunger_types",
     "any": ["flange", "flanged", "flange plunger*", "cup plunger*", "flat plunger*", "accordion plunger*",
             "sink plunger*", "toilet plunger*", "regular plunger*", "normal plunger*", "kinds of plunger*",
             "types of plunger*", "different plunger*", "two plungers", "plunger with a", "which plunger"],
     "also": [["plunger*"]],
     "answers": ["Yes. A flange plunger has an extra soft rubber sleeve that folds out of the cup and fits into a "
                 "toilet's curved drain, so it seals and pushes water through. A plain cup plunger has a flat rim "
                 "that seals best on flat surfaces, like sinks, tubs and shower drains. Keep the flange one for the "
                 "toilet and the cup one for everything else."],
     "ask": "", "weight": 0.05},
    {"id": "school.objects.microwave_sparks",
     "any": ["spark*", "arcing", "arcs", "crackl*", "flash*", "lightning", "little lights"],
     "also": [["microwave*"]],
     "not": ["microwave popcorn", "radiation"],
     "answers": ["Sparks usually mean metal is in there: foil, a twist tie, a fork, or a plate or mug with gold or "
                 "silver trim, since the microwaves make electric charge pile up on thin metal edges until it "
                 "jumps. If nothing metal is inside, the small cover panel on the inner wall may be burned or "
                 "caked with food. Stop it right away, since arcing can damage the oven or start a fire, and don't "
                 "use it again until that's sorted."],
     "ask": "", "weight": 0.1},
    {"id": "school.objects.metal_in_microwave",
     "any": ["can i put", "can you put", "safe to put", "okay to put", "ok to put", "fine to put", "safe to use",
             "safe to microwave", "microwave safe", "allowed in", "go in the microwave", "goes in the microwave"],
     "also": [["foil", "aluminum", "aluminium", "tin foil", "metal", "metals", "fork", "spoon", "steel",
               "stainless"], ["microwave*"]],
     "answers": ["Mostly no. Crumpled foil, forks, twist ties and dishes with gold or silver trim can spark and "
                 "even start a fire, because the microwaves make charge pile up on thin metal edges. Small, smooth "
                 "pieces of foil used to shield chicken wings or the edges of a dish are okay if they stay well "
                 "away from the walls, and a metal rack that came with the oven is safe to use."],
     "ask": ""},
    {"id": "school.objects.pencil_lead",
     "any": ["pencil lead", "lead pencil*", "lead in pencil*", "lead in a pencil", "lead in my pencil",
             "made of lead", "real lead", "actual lead", "lead poison*", "graphite", "pencil leads", "called lead",
             "no lead"],
     "also": [["pencil*", "graphite"]],
     "answers": ["Pencil 'lead' has no lead in it: it's graphite, a soft form of carbon, mixed with clay and baked "
                 "hard. The name stuck from the 1500s, when people who found a big graphite deposit at Borrowdale "
                 "in England thought it was a kind of lead. So chewing a pencil or getting poked by one won't give "
                 "you lead poisoning."],
     "ask": ""},
    {"id": "school.objects.pencil_grades",
     "any": ["hb", "2b", "4b", "6b", "8b", "2h", "4h", "number 2 pencil*", "no 2 pencil*", "2 pencil", "2 pencils",
             "pencil grade*", "grades of pencil*", "pencil hardness", "letters on a pencil", "letters on pencil*",
             "numbers on pencil*", "number on a pencil", "number on my pencil", "h and b"],
     "also": [["pencil*", "graphite", "lead", "sketch*", "drawing"]],
     "answers": ["HB is the middle of the pencil hardness scale: H stands for hard and B for black. H pencils (2H, "
                 "4H) have more clay, so they're harder and draw light, fine lines for technical drawing, while B "
                 "pencils (2B up to 9B) have more graphite, so they're softer and darker for sketching and "
                 "shading. The US 'number 2' pencil is about the same as HB."],
     "ask": ""},
    {"id": "school.objects.pencil_yellow",
     "any": ["yellow"],
     "also": [["pencil", "pencils"]],
     "answers": ["Mostly marketing from the 1890s. The Koh-i-Noor company painted its top pencils yellow, a color "
                 "linked with Chinese royalty, to show off their fine graphite from near the Chinese border, and "
                 "other makers copied the look so their pencils would seem just as good. Yellow became the "
                 "standard for a basic school pencil, and most American pencils are still yellow."],
     "ask": ""},
    {"id": "school.objects.pencil_eraser",
     "any": ["invent*", "who made", "who came up", "first"],
     "also": [["eraser", "erasers", "rubber on the end", "rubber on top"], ["pencil", "pencils"]],
     "answers": ["Hymen Lipman, a Philadelphia stationer, patented the pencil with an eraser attached to the end in "
                 "1858. He sold the patent for a fortune, but in 1875 the US Supreme Court threw it out, ruling "
                 "that sticking two existing things together wasn't a new invention."],
     "ask": ""},
    {"id": "school.objects.hammer_types",
     "any": ["mallet*", "claw hammer*", "sledgehammer*", "sledge hammer*", "ball peen*", "types of hammer*",
             "kinds of hammer*", "different hammer*", "rubber hammer*"],
     "answers": ["A claw hammer has a steel head for driving nails and a split claw on the back for pulling them "
                 "out. A rubber or wooden mallet has a wider, softer head that won't dent or mark what it hits, so "
                 "it's for tapping furniture joints together, setting tiles, driving tent stakes or striking a "
                 "chisel. A sledgehammer is the heavy, long-handled kind for breaking concrete or driving posts."],
     "ask": ""},
    {"id": "school.objects.screwdriver_types",
     "any": ["phillips", "flathead*", "flat head*", "flat blade*", "slotted", "cross head*", "torx", "star bit*",
             "types of screwdriver*", "kinds of screwdriver*", "different screwdriver*"],
     "also": [["screwdriver*", "screw", "screws", "screw head*", "bit", "bits", "head", "heads"]],
     "answers": ["It's the tip. A flathead, or slotted, screwdriver has a single flat blade for screws with one "
                 "straight slot, while a Phillips has a pointed cross for screws with a cross-shaped recess. The "
                 "Phillips design from the 1930s centers itself and grips better, which is why it's used on most "
                 "furniture, electronics and power drills; flatheads still show up on old hardware and outlet "
                 "covers. Match the tip size to the screw so you don't strip it."],
     "ask": ""},
    {"id": "school.objects.toaster_timer",
     "any": ["know when", "knows when", "know to pop", "knows to pop", "pop up", "pops up", "popping up", "popped up", "timer", "when it is done", "when to stop",
             "shut off", "shuts off", "turn off", "turns off", "browning dial", "dial", "settings", "setting"],
     "also": [["toaster", "toasters"]],
     "not": ["toaster oven*", "plugged in", "plug", "crumb*", "clean*", "fire"],
     "answers": ["Most toasters don't sense the bread at all: the dial sets a timer, an electronic circuit or, in "
                 "older models, a metal strip that bends as it heats. When time runs out it releases the catch "
                 "holding the lever down, a spring pops the bread up and the power cuts off. That's why a second "
                 "batch in an already hot toaster comes out darker."],
     "ask": ""},
    {"id": "school.objects.toaster_plugged_in",
     "any": ["plugged in", "leave it plugged", "unplug*", "fire", "fires", "crumb*", "safe"],
     "also": [["toaster", "toasters"]],
     "not": ["toaster oven*"],
     "answers": ["It's generally fine when it's switched off, but unplugging it is a cheap habit that removes the "
                 "small fire risk from a fault or a stuck lever, and you should always unplug it before shaking out "
                 "crumbs or fishing out stuck bread. Empty the crumb tray every week or two, since built-up crumbs "
                 "are the usual cause of toaster fires."],
     "ask": ""},
    {"id": "school.objects.egg_carton_shape",
     "any": ["shape*", "shaped", "bump*", "bumpy", "cups", "design*", "made of", "why are", "why do", "why does",
             "how do", "protect*"],
     "also": [["egg carton*", "egg box*", "egg crate*", "egg tray*"]],
     "not": ["recycl*", "compost*", "craft*"],
     "answers": ["Each egg sits in its own cup so the eggs can't knock into each other, and the curved walls and "
                 "peaks spread a bump across the whole carton instead of onto one shell. Most are molded from "
                 "recycled paper pulp or foam, which cushions the eggs and lets the cartons stack without "
                 "crushing them."],
     "ask": ""},
    {"id": "school.objects.milk_carton_coating",
     "any": ["wax*", "coating", "coated", "lined", "lining", "plastic layer", "foil layer", "foil", "layers",
             "soggy", "leak*", "made of"],
     "also": [["milk carton*", "juice carton*", "cartons", "carton", "juice box*", "tetra pak*"]],
     "not": ["recycl*", "egg carton*"],
     "answers": ["That slick layer is a thin coat of plastic, polyethylene, on both sides of the paperboard, so "
                 "the milk can't soak in and the carton doesn't go soggy or leak; older cartons used paraffin wax. "
                 "Shelf-stable cartons like Tetra Paks add a layer of aluminum foil too, to keep out light and air "
                 "so the milk or juice lasts for months unopened."],
     "ask": ""},
]
