"""How well animals see, hear, smell, taste and feel: "Do dogs have good eyesight?", "Can cats see
in the dark?", "Are dogs color blind?", "How far can an eagle see?", "How do bats find their way in
the dark?", "Why do snakes flick their tongues?", "How do sharks find their prey?", "Which animal has
the best sense of smell?", "What senses do animals have that humans don't?".

Before this module these asks got the 0.01 "more detail" reply, a care row (a dog's eyesight ask got
the blind-dog care entry) or the human five-senses list. The answer is a cell of an animal x sense
table (_CELLS); an animal with no cell for the sense asked stands down rather than answer another
sense. The ask clause must name the animal and the sense, the sense after the animal ("do dogs
see...", "a cat's night vision") or tied to it ("the eyesight of an eagle"), and a pet ask about a
problem (going blind, ear infections, fear of noises, a smelly coat) is left to the care entries.
"""

import re

from ..core.types import Candidate

SCORE = 0.8        # a specific cell: above the broad pet rows (0.57-0.72) and the senses list (0.62)
SCORE_GENERAL = 0.76  # superlatives and asks about animals in general


def _rx(bodies):
    return re.compile(r"(?:^| )(?:" + "|".join(bodies) + r")(?= |$|\?)")


# Specific names before the groups that contain them ("birds of prey" before "birds").
_ANIMALS = [
    ("eagle", _rx([r"eagles?", r"eagle's", r"hawks?", r"hawk's", r"falcons?", r"birds? of prey", r"raptors?"])),
    ("dog", _rx([r"dogs?", r"dog's", r"pupp(?:y|ies)", r"puppy's", r"pups?", r"canines?", r"doggy", r"doggie",
                 r"bloodhounds?", r"beagles?", r"german shepherds?", r"labradors?", r"retrievers?", r"poodles?",
                 r"huskies", r"husky"])),
    ("cat", _rx([r"cats?", r"cat's", r"kittens?", r"kitten's", r"kitty", r"kitties", r"felines?"])),
    ("bat", _rx([r"bats", r"bat's", r"a bat", r"the bat", r"fruit bats?"])),
    ("owl", _rx([r"owls?", r"owl's"])),
    ("snake", _rx([r"snakes?", r"snake's", r"rattlesnakes?", r"pythons", r"vipers?", r"cobras?", r"serpents?"])),
    ("shark", _rx([r"sharks?", r"shark's"])),
    ("bee", _rx([r"bees", r"bee's", r"a bee", r"honey ?bees?", r"bumble ?bees?"])),
    ("butterfly", _rx([r"butterfl(?:y|ies)", r"butterfly's", r"moths?"])),
    ("dolphin", _rx([r"dolphins?", r"dolphin's", r"porpoises?"])),
    ("whale", _rx([r"whales?", r"whale's", r"humpbacks?"])),
    ("elephant", _rx([r"elephants?", r"elephant's"])),
    ("horse", _rx([r"horses?", r"horse's", r"pon(?:y|ies)"])),
    ("catfish", _rx([r"catfish"])),
    ("fish", _rx([r"fish", r"fishes", r"fish's", r"goldfish", r"salmon"])),
    ("ant", _rx([r"ants", r"ant's", r"an ant"])),
    ("insect", _rx([r"insects?", r"bugs"])),
    ("bird", _rx([r"birds?", r"bird's", r"pigeons?", r"parrots?", r"songbirds?", r"vultures?"])),
]
_PETS = frozenset(("dog", "cat", "horse"))
_GENERIC = _rx([r"animals?", r"animal's", r"creatures?", r"species", r"wildlife", r"mammals?",
                r"nocturnal animals?", r"night animals?"])
_WHICH = _rx([r"which (?:\w+ )?(?:animals?|creatures?|species|mammals?)", r"what (?:\w+ )?(?:animals?|creatures?|species|mammals?)",
              r"what kinds? of animals?", r"any animals?", r"animals? (?:that|which|with)", r"who has"])
_BEST = _rx([r"best", r"strongest", r"keenest", r"sharpest", r"most sensitive", r"most powerful", r"greatest",
             r"highest", r"most amazing", r"most incredible", r"most acute", r"most developed", r"top"])

