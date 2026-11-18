"""Simple machines beyond the definitions: lever classes, Archimedes, kinds of pulley, the work
trade-off, and "what simple machine is a doorknob / a knife / a ramp / a jar lid?" by object."""

# Words that say the ask is about simple machines; each object entry adds its own type's names.
_MACHINE = ["simple machine*", "kind of machine", "type of machine", "kind of simple", "type of simple"]


def _obj(kind, names, body):
    """Answer naming the object asked about: "Yes, a doorknob is a wheel and axle. <body>"."""
    order = sorted(names, key=len, reverse=True)

    def answer(turn, ctx):
        lead = ""
        for name in order:
            if (" " + name + " ") in turn.padded:
                lead = "%s %s." % (names[name], kind)
                break
        if not lead:
            lead = "That's %s." % kind
            return lead + " " + body
        if turn.qtype == "yesno":
            return "Yes, " + lead + " " + body
        return lead[0].upper() + lead[1:] + " " + body
    return answer


def _yes_no(yes, no, text):
    """Lead with "Yes," or "No," when the ask is a yes/no question, else start at the fact."""
    def answer(turn, ctx):
        if turn.qtype == "yesno":
            return (yes or no) + text
        return text[0].upper() + text[1:]
    return answer


_WORK = ("Work is force times distance, so a ramp, lever or pulley spreads the same job over a longer path with "
         "a smaller force: a ramp twice as long as it is high halves the force, but you walk twice as far. Friction "
         "means you actually put in a little more work than you get out.")


def _work(turn, ctx):
    """"Do simple machines reduce work?" gets a no; "Do they make work easier?" a yes, same reason."""
    if turn.has("easier") or turn.has("make it easier") or turn.has("help"):
        lead = "They make the job easier by trading force for distance, not by cutting the work itself. "
        return ("Yes. " + lead if turn.qtype == "yesno" else lead) + _WORK
    lead = "they don't cut the work itself, they trade force for distance. "
    return ("No, " + lead if turn.qtype == "yesno" else lead[0].upper() + lead[1:]) + _WORK


_WHEEL = {"doorknob": "a doorknob is", "doorknobs": "doorknobs are", "door knob": "a door knob is",
          "door handle": "a door handle is", "steering wheel": "a steering wheel is", "rolling pin": "a rolling pin is",
          "faucet": "a faucet handle is", "faucets": "faucet handles are", "ferris wheel": "a Ferris wheel is",
          "windmill": "a windmill is", "crank": "a crank is", "screwdriver": "a screwdriver is",
          "pencil sharpener": "a crank pencil sharpener is", "fishing reel": "a fishing reel is"}
_RAMP = {"ramp": "a ramp is", "ramps": "ramps are", "slide": "a slide is", "slides": "slides are",
         "stairs": "stairs are", "staircase": "a staircase is", "wheelchair ramp": "a wheelchair ramp is",
         "loading ramp": "a loading ramp is", "slope": "a slope is", "hill": "a hill is"}
_WEDGE = {"knife": "a knife is", "knives": "knives are", "axe": "an axe is", "ax": "an ax is", "chisel": "a chisel is",
          "doorstop": "a doorstop is", "door stop": "a door stop is", "nail": "a nail is", "nails": "nails are",
          "pizza cutter": "a pizza cutter's blade is", "teeth": "your front teeth are", "plow": "a plow is",
          "fork": "a fork is", "shovel blade": "a shovel blade is", "zipper": "a zipper's slider is"}
_LEVER = {"seesaw": "a seesaw is", "see saw": "a seesaw is", "crowbar": "a crowbar is",
          "bottle opener": "a bottle opener is", "tweezers": "tweezers are", "broom": "a broom is",
          "shovel": "a shovel is", "nutcracker": "a nutcracker is", "fishing rod": "a fishing rod is",
          "fishing pole": "a fishing pole is", "stapler": "a stapler is", "oar": "an oar is", "paddle": "a paddle is",
          "nail clippers": "nail clippers are", "tongs": "tongs are", "catapult": "a catapult is",
          "baseball bat": "a baseball bat is", "hammer": "a claw hammer pulling a nail is", "forearm": "your forearm is"}
_PULLEY = {"flagpole": "a flagpole rope is", "flag pole": "a flagpole rope is", "blinds": "window blinds are",
           "crane": "a crane is", "water well": "a water well bucket is", "wishing well": "a wishing well bucket is", "clothesline": "a pulley clothesline is",
           "elevator": "an elevator is", "garage door": "a garage door opener is", "sailboat": "a sailboat's rigging is"}
