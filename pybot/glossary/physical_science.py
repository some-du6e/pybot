"""Physical science terms: forces and motion, energy, heat, electricity, magnets, light, sound,
simple machines, matter and basic chemistry."""

_ELECTRIC = ["electric", "electricity", "electrical", "circuit", "circuits", "battery", "wire", "wires", "voltage",
             "volts", "amps", "charge", "power"]
_ATOM = ["atom", "atoms", "proton", "protons", "neutron", "neutrons", "electron", "electrons", "atomic", "nuclear"]
_CHEM = ["acid", "acids", "ph", "chemistry", "alkaline", "chemical", "chemicals", "neutral"]

TERMS = [
    # forces and motion
    {"term": "force",
     "def": "A force is a push or a pull that can make something start moving, stop, speed up, slow down or change "
            "direction. Kicking a ball, a magnet pulling a paperclip and gravity pulling an apple to the ground are all "
            "forces, and scientists measure them in newtons."},
    {"term": "gravity",
     "def": "Gravity is the force that pulls any two objects with mass toward each other. On Earth it pulls everything "
            "toward the ground, which is why a dropped ball falls, and it also keeps the Moon circling Earth and Earth "
            "circling the Sun."},
    {"term": "friction",
     "def": "Friction is the force that resists motion when two surfaces rub against each other. It's why a rolling "
            "ball eventually stops and why rubbing your hands together warms them up; rough surfaces like sandpaper "
            "create more friction than smooth ice."},
    {"term": "motion",
     "def": "Motion is a change in an object's position over time. A car driving down the street, a swinging "
            "pendulum and the Earth spinning are all in motion, and we describe it by its speed, direction and "
            "acceleration."},
    {"term": "speed",
     "def": "Speed is how fast something moves: the distance it covers divided by the time it takes. A car that "
            "travels 120 kilometers in 2 hours has an average speed of 60 km/h."},
    {"term": "velocity",
     "def": "Velocity is speed in a particular direction. Two cars both going 50 km/h, one heading north and one "
            "heading south, have the same speed but different velocities."},
    {"term": "acceleration",
     "def": "Acceleration is how quickly an object's velocity changes, whether it speeds up, slows down or turns. "
            "A car that goes from 0 to 100 km/h in 5 seconds accelerates twice as fast as one that takes 10 seconds."},
    {"term": "inertia",
     "def": "Inertia is an object's tendency to keep doing what it's already doing, staying still or moving in a "
            "straight line, unless a force acts on it. It's why you lurch forward when a bus brakes suddenly, and "
            "heavier objects have more of it."},
    {"term": "momentum",
     "def": "Momentum is mass in motion: an object's mass multiplied by its velocity. A slow, heavy truck can have "
            "more momentum than a fast bicycle, which is why it's much harder to stop."},
    {"term": "mass",
     "def": "Mass is the amount of matter in an object, measured in grams and kilograms. Unlike weight, it doesn't "
            "change with gravity: an astronaut has the same mass on the Moon as on Earth, even though they weigh "
            "about a sixth as much there."},
    {"term": "weight",
     "def": "In science, weight is the force of gravity pulling on an object's mass, measured in newtons. It changes "
            "with gravity: you'd weigh about a sixth as much on the Moon, even though your mass stays the same."},
    {"term": "newton's laws of motion", "aka": ["newton's laws", "newtons laws", "laws of motion", "newton's three laws",
                                                "newton's three laws of motion", "three laws of motion"],
     "def": "Newton's three laws of motion are: an object stays still or keeps moving in a straight line unless a "
            "force acts on it (inertia); force equals mass times acceleration (F = ma); and every action has an "
            "equal and opposite reaction, which is how a rocket pushes exhaust down to fly up."},
    {"term": "work", "sense": ["force", "physics", "joules", "distance", "energy"],
     "def": "In science, work is done when a force moves an object over a distance: work equals force times "
            "distance, measured in joules. Lifting a box onto a shelf is work, but pushing hard on a wall that "
            "doesn't move isn't, because nothing moved."},
    # energy and heat
    {"term": "energy",
     "def": "Energy is the ability to do work or cause change. It comes in forms like heat, light, sound, electricity, "
            "motion (kinetic energy) and stored energy (potential energy), and it's never created or destroyed, only "
            "changed from one form to another, as when a battery turns chemical energy into electricity."},
    {"term": "kinetic energy",
     "def": "Kinetic energy is the energy an object has because it's moving. A rolling bowling ball, flowing water "
            "and wind all have it, and the faster or heavier something is, the more kinetic energy it carries."},
    {"term": "potential energy",
     "def": "Potential energy is stored energy an object has because of its position or condition. A book on a high "
            "shelf, a stretched rubber band and a drawn bow all hold potential energy that turns into motion when "
            "released."},
    {"term": "heat", "aka": ["thermal energy", "heat energy"],
     "def": "Heat is energy that flows from something warmer to something cooler. When you hold a mug of hot cocoa, "
            "heat moves from the mug into your hands; it travels by conduction (touch), convection (moving air or "
            "water) and radiation (like warmth from the Sun)."},
    {"term": "temperature",
     "def": "Temperature measures how hot or cold something is, which is really how fast its particles are moving. "
            "It's measured with a thermometer in degrees Celsius or Fahrenheit: water freezes at 0 °C (32 °F) and "
            "boils at 100 °C (212 °F)."},
    {"term": "conduction",
     "def": "Conduction is heat moving through direct contact, from one particle to the next. A metal spoon left in "
            "hot soup gets hot all the way up the handle because the metal conducts the heat."},
    {"term": "convection",
     "def": "Convection is heat moving through a liquid or gas as warmer, lighter parts rise and cooler parts sink, "
            "making a circular current. It's how a pot of water heats all the way through and how a radiator warms a "
            "whole room."},
    {"term": "radiation",
     "def": "Radiation is energy that travels as waves or particles, even through empty space. The warmth you feel "
            "from the Sun or a campfire is heat radiation; light, radio waves and X-rays are other kinds."},
    {"term": "conductor",
     "def": "A conductor is a material that lets heat or electricity flow through it easily. Metals like copper and "
            "aluminum are good conductors, which is why electrical wires are made of copper."},
    {"term": "insulator",
     "def": "An insulator is a material that slows down the flow of heat or electricity. Rubber, plastic, wood, wool "
            "and air are good insulators, which is why wires are coated in plastic and why a puffy coat keeps you "
            "warm by trapping air."},
    # electricity and magnets
    {"term": "electricity",
     "def": "Electricity is the flow of electric charge, carried by tiny particles called electrons. It moves through "
            "wires in a circuit to power lights, phones and fridges, and it can come from batteries, power plants, "
            "solar panels or wind turbines."},
    {"term": "static electricity",
     "def": "Static electricity is electric charge that builds up on the surface of an object. Rubbing a balloon on "
            "your hair moves electrons onto it so it sticks to a wall, and the little zap from a doorknob is static "
            "jumping away."},
    {"term": "circuit", "aka": ["electric circuit", "electrical circuit"],
     "def": "A circuit is a closed loop that electricity flows around. A simple one has a power source like a "
            "battery, wires and a device such as a light bulb; if the loop is broken, for example by flipping a "
            "switch off, the current stops."},
    {"term": "electric current", "aka": ["current"], "sense": _ELECTRIC,
     "def": "Electric current is the flow of electric charge through a wire or circuit, measured in amperes (amps). "
            "It's like water flowing through a pipe: voltage is the push, and current is how much charge flows "
            "past each second."},
    {"term": "voltage",
     "def": "Voltage is the electrical push that drives current around a circuit, measured in volts. A AA battery "
            "supplies 1.5 volts, while a wall socket supplies about 120 volts in the US or 230 volts in Europe."},
    {"term": "battery",
     "def": "A battery stores chemical energy and turns it into electricity when it's connected in a circuit. "
            "Current flows from its negative end to its positive end through whatever it powers, like a "
            "flashlight bulb."},
    {"term": "magnet",
     "def": "A magnet is an object with a magnetic field that attracts iron, nickel and cobalt and pushes or pulls on "
            "other magnets. Every magnet has a north and a south pole: opposite poles attract and like poles repel."},
    {"term": "magnetism",
     "def": "Magnetism is the force magnets exert: it pulls on iron, nickel and cobalt and pushes or pulls on other "
            "magnets. It comes from the way electrons spin and line up inside a material, and Earth itself acts like "
            "a giant magnet, which is why a compass needle points north."},
    {"term": "magnetic field",
     "def": "A magnetic field is the invisible area around a magnet where its force acts. Sprinkle iron filings "
            "around a bar magnet and they line up along curved lines running from its north pole to its south pole, "
            "showing the field's shape."},
    {"term": "earth's magnetic field", "aka": ["earths magnetic field", "magnetic field of the earth",
                                               "magnetic field of earth", "geomagnetic field"],
     "def": "Earth's magnetic field is made by molten iron swirling in the planet's outer core, which turns Earth "
            "into a giant magnet. It makes compass needles point north and shields us from charged particles from "
            "the Sun; when those particles hit it near the poles, they light up the sky as auroras."},
    {"term": "magnetic pole", "aka": ["poles of a magnet", "magnet poles"],
     "def": "A magnet's poles are its two ends, north and south, where its pull is strongest. Opposite poles attract "
            "and like poles repel, so two north poles push each other away."},
    {"term": "compass",
     "def": "A compass is a tool for finding direction. Its magnetized needle lines up with Earth's magnetic field so "
            "it always points north, and once you know north you can work out east, south and west."},
    {"term": "compass", "sense": ["circle", "circles", "draw", "drawing", "geometry", "arc", "arcs", "radius",
                                 "math", "maths", "mathematics", "protractor"],
     "def": "In math class, a compass is a drawing tool with two hinged legs, one ending in a sharp point and the "
            "other holding a pencil. You fix the point at the center and swing the pencil around to draw a perfect "
            "circle or arc."},
    {"term": "electromagnet",
     "def": "An electromagnet is a magnet made by running electricity through a coil of wire, often wrapped around an "
            "iron core. Because it can be switched on and off, it's used in scrapyard cranes, doorbells, speakers and "
            "electric motors."},
    # light
    {"term": "light", "no_plural": True,
     "def": "Light is a form of energy that travels in waves, and it's what lets us see: our eyes pick up light coming "
            "from sources like the Sun or a lamp, or bouncing off objects. It's the fastest thing there is, moving "
            "about 300,000 kilometers per second."},
    {"term": "speed of light",
     "def": "The speed of light is about 300,000 kilometers (186,000 miles) per second in empty space, the fastest "
            "anything can travel. At that speed, sunlight takes about 8 minutes to reach Earth."},
    {"term": "reflection",
     "def": "Reflection is when light, sound or another wave bounces off a surface. A mirror reflects light so you can "
            "see yourself, and an echo is sound reflecting off a wall or a cliff."},
    {"term": "refraction",
     "def": "Refraction is the bending of light as it passes from one material into another, like from air into "
            "water, because it changes speed. It's why a straw in a glass of water looks bent, and it's how lenses "
            "and rainbows work."},
    {"term": "shadow",
     "def": "A shadow is the dark area that forms when an object blocks light. Because light travels in straight "
            "lines, it can't bend around the object, and outdoor shadows are longest early and late in the day when "
            "the Sun is low."},
    {"term": "prism",
     "def": "A prism is a clear, usually triangular piece of glass that bends light. White light passing through it "
            "spreads out into a rainbow of colors, because each color bends by a slightly different amount.",
     "use": "A prism is used to bend light and split white light into a rainbow of colors, which is how scientists "
            "study the colors in light. Prisms also redirect light inside binoculars, cameras and periscopes."},
    {"term": "prism", "sense": ["shape", "shapes", "geometry", "math", "maths", "faces", "3d", "solid", "volume"],
     "def": "In geometry, a prism is a 3D shape with two identical, parallel ends joined by flat sides. A triangular "
            "prism looks like a tent or a Toblerone box, and a rectangular prism is a box shape like a brick."},
    {"term": "rainbow",
     "def": "A rainbow is an arc of colors that appears when sunlight shines through raindrops. Each drop bends and "
            "reflects the light, splitting it into red, orange, yellow, green, blue, indigo and violet, which is why "
            "you see one with the Sun behind you and rain in front."},
    {"term": "visible spectrum", "aka": ["color spectrum", "colour spectrum", "light spectrum", "spectrum of light"],
     "def": "The visible spectrum is the range of light colors our eyes can see, from red (the longest wavelength) "
            "through orange, yellow, green and blue to violet (the shortest). A rainbow is the spectrum spread out "
            "across the sky."},
    {"term": "lens",
     "def": "A lens is a curved piece of clear glass or plastic that bends light to focus it. A convex lens bulges "
            "outward and makes things look bigger, as in a magnifying glass, while a concave lens curves inward; "
            "lenses are in glasses, cameras, microscopes and your own eyes."},
    {"term": "transparent", "aka": ["transparent material", "transparent object"],
     "def": "Transparent means light passes straight through a material, so you can see clearly through it, like "
            "window glass, clean water or clear plastic wrap."},
    {"term": "translucent", "aka": ["translucent material", "translucent object"],
     "def": "Translucent means a material lets some light through but scatters it, so you can't see clearly through "
            "it. Frosted glass, wax paper and thin curtains are translucent."},
    {"term": "opaque", "aka": ["opaque material", "opaque object"],
     "def": "Opaque means a material blocks light completely, so you can't see through it at all. Wood, metal, stone "
            "and cardboard are opaque, and opaque objects cast the darkest shadows."},
    # sound
    {"term": "sound",
     "def": "Sound is energy made when something vibrates, sending waves through air, water or solids to your ears. "
            "A plucked guitar string vibrates the air around it, and the faster something vibrates, the higher the "
            "sound's pitch."},
    {"term": "vibration",
     "def": "A vibration is a quick back-and-forth movement. Every sound starts with one: a drum skin, a guitar string "
            "or your vocal cords vibrate and push on the air, making sound waves."},
    {"term": "sound wave",
     "def": "A sound wave is a vibration that travels through air, water or a solid by squeezing and stretching the "
            "material it passes through. In air it moves at about 343 meters per second, and it can't travel through "
            "empty space, which is why space is silent."},
    {"term": "pitch",
     "def": "Pitch is how high or low a sound is, and it depends on how fast the source vibrates. A whistle's fast "
            "vibrations make a high pitch, while a tuba's slow ones make a low pitch."},
    {"term": "pitch", "sense": ["baseball", "softball", "pitcher", "pitchers", "batter", "strike", "inning"],
     "def": "In baseball, a pitch is the throw from the pitcher to the batter, who tries to hit it. Pitchers mix "
            "fastballs, curveballs and changeups to fool the batter, and four pitches outside the strike zone give "
            "the batter a free walk to first base."},
    {"term": "pitch", "sense": ["soccer", "football", "rugby", "cricket", "hockey", "field", "stadium"],
     "def": "A pitch is the playing field for sports like soccer, rugby, cricket and field hockey; it's the British "
            "word for a field. A full-size soccer pitch is about 100 to 110 meters long, with a penalty area and goal "
            "at each end."},
    {"term": "volume",
     "sense": ["sound", "sounds", "loud", "loudness", "quiet", "music", "speaker", "noise", "decibels", "hearing"],
     "def": "Volume is how loud or quiet a sound is. It depends on how much energy the sound wave carries (its "
            "amplitude), and it's measured in decibels: a whisper is about 30 dB and a rock concert about 110 dB."},
    {"term": "volume",
     "def": "Volume is the amount of space a 3D object takes up or a container holds, measured in cubic units like "
            "cubic centimeters, or in liters for liquids. For a box it's length times width times height, so a "
            "2 by 3 by 4 cm box has a volume of 24 cubic centimeters."},
    {"term": "echo",
     "def": "An echo is a sound that bounces off a hard surface, like a cliff or a big empty wall, and comes back to "
            "you a moment later. Bats and dolphins use echoes to find their way and their food, which is called "
            "echolocation."},
    {"term": "echolocation",
     "def": "Echolocation is how animals like bats, dolphins and some whales find things with sound: they send out "
            "clicks or squeaks and listen for the echoes, which tell them where objects and prey are and how far "
            "away they are."},
    {"term": "decibel", "aka": ["db"],
     "def": "A decibel (dB) is the unit for measuring how loud a sound is. A whisper is about 30 dB, normal "
            "conversation about 60 dB and a rock concert around 110 dB; long exposure to anything above about 85 dB "
            "can damage hearing."},
    {"term": "frequency",
     "def": "Frequency is how many times something repeats each second, measured in hertz (Hz). For sound, higher "
            "frequency means a higher pitch; people can hear from about 20 Hz to 20,000 Hz, and dogs can hear even "
            "higher."},
    {"term": "wavelength",
     "def": "Wavelength is the distance from the top of one wave to the top of the next. For light it decides the "
            "color: red light has the longest wavelength we can see and violet the shortest."},
    {"term": "amplitude",
     "def": "Amplitude is the height of a wave, how far it moves from its resting position. In sound, a bigger "
            "amplitude means a louder sound; in the ocean, it means taller waves."},
    # simple machines
    {"term": "simple machine",
     "def": "A simple machine is a basic device that makes work easier by changing the size or direction of a force. "
            "There are six: the lever, wheel and axle, pulley, inclined plane, wedge and screw.",
     "aka": ["six simple machines", "6 simple machines", "types of simple machines", "six types of simple machines"]},
    {"term": "lever",
     "def": "A lever is a stiff bar that pivots on a fixed point called a fulcrum, so a small push on one end can "
            "move a heavy load on the other. Seesaws, crowbars, scissors and bottle openers are all levers."},
    {"term": "fulcrum",
     "def": "A fulcrum is the fixed point a lever turns on. On a seesaw it's the support in the middle, and moving "
            "the fulcrum closer to a load makes that load easier to lift."},
    {"term": "pulley",
     "def": "A pulley is a wheel with a groove that holds a rope or chain, used to lift loads by pulling down instead "
            "of up. Flagpoles, window blinds and cranes use pulleys, and linking several together makes a heavy "
            "load feel lighter."},
    {"term": "wheel and axle",
     "def": "A wheel and axle is a simple machine made of a large wheel fixed to a smaller rod, the axle, so they turn "
            "together. Turning the big wheel takes less force to turn the axle, which is how doorknobs, steering "
            "wheels and screwdrivers make work easier."},
    {"term": "inclined plane", "aka": ["ramp"],
     "def": "An inclined plane is a flat, sloped surface, like a ramp, that makes it easier to raise or lower a heavy "
            "load. You push over a longer distance but with less force; wheelchair ramps, slides and loading ramps "
            "are examples."},
    {"term": "wedge",
     "def": "A wedge is a simple machine that's thick at one end and narrows to a thin edge, used to split, cut or "
            "hold things apart. Axes, knives, chisels and doorstops are wedges: pushing the thick end drives the "
            "sharp edge into the material."},
    {"term": "screw",
     "def": "A screw is an inclined plane wrapped in a spiral around a rod. Turning it changes a twisting force into a "
            "strong straight push or pull, which is why screws hold wood together so firmly; jar lids and light "
            "bulbs use the same idea."},
    {"term": "compound machine",
     "def": "A compound machine is two or more simple machines working together. Scissors combine two levers with "
            "two wedges (the blades), and a bicycle uses wheels and axles, levers and gears."},
    {"term": "mechanical advantage",
     "def": "Mechanical advantage is how many times a machine multiplies the force you put in, so a heavy load "
            "takes less effort. You pay for it in distance: a ramp 3 meters long that rises 1 meter has a "
            "mechanical advantage of 3, letting you push with a third of the force over three times the "
            "distance, and a lever's is its effort arm divided by its load arm."},
    {"term": "wind tunnel",
     "def": "A wind tunnel is a tube or chamber where powerful fans blow air past a model or a real object, such as a "
            "car, an airplane wing or a cyclist, so engineers can watch how air flows around it and reduce drag."},
    # matter
    {"term": "matter",
     "def": "Matter is anything that has mass and takes up space. Air, water, rocks and your own body are all matter, "
            "made of tiny particles called atoms, and it usually exists as a solid, a liquid or a gas."},
    {"term": "states of matter", "aka": ["state of matter", "three states of matter", "three main states of matter",
                                         "main states of matter", "phases of matter", "3 states of matter"],
     "def": "Matter usually comes in three states: solid, liquid and gas. Solids keep their own shape (ice), liquids "
            "flow and take the shape of their container (water), and gases spread out to fill any space (steam); "
            "plasma, found in stars and lightning, is a fourth."},
    {"term": "solid",
     "def": "A solid is matter that keeps its own shape and volume, because its particles are packed tightly together "
            "and only vibrate in place. Ice, wood, rocks and a pencil are solids."},
    {"term": "liquid",
     "def": "A liquid is matter that has a fixed volume but takes the shape of its container, because its particles "
            "are close together but can slide past each other. Water, milk, juice and oil are liquids."},
    {"term": "gas",
     "def": "A gas is matter with no fixed shape or volume: its particles move fast and spread out to fill whatever "
            "space they're in. Air, steam and the helium in a balloon are gases."},
    {"term": "plasma",
     "def": "Plasma is the fourth state of matter: a gas heated so much that its atoms lose electrons and become "
            "electrically charged. The Sun and other stars, lightning and neon signs are made of plasma."},
    {"term": "plasma", "sense": ["blood", "donate", "donating", "donation", "cells", "body"],
     "def": "Plasma is the pale yellow liquid part of blood, a bit over half of it. It's mostly water and carries "
            "nutrients, hormones and proteins around the body, along with the red cells, white cells and platelets "
            "floating in it."},
    {"term": "melting",
     "def": "Melting is when a solid turns into a liquid because it warms up. Ice melts into water at 0 °C (32 °F), "
            "and a chocolate bar melts in a hot car for the same reason."},
    {"term": "freezing",
     "def": "Freezing is when a liquid turns into a solid because it loses heat. Water freezes into ice at 0 °C "
            "(32 °F), which is why puddles ice over on cold winter nights."},
    {"term": "boiling",
     "def": "Boiling is when a liquid gets hot enough to turn into gas all the way through, forming bubbles. Water "
            "boils at 100 °C (212 °F) at sea level, and at a lower temperature high in the mountains."},
    {"term": "boiling point", "aka": ["boiling point of water"],
     "def": "The boiling point is the temperature at which a liquid turns into a gas. For water at sea level it's "
            "100 °C (212 °F); it's lower at high altitude, which is why pasta takes longer to cook in the mountains."},
    {"term": "melting point", "aka": ["freezing point", "freezing point of water", "melting point of ice"],
     "def": "The melting point is the temperature at which a solid turns into a liquid, and for most substances it's "
            "the same as the freezing point going the other way. Ice melts and water freezes at 0 °C (32 °F), while "
            "iron needs about 1,538 °C to melt."},
    {"term": "evaporation",
     "def": "Evaporation is when a liquid slowly turns into a gas (water vapor) at its surface, without boiling. It's "
            "why puddles dry up on a sunny day, and in the water cycle it's how the Sun's heat lifts water from "
            "oceans, lakes and rivers into the air."},
    {"term": "condensation",
     "def": "Condensation is when a gas cools down and turns back into a liquid. It's the droplets that form on a cold "
            "glass on a hot day, and in the water cycle it's how water vapor cools high in the sky to form clouds."},
    {"term": "sublimation",
     "def": "Sublimation is when a solid turns straight into a gas without melting first. Dry ice (frozen carbon "
            "dioxide) does this, and snow can slowly disappear this way on cold, sunny, windy days."},
    {"term": "water vapor", "aka": ["water vapour", "vapor", "vapour"],
     "def": "Water vapor is water in its gas form, invisible and mixed into the air. It forms when water evaporates "
            "or boils, and when it cools it condenses into the tiny droplets that make up clouds, fog and the steam "
            "you see above a kettle."},
    {"term": "density",
     "def": "Density is how much mass is packed into a given space: mass divided by volume. A rock is denser than "
            "water, so it sinks, while wood and oil are less dense, so they float."},
    {"term": "buoyancy",
     "def": "Buoyancy is the upward push a liquid or gas gives anything placed in it. If that push is stronger than "
            "the object's weight, it floats: a huge steel ship floats because its hollow shape pushes aside a lot of "
            "water."},
    {"term": "air pressure", "aka": ["atmospheric pressure", "barometric pressure"],
     "def": "Air pressure is the weight of all the air above pressing down on everything. It drops as you go higher, "
            "which is why your ears pop on a plane, and falling pressure is often a sign that stormy weather is on "
            "the way."},
    # chemistry
    {"term": "atom",
     "def": "An atom is the smallest unit of a chemical element and the basic building block of all matter. It has a "
            "nucleus of protons and neutrons with electrons moving around it, and it's so tiny that a million atoms "
            "lined up would be thinner than a human hair."},
    {"term": "molecule",
     "def": "A molecule is two or more atoms bonded together. In a water molecule (H2O) one oxygen atom holds on to "
            "two hydrogen atoms, and the oxygen we breathe is a pair of oxygen atoms (O2)."},
    {"term": "element", "aka": ["chemical element"],
     "def": "An element is a pure substance made of only one kind of atom, so it can't be broken down into anything "
            "simpler. There are 118 known elements, including oxygen, carbon, iron and gold, and they're all listed "
            "on the periodic table."},
    {"term": "compound", "aka": ["chemical compound"],
     "def": "A compound is a substance made of two or more different elements chemically joined in a fixed ratio. "
            "Water (H2O), table salt (NaCl) and carbon dioxide (CO2) are compounds, and they often behave nothing "
            "like the elements they're made from."},
    {"term": "mixture",
     "def": "A mixture is two or more substances combined without chemically joining, so they can be separated "
            "again. Trail mix, salad, sand stirred into water and the air we breathe are all mixtures."},
    {"term": "solution",
     "sense": ["dissolve", "dissolves", "dissolved", "chemistry", "mixture", "mixtures", "salt", "sugar", "science",
               "solute", "solvent", "substance"],
     "def": "In science, a solution is a mixture where one substance dissolves completely and evenly into another, "
            "like salt or sugar stirred into water. The substance that dissolves is the solute and the liquid it "
            "dissolves in is the solvent."},
    {"term": "periodic table", "aka": ["periodic table of elements", "periodic table of the elements"],
     "def": "The periodic table is a chart of all 118 known chemical elements, arranged by atomic number, the number "
            "of protons in each atom. Elements in the same column behave alike; hydrogen comes first, and Dmitri "
            "Mendeleev organized the first version in 1869."},
    {"term": "chemical reaction",
     "def": "A chemical reaction is when substances combine or break apart to form new substances. Bubbles, a color "
            "change, heat or light are clues: baking soda fizzing with vinegar, iron rusting and wood burning are "
            "all chemical reactions."},
    {"term": "physical change",
     "def": "A physical change alters how a substance looks or what state it's in, but not what it's made of. Melting "
            "ice, tearing paper and dissolving sugar in tea are physical changes, and many can be reversed."},
    {"term": "chemical change",
     "def": "A chemical change turns a substance into a new substance with different properties, and it usually "
            "can't be undone. Burning wood, baking a cake, frying an egg and iron rusting are chemical changes."},
    {"term": "acid",
     "def": "An acid is a substance with a pH below 7 that tastes sour and can react with metals. Lemon juice, vinegar "
            "and the acid in your stomach are acids; strong ones, like battery acid, can burn skin."},
    {"term": "base", "sense": _CHEM,
     "def": "In chemistry, a base is a substance with a pH above 7, the chemical opposite of an acid. Bases taste "
            "bitter and feel slippery; baking soda, soap and bleach are bases, and mixing one with an acid "
            "neutralizes both."},
    {"term": "ph", "aka": ["ph scale", "ph level"],
     "def": "pH is a scale from 0 to 14 that measures how acidic or basic something is. Pure water is neutral at 7; "
            "lower numbers are acids (lemon juice is about 2) and higher numbers are bases (bleach is about 13)."},
    {"term": "rust",
     "def": "Rust is the flaky reddish-brown coating that forms when iron or steel reacts with oxygen and water. It's "
            "a chemical change called oxidation, which is why a bike left out in the rain rusts and why paint or oil "
            "protects metal."},
    {"term": "oxidation",
     "def": "Oxidation is a chemical reaction in which a substance combines with oxygen or loses electrons. Iron "
            "rusting, a cut apple turning brown and fuel burning are everyday examples."},
    {"term": "catalyst",
     "def": "A catalyst is a substance that speeds up a chemical reaction without getting used up itself. Enzymes in "
            "your body are natural catalysts that help digest food, and a car's catalytic converter uses metals like "
            "platinum to clean up exhaust."},
    {"term": "metal", "sense": ["element", "elements", "conductor", "chemistry", "science", "nonmetal", "nonmetals",
                                "shiny", "iron", "copper", "material", "materials"],
     "def": "A metal is an element that's usually shiny, solid at room temperature and a good conductor of heat and "
            "electricity, and that can be hammered into shape or pulled into wire. Iron, copper, gold and aluminum "
            "are metals; mercury is the odd one out, a liquid."},
    {"term": "nonmetal", "aka": ["non metal", "non-metal"],
     "def": "A nonmetal is an element without metal properties: it's usually dull, brittle when solid and a poor "
            "conductor of heat and electricity. Oxygen, carbon, nitrogen and sulfur are nonmetals."},
    {"term": "alloy",
     "def": "An alloy is a metal made by mixing two or more elements to get better properties. Steel is iron with a "
            "little carbon, which makes it much stronger; bronze is copper and tin, and brass is copper and zinc."},
    {"term": "oxygen",
     "def": "Oxygen is a colorless, odorless gas that makes up about 21% of the air. People and animals need it to "
            "breathe, our cells use it to release energy from food, and plants give it off during photosynthesis; "
            "its chemical symbol is O."},
    {"term": "carbon dioxide", "aka": ["co2"],
     "def": "Carbon dioxide (CO2) is a colorless gas made of one carbon atom and two oxygen atoms. We breathe it out, "
            "plants take it in to make food, and burning fossil fuels adds extra to the air, where it traps heat as "
            "a greenhouse gas."},
    {"term": "hydrogen",
     "def": "Hydrogen is the lightest and most common element in the universe, number one on the periodic table. "
            "It's a colorless gas that powers the Sun and other stars through fusion, and two hydrogen atoms joined "
            "to an oxygen atom make water (H2O)."},
    {"term": "nitrogen",
     "def": "Nitrogen is a colorless, odorless gas that makes up about 78% of the air we breathe. Living things need "
            "it to build proteins and DNA, and plants get it from the soil, which is why many fertilizers are rich in "
            "nitrogen."},
    {"term": "carbon",
     "def": "Carbon is the element at the heart of all living things: it bonds easily with other atoms to build the "
            "molecules in our bodies and food. Pure carbon takes forms as different as soft pencil graphite and hard "
            "diamond."},
    {"term": "electron",
     "def": "An electron is a tiny particle with a negative charge that moves around the nucleus of an atom. "
            "Electrons flowing through a wire are what we call electricity."},
    {"term": "proton",
     "def": "A proton is a particle with a positive charge in the nucleus of an atom. The number of protons decides "
            "which element an atom is: hydrogen has one, carbon has six and oxygen has eight."},
    {"term": "neutron",
     "def": "A neutron is a particle with no electric charge that sits with the protons in an atom's nucleus. "
            "Neutrons add mass and help hold the nucleus together."},
    {"term": "nucleus", "aka": ["nuclei"], "no_plural": True, "sense": _ATOM,
     "def": "The nucleus of an atom is its tiny, dense center, made of protons and neutrons. It holds almost all of "
            "the atom's mass, while the much lighter electrons move around it."},
    {"term": "fossil fuel", "aka": ["fossil fuels"],
     "def": "Fossil fuels are coal, oil and natural gas, formed over millions of years from the remains of ancient "
            "plants and animals buried under heat and pressure. They supply most of the world's energy, but they "
            "will run out and burning them releases carbon dioxide that warms the climate."},
    {"term": "renewable energy", "aka": ["renewable energy sources", "renewable energy source", "renewables",
                                         "clean energy", "green energy", "alternative energy"],
     "def": "Renewable energy comes from sources that naturally refill and won't run out, like sunlight, wind, "
            "flowing water, the Earth's inner heat and plant material. It produces little or no greenhouse gas "
            "compared with coal, oil and gas."},
    {"term": "nonrenewable energy", "aka": ["non renewable energy", "nonrenewable energy sources",
                                            "non renewable energy sources"],
     "def": "Nonrenewable energy comes from sources that took millions of years to form and will run out once we use "
            "them up: mainly coal, oil and natural gas, plus the uranium used in nuclear power plants."},
    {"term": "solar energy", "aka": ["solar power"],
     "def": "Solar energy is energy from sunlight. Solar panels turn it directly into electricity and solar water "
            "heaters use it to warm water; it's renewable and makes no pollution while it runs."},
    {"term": "solar panel",
     "def": "A solar panel is a flat panel of photovoltaic cells, usually made of silicon, that turns sunlight "
            "directly into electricity. Panels on a roof can power a home during the day, and batteries can store "
            "extra for the night."},
    {"term": "wind energy", "aka": ["wind power"],
     "def": "Wind energy is power from moving air. Wind turbines use giant blades to spin a generator and make "
            "electricity; it's clean and renewable, though it only works when the wind blows, so it's paired with "
            "other sources."},
    {"term": "wind turbine",
     "def": "A wind turbine is a tall tower with big blades that the wind spins. The spinning blades turn a generator "
            "inside the turbine's head, making electricity without burning any fuel."},
    {"term": "hydroelectric power", "aka": ["hydropower", "hydroelectricity", "hydroelectric energy"],
     "def": "Hydroelectric power is electricity made from flowing water. A dam holds back a river, and the water "
            "rushing through it spins turbines connected to generators; it's the world's biggest source of renewable "
            "electricity."},
    {"term": "geothermal energy", "aka": ["geothermal power"],
     "def": "Geothermal energy is heat from inside the Earth. Power plants tap hot water and steam underground to "
            "spin turbines, and Iceland heats most of its homes this way."},
    {"term": "nuclear energy", "aka": ["nuclear power"],
     "def": "Nuclear energy is energy stored in the nucleus of an atom. Nuclear power plants split uranium atoms "
            "(fission) to release heat, which boils water into steam that turns turbines; it makes no carbon "
            "emissions but leaves radioactive waste that has to be stored safely."},

    {"term": "magnetic levitation", "aka": ["maglev", "maglev train", "maglev trains", "magnetic levitation train"],
     "def": "Magnetic levitation (maglev) uses powerful magnets to lift an object and hold it up in the air with no "
            "contact. Maglev trains float about a centimeter above their track, so with no wheel friction they reach "
            "over 400 km/h; Shanghai's airport maglev runs at about 300 km/h."},
    {"term": "electric motor",
     "def": "An electric motor turns electricity into motion. Current flowing through coils of wire creates a magnetic "
            "field that pushes against permanent magnets, making the shaft spin; motors run fans, washing machines "
            "and electric cars."},
    {"term": "generator", "sense": ["electricity", "electric", "power", "energy", "magnet", "magnets", "turbine",
                                    "coil", "outage", "backup", "fuel"],
     "def": "A generator turns motion into electricity, the opposite of a motor: spinning a coil of wire inside a "
            "magnetic field makes current flow. Power plants use giant ones turned by steam, water or wind."},
    {"term": "solar cell", "aka": ["photovoltaic cell", "photovoltaic"],
     "def": "A solar cell, or photovoltaic cell, is a thin slice of material, usually silicon, that turns sunlight "
            "directly into electricity. Many cells wired together make a solar panel."},
    {"term": "states of energy", "aka": ["forms of energy", "types of energy", "kinds of energy"], "no_plural": True,
     "def": "The main forms of energy are kinetic (motion), potential (stored), thermal (heat), chemical (in food and "
            "fuel), electrical, light (radiant), sound and nuclear. Energy constantly changes from one form to "
            "another, like a battery's chemical energy becoming light in a flashlight."},
    {"term": "conservation of energy", "aka": ["law of conservation of energy"],
     "def": "The law of conservation of energy says energy can't be created or destroyed, only changed from one form to "
            "another. When you brake a bike, its motion energy doesn't vanish; it turns into heat in the brakes."},
    {"term": "series circuit",
     "def": "A series circuit has only one path for electricity, with every part connected one after another. If one "
            "bulb breaks, the whole circuit stops, like old strings of holiday lights."},
    {"term": "parallel circuit",
     "def": "A parallel circuit has several separate paths for electricity, so each device gets its own branch. If one "
            "bulb goes out, the others stay lit, which is how homes are wired."},
    {"term": "simple circuit",
     "def": "A simple circuit is the most basic electric loop: a power source such as a battery, wires, and one device "
            "like a bulb, often with a switch. Electricity flows only when the loop is complete."},
]