# Senses in the order they are tried, the narrow ones first: "can cats see in the dark" is a night vision
# ask and "do dogs see colors" a color ask, not eyesight.
_FACETS = [
    ("detect", _rx([r"smell (?:fear|cancer|illness|disease\w*|sickness|emotions?|pregnan\w*|seizures?|diabetes|"
                    r"low blood sugar|covid|drugs?|bombs?|explosives?|stress|when (?:you|we|someone|people|i|a person)|"
                    r"if (?:you|we|someone|i|a person))", r"sniff out", r"sniffer dogs?", r"detection dogs?",
                    r"bomb dogs?", r"drug dogs?"])),
    ("tv", _rx([r"tv", r"television", r"screens?", r"phone screens?", r"facetime", r"video calls?"])),
    ("wet_nose", _rx([r"wet noses?", r"noses? (?:is |are |so |always |feel |feels )*(?:wet|cold|moist|damp)",
                      r"cold noses?"])),
    ("glow", _rx([r"glow\w*", r"shine in the dark", r"shiny eyes", r"eyeshine", r"eyes shine", r"eyes reflect\w*",
                  r"reflective eyes"])),
    ("color", _rx([r"colou?rs?", r"colou?r ?blind\w*", r"black and white", r"in colou?r", r"ultraviolet", r"uv",
                   r"see (?:the colou?r )?(?:red|green|blue|yellow|purple|orange|pink)"])),
    ("talk", _rx([r"communicat\w*", r"talk to each other", r"call to each other", r"waggle dance",
                  r"tell each other", r"send messages?", r"sing\w*", r"songs?"])),
    ("navigate", _rx([r"navigat\w*", r"find (?:their|its) way", r"echolocat\w*", r"sonar", r"know where to (?:go|fly|swim)",
                      r"find (?:their|its) way home", r"not bump into", r"avoid (?:bumping|hitting|obstacles)",
                      r"know where to migrate", r"find (?:their|its) way when (?:they|it) migrates?"])),
    ("hunt", _rx([r"find (?:their |its |the )?(?:prey|food|flowers?|nectar|a meal|meals|mice|fish|insects|bugs)",
                  r"hunt\w*", r"catch (?:their |its )?(?:prey|food|fish|mice|insects|bugs)",
                  r"track (?:their |its )?prey", r"locate (?:their |its )?(?:prey|food)", r"sense (?:their |its )?prey"])),
    ("heat", _rx([r"(?:sense|feel|detect|see) (?:body )?heat", r"heat (?:sensing|seeking|sensors?|pits?|vision)",
                  r"infrared", r"heat of (?:their|its) prey"])),
    ("head", _rx([r"turn (?:their|its|his|her) heads?", r"heads? (?:all the way )?around", r"rotate (?:their|its) heads?",
                  r"spin (?:their|its) heads?", r"turn (?:their|its) heads? so far"])),
    ("blind", _rx([r"blind"])),
    ("tongue", _rx([r"tongues?"])),
    ("smell", _rx([r"smell", r"smells", r"smelling", r"sense of smell", r"noses?", r"nose's", r"scents?"])),
    ("taste", _rx([r"taste", r"tastes", r"tasting", r"taste ?buds?", r"sense of taste"])),
    ("hearing", _rx([r"hear", r"hears", r"hearing", r"ears?", r"sense of hearing", r"dog whistles?",
                     r"high ?pitch\w*", r"ultrasound", r"infrasound"])),
    ("touch", _rx([r"whiskers?", r"sense of touch", r"feelers?", r"antennae", r"antennas?", r"barbels?"])),
    # Darkness tied to sight: "why does my dog howl at night" is not a night vision ask.
    ("dark", _rx([r"night ?vision", r"(?:see|sees|seeing|eyesight|vision|sight|eyes) (?:\w+ ){0,3}?(?:in the dark|at night|"
                  r"in (?:dim|low) light|in (?:the )?darkness|in pitch black|in total darkness|when it is dark|"
                  r"with no light)", r"(?:in the dark|at night) (?:\w+ ){0,2}?(?:see|sees|eyes)"])),
    ("sight", _rx([r"eyesight", r"vision", r"sight", r"eyes", r"eye", r"see", r"sees", r"seeing", r"nearsighted",
                   r"farsighted"])),
    ("senses", _rx([r"senses", r"sense", r"super ?senses", r"perceive", r"experience the world", r"sense the world"])),
]

# Asks that point at a sense in another way, or at the animal doing something it senses with.
_ASKED = _rx([r"tell me", r"explain", r"i wonder\w*", r"i want to know", r"i would like to know", r"i am curious",
              r"curious (?:about|whether|if|how)", r"wondering"])

# A pet ask about a problem or a care task, not about what the sense can do.
_PET_PROBLEM = _rx([
    r"go(?:ing|ne)? blind", r"went blind", r"is blind", r"blind (?:dog|cat|puppy|kitten|horse)s?", r"half blind",
    r"losing (?:\w+ )?(?:sight|eyesight|vision|hearing)", r"lost (?:\w+ )?(?:sight|eyesight|vision|hearing)",
    r"cataracts?", r"infect\w*", r"discharge", r"goop\w*", r"gunk\w*", r"crust\w*", r"swollen", r"swelling",
    r"red eyes?", r"eyes? (?:are|is|look\w*|seem\w*|went|turned|getting) (?:\w+ )?(?:red|cloudy|watery|swollen|weird|blue)",
    r"ears? (?:are|is|look\w*|seem\w*) (?:\w+ )?(?:red|swollen|hot|smelly|dirty|itchy|sore)", r"cloudy", r"watery",
    r"tear stains?", r"weeping", r"squint\w*", r"itch\w*", r"scratch\w*", r"mites?", r"ear wax", r"earwax", r"clean\w*",
    r"drops", r"vets?", r"vet's", r"veterinar\w*", r"injur\w*", r"hurt\w*", r"pain\w*", r"bleed\w*", r"allerg\w*",
    r"deaf\w*", r"old age", r"getting old\w*", r"senior", r"elderly", r"aging", r"ageing", r"scared", r"afraid",
    r"fearful", r"frighten\w*", r"anxi\w*", r"panic\w*", r"nervous", r"fireworks?", r"thunder\w*", r"bark\w*",
    r"meow\w*", r"hiss\w*", r"growl\w*", r"stop", r"train\w*", r"teach\w*", r"punish\w*", r"vomit\w*", r"diarrh\w*",
    r"lethar\w*", r"worried", r"worry\w*", r"concern\w*", r"problems?", r"wrong", r"normal", r"shak\w* (?:his|her|its) head",
    r"head shak\w*", r"bumps? into", r"bumping into", r"dry noses?", r"cracked", r"runny", r"sneez\w*", r"nosebleeds?",
    r"seizures?", r"stroke", r"tumou?rs?", r"lumps?"])
