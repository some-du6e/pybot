"""Dog outings with a specific angle: walks in the rain, cracked paw pads, a sudden limp, and hiking
with an older dog. Hot pavement and summer walks are pets.dogs.summer_heat; packing for a hike is
the dog activities entries (dog_activities.py)."""

from .pet_senior import SENIOR
from .words import DOG, NOT_DOG, OTHER_PETS, PUPPY

ENTRIES = [
    {"id": "pets.dogs.rain_walks",
     "any": ["rain", "raining", "rainy", "wet weather", "drizzl*", "downpour"],
     "also": [DOG, ["walk", "walks", "walking", "go out", "go outside", "potty", "pee", "outside"]],
     "not": NOT_DOG + OTHER_PETS + ["thunder*", "storm*", "lightning", "smell*", "wet dog smell"],
     "answers": ["Yes, a walk in light rain is fine for most healthy dogs, though a shorter one is okay on wet days. "
                 "Small, short-haired, young or old dogs stay warmer in a waterproof coat, and towel off the paws, "
                 "belly and ears afterwards, drying between the toes to keep skin infections away. Skip walks in "
                 "thunderstorms, and play an indoor game or a sniffing puzzle to make up for a short outing."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.paw_pads",
     "any": ["cracked", "cracking", "cracks", "dry pads", "dry paws", "rough pads", "chapped", "peeling", "paw balm*",
             "paw wax", "pad balm*", "paw moisturiz*", "paw cream", "calloused", "callused"],
     "also": [DOG + ["cat", "cats", "pet", "pets"], ["paw", "paws", "pad", "pads", "paw pad*", "feet", "foot"]],
     "not": NOT_DOG + OTHER_PETS + ["nail", "nails", "cracked nail*", "tooth", "teeth", "nose", "lick*"],
     "answers": ["Rub a paw balm such as Musher's Secret or a plain beeswax balm into the pads once or twice a day, "
                 "ideally before a nap so it soaks in; plain coconut oil works in a pinch. Rinse off ice melt and "
                 "salt after winter walks, avoid hot pavement, and see a vet if the cracks bleed, smell or keep "
                 "coming back, since allergies and some skin conditions show up as dry pads."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.dogs.limping",
     "any": ["limp", "limps", "limping", "favoring", "favouring", "holding up his paw", "holding up her paw",
             "holding his paw up", "holding her paw up", "lame", "hopping on three legs", "three legs"],
     "also": [DOG],
     # Stiffness in an older dog is arthritis (pets.dogs.joints).
     "not": NOT_DOG + OTHER_PETS + SENIOR + ["arthritis", "stiff*", "getting up", "in the morning", "mornings",
                                             "hips", "hip dysplasia", "after surgery", "cast"],
     "answers": ["Check the paw first: look between the toes and pads for a thorn, burr, cut or torn nail, and press "
                 "gently along the leg to find a sore spot. If it is mild and your dog still puts weight on it, rest "
                 "with leash-only potty trips for 24 to 48 hours; see a vet if it lasts longer, the leg is held up, "
                 "there is swelling or it followed a fall, since sprains, torn ligaments and fractures need an exam. "
                 "Never give human pain pills."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.senior.hiking",
     "any": ["hike", "hikes", "hiking", "trail", "trails", "long walk*", "mountain*", "backpacking", "camping trip*"],
     "also": [DOG, SENIOR],
     "not": NOT_DOG + OTHER_PETS + PUPPY + ["pack for", "packing", "bring for"],
     "answers": ["Often yes, with adjustments: pick shorter, flatter trails with shade and water, go in the cool hours, "
                 "and plan a rest every 20 to 30 minutes. Watch for lagging, heavy panting or lying down, and check "
                 "for stiffness or limping the next day, which means the outing was too long. A harness with a "
                 "handle helps over rocks, and a vet check first is wise if your dog has arthritis or a heart "
                 "condition."],
     "ask": "",
     "weight": 0.1},
]