_SCREW = {"jar lid": "a jar lid is", "bottle cap": "a screw-on bottle cap is", "light bulb": "a light bulb's base is",
          "lightbulb": "a light bulb's base is", "bolt": "a bolt is", "bolts": "bolts are", "corkscrew": "a corkscrew is",
          "drill bit": "a drill bit is", "spiral staircase": "a spiral staircase is", "car jack": "a car jack is",
          "vise": "a vise is", "piano stool": "a spinning piano stool is"}

ENTRIES = [
    {"id": "school.machines.lever_classes",
     "any": ["classes of lever*", "class of lever*", "class lever*", "types of lever*", "kinds of lever*",
             "lever class*", "three classes", "3 classes", "first class", "second class", "third class",
             "three types", "three kinds", "3 types", "3 kinds"],
     "also": [["lever", "levers"]],
     "answers": ["It depends on what sits in the middle. A first-class lever has the fulcrum in the middle (a "
                 "seesaw, scissors, a crowbar), a second-class lever has the load in the middle (a wheelbarrow, a "
                 "nutcracker, a bottle opener), and a third-class lever has your effort in the middle (tweezers, a "
                 "broom, your own forearm). A handy memory trick: F, L, E for 1, 2, 3."],
     "ask": "", "weight": 0.1},
    {"id": "school.machines.archimedes_lever",
     "any": ["archimedes"],
     "also": [["lever", "levers", "leverage", "fulcrum", "simple machine*", "move the earth", "move the world"]],
     "answers": ["Archimedes, the Greek mathematician from Syracuse (about 287 to 212 BC), worked out the law of "
                 "the lever: a load and an effort balance when each one times its distance from the fulcrum is "
                 "equal, so a small push far from the pivot can lift a heavy weight close to it. That's why he "
                 "boasted, 'Give me a place to stand and I will move the Earth.'"],
     "ask": ""},
    {"id": "school.machines.archimedes",
     "any": ["archimedes"],
     "not": ["lever", "levers", "leverage", "fulcrum"],
     "answers": ["Archimedes was a Greek mathematician and inventor from Syracuse in Sicily, about 287 to 212 BC. "
                 "He explained how levers work, worked out that a floating object pushes aside its own weight in "
                 "water (supposedly shouting 'Eureka!' in his bath), estimated pi very closely, and gave his name "
                 "to the Archimedes screw, a spiral pump still used to lift water."],
     "ask": ""},
    {"id": "school.machines.pulley_types",
     "any": ["fixed pulley*", "movable pulley*", "moveable pulley*", "moving pulley*", "compound pulley*",
             "types of pulley*", "kinds of pulley*", "different pulley*", "pulley types", "single pulley",
             "block and tackle"],
     "answers": ["A fixed pulley is attached to a beam and only changes the direction of your pull, like a "
                 "flagpole rope: you pull down to raise the flag, with no force saved. A movable pulley hangs on "
                 "the load and rises with it, so two rope sections share the weight and you pull with half the "
                 "force but twice as much rope. A compound pulley, or block and tackle, combines both."],
     "ask": ""},
    {"id": "school.machines.work_tradeoff",
     "any": ["less work", "reduce work", "reduces work", "reducing work", "reduce the work", "reduces the work", "reducing the work", "save work", "saves work", "saving work", "save energy", "saves energy", "saving energy",
             "reduce the amount of work", "reduces the amount of work", "reducing the amount of work", "amount of work", "same work", "same amount of work", "trade off",
             "tradeoff", "free energy", "make work easier", "makes work easier", "making work easier", "makes it easier"],
     "also": [["simple machine*", "machines", "lever", "levers", "pulley*", "ramp", "ramps", "inclined plane*",
               "wheel and axle"]],
     "not": ["job", "jobs", "office", "boss", "coworker*", "washing machine*", "dishwasher*"],
     "answers": [_work],
     "ask": ""},
    {"id": "school.machines.screw_plane",
     "any": ["screw", "screws"],
     "also": [["inclined plane*", "ramp", "ramps", "simple machine*", "spiral*", "wrapped", "wraps"]],
     "not": ["screwdriver*", "screw up", "screwed up"],
     "answers": [_yes_no("Yes, ", "", "a screw is an inclined plane wrapped around a rod: unroll the thread and "
                         "you'd get a long, gentle ramp. Each turn moves the screw forward only a little, which is "
                         "why it can pull wood together or lift a heavy load with a small twisting force. Jar lids, "
                         "light bulbs, bolts and spiral staircases work the same way.")],
     "ask": ""},
    {"id": "school.machines.is_wheel_axle",
     "any": sorted(_WHEEL) + ["doorknob*", "door handles", "steering wheels", "rolling pins", "windmills", "cranks"],
     "also": [_MACHINE + ["wheel and axle", "wheel and axel"]],
     "answers": [_obj("a wheel and axle", _WHEEL,
                      "A wide wheel or handle is fixed to a thin rod that turns with it, so turning the big outer "
                      "part takes less force to turn the narrow axle. That's how a doorknob opens a stiff latch and "
                      "a steering wheel turns a car; screwdrivers, faucet handles and Ferris wheels work the same way.")],
     "ask": "", "weight": 0.15},
    {"id": "school.machines.is_inclined_plane",
     "any": sorted(_RAMP) + ["staircases", "wheelchair ramps"],
     "also": [_MACHINE + ["inclined plane*"]],
     "not": ["screw", "screws"],
     "answers": [_obj("an inclined plane, one of the six simple machines", _RAMP,
                      "Instead of lifting something straight up, you push it along a longer, gentler slope, so it "
                      "takes less force, though you move it farther. Slides, stairs, wheelchair ramps and zigzag "
                      "mountain roads all use the same idea.")],
     "ask": "", "weight": 0.15},
    {"id": "school.machines.is_wedge",
     "any": sorted(_WEDGE) + ["chisels", "axes", "doorstops", "plows", "forks"],
     "also": [_MACHINE + ["wedge", "wedges"]],
     "answers": [_obj("a wedge, one of the six simple machines", _WEDGE,
                      "Its two sloped faces meet at a thin edge, so a downward push turns into a sideways force that "
                      "splits or cuts things apart, and the thinner the edge, the less force it takes. Knives, axes, "
                      "chisels, nails and doorstops are all wedges.")],
     "ask": "", "weight": 0.15},
    {"id": "school.machines.is_lever",
     "any": sorted(_LEVER) + ["seesaws", "crowbars", "bottle openers", "brooms", "shovels", "nutcrackers",
                              "fishing rods", "staplers", "oars", "paddles", "hammers"],
     "also": [_MACHINE + ["lever", "levers"]],
     "not": ["wheelbarrow*", "scissors"],
     "answers": [_obj("a lever", _LEVER,
                      "A lever is a stiff bar that turns on a pivot called a fulcrum, and where the fulcrum, load and "
                      "effort sit sets its class: a seesaw or crowbar has the fulcrum in the middle, a bottle opener "
                      "the load in the middle, and tweezers, brooms and fishing rods your effort in the middle.")],
     "ask": "", "weight": 0.15},
    {"id": "school.machines.is_pulley",
     "any": sorted(_PULLEY) + ["flagpoles", "cranes", "elevators", "clotheslines"],
     "also": [_MACHINE + ["pulley", "pulleys"]],
     "answers": [_obj("a pulley", _PULLEY,
                      "A pulley is a grooved wheel with a rope or cable running over it. A single fixed pulley, like "
                      "the one at the top of a flagpole, lets you pull down to lift up, and cranes and elevators "
                      "combine several pulleys so a motor can lift heavy loads with less force.")],
     "ask": "", "weight": 0.15},
    {"id": "school.machines.is_screw",
     "any": sorted(_SCREW) + ["jar lids", "bottle caps", "light bulbs", "corkscrews", "drill bits"],
     "also": [_MACHINE + ["screw", "screws"]],
     "answers": [_obj("a screw, an inclined plane wrapped around a rod", _SCREW,
                      "As you turn it, the spiral thread slides along and moves the object a little with each turn, "
                      "trading many easy turns for a strong pull or push. Jar lids, light bulbs, bolts, corkscrews "
                      "and car jacks all work this way.")],
     "ask": "", "weight": 0.15},
    {"id": "school.machines.bicycle",
     "any": ["bicycle*", "bike", "bikes"],
     "also": [["simple machine*", "lever", "levers", "wheel and axle", "pulley*", "compound machine*"]],
     "answers": ["A bicycle is a compound machine built from simple ones. The pedals and cranks are a wheel and "
                 "axle, the wheels turn on axles, the brake handles are levers, and the chain and gears work like "
                 "pulleys that let you trade speed for easier pedaling on hills. Even the screws holding it "
                 "together are simple machines."],
     "ask": ""},
    {"id": "school.machines.switchbacks",
     "any": ["zigzag*", "zig zag*", "switchback*", "hairpin turn*", "hairpin bend*", "serpentine*"],
     "also": [["road", "roads", "trail", "trails", "path", "paths", "highway*", "mountain*", "hill", "hills"]],
     "not": ["lightning", "stitch*", "sewing"],
     "answers": ["Zigzags, or switchbacks, turn one steep climb into a longer, gentler slope, like a ramp folded "
                 "back on itself. Cars and trucks can't grip or pull up a very steep grade, so most mountain "
                 "highways keep the climb under about 6 to 8 percent, and the gentler route also keeps brakes from "
                 "overheating on the way down and stops rain from washing the road or trail away."],
     "ask": ""},
]