_PET_FOOD = _rx([r"good for", r"bad for", r"healthy for", r"safe for", r"ok for", r"okay for", r"vitamin\w*",
                 r"supplement\w*", r"carrots?", r"eat\w*", r"feed\w*", r"food", r"foods", r"treats?", r"diet"])
# Smells, food and the other senses of an animal word.
_NOT = _rx([r"smells? (?:bad|funny|weird|awful|terrible|strange|fishy|off|like|so bad)", r"stinks?", r"stinky",
            r"smelly", r"odou?rs?", r"bad smell", r"the smell of", r"smell coming", r"breath", r"cook\w*", r"recipes?",
            r"grill\w*", r"fried", r"fry", r"frying", r"bake\w*", r"menu", r"restaurant\w*", r"gone bad", r"go bad",
            r"goes bad", r"spoil\w*", r"sushi", r"fillets?", r"spelling bees?", r"baseball", r"softball", r"cricket",
            r"python (?:code|script|program\w*)", r"in python", r"catfish(?:ed|ing)", r"hot dogs?", r"corn dogs?",
            r"movies?", r"films?", r"cartoons?", r"lyrics", r"novels?", r"stuffed", r"plush", r"toy (?:dog|cat)s?",
            r"robot\w*", r"tattoos?", r"costumes?", r"logos?", r"mascots?", r"teams?"])

_ALL = "*"  # a cell that answers every sense of that animal

