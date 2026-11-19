"""Everyday objects, round 2 (task #789): the household tools, kitchen gadgets and school supplies
people find, inherit or get sent to buy, and the second questions about them (how an eraser works,
what an Allen key or a level is for, why a toaster smells, the bagel button, plastic in the
microwave, foil's shiny side, why pencils are six-sided, who invented the pencil and the clock),
plus the simple machines people meet at home (ramps, seesaws, long wrenches, wedges)."""

ENTRIES = [
    {"id": "school.objects.eraser_how",
     "any": ["eraser", "erasers", "rubber eraser*", "pencil eraser*"],
     "also": [["work", "works", "working", "erase", "erases", "remove", "removes", "get rid", "gets rid", "rub out",
               "rubs out", "lift", "lifts", "pick up", "picks up", "take off", "takes off", "disappear*",
               "how does", "how do", "why does", "why do"]],
     "not": ["invent*", "who made", "who came up", "pink", "magic eraser*", "melamine", "best eraser*",
             "buy", "recommend*", "smudg*", "streak*", "ripping", "tearing", "tears the paper"],
     "answers": ["Pencil marks are tiny flakes of graphite resting on the paper's fibers, and an eraser's rubber "
                 "or vinyl is stickier to graphite than the paper is. Rubbing pulls the flakes off, and the eraser "
                 "wears away into crumbs that carry the graphite with them. Ink soaks into the fibers instead, "
                 "which is why an ordinary eraser can't remove pen."],
     "ask": ""},
    {"id": "school.objects.allen_key",
     "any": ["allen key*", "allen wrench*", "hex key*", "hex wrench*", "l shaped tool*", "l shaped metal",
             "l shaped key*", "l shaped wrench*", "l shaped thing*", "l shaped piece*", "little l shaped",
             "small l shaped", "hexagon key*", "six sided key*", "hexagonal key*"],
     "answers": ["That's an Allen key, also called a hex key: a small L-shaped bar with a six-sided tip that fits "
                 "screws and bolts with a hexagonal hole in the head. It comes with flat-pack furniture, bikes and "
                 "faucets. Use the long arm as a handle for extra turning force and the short end for tight spots, "
                 "and push it all the way in so you don't round out the hole."],
     "ask": "", "weight": 0.1},
    {"id": "school.objects.spirit_level",
     "any": ["spirit level*", "bubble level*", "torpedo level*", "laser level*", "carpenter level*",
             "carpenters level*", "level tool*", "bubble in a tube", "bubble in the tube", "bubble inside a tube",
             "bubble in a little tube", "bubble in liquid", "bubble in some liquid", "a level used for",
             "is a level for", "a level is for", "use a level", "using a level", "a level work", "a level do",
             "does a level", "a level for hanging"],
     "not": ["a levels", "a level exam*", "a level student*", "a level result*", "a level subject*", "gcse*",
             "sea level", "level up", "noise level", "skill level", "video game*", "university", "college"],
     "answers": ["A level, or spirit level, shows whether something is perfectly horizontal or vertical. It holds "
                 "a small vial of liquid with an air bubble, and when the bubble sits exactly between the two "
                 "lines, the surface is level. Use it to hang shelves, pictures and curtain rods straight, check "
                 "a fence post is upright, or set a washing machine so it doesn't rock."],
     "ask": ""},
    {"id": "school.objects.stud_finder",
     "any": ["stud finder*", "stud sensor*", "stud detector*", "find a stud", "find the stud*", "find studs",
             "finding studs", "finding a stud", "locate a stud", "locate studs", "wall stud*", "into a stud",
             "hit a stud"],
     "not": ["without a stud finder", "no stud finder", "do not have a stud finder", "earring*", "dating"],
     "answers": ["A stud finder is a handheld scanner that finds the wooden or metal studs, the upright beams "
                 "behind drywall. Most sense the change in density as you slide them along the wall and beep at a "
                 "stud's edge, while magnetic ones find the nails or screws in it. Studs are usually 16 inches "
                 "(40 cm) apart, and screwing into one is the secure way to hang a TV, a heavy mirror or shelves."],
     "ask": "", "weight": 0.1},
    {"id": "school.objects.stud_without_finder",
     "any": ["without a stud finder", "no stud finder", "do not have a stud finder", "without using a stud finder",
             "find a stud without", "find studs without", "find the studs without"],
     "answers": ["Knock along the wall: it sounds hollow between studs and duller over one. Outlets and light "
                 "switches are usually fixed to the side of a stud, and studs sit about 16 inches (40 cm) apart, "
                 "so measure along from there or from a corner. A strong magnet slid over the wall sticks to the "
                 "drywall screws in a stud, and a small test nail where it will be hidden confirms it."],
     "ask": ""},
    {"id": "school.objects.toaster_smell",
     "any": ["smell*", "smok*", "fumes", "odor*", "odour*", "stink*", "stench"],
     "also": [["toaster*"]],
     "not": ["toaster oven*", "toaster strudel*"],
     "answers": ["Usually it's old crumbs charring on the hot elements. Unplug it, let it cool, empty the crumb "
                 "tray, then turn the toaster upside down over the sink and tap out the rest; a dry pastry brush "
                 "gets the bits stuck inside. A brand-new toaster can smell for its first few uses while the "
                 "factory coating burns off. If it still smells after cleaning, or you see sparks or melted "
                 "plastic, stop using it."],
     "ask": ""},
    {"id": "school.objects.toaster_bagel",
     "any": ["bagel button*", "bagel setting*", "bagel mode", "bagel function", "bagel option", "bagel feature",
             "bagel lever", "bagel switch", "defrost button", "defrost setting", "reheat button",
             "reheat setting", "buttons on my toaster", "buttons on the toaster", "buttons on a toaster"],
     "answers": ["The bagel setting heats only the inner side of each slot, or turns the outer side down, so the "
                 "cut face gets crisp while the rounded crust just warms through. Put the halves in with the cut "
                 "sides facing the middle of the toaster. Defrost adds extra time for frozen bread, and reheat "
                 "gives cold toast a quick warm-up without more browning."],
     "ask": "", "weight": 0.1},
    {"id": "school.objects.toaster_uneven",
     "any": ["one side", "uneven*", "only half", "half of the", "one slot", "one of the slots", "patchy",
             "toasts on one", "lighter on one", "darker on one", "burns one"],
     "also": [["toaster*"]],
     "not": ["toaster oven*", "bagel button*", "bagel setting*", "smell*", "smok*", "stay down", "staying down"],
     "answers": ["Uneven toast usually means one heating element has a broken or burned-out wire: push the lever "
                 "down with no bread in and look into the slots for a coil that stays dark. It can also be the "
                 "bagel setting left on, which heats only the inner side of each slot, crumbs piled against one "
                 "side, or thick, uneven slices. A dead element usually isn't worth repairing on a cheap toaster."],
     "ask": ""},
    {"id": "school.objects.toaster_lever",
     "any": ["will not stay down", "does not stay down", "not stay down", "not staying down", "keeps popping up",
             "pops right back up", "pops back up", "pops up right away", "lever will not", "lever does not",
             "stopped working", "not working", "does not work", "will not work", "not heating", "does not heat",
             "not getting hot", "not toasting", "does not toast", "will not toast", "stopped toasting"],
     "also": [["toaster*"]],
     "not": ["toaster oven*", "one side", "uneven*", "smell*", "smok*"],
     "answers": ["First check it's plugged into a working outlet: most toasters hold the lever down with an "
                 "electromagnet, so with no power it pops straight back up. Then unplug it and empty the crumb "
                 "tray, since crumbs can jam the latch or the carriage. If it still won't stay down or heat, the "
                 "latch or a heating element has failed, and on a cheap toaster a new one costs less than a repair."],
     "ask": ""},
    {"id": "school.objects.toaster_clean",
     "any": ["clean*", "crumb*", "wash*", "dishwasher", "gunk", "grime"],
     "also": [["toaster*"]],
     "not": ["toaster oven*", "smell*", "smok*", "leave it plugged", "left plugged", "stay plugged",
             "keep it plugged", "unplug it every", "unplug my toaster after", "unplug the toaster after"],
     "answers": ["Unplug it and let it cool, then slide out the crumb tray at the bottom and empty it. Turn the "
                 "toaster upside down over the sink or bin and shake it gently, and loosen stuck bits with a dry "
                 "pastry brush, never a knife or a fork. Wipe the outside with a damp cloth and a drop of dish "
                 "soap; never put it in water or the dishwasher."],
     "ask": ""},
    {"id": "school.objects.microwave_plastic",
     "any": ["plastic*", "tupperware", "takeout container*", "take out container*", "takeaway container*",
             "yogurt container*", "margarine tub*", "styrofoam", "polystyrene", "cling film", "cling wrap",
             "saran wrap", "bpa"],
     "also": [["microwave*"]],
     "not": ["recycl*", "microwave popcorn", "plastic surgery"],
     "answers": ["Only if it's labeled microwave-safe, usually with a wavy-lines symbol on the bottom. Other "
                 "plastics, like takeout tubs, yogurt and margarine containers and old scratched ones, can warp or "
                 "melt and leach chemicals such as BPA and phthalates into hot food, especially fatty or oily "
                 "food. Glass or ceramic is the safest choice, and don't let plastic wrap touch the food."],
     "ask": ""},
    {"id": "school.objects.foil_sides",
     "any": ["shiny side", "dull side", "shiny and dull", "dull and shiny", "matte side", "shiny and a dull",
             "shiny one side", "which side of the foil", "which side of foil", "which side of aluminum",
             "which side of tin foil", "side of the foil", "side of foil", "foil side", "two sides"],
     "also": [["foil", "aluminum", "aluminium", "tinfoil"]],
     "answers": ["It's just how foil is made: in the last rolling step two sheets go through the mill together, so "
                 "the sides touching the polished steel rollers come out shiny and the sides touching each other "
                 "come out dull. It makes almost no difference to cooking, so use either side. The exception is "
                 "non-stick foil, where the dull side is the coated one and should face the food."],
     "ask": ""},
    {"id": "school.objects.mechanical_pencil",
     "any": ["mechanical pencil*", "click pencil*", "propelling pencil*"],
     "also": [["regular", "normal", "wooden", "wood", "traditional", "difference", "better", "vs", "versus",
               "instead", "compared", "or a pencil", "or pencil*", "or a regular", "or a wooden"]],
     "answers": ["A mechanical pencil holds a thin stick of lead, usually 0.5 or 0.7 mm, that you click forward, so "
                 "it never needs sharpening and its line stays the same width, which suits writing, math and "
                 "technical drawing. A wooden pencil has a thicker core you sharpen, which is better for shading "
                 "and sketching. For bubble-sheet tests, a wooden number 2 (HB) pencil is the safe choice."],
     "ask": ""},
    {"id": "school.objects.hammer_thumb",
     "any": ["thumb", "thumbs", "finger", "fingers", "my hand", "your hand"],
     "also": [["hammer", "hammers", "hammering", "nail", "nails"],
              ["without", "avoid*", "not hit", "not to hit", "stop hitting", "keep hitting", "keep from",
               "protect*", "safely", "safe way", "hold the nail", "holding the nail", "hold a nail"]],
     "not": ["thumbnail*", "nail polish", "fingernail*", "toenail*", "nail art", "nail salon", "manicure",
             "my nails", "nail biting", "bite my nails", "hangnail*", "nail bed", "fungus", "ingrown",
             "hammer toe*", "hammertoe*", "swollen", "bruise*", "throbbing", "injur*", "broken", "bleed*",
             "blood*"],
     "answers": ["Hold the nail between your thumb and finger and tap it gently a few times until it stands up on "
                 "its own, then let go before you swing harder. Grip the hammer near the end of the handle, keep "
                 "your eye on the nail head and swing from the elbow. For small nails, hold them with needle-nose "
                 "pliers, a comb or a clothespin instead of your fingers."],
     "ask": ""},
    {"id": "school.objects.pencil_hexagon",
     "any": ["hexagon*", "six sided", "six sides", "6 sided", "6 sides", "shaped like that", "that shape",
             "not round", "round pencil*", "flat sides", "shape of a pencil", "shape of pencils",
             "pencils shaped", "pencil shaped"],
     "also": [["pencil", "pencils"]],
     "answers": ["Mostly so they don't roll off the desk: a six-sided pencil stops on a flat side, while a round "
                 "one keeps rolling. The flat sides are also comfortable to grip between your thumb and two "
                 "fingers, and hexagons waste less wood when they're cut from a block. Colored pencils are often "
                 "round because artists turn them as they draw."],
     "ask": ""},
    {"id": "school.inventors.pencil",
     "any": ["invent*", "who made the first", "who came up", "first pencil*", "history of the pencil",
             "history of pencils", "pencils come from", "where did pencils", "when were pencils",
             "when was the pencil", "how old is the pencil", "how old are pencils"],
     "also": [["pencil", "pencils"]],
     "not": ["eraser*", "rubber on", "mechanical", "sharpener*", "colored pencil*", "coloured pencil*", "crayon*"],
     "answers": ["No one person invented it. The pencil grew out of a huge deposit of pure graphite found at "
                 "Borrowdale in England in the mid-1500s: people first wrapped sticks of it in string, then in "
                 "wood. In 1795 the Frenchman Nicolas-Jacques Conté invented the modern lead, powdered graphite "
                 "mixed with clay and baked, which lets makers set how hard or dark a pencil writes."],
     "ask": ""},
    {"id": "school.inventors.clock",
     "any": ["invent*", "who made the first", "who came up", "first clock*", "history of clocks",
             "history of the clock", "first mechanical clock*", "when were clocks", "when was the clock",
             "how old are clocks"],
     "also": [["clock", "clocks"]],
     "not": ["alarm clock*", "body clock*", "biological clock*", "internal clock*", "cuckoo"],
     "answers": ["No one person invented the clock. Egyptians and Babylonians told time with sundials and water "
                 "clocks over 3,500 years ago, the first mechanical clocks, driven by falling weights, appeared "
                 "in European church towers around 1300, and Christiaan Huygens built the first accurate pendulum "
                 "clock in 1656. Quartz clocks followed in 1927 and atomic clocks, the most precise, in 1955."],
     "ask": ""},
    {"id": "school.time.units_origin",
     "any": ["minutes and hours", "hours and minutes", "seconds and minutes", "minutes and seconds",
             "hours minutes and seconds", "seconds minutes and hours", "hours and seconds"],
     "also": [["who", "why", "came up", "invent*", "decided", "origin*", "come from", "comes from", "history",
               "where did"]],
     "answers": ["We got them from two ancient peoples. The Egyptians split daytime and night into 12 parts each, "
                 "which gave us the 24-hour day, and the Babylonians, who counted in 60s, gave us 60 minutes in an "
                 "hour and 60 seconds in a minute. Sixty divides evenly by 2, 3, 4, 5, 6, 10, 12, 15, 20 and 30, "
                 "which makes halves, thirds and quarters of an hour easy."],
     "ask": ""},
    {"id": "school.machines.wedge_examples",
     "any": ["example*", "everyday", "around the house", "at home", "in real life", "daily life", "things that",
             "objects that", "list of", "kinds of wedge*", "types of wedge*"],
     "also": [["wedge", "wedges"]],
     "not": ["potato wedge*", "lemon wedge*", "lime wedge*", "wedge salad", "wedge heel*", "heel*", "sandal*",
             "shoe*", "golf", "sand wedge", "pitching wedge", "cheese", "hair", "haircut"],
     "answers": ["Knives, axes, chisels, nails, the blades of scissors, shovels, forks, zippers, doorstops and even "
                 "your front teeth are all wedges. Each is thick at one end and tapers to a thin edge, so pushing "
                 "it forward turns into a strong sideways force that splits, cuts or holds things apart: an axe "
                 "splits a log, and a doorstop jams under the door to hold it open."],
     "ask": ""},
    {"id": "school.machines.ramp_easier",
     "any": ["ramp", "ramps", "inclined plane*", "slope", "sloped", "incline"],
     "also": [["easier", "less force", "less effort", "less strength", "mechanical advantage", "why"],
              ["push*", "lift*", "rais*", "move", "moving", "roll*", "pull*", "carry*", "load", "heavy", "box",
               "boxes", "drag*", "advantage", "up a", "up the"]],
     "not": ["wheelchair ramp*", "skate*", "bike", "dog ramp*", "boat ramp*", "highway", "on ramp", "off ramp",
             "how long", "steep", "build", "building"],
     "answers": ["A ramp spreads the lift over a longer path, so you push with less force but for a longer "
                 "distance. Pushing a box up a 3-meter ramp onto a 1-meter-high truck bed takes only about a third "
                 "of the force of lifting it straight up, ignoring friction, though you move it three times as "
                 "far, so the work is about the same. That ratio, ramp length divided by height, is the ramp's "
                 "mechanical advantage: 3 here."],
     "ask": "", "weight": 0.1},
    {"id": "school.machines.seesaw",
     "any": ["seesaw", "seesaws", "see saw", "see saws", "teeter totter*"],
     "also": [["work", "works", "how", "balance*", "why", "lever", "simple machine*", "heavier", "lighter",
               "physics", "science", "fulcrum"]],
     "answers": ["A seesaw is a lever: the pivot in the middle is the fulcrum, and the riders take turns being the "
                 "load and the effort. It balances when each rider's weight times their distance from the middle "
                 "is the same on both sides, so a heavier rider sits closer to the center: a 40 kg rider 1 meter "
                 "out balances a 20 kg child 2 meters out."],
     "ask": ""},
    {"id": "school.machines.long_wrench",
     "any": ["longer wrench*", "long wrench*", "longer handle*", "long handle*", "longer bar", "longer lever*",
             "long lever*", "cheater bar*", "pipe over", "breaker bar*", "longer spanner*", "long spanner*",
             "extension on"],
     "also": [["easier", "less force", "less effort", "more force", "more power", "why", "help*", "loosen*",
               "turn*", "open*", "stuck"]],
     "not": ["broom*", "mop*", "shovel*", "golf", "racket*", "pan", "pans"],
     "answers": ["A longer handle gives you more leverage. The twisting force on a bolt, called torque, is your "
                 "push times its distance from the bolt, so doubling the handle length doubles the turning force "
                 "for the same effort. That's why mechanics slip a pipe over a wrench to break a stuck bolt, and "
                 "why door handles sit far from the hinges."],
     "ask": ""},
    {"id": "school.machines.project_ideas",
     "any": ["project*", "science fair", "build", "building", "homemade", "make a simple machine", "make one",
             "make my own", "make our own", "make a lever", "make an inclined plane", "make a model", "experiment*",
             "demonstrat*", "model of"],
     "also": [["simple machine", "simple machines", "compound machine*", "lever", "levers", "inclined plane*",
               "wheel and axle"]],
     "not": ["pulley*", "how do levers", "what is a lever", "what are levers", "types of levers",
             "classes of levers"],
     "answers": ["Easy ones that really work: a catapult from a ruler balanced on a pencil (a lever) that flings a "
                 "marshmallow, a ramp of books and a board where you pull a toy car up with a rubber band and "
                 "compare the stretch at different heights (an inclined plane), and a winch from a pencil pushed "
                 "through a cardboard box that winds up a string to lift a cup of coins (a wheel and axle). "
                 "Chaining them into a Rube Goldberg machine makes a great display."],
     "ask": ""},
]
