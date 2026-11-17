"""Grade-school forces and motion: falling, floating, Newton's laws, weightlessness, air resistance.

The glossary defines gravity, friction and inertia; these entries answer the why questions and
the numbered laws, which a definition lookup can't match."""

ENTRIES = [
    {"id": "school.forces.things_fall",
     "any": ["fall down", "falls down", "fall to the ground", "falls to the ground", "things fall", "objects fall",
             "fall instead", "fall downward", "fall downwards", "drop to the ground", "drops to the ground",
             "float off", "fly off the earth", "fall off the earth", "pulls us down", "keeps us on the ground",
             "keep us on the ground", "what goes up", "come back down", "comes back down", "fall at the same",
             "fall at different", "heavier objects fall", "heavy objects fall", "fall faster", "falls faster"],
     "also": [["things", "objects", "object", "everything", "ball", "apple", "we", "us", "people", "earth", "gravity",
               "ground", "dropped", "drop", "heavier", "heavy", "feather", "rock"]],
     "not": ["asleep", "sleep", "in love", "toddler*", "baby", "elderly", "grandma", "grandpa", "hair", "leaves",
             "autumn", "stock*", "price*"],
     "answers": ["Things fall because of gravity: Earth's huge mass pulls every object toward its center, which is "
                 "also what keeps us on the ground and the Moon in orbit. Without air in the way, everything falls "
                 "at the same rate, speeding up by about 9.8 meters per second every second, so a hammer and a "
                 "feather dropped on the Moon land together."]},
    {"id": "school.forces.float_sink",
     "any": ["float", "floats", "floating", "sink", "sinks", "sinking", "float or sink", "sink or float"],
     "also": [["why", "how", "what makes", "what determines", "what decides", "how come", "explain"],
              ["objects", "things", "boat", "boats", "ship", "ships", "rock", "rocks", "stone", "stones", "wood",
               "metal", "steel", "object", "items", "heavy", "coin", "coins", "egg", "eggs", "apple", "apples"]],
     "not": ["kitchen sink", "bathroom sink", "drain*", "clog*", "faucet", "astronaut*", "space", "ice", "iceberg*",
             "float trip", "pool float*", "sinking feeling", "plumb*", "fresh", "rotten", "spoiled", "boil*"],
     "answers": ["Whether something floats depends on its density, how much mass is packed into its size. Objects "
                 "less dense than water, like wood, ice or a beach ball, float, while denser ones like a rock or a "
                 "coin sink. A huge steel ship floats because its hollow hull is full of air, so the ship as a whole "
                 "is less dense than the water it pushes aside."]},
    {"id": "school.forces.newton_first_law",
     "any": ["first law", "1st law", "law of inertia"],
     "also": [["newton", "newton's", "newtons", "motion", "inertia"]],
     "answers": ["Newton's first law, the law of inertia, says an object stays still, or keeps moving at the same "
                 "speed in a straight line, unless a force acts on it. That's why you lurch forward when a car "
                 "brakes suddenly: your body keeps moving until the seatbelt stops it."]},
    {"id": "school.forces.newton_second_law",
     "any": ["second law", "2nd law", "f ma", "f equals ma", "force equals mass"],
     "also": [["newton", "newton's", "newtons", "motion", "force", "acceleration"]],
     "not": ["thermodynamics"],
     "answers": ["Newton's second law says force equals mass times acceleration (F = ma): the harder you push "
                 "something, the faster it speeds up, and a heavier object needs more force to speed up by the same "
                 "amount. That's why an empty shopping cart is easy to push and a full one takes real effort."]},
    {"id": "school.forces.newton_third_law",
     "any": ["third law", "3rd law", "equal and opposite reaction", "action and reaction", "every action has"],
     "also": [["newton", "newton's", "newtons", "motion", "reaction"]],
     "not": ["thermodynamics"],
     "answers": ["Newton's third law says every action has an equal and opposite reaction: when you push on something, "
                 "it pushes back on you just as hard. A rocket pushes hot gas down and the gas pushes the rocket up, "
                 "and a swimmer pushes water backward to move forward."]},
    {"id": "school.forces.newton_laws",
     "any": ["newton's laws", "newtons laws", "newton's three laws", "three laws of motion", "3 laws of motion",
             "laws of motion", "newton laws"],
     "not": ["first law", "1st law", "second law", "2nd law", "third law", "3rd law"],
     "answers": ["Newton's three laws of motion: first, an object keeps doing what it's doing, staying still or "
                 "moving steadily, unless a force acts on it (inertia); second, force equals mass times acceleration "
                 "(F = ma); and third, every action has an equal and opposite reaction, like a rocket pushing gas "
                 "down to go up."]},
    {"id": "school.forces.astronauts_float",
     "any": ["float", "floats", "floating", "weightless", "weightlessness", "zero gravity", "no gravity",
             "gravity in space", "microgravity", "zero g"],
     "also": [["astronaut", "astronauts", "space", "space station", "iss", "orbit", "spacecraft", "spaceship"]],
     "answers": ["Astronauts float because they and their spacecraft are falling around Earth together, so nothing "
                 "presses them against the floor. Gravity is still about 90% as strong at the space station's height, "
                 "but the station moves sideways so fast, about 28,000 km/h, that it keeps falling around the Earth "
                 "instead of into it."]},
    {"id": "school.forces.air_resistance",
     "any": ["air resistance", "drag force", "air friction"],
     "answers": ["Air resistance, or drag, is the force air pushes against anything moving through it, and it grows "
                 "the faster you go. It's why a feather drifts down slowly while a stone drops fast, why parachutes "
                 "work, and why cars and planes are built with smooth, streamlined shapes."]},
    {"id": "school.forces.balanced",
     "any": ["balanced force*", "unbalanced force*", "balanced and unbalanced", "net force"],
     "answers": ["Forces are balanced when they're equal in size and act in opposite directions, so they cancel out "
                 "and an object's motion doesn't change, like a book resting on a table or a tug of war at a "
                 "standstill. Unbalanced forces don't cancel, so the object starts moving, speeds up, slows down or "
                 "changes direction."]},
    {"id": "school.forces.potential_kinetic_examples",
     "any": ["roller coaster*", "pendulum*", "swing"],
     "also": [["energy", "potential", "kinetic", "physics", "gravity", "how does", "why does"]],
     "not": ["golf", "tennis", "baseball", "bat", "dance", "music", "jazz", "mood*", "baby", "toddler*", "kid", "kids",
             "child", "children", "trade*", "trading", "vote*", "voter*", "state*", "shift*", "set", "swing set"],
     "answers": ["A roller coaster or a swing keeps trading two kinds of energy: at the top it has the most potential "
                 "energy, stored by its height, and as it drops gravity turns that into kinetic energy, the energy "
                 "of motion, so it's fastest at the bottom. Friction and air resistance slowly use up the energy, "
                 "which is why a swing needs a push."]},
]