_CELLS = {
    "dog": {
        "sight": "Dogs see less sharply than we do, roughly 20/75 vision, so a detail we can make out at 75 feet "
                 "they need to be about 20 feet away to see. They make up for it with a wider field of view, about "
                 "240 degrees to our 180, better sight in dim light and a sharp eye for movement.",
        "color": "Dogs aren't color blind in the black-and-white sense: they see blues and yellows, but reds and "
                 "greens look brownish or gray, much like a person with red-green color blindness. That's why a red "
                 "ball on green grass is hard for a dog to spot, while a blue or yellow toy stands out.",
        "dark": "Dogs see much better than we do in dim light, thanks to extra light-sensing rod cells and a "
                "mirror-like layer behind the retina, the tapetum lucidum, which also makes their eyes glow in "
                "photos. They can't see in total darkness, though, so at night they lean on their nose and ears.",
        "hearing": "Dogs hear far better than we do: they pick up sounds about four times farther away and high "
                   "pitches up to about 45,000 hertz, more than twice our limit of 20,000, which is why a dog "
                   "whistle works. Around 18 muscles in each ear let them swivel and tilt it to pinpoint a sound.",
        "smell": "A dog's nose is 10,000 to 100,000 times more sensitive than ours: dogs have up to 300 million "
                 "scent receptors to our 6 million, and a big part of their brain works on smells. That's how they "
                 "follow a trail that's days old and can be trained to sniff out drugs, explosives and even some "
                 "diseases.",
        "detect": "Yes, dogs can pick up changes in our scent that we can't: trained dogs detect some cancers, "
                  "low blood sugar and even COVID-19, and studies show dogs can smell the stress chemicals in a "
                  "frightened person's sweat and breath. Their noses are 10,000 to 100,000 times more sensitive "
                  "than ours.",
        "wet_nose": "A dog's nose is wet because it makes a thin layer of mucus that traps scent particles, which "
                    "helps him smell, and dogs lick their noses to keep it that way. A dry nose on its own isn't a "
                    "sign of illness; it often dries out after a nap, in the sun or in dry air.",
        "taste": "Dogs have about 1,700 taste buds to our 9,000 or so, so taste matters much less to them than "
                 "smell. They can taste sweet, sour, salty and bitter, and they even have taste buds tuned to "
                 "water on the tip of the tongue.",
        "touch": "A dog's whiskers are touch sensors: each one sits in a nerve-packed follicle and feels air "
                 "movement and nearby objects, which helps a dog sense things close to its face and in the dark. "
                 "Don't trim them, since they're part of how your dog reads the world.",
        "tv": "Yes, dogs can see TV, and modern screens refresh fast enough that the picture looks smooth to them, "
              "not flickery like old sets did. They react most to moving animals, especially other dogs, and to "
              "sounds like barking or squeaks, though they see the colors mainly as blues and yellows.",
        "glow": "Dogs' eyes glow in the dark because of the tapetum lucidum, a mirror-like layer behind the retina "
                "that bounces light back through the eye for a second chance to see it. It helps them see in dim "
                "light, and it's why their eyes shine green, yellow or blue in photos and headlights.",
        "senses": "Smell is a dog's strongest sense, 10,000 to 100,000 times keener than ours, followed by hearing, "
                  "which catches sounds four times farther away and pitches far higher than we can hear. Their "
                  "eyesight is blurrier than ours and they see mainly blues and yellows, but they spot movement "
                  "and see in dim light very well.",
    },
    "cat": {
        "sight": "Cats see less sharply than we do, roughly 20/100 to 20/200 vision, and they're a little "
                 "nearsighted, so faraway things look blurry. In return they have a wider field of view (about 200 "
                 "degrees), an excellent eye for movement and great night vision.",
        "color": "Cats see some colors, but fewer than we do: blues and greens look clear, while reds and pinks "
                 "look dull or grayish, a bit like red-green color blindness in people. Their eyes trade color for "
                 "night vision, with far more light-sensing rod cells than ours.",
        "dark": "Cats can't see in total darkness, but they need only about a sixth of the light we do. Big "
                "pupils, lots of light-sensing rod cells and a mirror-like layer behind the retina (the tapetum "
                "lucidum, which makes their eyes glow) let them hunt at dawn and dusk, and their whiskers help them "
                "feel their way.",
        "hearing": "Cats have some of the best hearing of any pet, picking up high pitches up to about 64,000 "
                   "hertz, three times higher than we can, so they hear the faint squeaks of mice. Each ear has 32 "
                   "muscles and can swivel about 180 degrees on its own to pinpoint a sound.",
        "smell": "A cat's sense of smell is about 14 times stronger than ours, and a second scent organ in the "
                 "roof of the mouth, the Jacobson's organ, lets her 'taste' smells, which is why cats sometimes "
                 "sniff with their mouth open. Smell is how cats recognize people, food and their own territory.",
        "wet_nose": "A cat's nose is usually slightly damp because a thin layer of moisture traps scent "
                    "particles and helps her smell. It's normal for it to be dry or warm at times, such as after a "
                    "nap or in the sun, so a dry nose on its own isn't a sign of illness.",
        "taste": "Cats can't taste sweet things: as strict meat eaters they lost the working gene for sweet taste, "
                 "so sugar does nothing for them. They have only about 470 taste buds to our 9,000 or so, which is "
                 "why smell and texture matter more when they pick their food.",
        "touch": "Whiskers are a cat's touch radar: each one is rooted deep in nerve-packed skin and feels the "
                 "slightest touch or air movement, helping her judge if she fits through a gap, find her way in the "
                 "dark and sense prey up close. Never trim them, since it leaves a cat confused and clumsy.",
        "tv": "Yes, cats can see TV, and fast modern screens look smooth to them. Many cats love videos of birds, "
              "fish and mice, since quick, darting movement triggers their hunting instinct, though they see the "
              "colors as mostly blues and greens.",
        "glow": "Cats' eyes glow in the dark because of the tapetum lucidum, a mirror-like layer behind the retina "
                "that bounces light back through the eye for a second chance to see it. It's one reason cats need "
                "only about a sixth of the light we do, and why their eyes shine green or gold in photos.",
        "senses": "Cats rely most on hearing and smell: they hear pitches three times higher than we can and smell "
                  "about 14 times better. Their eyes see less detail and color than ours but work in a sixth of the "
                  "light we need, and their whiskers feel air currents and tight spaces.",
    },
    "bat": {
        "blind": "No, bats aren't blind: all bats can see, and big fruit bats see very well. Most small bats also "
                 "use echolocation, sending out high-pitched calls and listening for the echoes, to find insects "
                 "and dodge obstacles in the dark.",
        _ALL: "Most bats find their way in the dark by echolocation: they send out high-pitched calls, mostly too "
              "high for us to hear, and listen to the echoes that bounce back to work out where trees, walls and "
              "insects are, and even how big they are. Bats aren't blind, though: fruit bats in particular see well "
              "and find food by sight and smell.",
    },
    "owl": {
        "hearing": "Owls can hunt by sound alone: a barn owl can catch a mouse in total darkness because its ears "
                   "sit at different heights on its head, so it can tell exactly where a rustle comes from, and its "
                   "dish-shaped face funnels sound to them. Soft-edged feathers keep its own flight almost silent.",
        "head": "Owls turn their heads so far, up to 270 degrees, because their eyes can't move in their sockets: "
                "they're huge tube shapes held in place by bone. Extra neck bones (14, twice our 7) and special "
                "blood vessels let them twist that far without cutting off blood to the brain.",
        "color": "Owls see little color: their eyes are packed with light-sensing rod cells for night vision and "
                 "have few of the cone cells that see color. That trade lets them hunt in light far too dim for "
                 "us.",
        _ALL: "Owls rely on sharp night vision and superb hearing: their big, tube-shaped eyes are packed with "
              "light-sensing rod cells, so they need far less light than we do, and their lopsided ears, set at "
              "different heights, let a barn owl catch a mouse in total darkness by sound alone. Their eyes can't "
              "move, so they turn their heads up to 270 degrees instead.",
    },
    "eagle": {
        "sight": "Eagles have some of the sharpest eyesight of any animal, about four to five times sharper than "
                 "ours, so a golden eagle can spot a rabbit from around 3 kilometers (2 miles) away. Their eyes are "
                 "huge for their head and packed with light-sensing cells, with two focus spots, one for looking "
                 "ahead and one for the side.",
        "color": "Eagles and hawks see colors at least as well as we do, and many raptors also see some "
                 "ultraviolet light. Combined with eyesight four to five times sharper than ours, that helps them "
                 "spot prey moving in grass from high above.",
        "hunt": "Eagles hunt mainly by sight: their eyes are four to five times sharper than ours, so they can "
                "spot a rabbit or a fish from more than a kilometer up, then dive and grab it with their powerful "
                "talons.",
        "senses": "Sight is an eagle's main sense, about four to five times sharper than ours, enough to spot a "
                  "rabbit from around 3 kilometers (2 miles) away. Their hearing is about as good as ours, and like "
                  "most birds they have a weak sense of smell.",
    },
    "snake": {
        "smell": "Snakes smell with their tongues: each flick picks up scent particles from the air and ground and "
                 "carries them to a scent organ in the roof of the mouth, the Jacobson's organ, and the forked tip "
                 "tells them which side a smell is coming from. That's how they track prey and find mates.",
        "tongue": "Snakes flick their tongues to smell: each flick picks up scent particles from the air and "
                  "ground and carries them to a scent organ in the roof of the mouth, the Jacobson's organ, and the "
                  "forked tip tells them which side a smell is coming from. That's how they track prey and find "
                  "mates.",
        "heat": "Pit vipers like rattlesnakes, plus pythons and boas, can sense the body heat of prey: pits on "
                "their face detect infrared, so they can 'see' a warm mouse in total darkness. Other snakes hunt "
                "mostly by smell, using their flicking tongue.",
        "hearing": "Snakes have no outer ears, but they aren't deaf: their inner ear is connected to the jawbone, "
                   "so they feel vibrations through the ground and hear low sounds, though most of what we say is "
                   "too high for them. A charmer's cobra follows the flute's movement, not the music.",
        "sight": "Most snakes see fairly poorly and notice movement more than detail, though tree snakes and some "
                 "daytime hunters see better. They make up for it with their tongue, which smells the air, and pit "
                 "vipers, pythons and boas also sense the body heat of prey.",
        "senses": "Snakes rely mostly on smell, flicking their tongue to carry scents to an organ in the roof of "
                  "their mouth, and they feel ground vibrations through their jaw instead of hearing like we do. "
                  "Pit vipers, pythons and boas can also sense the body heat of prey, so they can hunt in total "
                  "darkness.",
    },
    "shark": {
        "smell": "Sharks have a superb sense of smell: they can pick up blood at about one part per million and "
                 "follow the trail from hundreds of meters away, turning toward whichever nostril smells it "
                 "stronger. The tale that they smell a single drop from miles off is an exaggeration, though.",
        "sight": "Sharks see quite well in dim water: like cats, they have a mirror-like layer behind the retina "
                 "that boosts low light, though most see little or no color. Up close, their electric sense and "
                 "the lateral line along their body take over from their eyes.",
        "hearing": "Sharks hear low-pitched sounds very well, like the splashing of a struggling fish, from "
                   "hundreds of meters away. Their ears are inside the head, with only tiny openings on top, and "
                   "they also feel water movement through the lateral line along their sides.",
        _ALL: "Sharks find prey with a set of super senses: a keen nose that picks up blood at about one part per "
              "million, a lateral line along each side that feels movement in the water, and jelly-filled pores "
              "on the snout (the ampullae of Lorenzini) that sense the tiny electric fields of living animals, even "
              "ones hidden in sand.",
    },
    "bee": {
        "color": "Bees see color, but a different range from ours: they see blue, green and ultraviolet but not "
                 "red, which looks black to them. Many flowers have ultraviolet patterns we can't see that guide "
                 "bees to the nectar, which is why bees favor blue, purple and yellow flowers.",
        "talk": "Honeybees talk with the waggle dance: a forager back at the hive waggles in a figure-eight, and "
                "the angle of the waggle shows the direction of the flowers compared with the sun while its length "
                "shows how far away they are. Bees also share smells (pheromones) to raise alarms and mark the way.",
        "smell": "Bees smell with their antennae, and their sense of smell is keen enough that they've been "
                 "trained to sniff out explosives. They find flowers by scent and color, and use scent signals "
                 "called pheromones to raise alarms and guide nestmates.",
        "hearing": "Bees have no ears, but they feel sound as vibration: sensors in their legs and antennae pick "
                   "up the buzzing and tremors of other bees, which matters during the waggle dance in the dark "
                   "hive.",
        _ALL: "Bees find flowers by color and scent: they see ultraviolet patterns on petals that work like "
              "landing lights, smell flowers with their antennae, and when one finds a good patch it tells the "
              "hive where it is with a waggle dance.",
    },
    "butterfly": {
        "hearing": "Most butterflies have no ears, but many sense sound vibrations through thin, eardrum-like "
                   "patches on their wings, and some moths can hear the high-pitched calls of the bats that hunt "
                   "them, then dive to escape.",
        _ALL: "Butterflies taste with their feet: sensors on their legs tell a female whether a leaf is the right "
              "plant for her caterpillars, and they sip nectar through a long, coiled tongue called a proboscis. "
              "They smell with their antennae, and they see colors we can't, including ultraviolet.",
    },
    "dolphin": {
        "talk": "Dolphins talk with clicks, squeaks and whistles, and each dolphin has its own 'signature whistle' "
                "that works like a name, which others copy to call it. They also use body language like leaps, "
                "tail slaps and head nods.",
        "sight": "Dolphins see well both underwater and in air, and in murky water they switch to echolocation: "
                 "they send out clicks and listen to the echoes to find fish and judge their size, shape and "
                 "distance.",
        _ALL: "Dolphins use echolocation: they send out rapid clicks from a fatty organ in their forehead, the "
              "melon, and listen to the echoes through their lower jaw to find fish and tell their size, shape and "
              "distance, even in murky water. They also see well both in and out of the water.",
    },
    "whale": {
        "talk": "Whales talk with sound, which carries far underwater: humpback males sing long, repeating songs "
                "that can be heard many kilometers away, blue and fin whales make deep rumbles that may travel "
                "hundreds of kilometers, and toothed whales like orcas use clicks and whistles.",
        "navigate": "Toothed whales like orcas and sperm whales find their way and their food by echolocation, "
                    "sending out clicks and listening to the echoes. Great whales on long migrations seem to use "
                    "the sea floor, ocean currents, the sun and possibly Earth's magnetic field.",
        "senses": "Hearing is a whale's most important sense, since sound carries far in water: toothed whales use "
                  "echolocation to find food, and great whales call to each other over huge distances. Their "
                  "eyesight is fair, and most have little or no sense of smell.",
    },
    "elephant": {
        "smell": "Elephants may have the best sense of smell of any animal: African elephants have about 2,000 "
                 "smell genes, roughly five times as many as people and twice as many as dogs, and they can smell "
                 "water from kilometers away. The trunk holds the nose and doubles as a sensitive hand.",
        "sight": "Elephants have fairly weak eyesight and see best in dim light, so they rely mostly on their "
                 "superb sense of smell and on hearing, including rumbles too low for us to hear.",
        "talk": "Elephants communicate with deep rumbles, many too low for us to hear (infrasound), that travel "
                "several kilometers through the air and the ground. Other elephants pick up the vibrations through "
                "their sensitive feet and trunk, so herds keep in touch over long distances.",
        "hearing": "Elephants hear sounds far too low for us, called infrasound, and use deep rumbles that carry "
                   "several kilometers to keep in touch. They also pick up those vibrations through their feet and "
                   "trunk, and their big ears help pinpoint where a sound comes from.",
        "senses": "Smell is an elephant's strongest sense, among the best of any animal, followed by hearing that "
                  "picks up rumbles too low for us, even through their feet. Their eyesight is fairly weak, and "
                  "their trunk is a superb touch organ.",
    },
    "horse": {
        "sight": "Horses see almost all the way around them, about 350 degrees, because their eyes sit on the "
                 "sides of the head, but they have blind spots right in front of the nose and directly behind them, "
                 "so never walk up behind a horse without speaking. They see some colors, mainly blues and "
                 "yellows, and spot movement very well.",
        "color": "Horses see some colors, mainly blues and yellows, while reds and greens look dull, much like "
                 "red-green color blindness in people. They're far better than us at spotting movement around "
                 "them.",
        "hearing": "Horses hear higher pitches than we do, and each ear can turn about 180 degrees on its own, "
                   "which is why a horse's ears flick toward every sound. Where the ears point tells you what has "
                   "its attention.",
        "senses": "Horses rely on sight and hearing to spot danger early: their side-set eyes see almost all the "
                  "way around, and each ear swivels on its own toward sounds. They also have a good sense of smell "
                  "and very sensitive skin, especially around the muzzle.",
    },
    "catfish": {
        _ALL: "Catfish are swimming tongues: they have taste buds all over their body, more than 100,000 of them, "
              "so they can taste food just by touching it with their whiskers (barbels) or skin, which lets them "
              "find food in muddy, dark water.",
    },
    "fish": {
        "hearing": "Fish have no outer ears, but they do hear: inner ears inside the skull pick up sound "
                   "vibrations in the water, and in many fish the swim bladder works like an amplifier. A lateral "
                   "line, a row of tiny sensors along each side, also lets fish feel movement and pressure changes.",
        "color": "Many fish see color well, and some, like goldfish, even see ultraviolet light that we can't. "
                 "Fish in deep or murky water see fewer colors, since red light fades out first underwater.",
        "sight": "Most fish see well up close, with round lenses built for focusing underwater, and many see color, "
                 "some even ultraviolet. They also feel movement around them through the lateral line along their "
                 "sides, which helps in murky water.",
        "smell": "Fish smell through nostrils called nares, which are only for smelling, not breathing, and some "
                 "have a superb nose: salmon find their way back to the stream where they hatched by its smell, "
                 "and sharks pick up blood at about one part per million.",
        "senses": "Besides sight, hearing, smell and taste, fish have a lateral line: a row of tiny sensors along "
                  "each side that feels movement and pressure changes in the water, which helps schools swim "
                  "together and fish sense predators in the dark. Catfish even have taste buds all over their body.",
    },
    "ant": {
        "talk": "Ants talk mostly with smell: they leave scent chemicals called pheromones to mark trails to food, "
                "raise alarms and tell nestmates apart, and they touch antennae to read each other's scent. Some "
                "also make squeaking sounds by rubbing body parts together.",
        _ALL: "Ants find food by smell: when a scout finds food, it lays a scent trail (pheromones) on its way home, "
              "and other ants follow it with their antennae, adding scent as they go, which is why ants march in "
              "lines. Many ants see poorly, so smell and touch through their antennae do most of the work.",
    },
    "insect": {
        "smell": "Most insects smell with their antennae, which are covered in tiny scent sensors: a male moth can "
                 "smell a female from more than a kilometer away. Many, like flies and butterflies, taste with "
                 "their feet, too.",
        "sight": "Most insects see with compound eyes made of hundreds or thousands of tiny lenses, which give a "
                 "blurry mosaic picture but are superb at catching movement, which is why flies are so hard to "
                 "swat. Many, like bees, also see ultraviolet light.",
        "senses": "Insects sense the world mostly through their antennae, which smell, taste and feel, and with "
                  "compound eyes that are superb at spotting movement. Many taste with their feet, and some hear "
                  "through thin eardrum-like patches on their legs or body.",
    },
    "bird": {
        "color": "Most birds see more colors than we do: they have four kinds of color cones to our three, "
                 "including one for ultraviolet light, so feathers and berries that look plain to us show bright "
                 "patterns to a bird.",
        "sight": "Birds have some of the best eyesight of any animals, with big eyes for their head size and more "
                 "color cones than we have, including one for ultraviolet light. Birds of prey like eagles see four "
                 "to five times sharper than we do.",
        "navigate": "Migrating birds find their way using several clues at once: the sun by day and the stars at "
                    "night, Earth's magnetic field, which they can sense, and landmarks like coastlines, rivers and "
                    "mountains. Many young birds make their first trip on instinct alone.",
        "smell": "Most birds have a fairly weak sense of smell, but some rely on it: turkey vultures find dead "
                 "animals by smell from high in the air, and albatrosses smell food across the open ocean.",
        "hearing": "Birds hear about the same range of pitches as we do, but they're better at catching fast "
                   "changes in sound, which helps them recognize songs. Their ears are small openings hidden under "
                   "feathers on the sides of the head.",
        "senses": "Sight is most birds' strongest sense: their eyes are big for their head and see more colors than "
                  "ours, including ultraviolet. Hearing is good too, while most birds have a weak sense of smell "
                  "and taste, with exceptions like vultures.",
    },
}

