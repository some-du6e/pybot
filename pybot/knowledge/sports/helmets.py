"""Helmets: what to look for when buying one (bike, ski and snowboard, motorcycle, skate, horse
riding), when to replace or how to clean one, and whether you need one for cycling (fit is
transport.cycling.helmet_fit in knowledge/transport/getting_around.py). Knowledge ENTRIES (see
pybot/modules/knowledge.py); the sports module ignores this file. The transport module's mode
"gear" cells answer the broader "what gear do I need for cycling?", and they also catch any ask
that says "helmet", so the weight lifts these narrower asks over them."""

_CHOOSE = ["look for", "looking for", "choose", "choosing", "pick", "picking", "buy", "buying", "purchase",
           "shopping for", "shop for", "best", "a good", "which", "what kind", "what type", "what sort", "features",
           "recommend*", "worth it", "worth the", "get a", "getting a", "should i get", "important"]
_LATER = ["replace*", "replacing", "expire*", "expiry", "expiration", "crash*", "clean*", "wash*"]
_BIKE = ["bike", "bikes", "bicycle", "bicycles", "cycling", "biking", "cyclist", "cyclists", "commut*", "e bike",
         "ebike", "e bikes"]
_SKI = ["ski", "skis", "skiing", "skier", "skiers", "snowboard*", "slopes"]
_MOTO = ["motorcycle", "motorcycles", "motorbike", "motorbikes", "moped", "mopeds", "dirt bike", "dirt bikes"]
_SKATE = ["skateboard*", "skating", "skate", "skates", "skater", "rollerblad*", "inline skat*", "roller skat*",
          "longboard*", "scooter", "scooters", "kick scooter*"]
_HORSE = ["horse", "horses", "horseback", "equestrian", "pony", "ponies", "show jumping", "dressage", "riding lessons",
          "riding helmet*"]
# "a bike helmet" counts twice with "helmet*", so a typed ask outranks the transport gear cells.
_TYPED = ["bike helmet*", "bicycle helmet*", "cycling helmet*", "ski helmet*", "snowboard helmet*",
          "motorcycle helmet*", "skate helmet*", "skateboard helmet*", "riding helmet*", "kids helmet*"]
_SPORT_HELMETS = ["hockey", "football", "lacrosse", "baseball", "batting", "softball", "climbing", "welding",
                  "hard hat*", "construction", "military", "astronaut*"]

ENTRIES = [
    {"id": "sports.helmets.bike_choose",
     "any": ["helmet*"],
     "also": [_BIKE, _CHOOSE],
     "not": _LATER + _SKI + _MOTO + _HORSE + _SPORT_HELMETS + ["skateboard*", "rollerblad*"],
     "weight": 0.15,
     "answers": ["Check for a safety certification first (CPSC in the US, EN 1078 in Europe), then the fit: it should "
                 "sit level and snug, about two finger-widths above your eyebrows, without rocking. A rotational-impact "
                 "liner like MIPS, plenty of vents and a bright color are worth having too."]},
    {"id": "sports.helmets.ski_choose",
     "any": ["helmet*"],
     "also": [_SKI, _CHOOSE],
     "not": _LATER + _MOTO + _HORSE + _SPORT_HELMETS,
     "weight": 0.15,
     "answers": ["Pick one certified to ASTM F2040 or EN 1077, ideally with MIPS, and try it on with your goggles: there "
                 "should be no gap between the goggle frame and the brim. It should feel snug all round with no "
                 "pressure points, and adjustable vents and removable ear pads help on both warm and cold days."]},
    {"id": "sports.helmets.motorcycle_choose",
     "any": ["helmet*"],
     "also": [_MOTO, _CHOOSE],
     "not": _LATER + _SKI + _HORSE + _SPORT_HELMETS,
     "weight": 0.15,
     "answers": ["Go for a full-face helmet, which also protects your chin, with a DOT label in the US or ECE 22.06 in "
                 "Europe; Snell approval is a bonus. It should feel snug all round without pressure points and stay put "
                 "when you push up on the back with the strap done up. A clear anti-fog visor and good vents make long "
                 "rides much nicer."]},
    {"id": "sports.helmets.skate_choose",
     "any": ["helmet*"],
     "also": [_SKATE, _CHOOSE],
     "not": _LATER + _SKI + _MOTO + _HORSE + _SPORT_HELMETS + ["ice", "figure skat*"],
     "weight": 0.15,
     "answers": ["Get one certified for skateboarding, ASTM F1492, or dual-certified with CPSC so it also counts for bike "
                 "riding. Skate helmets come down lower at the back to protect you in backward falls, and it should sit "
                 "level and snug, with room for just one finger under the chin strap."]},
    {"id": "sports.helmets.horse_choose",
     "any": ["helmet*"],
     "also": [_HORSE, _CHOOSE + ["need"]],
     "not": _LATER + _SKI + _MOTO + _SPORT_HELMETS,
     "weight": 0.15,
     "answers": ["Choose a helmet certified for riding, such as ASTM F1163 with SEI in the US or PAS 015 or VG1 in the "
                 "UK and Europe, since bike helmets aren't tested for falls from a horse. Try several brands, because "
                 "head shapes vary, and pick one that sits level and snug with the harness done up."]},
    {"id": "sports.helmets.replace",
     "any": ["helmet*"] + _TYPED,
     "also": [["replace*", "replacing", "expire*", "expiry", "expiration", "how long do", "how long does",
               "how long will", "how long should", "lifespan", "how old", "too old", "after a crash", "after a fall",
               "after an accident", "crashed", "i fell", "hit my head", "still safe", "new one"]],
     "not": _SPORT_HELMETS,
     "weight": 0.2,
     "answers": ["Replace a helmet after any crash where it takes a hit, even if it looks fine, because the foam inside "
                 "crushes to absorb the blow and only works once. Otherwise most makers suggest a new one about every "
                 "five years, or sooner if the straps, buckle or shell are worn or cracked."]},
    {"id": "sports.helmets.need_bike",
     "any": ["helmet*"],
     "also": [_BIKE, ["do i need", "do i really need", "do you need", "need to wear", "have to wear", "should i wear",
                      "should you wear", "necessary", "required", "require", "law", "laws", "legal", "illegal",
                      "mandatory", "worth wearing", "is it safe without", "without a helmet"]],
     "not": _MOTO + _SKI + _HORSE + _SPORT_HELMETS,
     "weight": 0.12,
     "answers": ["Yes, wear one on every ride: in a crash a helmet cuts the risk of a serious head injury by about "
                 "two-thirds, and most crashes happen on ordinary short trips. Whether it's the law depends on where "
                 "you live: many US states require them for kids, while Australia and New Zealand require them for "
                 "everyone."]},
    {"id": "sports.helmets.clean",
     "any": ["helmet*"] + _TYPED,
     "also": [["clean*", "wash*", "smell*", "stink*", "sweaty", "sanitiz*", "disinfect*", "pads"]],
     "not": _SPORT_HELMETS,
     "weight": 0.2,
     "answers": ["Wipe the shell and straps with mild soap, lukewarm water and a soft cloth, take the pads out and "
                 "hand-wash them, then let everything air-dry away from heat. Skip solvents, strong cleaning sprays "
                 "and the dishwasher, which can weaken the foam and shell."]},
]
