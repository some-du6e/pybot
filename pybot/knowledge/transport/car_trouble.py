"""Car trouble: symptoms, likely causes and what to do now (task #147).

Each entry leads with the most likely cause or the first thing to do, then the sign that makes it
urgent. Symptom words have other senses (a phone battery that keeps dying, hands that shake, a
house that smells of burning), so most entries need a car word too. Upkeep intervals are in
car_care.py; bikes have their own entries in knowledge/vehicles/bikes.py."""

from ._words import CAR, NOT_CAR

DRIVING = ["drive", "driving", "drove", "highway", "freeway", "motorway", "road", "accelerate", "accelerating"]

ENTRIES = [
    {"id": "transport.car_trouble.battery_keeps_dying",
     "any": ["keeps dying", "keep dying", "keeps going dead", "keeps draining", "keeps going flat", "keeps running down",
             "battery keeps", "battery drain", "battery draining", "battery drains", "battery dies", "battery died again",
             "battery is always dead", "battery going dead", "battery dying", "dead every morning"],
     "also": [["battery", "batteries"],
              CAR + DRIVING + ["alternator", "headlights", "jump", "jumped", "jump start", "overnight", "morning",
                               "mornings"]],
     "not": ["phone", "phones", "iphone", "android", "laptop", "laptops", "tablet", "ipad", "watch", "airpods",
             "headphones", "earbuds", "controller", "remote", "camera", "smoke detector", "electric", "ev", "tesla"]
            + NOT_CAR,
     "answers": ["The usual causes are an old battery (most last 3 to 5 years), corroded or loose terminals, something "
                 "left draining it overnight like an interior light or a faulty accessory, or an alternator that isn't "
                 "recharging it while you drive. Most auto parts stores test the battery and alternator for free, "
                 "which tells you which one to replace."],
     "ask": "How old is the battery?"},
    {"id": "transport.car_trouble.jump_start",
     "any": ["jump start", "jump starting", "jump started", "jumpstart", "jump my car", "jump the car", "jump a car",
             "jumper cables", "jump leads", "jump starter", "boost my car", "jump my battery"],
     "also": [CAR + ["battery", "batteries", "cables", "dead battery"]],
     "not": ["career", "day", "metabolism", "weight loss", "business", "garden", "motivation", "routine", "diet",
             "morning routine", "my brain", "sourdough"] + NOT_CAR,
     "answers": ["Park the working car nose to nose, both engines off. Clamp red to the dead battery's positive (+) "
                 "terminal, then red to the good battery's positive, black to the good battery's negative (-), and the "
                 "last black clamp to bare metal on the dead car's engine, away from the battery. Start the good car, "
                 "wait a few minutes, start yours, then remove the clamps in reverse order and drive for 20 minutes."],
     "ask": ""},
    {"id": "transport.car_trouble.flat_tire",
     "any": ["flat tire", "flat tires", "flat tyre", "flat tyres", "change a tire", "change the tire", "change my tire",
             "changing a tire", "changing the tire", "change a flat", "changing a flat", "spare tire", "put on the spare",
             "punctured tire", "tire is flat", "tire went flat", "tire blew", "blew a tire", "blowout"],
     "not": NOT_CAR + ["inner tube", "tube", "tubeless"],
     "answers": ["Pull well off the road, turn on your hazards and set the parking brake. Loosen the lug nuts half a "
                 "turn while the wheel is still on the ground, jack the car up at the point shown in the manual, "
                 "swap on the spare, then tighten the nuts in a star pattern and lower the car. Most compact spares "
                 "are good for about 50 miles at up to 50 mph."],
     "ask": ""},
    {"id": "transport.car_trouble.brake_noise",
     "any": ["squeak*", "squeal*", "grind*", "screech*", "noise", "noises", "noisy", "sound", "sounds", "scraping"],
     "also": [["brake", "brakes", "braking", "brake pedal"]],
     "not": NOT_CAR,
     "answers": ["A high-pitched squeal when you brake is usually the pads' built-in wear indicator, so have them "
                 "checked within the next few weeks. Grinding is more urgent: it often means the pads are worn down "
                 "to metal, which cuts stopping power and damages the rotors, so get it looked at right away. A light "
                 "squeak on damp mornings that stops after a few uses is normal."],
     "ask": ""},
    {"id": "transport.car_trouble.check_engine_light",
     "any": ["check engine light", "check engine", "engine light", "service engine soon", "engine warning light"],
     "answers": ["A steady check-engine light means the car's computer has logged a fault: first make sure the gas cap "
                 "is tight, then get the code read soon, which many auto parts stores do for free. A flashing light "
                 "means a serious misfire that can damage the catalytic converter, so ease off and get to a mechanic "
                 "as soon as you safely can. Red lights like oil pressure or temperature mean stop now."],
     "ask": ""},
    {"id": "transport.car_trouble.noise_when_turning",
     "any": ["when i turn", "when turning", "turn the wheel", "turn the steering wheel", "turning the wheel",
             "steering wheel", "when i steer", "when steering", "on turns", "tight turns"],
     "also": [["noise", "noises", "noisy", "sound", "sounds", "grind*", "click*", "clunk*", "squeal*", "whin*",
               "creak*", "knock*", "pop*", "groan*"]],
     "not": ["key", "ignition", "brake", "brakes", "braking", "shak*", "vibrat*"] + NOT_CAR,
     "answers": ["A clicking or grinding noise when you turn is most often a worn CV joint on a front axle, especially "
                 "if it's loudest on tight, slow turns. A whine that rises as you turn points to low power-steering "
                 "fluid, and a clunk can mean worn suspension parts. Have it checked soon, since a failing CV joint can "
                 "eventually break."],
     "ask": ""},
    {"id": "transport.car_trouble.overheating",
     "any": ["overheat*", "over heat*", "temperature gauge", "temp gauge", "engine is hot", "engine too hot",
             "engine is too hot", "steam from the hood", "steam coming from", "smoke from the hood", "running hot"],
     "also": [CAR + DRIVING + ["radiator", "hood", "gauge", "coolant", "temperature light"]],
     "not": ["laptop", "laptops", "phone", "phones", "computer", "pc", "console", "xbox", "playstation", "dog", "dogs",
             "cat", "cats", "pet", "baby", "body", "house", "room", "bedroom", "oven", "router", "tv", "charger"]
            + NOT_CAR,
     "answers": ["Pull over somewhere safe and turn the engine off; turning the heater on full while you find a spot "
                 "pulls heat out of the engine. Never open the radiator cap while it's hot. Once it has cooled for "
                 "about 30 minutes, check the coolant and top it up if it's low, then get it checked soon, since a "
                 "leak, a stuck thermostat or a failing water pump are the usual causes."],
     "ask": ""},
    {"id": "transport.car_trouble.fluid_leak",
     "any": ["puddle", "puddles", "leak", "leaks", "leaking", "drip", "drips", "dripping", "fluid under", "spots under",
             "spot under", "stain under", "stains on my driveway", "spots on my driveway"],
     "also": [["car", "cars", "truck", "suv", "vehicle", "engine", "under my car", "under the car", "driveway",
               "garage floor", "parked"]],
     "not": ["roof", "window", "windows", "sunroof", "tire", "tires", "tyre", "air", "faucet", "sink", "pipe",
             "pipes", "toilet", "ceiling", "fridge", "dishwasher", "washing machine"] + NOT_CAR,
     "answers": ["The color tells you most: clear and watery is usually condensation from the AC, which is normal; "
                 "green, orange or pink and sweet-smelling is coolant; brown or black is engine oil; red or "
                 "reddish-brown is transmission or power-steering fluid; and blue is washer fluid. Slide white "
                 "cardboard under the car overnight to see it clearly, and get anything but water checked."],
     "ask": ""},
    {"id": "transport.car_trouble.shaking",
     "any": ["shake", "shakes", "shaking", "shaky", "vibrate", "vibrates", "vibrating", "vibration", "vibrations",
             "wobble", "wobbles", "wobbling", "shimmy", "shudder*"],
     "also": [CAR + ["steering wheel", "steering", "high speed", "high speeds", "at speed", "when i drive",
                     "while driving", "when driving", "when i brake", "highway", "freeway", "mph"]],
     "not": ["protein", "milk", "milkshake", "smoothie", "smoothies", "hand", "hands", "leg", "legs", "phone",
             "washing machine", "washer", "dryer", "fan", "earthquake", "dog", "cat", "baby", "voice", "nervous",
             "anxiety", "anxious", "scared"] + NOT_CAR,
     "answers": ["A shake that shows up around 50 to 70 mph is usually a wheel out of balance, which a tire shop fixes "
                 "quickly and cheaply. If it shakes mainly when you brake, the rotors are likely warped, and if the "
                 "car also pulls to one side, check the alignment and tire pressure. A sudden new vibration can be a "
                 "damaged tire, so look for bulges before driving far."],
     "ask": ""},
    {"id": "transport.car_trouble.wont_start",
     "any": ["will not start", "would not start", "does not start", "did not start", "not starting", "not start",
             "will not turn over", "would not turn over", "does not turn over", "not turn over", "trouble starting",
             "hard to start", "problem starting", "problems starting", "cannot start my car", "can not start my car",
             "could not start my car", "turn the key", "only clicks", "just clicks", "clicking noise when i turn the key"],
     "also": [CAR + ["key", "ignition", "battery", "dashboard", "lights come on", "starter"]],
     "not": ["computer", "laptop", "pc", "phone", "tv", "generator", "business", "career", "school", "day",
             "conversation", "project", "diet", "fire", "grill", "dishwasher", "washing machine", "boat"] + NOT_CAR,
     "answers": ["If the lights work but the engine only clicks or cranks slowly, it's almost always a weak or dead "
                 "battery, so try a jump-start and have the battery and alternator tested. If it cranks normally but "
                 "won't fire, it may be a fuel or spark problem, and if nothing happens at all, check that it's in "
                 "park and try the spare key. Corroded battery terminals are a common, cheap fix."],
     "ask": ""},
    {"id": "transport.car_trouble.breakdown",
     "any": ["breaks down", "broke down", "broken down", "break down", "breakdown", "stalled", "stalls", "car died",
             "car stopped", "car dies", "stranded"],
     "also": [CAR + ["highway", "freeway", "motorway", "interstate", "side of the road", "shoulder", "roadside"]],
     "not": ["mental", "emotional", "nervous", "relationship", "marriage", "crying", "budget", "cost", "costs",
             "price", "prices", "food", "compost", "plastic", "chemical", "muscle", "word", "words", "sentence",
             "process", "task", "tasks", "project", "projects", "fat", "protein"] + NOT_CAR,
     "answers": ["Get as far onto the shoulder as you can and turn on your hazard lights. If it's safe, get out on the "
                 "side away from traffic and wait behind the barrier or well up the bank, not in the car. Then call "
                 "roadside assistance (your insurer, AAA or the car maker often include it), or 911 if you're stuck in "
                 "a dangerous spot, and don't try repairs beside fast traffic."],
     "ask": ""},
    {"id": "transport.car_trouble.burning_smell",
     "any": ["burning", "burnt", "burning rubber", "burning oil", "smells sweet", "sweet smell", "smell of gas",
             "smells like gas", "gas smell", "smells like syrup", "rotten egg*", "maple syrup"],
     "also": [["smell", "smells", "smelling", "smelled", "odor", "odors", "odour", "stink", "stinks", "fumes"],
              CAR + DRIVING + ["hood", "brakes", "exhaust", "vents", "heater"]],
     "not": ["house", "home", "kitchen", "oven", "stove", "microwave", "toaster", "outlet", "dryer", "laptop",
             "fridge", "room", "food", "cooking", "candle", "candles", "hair", "breath", "dog", "cat", "baby",
             "shoes", "clothes", "towels", "calories", "fat", "heartburn", "eyes", "skin", "sun", "incense"]
            + NOT_CAR,
     "answers": ["Pull over and check soon: a burning-rubber smell is often a slipping belt or a hose touching hot "
                 "parts, a burning-oil smell usually means oil dripping onto the exhaust, and a sweet, syrupy smell is "
                 "leaking coolant. A sharp, hot smell after a long downhill is just hot brakes. Smoke, or a strong "
                 "smell of fuel, means stop and call for help."],
     "ask": ""},
    {"id": "transport.car_trouble.stuck_snow",
     "any": ["stuck in the snow", "stuck in snow", "stuck in the mud", "stuck in mud", "wheels spin", "wheels spinning",
             "wheels keep spinning", "tires spin", "tires spinning", "spinning wheels", "spinning tires",
             "get my car out", "get the car out", "get unstuck", "car is stuck", "car stuck", "stuck in a ditch"],
     "not": ["phone", "kid", "kids", "head", "song", "traffic", "elevator"],
     "answers": ["Straighten the wheels, clear snow from around the tires and under the car, then pull away gently in "
                 "the highest gear you can (second, or low on an automatic) so the wheels don't spin. Rocking between "
                 "drive and reverse helps, and sand, kitty litter or the floor mats under the drive wheels add grip. "
                 "If you sit with the engine running, keep the exhaust pipe clear of snow."],
     "ask": ""},
    {"id": "transport.car_trouble.pulling",
     "any": ["pulls to one side", "pulling to one side", "pulls to the left", "pulls to the right", "pulling to the left",
             "pulling to the right", "pulls left", "pulls right", "drifts to one side", "drifting to one side",
             "drifts to the left", "drifts to the right", "car pulls", "car is pulling", "pull to one side"],
     "also": [CAR + DRIVING + ["steering", "wheel", "brake", "brakes", "braking", "alignment"]],
     "not": ["dog", "dogs", "puppy", "leash", "horse", "muscle", "back", "shoulder"] + NOT_CAR,
     "answers": ["Start with the cheap check: uneven tire pressure is the most common cause, so set all four to the "
                 "number on the driver's door frame. If it still pulls, the wheels probably need an alignment, "
                 "especially after hitting a pothole or curb. Pulling only when you brake points to a sticking brake "
                 "caliper, which a mechanic should look at soon."],
     "ask": ""},
]