# Asks about animals in general or which one is best at a sense (sense -> answer).
_BEST_CELLS = {
    "smell": "Elephants and bears are usually ranked top: African elephants have about 2,000 smell genes, the most "
             "of any animal studied, and a bear's nose is often said to be about seven times keener than a "
             "bloodhound's. Among familiar animals, dogs come next, with up to 300 million scent receptors to our "
             "6 million.",
    "hearing": "The greater wax moth holds the record, hearing pitches up to 300,000 hertz, 15 times higher than "
               "the 20,000 humans can hear. Among mammals, bats and dolphins hear past 100,000 hertz for "
               "echolocation, and owls can find a mouse in the dark by sound alone.",
    "sight": "Eagles and other birds of prey have the sharpest eyesight, about four to five times sharper than "
             "ours, enough to spot a rabbit from about 3 kilometers (2 miles) away. For color, the mantis shrimp "
             "has 12 to 16 kinds of color receptors to our three, and for night vision, owls and cats lead.",
    "dark": "Owls, cats, tarsiers and many foxes and geckos see best at night: big eyes, wide pupils and retinas "
            "packed with light-sensing rod cells let them see in a fraction of the light we need. Bats and dolphins "
            "skip sight and 'see' in the dark with echolocation instead.",
    "taste": "Catfish have the most taste buds of any animal, more than 100,000 spread over their whole body, so "
             "they taste food just by touching it. We have about 9,000, dogs about 1,700 and cats only about 470.",
    "touch": "The star-nosed mole has one of the most sensitive touch organs known: 22 fleshy tentacles on its "
             "nose with about 25,000 tiny touch sensors, which let it identify food in a fraction of a second. "
             "Cats' whiskers and elephants' trunks are also superb touch organs.",
}
_GENERAL_CELLS = {
    "extra": "Many animals have senses we lack: bats and dolphins use echolocation, sharks and platypuses sense "
             "the electric fields of prey, rattlesnakes and pythons see body heat, birds and sea turtles navigate "
             "by Earth's magnetic field, and bees see ultraviolet light.",
    "senses": "Animals use their senses to find food, spot danger, find mates and find their way, and each species "
              "leans on the sense its life needs most: dogs on smell, bats and owls on hearing, eagles on sight, "
              "and snakes on smell and heat. Some have extra senses too, like echolocation in bats and dolphins.",
    "color": "Most animals see color, just not the same colors we do: dogs, cats and horses see mainly blues and "
             "yellows, many birds, fish and insects see ultraviolet, bees can't see red, and the mantis shrimp has "
             "up to 16 kinds of color receptors to our three.",
    "dark": "Night animals see in the dark with big eyes and wide pupils that let in more light and retinas packed "
            "with light-sensing rod cells, and many, like cats and deer, have a mirror-like layer behind the retina "
            "that makes their eyes glow. Others skip sight: bats use echolocation and pit vipers sense body heat.",
    "glow": "Many animals' eyes glow at night because of the tapetum lucidum, a mirror-like layer behind the retina "
            "that bounces light back through the eye for a second chance to see in dim light. Cats, dogs, deer and "
            "many night animals have it, which is why their eyes shine in headlights; people don't.",
    "navigate": "Animals find their way with senses we barely have: birds and sea turtles read Earth's magnetic "
                "field and the sun and stars, salmon follow the smell of their home stream, and bats and dolphins "
                "use echolocation. Many also learn landmarks like coastlines and rivers.",
}
# Which general cell a sense goes to when the ask names no particular animal.
_GENERAL_OF = {"senses": "senses", "color": "color", "dark": "dark", "glow": "glow", "navigate": "navigate",
               "sight": "senses"}
_EXTRA = _rx([r"humans? (?:do not|can not|lack|cannot)", r"we (?:do not|can not|lack|cannot)",
              r"people (?:do not|can not|lack)", r"extra", r"special", r"super ?senses?", r"unusual", r"sixth sense",
              r"other than (?:the )?five", r"beyond (?:the )?five", r"besides (?:the )?five", r"more than (?:the )?five",
              r"that we do not", r"we do not have", r"humans do not have", r"weird", r"strange", r"cool"])

# Senses that fall back to another cell of the same animal.
_ALIAS = {"dark": "sight", "head": "sight", "hunt": "senses", "navigate": "senses", "blind": "sight",
          "glow": "dark", "detect": "smell", "wet_nose": "smell"}

_WORD = re.compile(r"[a-z']+")


def _first(text, table):
    """(key, start, end) of the earliest match in `text` among (key, regex) pairs; ties go to the earlier key."""
    best = None
    for key, rx in table:
        m = rx.search(text)
        if m and (best is None or m.start() < best[1]):
            best = (key, m.start(), m.end())
    return best


def _sense(ask):
    """(sense, start, end) of the first sense in _FACETS order that the ask names."""
    for key, rx in _FACETS:
        m = rx.search(ask)
        if m:
            return key, m.start(), m.end()
    return None


# A sense verb with a person as its subject is the user seeing or hearing animals ("animals to see on a
# safari", "where can I see whales?", "can you hear me?"), not an animal sensing.
_PERSON = frozenset(("to", "i", "we", "you", "me", "us", "people", "kids", "children", "visitors", "tourists"))
_VERBS = frozenset(("see", "sees", "seeing", "hear", "hears", "smell", "smells", "smelling", "taste", "tastes",
                    "tasting"))


def _person_senses(ask, facet):
    if ask[facet[1]:facet[2]].strip() not in _VERBS:
        return False
    return not _PERSON.isdisjoint(_WORD.findall(ask[:facet[1]])[-2:])


def _tied(ask, animal, facet):
    """True when the sense in the ask belongs to the animal: it comes after the animal ("do dogs see", "a
    cat's whiskers") or names it close behind ("the eyesight of an eagle", "night vision in cats")."""
    if facet[1] >= animal[2]:
        return len(_WORD.findall(ask[animal[2]:facet[1]])) <= 6
    gap = _WORD.findall(ask[facet[2]:animal[1]])
    return len(gap) <= 3 and bool(set(gap) & {"of", "in", "for", "do", "does", "can", "like"})


class AnimalSenses(object):
    name = "animal_senses"
    keywords = frozenset("""dog dogs dog's puppy puppies puppy's pup pups canine canines doggy doggie bloodhound
        bloodhounds beagle beagles shepherd shepherds labrador labradors retriever retrievers poodle poodles husky
        huskies cat cats cat's kitten kittens kitten's kitty kitties feline felines bats bat's bat owl owls owl's
        eagle eagles eagle's hawk hawks hawk's falcon falcons prey raptor raptors snake snakes snake's rattlesnake
        rattlesnakes pythons viper vipers cobra cobras serpent serpents shark sharks shark's bees bee's bee honeybee
        honeybees bumblebee bumblebees honey bumble butterfly butterflies butterfly's moth moths dolphin dolphins
        dolphin's porpoise porpoises whale whales whale's humpback humpbacks elephant elephants elephant's horse
        horses horse's pony ponies catfish fish fishes fish's goldfish salmon ants ant's ant insect insects bugs
        bird birds bird's pigeon pigeons parrot parrots songbird songbirds vulture vultures animal animals animal's
        creature creatures species wildlife mammal mammals nocturnal""".split())
    priority = 5

    def answer(self, turn):
        ask = turn.focus or turn.text
        if not (turn.question or _ASKED.search(ask)):
            return None
        if _NOT.search(turn.text):
            return None
        facet = _sense(ask)
        if facet is None or _person_senses(ask, facet):
            return None
        animal = _first(ask, _ANIMALS)
        if animal is None:
            return self._general(ask, facet)
        if not _tied(ask, animal, facet):
            return None
        kind, sense = animal[0], facet[0]
        if kind in _PETS:
            if sense != "detect" and _PET_PROBLEM.search(turn.text):
                return None
            if sense not in ("taste", "detect") and _PET_FOOD.search(turn.text):
                return None
        if sense == "tongue" and kind != "snake":
            return None
        if _WHICH.search(ask) and _BEST.search(ask) and sense in _BEST_CELLS:
            return "best." + sense, _BEST_CELLS[sense], SCORE_GENERAL
        cells = _CELLS[kind]
        text = cells.get(sense) or cells.get(_ALIAS.get(sense, "")) or cells.get(_ALL)
        if text is None and sense in ("hunt", "navigate", "senses"):
            text = cells.get("senses")
        if text is None:
            return None
        return kind + "." + sense, text, SCORE

    @staticmethod
    def _general(ask, facet):
        sense = facet[0]
        if not (_GENERIC.search(ask) or _WHICH.search(ask)):
            return None
        if _BEST.search(ask) and sense in _BEST_CELLS:
            return "best." + sense, _BEST_CELLS[sense], SCORE_GENERAL
        if sense in ("senses", "sight", "hearing", "smell", "taste") and _EXTRA.search(ask):
            return "general.extra", _GENERAL_CELLS["extra"], SCORE_GENERAL
        key = _GENERAL_OF.get(sense)
        if key is None or (sense == "sight" and not _GENERIC.search(ask)):
            return None
        return "general." + key, _GENERAL_CELLS[key], SCORE_GENERAL

    def propose(self, turn, ctx):
        found = self.answer(turn)
        if found is None:
            return []
        note, text, score = found
        return [Candidate(text, score, self.name, note)]


MODULE = AnimalSenses()
