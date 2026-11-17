"""Pet body language and quirks: why a dog or cat does something, and what its tail, ears, belly or
eyes are saying. Head tilts (and the tilt that needs a vet), tail wags and tucked tails, ears, belly
up, licking people, staring, following you everywhere, zoomies, tail chasing, circling before lying
down or pooping, kicking grass, rolling in smelly things, leaning, sighing, humping, yawning and lip
licking, bringing toys, howling at sirens, shaking off; for cats kneading, purring, head rubs, slow
blinks, prey gifts, knocking things over, boxes, chattering at birds, biting during petting, hiding,
water, sitting on the laptop, and the signs of a happy or upset cat.

Before this file, most of these asks got the 0.01 "more detail" reply or a wrong topic: head tilts
got the Earth's-tilt seasons primer, flat cat ears a flat-soda entry, a cat on the laptop a laptop
tip, and pet_species' catch-all cells (0.70) answered cat asks that named "talk", "at night" or
"hides". Cat entries carry weights that put them just above those cells (0.72); the dog entries
compete only with the broad dog rows (0.57). Answers are facts, so they get no follow-up, and a
yes/no "Is it normal...?" ask gets a direct yes first (`_say`)."""

from .pet_food import species
from .words import CAT, CAT_MORE, DOG, NOT_DOG, PET

_CATS = CAT + CAT_MORE
_PETS = PET + CAT_MORE
_TILT = ["tilt", "tilts", "tilting", "tilted", "cock his head", "cocks his head", "cocking his head",
         "cock her head", "cocks her head", "cocking her head", "cock its head", "cocks its head",
         "cock their head", "cock their heads", "cocks their heads", "cocking their heads"]
# A tilt that stays, or comes with balance or ear trouble: a vet visit, not curiosity.
_TILT_VET = ["balance", "stumbl*", "wobbl*", "fall over", "falls over", "falling over", "fell over", "falling down",
             "circles", "circling", "in circles", "dizzy", "unsteady", "disorient*", "eyes", "eye", "infection*",
             "scratch*", "shaking", "shakes his head", "shakes her head", "rubbing", "pawing", "paws at",
             "all the time", "constant", "constantly", "suddenly", "sudden", "stuck", "permanent*",
             "will not go away", "does not go away", "vomit*", "drool*", "leaning", "stroke", "seizure*", "sick",
             "pain", "to one side"]
# "How can I tell / what are the signs": asks for signs, not advice.
_SIGNS = ["how do i know", "how can i tell", "how do you know", "how to tell", "how can you tell", "how do i tell",
          "signs", "sign", "tell if", "know if", "tell whether", "know whether", "how will i know", "body language",
          "what does it look like"]
# Symptoms that make a belly or ear ask medical, not body language.
_MEDICAL = ["sick", "vomit*", "threw up", "throw up", "throwing up", "upset stomach", "bloat*", "swollen", "pregnan*",
            "sag*", "hanging", "pouch", "shav*", "hair loss", "bald", "rash", "lump*", "bump*", "hard", "distended",
            "pain", "hurt*", "diarrhea", "worm*", "spay*", "scar", "infection*", "mite*", "wax*", "discharge",
            "smell*", "itch*", "bleed*", "scab*", "crust*", "clean*", "dirty", "red", "hot", "warm", "cold"]
_TUCK = ["tuck", "tucks", "tucked", "tucking", "between his legs", "between her legs", "between its legs",
         "between their legs", "between the legs"]


def _say(dog=None, cat=None, pet=None, normal="Yes, that's normal. "):
    """An answer function in the wording for the species the message names (a dog-only entry uses
    `dog` for "pet" too). A yes/no ask about whether it is normal gets `normal` first: a direct yes,
    or "Not usually." for the signs that need a vet."""
    texts = {"dog": dog or pet or cat, "cat": cat or pet or dog, "pet": pet or dog or cat}

    def answer(turn, ctx):
        text = texts[species(turn)]
        padded = " " + turn.text + " "
        if turn.qtype == "yesno" and (" normal " in padded or " okay " in padded or " ok " in padded):
            return normal + text
        return text
    return answer


_VET = "Not usually. "


ENTRIES = [
    # ---- Head tilts ----
    {"id": "pets.signals.head_tilt",
     "any": _TILT,
     "also": [_PETS, ["head", "heads"]],
     "not": NOT_DOG + _TILT_VET,
     "answers": [_say(
         dog="Dogs tilt their heads to work out where a sound is coming from and what it means, which is why it "
             "happens most at words they know, like 'walk' or 'treat'. Tilting also helps them see your face past "
             "their muzzle, and since we love it, many dogs learn to do it more. It's only a worry if the tilt "
             "stays or comes with stumbling or ear scratching, which needs a vet.",
         cat="Cats tilt their heads to pinpoint a sound or get a better look at something new, since a small turn "
             "helps them judge exactly where a rustle came from, so it usually just means curiosity. It's only a "
             "worry if the tilt stays or comes with stumbling, circling or ear scratching, which can mean an ear "
             "infection or a balance problem and needs a vet.",
         pet="Pets tilt their heads to pinpoint where a sound is coming from and to get a better look at "
             "something new, so it usually just means curiosity. It's only a worry if the tilt stays or comes with "
             "stumbling, circling or ear scratching, which can mean an ear infection or a balance problem and "
             "needs a vet.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.head_tilt_vet",
     "any": _TILT + ["head tilt"],
     "also": [_PETS, _TILT_VET],
     "not": NOT_DOG,
     "answers": [_say(
         dog="A head tilt that stays, especially with stumbling, circling, flicking eyes or scratching at one ear, "
             "usually means an ear infection or vestibular disease, a balance problem that's common in older dogs. "
             "See your vet within a day. Old-dog vestibular disease looks frightening, but it often improves "
             "within a few days to weeks with rest and anti-nausea medicine.",
         cat="A head tilt that stays, especially with stumbling, circling, flicking eyes or scratching at one ear, "
             "usually means a middle or inner ear infection, an ear polyp or vestibular syndrome, a balance "
             "problem. See your vet within a day: infections need treatment, and most cats with vestibular "
             "syndrome get their balance back within a few weeks.",
         pet="A head tilt that stays, especially with stumbling, circling or scratching at one ear, usually means "
             "an ear infection or a balance (vestibular) problem, so see your vet within a day. Meanwhile, keep "
             "your pet in a small, padded space so it can't fall, with food and water close by.", normal=_VET)],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.rabbit_head_tilt",
     "any": _TILT + ["head tilt", "wry neck"],
     "also": [["rabbit", "rabbits", "rabbit's", "bunny", "bunnies", "bunny's"]],
     "not": ["cook*", "recipe*", "stew"],
     "answers": [_say(pet="A head tilt in a rabbit, sometimes called wry neck, needs a vet the same day: it's usually "
                          "an inner ear infection or the parasite E. cuniculi, and treatment works best when it "
                          "starts early. Keep your rabbit in a small, padded space so it can't roll or fall, and keep "
                          "it eating with fresh greens and hay within reach.", normal=_VET)],
     "ask": "",
     "weight": 0.1},

    # ---- Dogs ----
    {"id": "pets.signals.dog_tail_wag",
     "any": ["wag", "wags", "wagging", "wagged", "tail wag*"],
     "also": [DOG],
     "not": NOT_DOG + _TUCK + ["chase*", "chasing", "chew*", "bite*", "biting", "injur*", "broken", "hurt*", "limp",
                               "sprain*", "happy tail", "dock*", "bleed*", "wound*"],
     "answers": [_say(dog="A wag means your dog is feeling something, not always that he's happy: a loose, sweeping "
                          "wag with a wiggly body is friendly, while a stiff tail held high and flicking fast can "
                          "mean he's tense or on alert. A tail held low or tucked means he's nervous. Read it with "
                          "the rest of him: soft eyes and a relaxed, open mouth mean all is well.")],
     "ask": ""},
    {"id": "pets.signals.dog_tail_tucked",
     "any": _TUCK + ["tail down", "tail low", "tail is down", "low tail"],
     "also": [DOG, ["tail", "tails"]],
     "not": NOT_DOG,
     "answers": [_say(dog="A tail tucked between the legs means your dog is scared, anxious or unsure, often with "
                          "ears pinned back, a lowered body or lip licking. Give him space and a quiet spot rather "
                          "than pulling him toward whatever scares him, and reward calm behavior. If it comes on "
                          "suddenly with no trigger, or he yelps when his tail is touched, see a vet, since it can "
                          "mean pain.")],
     "ask": ""},
    {"id": "pets.signals.dog_ears",
     "any": ["ears", "ear"],
     "also": [DOG, ["flat", "flattened", "back", "pinned", "pricked", "perk*", "forward", "mean*", "ears up",
                    "ears down", "body language"]],
     "not": NOT_DOG + _MEDICAL + ["floppy", "crop*", "tape*", "stand*", "fold*", "hear*", "deaf*", "tip", "tips"],
     "answers": [_say(dog="Ears pinned flat back usually mean your dog is scared, anxious or being submissive, "
                          "especially with a tucked tail or lowered body, while gently pulled-back ears with a "
                          "wiggly body and soft eyes are a friendly greeting. Ears pricked forward mean he's alert "
                          "and interested. Read the whole dog: a stiff body with ears forward and a hard stare is a "
                          "warning.")],
     "ask": ""},
    {"id": "pets.signals.dog_belly",
     "any": ["belly", "tummy", "rolls over", "roll over", "rolling over", "rolled over", "rolls onto his back",
             "rolls onto her back"],
     "also": [DOG, ["show*", "expos*", "rolls over", "roll over", "rolling over", "rolled over", "flip*", "rub*",
                    "belly up", "on his back", "on her back", "onto his back", "onto her back"]],
     "not": NOT_DOG + _MEDICAL + ["sleep*", "nap*", "teach*", "trick*", "command*", "train*", "grass", "poop", "dead",
                                  "smelly", "mud"],
     "answers": [_say(dog="When your dog rolls onto his back, he's usually asking for a belly rub or inviting play, "
                          "and it shows he trusts you. Sometimes it's an appeasement signal instead, when he's "
                          "unsure, with a tucked tail, lip licking or looking away, and then it's best to give him "
                          "space. A wiggly, relaxed body with a loose, open mouth means rub away.")],
     "ask": ""},
    {"id": "pets.signals.dog_sleep_position",
     "any": ["on his back", "on her back", "on its back", "on their back", "on their backs", "belly up",
             "legs in the air", "paws in the air", "curled up", "curls up", "in a ball", "sleeping position*",
             "sleep position*"],
     "also": [DOG, ["sleep*", "nap*", "lies", "lying", "lays", "laying"]],
     "not": NOT_DOG + ["bed", "cannot", "can not", "trouble", "pant*", "breath*"],
     "answers": [_say(dog="Sleeping on his back with his legs in the air means your dog feels completely safe and "
                          "relaxed, since it leaves his belly exposed, and it helps him cool down: dogs lose heat "
                          "through the thin fur on their belly and the sweat glands in their paws. Curling up in a "
                          "ball keeps warmth in and protects the belly, which dogs do more when it's cold or when "
                          "they're somewhere new.")],
     "ask": ""},
    {"id": "pets.signals.dog_licks_you",
     "any": ["licks me", "licking me", "lick me", "licked me", "licks my", "licking my", "lick my", "licked my",
             "licks us", "licking us", "licks people", "licking people", "lick people", "licks everyone",
             "licks you", "licks your", "lick your", "licking your", "kisses"],
     "also": [DOG],
     "not": NOT_DOG + ["paw", "paws", "lips", "himself", "herself", "itself", "wound*", "private*", "butt", "rear"],
     "answers": [_say(dog="Licking is how dogs show affection, a habit from puppyhood, when pups lick their "
                          "mother's face, and your skin tastes interesting too, salty and lotion-scented. It quickly "
                          "becomes a way to get your attention. It's harmless for most healthy people, but skip face "
                          "licks around cuts or a weak immune system, and if it's too much, calmly turn away and "
                          "reward him for sitting instead.")],
     "ask": ""},
    {"id": "pets.signals.tail_chasing",
     "any": ["chase his tail", "chases his tail", "chasing his tail", "chased his tail", "chase her tail",
             "chases her tail", "chasing her tail", "chase its tail", "chases its tail", "chasing its tail",
             "chase their tail", "chase their tails", "chasing their tail", "chasing their tails",
             "chases his own tail", "chasing his own tail", "chasing her own tail", "chase their own tails",
             "tail chasing", "tail chaser*", "attacks her tail", "attacking her tail", "attacks his tail",
             "attacking his tail", "bites his tail", "biting his tail", "bites her tail", "biting her tail"],
     "also": [_PETS],
     "not": NOT_DOG,
     "answers": [_say(
         dog="Most tail chasing is play or boredom, especially in puppies who are just discovering their tails, and "
             "it can stick because we laugh. More walks, puzzle toys and calmly redirecting him usually fix it. "
             "Constant chasing or chewing at the tail needs a vet, though: fleas, worms, full anal glands, an "
             "injury or a compulsive habit, common in Bull Terriers and German Shepherds, can all cause it.",
         cat="Kittens chase their tails in play, and it's normal now and then. But an adult cat that suddenly "
             "attacks her tail may have fleas, a skin problem or feline hyperesthesia, where the skin on her back "
             "ripples and she twitches or bolts, so see your vet if it's new or frequent.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.signals.dog_circling_bed",
     "any": ["circle", "circles", "circling", "spin", "spins", "spinning", "turns around", "turn around",
             "turning around", "dig", "digs", "digging", "scratches his bed", "scratching his bed",
             "scratches at his bed", "scratches her bed", "scratching her bed", "scratch their bed",
             "scratch their beds", "scratch the bed", "scratches the bed", "scratching the bed",
             "scratch at their bed", "scratch at the bed", "scratches at the bed", "scratching at the bed"],
     "also": [DOG, ["lie down", "lies down", "lying down", "laying down", "lay down", "lays down", "before bed",
                    "bedtime", "settl*", "go to sleep", "goes to sleep", "sleep*", "nap*", "bed", "blanket*",
                    "couch", "crate"]],
     "not": NOT_DOG + ["disorient*", "confus*", "dizzy", "balance", "stumbl*", "tilt*", "pacing", "paces",
                       "dementia", "seizure*", "restless", "pant*", "poop*", "pee*", "potty", "bathroom",
                       "business", "tail", "yard", "garden", "hole*", "under the fence", "out of"],
     "answers": [_say(dog="Circling and scratching at the bed before lying down is an instinct from wild "
                          "ancestors, who trampled grass and dug at the ground to make a comfy, safe nest, checked "
                          "for bugs, and left scent from glands in their paws. It's completely normal. If he circles "
                          "over and over and can't settle, or seems stiff getting down, mention it to your vet, "
                          "since joint pain can make lying down uncomfortable.")],
     "ask": ""},
    {"id": "pets.signals.dog_circling_poop",
     "any": ["circle", "circles", "circling", "spin", "spins", "spinning", "turns around", "turn around",
             "turning around"],
     "also": [DOG, ["poop*", "potty", "bathroom", "business", "pee*", "toilet"]],
     "not": NOT_DOG + ["disorient*", "confus*", "dizzy", "balance", "stumbl*", "tilt*", "tail", "strain*", "blood",
                       "diarrhea", "constipat*"],
     "answers": [_say(dog="Dogs circle before pooping to flatten the grass, check that the coast is clear, and find "
                          "a spot that smells right; one study even found they prefer to line up north to south "
                          "with Earth's magnetic field. It's normal. If yours circles for ages, a quiet, familiar "
                          "spot and a patient wait usually speed things up.")],
     "ask": ""},
    {"id": "pets.signals.dog_kicking",
     "any": ["kick", "kicks", "kicking", "kicked", "kicks up", "scratches the ground", "scratch the ground",
             "scratching the ground", "scrape", "scrapes", "scraping", "wipes his feet", "wiping his feet",
             "paws the ground", "pawing the ground", "back legs", "back feet"],
     "also": [DOG, ["poop*", "pee*", "potty", "bathroom", "business", "grass", "dirt", "ground", "toilet"]],
     "not": NOT_DOG + ["sleep*", "dream*", "belly", "when i scratch", "kicks me", "kicked me", "limp*", "weak*",
                       "drag*", "wobbl*", "stairs"],
     "answers": [_say(dog="Kicking up grass after pooping is scent marking: glands between your dog's paw pads "
                          "leave his own scent, and the scrapes are a visible sign that says 'I was here'. It's "
                          "normal, and he isn't trying to bury it. If he's tearing up your lawn, walk him on right "
                          "after, or give him a patch of mulch or gravel to use.")],
     "ask": ""},
    {"id": "pets.signals.dog_rolling",
     "any": ["roll in", "rolls in", "rolling in", "rolled in", "rolls around in", "rolling around in",
             "rolls on", "rolling on", "rolls around on", "rolling around on", "rubs himself in",
             "rubs his face in", "rubs his body on", "rubbing himself on"],
     "also": [DOG, ["poop", "poo", "dead", "smelly", "stinky", "gross", "mud", "grass", "fox", "manure", "dung",
                    "garbage", "trash", "worms", "fish", "carcass*", "smell*", "dirt", "carpet", "rug", "snow",
                    "something", "stuff", "things"]],
     "not": NOT_DOG,
     "answers": [_say(dog="Rolling in smelly stuff like fox poo or something dead is an old instinct: wild canines "
                          "may do it to mask their own scent while hunting or to carry an interesting smell back to "
                          "the pack, and to your dog it smells fascinating, not gross. Rolling in grass or on the "
                          "carpet, especially after a bath, is mostly a good back scratch and a way to get his own "
                          "smell back. A solid 'leave it' and recall keep him off the worst finds.")],
     "ask": ""},
    {"id": "pets.signals.zoomies",
     "any": ["zoomies", "zoomy", "the zooms", "frap", "fraps", "runs around like crazy", "running around like crazy",
             "run around like crazy", "runs around like mad", "running around like mad", "runs laps", "running laps",
             "run laps", "tears around", "tearing around", "sprints around", "sprinting around", "races around",
             "racing around", "crazy half hour", "mad half hour"],
     "also": [_PETS],
     "not": NOT_DOG,
     "answers": [_say(
         dog="The zoomies, or frenetic random activity periods (FRAPs), are bursts of pent-up energy and "
             "excitement, common after a bath, in the evening, after pooping or when you come home. They're normal "
             "and usually last just a few minutes. Make sure he has a safe space to run, away from stairs and "
             "slippery floors, and add exercise if they happen a lot.",
         cat="Cats get the zoomies because they're built for short bursts of hunting and are most active at dawn "
             "and dusk, so after napping most of the day, that energy has to go somewhere. Some cats also sprint "
             "after using the litter box. A 10 to 15-minute play session with a wand toy before bed, followed by a "
             "meal, helps her settle at night.",
         pet="The zoomies, sudden bursts of running around, are a normal way for pets to burn off pent-up energy "
             "and excitement, often after a bath, a nap or in the evening, and they usually last just a few "
             "minutes. Give them a safe space to run, away from stairs and slippery floors, and more play during "
             "the day if they happen a lot.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.follows_you",
     "any": ["follows me", "following me", "follow me", "followed me", "follows us", "following us", "follows my",
             "glued to", "velcro", "shadows me", "will not leave my side", "does not leave my side",
             "never leaves my side", "sticks to me", "stuck to me", "clingy", "clingier", "so attached to me"],
     "also": [_PETS],
     "not": NOT_DOG + ["walk*", "leash", "recall", "not follow", "not following", "not come", "separation",
                       "anxiety", "when i leave", "alone", "instagram", "social media", "account"],
     "answers": [_say(
         dog="Dogs are social animals, and following you everywhere, even to the bathroom, means you're his "
             "favorite person and the source of food, walks and fun; companion and herding breeds like Labs, Border "
             "Collies and Vizslas are especially 'velcro'. It's only a problem if he panics when you leave, and if "
             "he's suddenly clingy, especially when older, a vet check rules out illness.",
         cat="Cats follow you around, even into the bathroom, out of curiosity and attachment: you're the source "
             "of food and attention, and a closed door is a mystery to solve, so it's a sign of a strong bond. If "
             "she suddenly becomes clingy, or cries whenever you leave, try more play and puzzle feeders, and check "
             "with your vet if it's a big change.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.dog_leaning",
     "any": ["lean on", "leans on", "leaning on", "leaned on", "lean against", "leans against", "leaning against",
             "leans into", "leaning into", "lean into", "sits on my feet", "sit on my feet", "sitting on my feet",
             "lies on my feet", "lays on my feet", "lying on my feet", "laying on my feet"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": [_say(dog="Leaning on you, or sitting on your feet, is your dog's way of getting close: it's "
                          "affection and a bid for attention, and big breeds like Great Danes and Rottweilers are "
                          "famous for it. Some dogs also lean when they're unsure, using you as a safe base in a "
                          "busy place. If it comes with trembling or hiding, help him feel secure; otherwise, enjoy "
                          "the hug.")],
     "ask": ""},
    {"id": "pets.signals.dog_sigh",
     "any": ["sigh", "sighs", "sighing", "sighed", "huff", "huffs", "huffing", "groan", "groans", "groaning",
             "grunt", "grunts", "grunting"],
     "also": [DOG],
     "not": NOT_DOG + ["pain", "hurt*", "cough*", "breath*", "pant*", "wheez*", "snor*", "honk*", "eat*", "food",
                       "poop*", "strain*"],
     "answers": [_say(dog="A sigh with half-closed eyes as your dog settles down means contentment, like a person "
                          "sinking into the sofa. A sigh with eyes open while he watches you often means mild "
                          "disappointment, say when the walk or game he hoped for isn't happening. Groaning as he "
                          "lies down is usually comfort too, but in an older dog it can be joint pain, so mention it "
                          "to your vet.")],
     "ask": ""},
    {"id": "pets.signals.dog_humping",
     "any": ["hump", "humps", "humping", "humped", "mounts other dogs", "mounting other dogs", "mounts people",
             "mounting people", "mounts my", "mounting my"],
     "also": [DOG],
     "not": NOT_DOG + ["camel*", "speed hump*"],
     "weight": 0.15,
     "answers": [_say(dog="Humping usually isn't about sex: dogs of both sexes, neutered or not, do it out of "
                          "excitement, play, stress or to get attention, and some pick a favorite toy or cushion. "
                          "Calmly interrupt it, ask for a sit and redirect him to a toy or game, since scolding can "
                          "add to the excitement. If it starts suddenly or comes with licking his rear, a vet check "
                          "rules out an infection or itch.")],
     "ask": ""},
    {"id": "pets.signals.dog_brings_toys",
     "any": ["brings me", "bring me", "bringing me", "brought me", "drops", "dropping", "shows me", "carries",
             "carrying"],
     "also": [DOG, ["toy", "toys", "ball", "balls", "shoe", "shoes", "sock", "socks", "stick", "sticks", "slipper*",
                    "gifts", "presents"]],
     "not": NOT_DOG + ["will not", "does not", "not bring", "buy*", "shop*", "bag", "backpack", "crate", "car",
                       "plane", "flight", "travel*"],
     "answers": [_say(dog="When your dog brings you a toy, he's usually inviting you to play, and since you're his "
                          "favorite playmate, it's a compliment. Some dogs, especially retrievers, just love carrying "
                          "things and grab a shoe or sock to greet you because they're excited. A quick game of "
                          "fetch or tug answers the invitation; when you're busy, ignore it calmly and he'll learn "
                          "there's a time for play.")],
     "ask": ""},
    {"id": "pets.signals.staring",
     "any": ["stare", "stares", "staring", "stared", "looks at me", "looking at me", "watches me", "watching me",
             "gaze", "gazes", "gazing"],
     "also": [_PETS],
     "not": NOT_DOG + ["wall", "walls", "nothing", "into space", "ceiling", "blank*", "seizure*", "beg*",
                       "other dogs", "other cats", "strangers", "window"],
     "answers": [_say(
         dog="Most staring is your dog communicating: asking for food, a walk or attention, or reading your face "
             "for clues about what happens next. A soft, relaxed gaze even releases oxytocin, the bonding hormone, "
             "in both of you, and dogs who stare while pooping are looking to you for protection while they're "
             "vulnerable. A hard, fixed stare with a stiff body is a warning, so give him space.",
         cat="Cats stare to keep an eye on you, usually because they want something, like food, play or attention, "
             "or are curious about what you're doing. A relaxed stare with slow blinks is affection, so blink "
             "slowly back. A hard, unblinking stare with big pupils and a tense body means she's wary or about to "
             "pounce, so give her space.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.dog_pawing",
     "any": ["paws at me", "pawing at me", "paw at me", "paws me", "pawing me", "puts his paw", "put his paw",
             "puts her paw", "put her paw", "puts his paws", "puts her paws", "gives me his paw", "gives me her paw",
             "paw on me", "paw on my", "paws on me", "paws at my", "pawing at my", "hits me with his paw"],
     "also": [DOG],
     "not": NOT_DOG + ["shake", "teach*", "trick*", "command*"],
     "answers": [_say(dog="Pawing at you is your dog's way of saying 'pay attention to me': he may want petting, "
                          "food, a walk or a game, and it keeps working because we usually respond. It can also be "
                          "a way of comforting you or asking for reassurance. If it's too much, wait for four paws "
                          "on the floor before you give attention, and teach a sit as the polite way to ask.")],
     "ask": ""},
    {"id": "pets.signals.dog_sniffing",
     "any": ["sniff", "sniffs", "sniffing", "sniffed", "smell each other", "smells each other",
             "smelling each other"],
     "also": [DOG, ["butt", "butts", "behind", "behinds", "rear", "rears", "bottom", "bottoms", "rear end*",
                    "each other", "other dogs", "crotch*", "privates", "private parts", "groin"]],
     "not": NOT_DOG + ["drug*", "bomb*", "detection", "cancer", "covid", "job", "career"],
     "answers": [_say(dog="Sniffing rear ends is a dog's handshake: glands there give off a scent that tells "
                          "another dog its sex, age, health and mood, read by a nose thousands of times more "
                          "sensitive than ours. A short sniff is a polite greeting, so let it happen briefly and "
                          "move on. Sniffing people's crotches is the same curiosity, so teach a sit for greetings "
                          "instead.")],
     "ask": ""},
    {"id": "pets.signals.dog_yawn",
     "any": ["yawn", "yawns", "yawning", "yawned"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": [_say(dog="Dogs yawn when they're tired, but a yawn while you hug or pet him, at the vet, or in a "
                          "tense moment is usually a calming signal: it says he feels a bit uneasy and helps him "
                          "settle himself. Dogs also catch yawns from people they know. If he yawns along with lip "
                          "licking, looking away or a lowered body, give him some space.")],
     "ask": ""},
    {"id": "pets.signals.dog_lip_lick",
     "any": ["lips", "lip lick*", "licks his nose", "licking his nose", "licks her nose", "licking her nose",
             "tongue flick*"],
     "also": [DOG, ["lick*", "smack*", "flick*"]],
     "not": NOT_DOG,
     "answers": [_say(dog="A quick lip or nose lick when there's no food around is usually a stress or appeasement "
                          "signal, often with yawning, looking away or ears back, when your dog feels unsure about "
                          "a hug, a stranger or the vet. Give him space and a calmer setting. Constant lip licking "
                          "with drooling or swallowing can mean nausea, though, so check with your vet if it "
                          "doesn't stop.")],
     "ask": ""},
    {"id": "pets.signals.dog_howling",
     "any": ["howl", "howls", "howling", "howled"],
     "also": [DOG, ["siren*", "music", "singing", "sing", "sings", "harmonica", "piano", "violin", "ambulance*",
                    "fire truck*", "fire engine*", "police", "song", "songs", "tv", "instrument*", "trumpet*",
                    "bells"]],
     "not": NOT_DOG + ["alone", "when i leave", "left alone", "crate"],
     "answers": [_say(dog="Dogs howl at sirens and music because the long, wailing sound is a lot like another "
                          "dog's howl, and howling is how dogs call to each other over long distances, so your dog "
                          "is answering. It doesn't mean the sound hurts his ears. Huskies, Malamutes, Beagles and "
                          "hounds are the keenest howlers; if it bothers the neighbors, reward quiet and give him a "
                          "chew when sirens pass.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.dog_shake_off",
     "any": ["shake off", "shakes off", "shaking off", "shakes himself", "shake himself", "shakes herself",
             "shaking himself", "shaking herself", "shakes his body", "shakes his whole body", "full body shake",
             "shakes after", "shake after"],
     "also": [DOG],
     "not": NOT_DOG + ["bath", "getting wet", "gets wet", "when wet", "is wet", "water", "swim*", "rain", "trembl*",
                       "shiver*", "cold", "scared", "seizure*", "head", "ears", "ear"],
     "answers": [_say(dog="A full-body shake when your dog isn't wet is a reset button: dogs shake off after a tense "
                          "or exciting moment, like a hug, a vet visit, rough play or meeting another dog, to "
                          "release the tension and move on. Many also shake after a nap to loosen up, along with a "
                          "good stretch. Trembling or shivering is different, and can mean fear, cold or pain.")],
     "ask": ""},
    {"id": "pets.signals.dog_stress",
     "any": ["stressed", "stress", "anxious", "scared", "afraid", "frightened", "fearful", "nervous",
             "uncomfortable", "unhappy", "not happy"],
     "also": [DOG, _SIGNS + ["symptoms"]],
     "not": NOT_DOG + ["separation", "when i leave", "alone", "pain", "hurting", "sick", "ill", "happy", "i am",
                       "i feel", "i get", "makes me"],
     "answers": [_say(dog="Signs of stress in dogs include yawning, lip licking, panting when it isn't hot, ears "
                          "pinned back, a tucked tail, showing the whites of the eyes, pacing, trembling and hiding; "
                          "some also drool, shed more, refuse food or have accidents. Move him somewhere calmer, "
                          "keep your voice soft, and note what set it off, so you can work on that trigger "
                          "gradually with treats.")],
     "ask": ""},
    {"id": "pets.signals.dog_play_or_fight",
     "any": ["playing or fighting", "play or fight", "play or fighting", "fighting or playing", "play fight*",
             "play fighting", "rough play", "playing rough", "play rough", "too rough", "wrestle", "wrestles",
             "wrestling"],
     "also": [DOG],
     "not": NOT_DOG + ["kid", "kids", "child*", "son", "daughter", "cat", "cats"],
     "answers": [_say(dog="Healthy play looks bouncy and loose: play bows, open mouths, taking turns chasing and "
                          "being on the bottom, and short pauses every so often. It's tipping into a fight if one "
                          "dog keeps trying to get away, bodies go stiff, hackles rise, growls turn deep, or the "
                          "play never pauses. Interrupt calmly with a happy recall and a short break, and separate "
                          "dogs that don't settle.", normal="Usually, yes. ")],
     "ask": ""},
    {"id": "pets.signals.dog_body_language",
     "any": ["body language", "calming signals", "dog language"],
     "also": [DOG],
     "not": NOT_DOG,
     "answers": [_say(dog="Read the whole dog: a relaxed dog has a loose body, soft eyes, an open mouth and a "
                          "wagging tail at middle height, while a stressed one shows ears pinned back, a tucked "
                          "tail, lip licking, yawning or the whites of his eyes. A stiff body, hard stare, raised "
                          "hackles or a high, rigid tail mean he's on alert, so give him space, and a play bow, "
                          "front end down and rear up, is an invitation to play.")],
     "ask": "",
     "weight": -0.05},

    # ---- Cats ----
    {"id": "pets.signals.cat_tail",
     "any": ["tail", "tails"],
     "also": [_CATS, ["mean*", "why", "wag*", "flick*", "twitch*", "swish*", "lash*", "thump*", "puff*", "fluff*",
                      "bottle brush", "straight up", "upright", "up in the air", "held high", "quiver*", "shak*",
                      "vibrat*", "wrap*", "curl*", "body language", "signal*", "trying to tell", "hook*",
                      "question mark"]],
     "not": ["chase*", "chasing", "chew*", "bite*", "biting", "attack*", "injur*", "broken", "hurt*", "limp", "pull*",
             "bald", "hair loss", "losing hair", "bleed*", "wound*", "short tail", "no tail", "stud tail", "greasy",
             "lump*", "swollen", "step* on", "stepped", "caught", "door"],
     "answers": [_say(cat="A cat's tail is a mood gauge: held straight up, often with a little hook at the tip, it "
                          "means she's happy to see you, and wrapped around her body it means she's calm. A "
                          "twitching or lashing tail means she's irritated or overstimulated, so it's time to stop "
                          "petting, and a puffed-up tail means she's frightened. A quivering upright tail is "
                          "excitement, usually when she greets you.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_ears",
     "any": ["ears", "ear"],
     "also": [_CATS, ["flat", "flattened", "flatten*", "back", "pinned", "sideways", "airplane", "swivel*", "forward",
                      "mean*", "body language", "down", "to the side"]],
     "not": _MEDICAL + ["shak*", "black", "hair*", "tip", "tips", "drops", "medicine", "fold*", "tag*", "tattoo*",
                        "notch*", "cut", "clip*", "hear*", "deaf*", "scratch*"],
     "answers": [_say(cat="A cat's ears show her mood: upright and facing forward means she's alert and interested, "
                          "while ears turned sideways like airplane wings, or pressed flat against her head, mean "
                          "she's scared, annoyed or ready to defend herself. Flat ears with a hiss or a lashing "
                          "tail mean back off and give her space. Ears that swivel toward sounds are just her "
                          "listening.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_kneading",
     "any": ["knead", "kneads", "kneading", "kneaded", "making biscuits", "make biscuits", "makes biscuits"],
     "also": [_CATS],
     "not": ["dough", "bread", "pizza", "recipe*", "bake*", "baking", "flour"],
     "answers": [_say(cat="Kneading is a comfort habit from kittenhood, when kittens press their mother's belly to "
                          "get milk flowing, so it means your cat feels safe and content with you. Scent glands in "
                          "her paws also mark you, or the blanket, as hers. If her claws hurt, put a thick blanket "
                          "on your lap and keep her nails trimmed rather than pushing her away.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.cat_purr",
     "any": ["purr", "purrs", "purring", "purred"],
     "also": [_CATS],
     "not": ["engine*", "motor*", "car", "cars"],
     "answers": [_say(cat="Cats purr mostly when they're relaxed and content, like when you stroke them or they "
                          "settle on your lap, and kittens purr to tell their mother all is well. Cats also purr to "
                          "soothe themselves when they're stressed, hurt or unwell, so a purring cat that's hiding "
                          "or off her food needs a vet check. The sound comes from fast twitches of the muscles in "
                          "the voice box, 25 to 150 times a second.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.cat_bunting",
     "any": ["headbutt", "headbutts", "headbutting", "head butt", "head butts", "head butting", "head bump*",
             "bunting", "rub against", "rubs against", "rubbing against", "rubbed against", "rubs up against",
             "rubbing up against", "rubs her head", "rubs his head", "rubbing her head", "rubbing his head",
             "rubs her face", "rubs his face", "rubbing her face", "rubbing his face", "rubs her cheek*",
             "rubs his cheek*", "rubs on", "rubbing on", "rubs my", "rubbing my"],
     "also": [_CATS],
     "not": ["belly", "tummy", "when i rub", "eye", "eyes", "itch*", "carpet", "floor", "butt"],
     "answers": [_say(cat="Headbutting and rubbing against you, called bunting, is how your cat marks you with scent "
                          "from glands on her cheeks and forehead, the same way she marks her favorite furniture. "
                          "It means she trusts you and counts you as family, and it's often a request for "
                          "attention, so a gentle chin or cheek scratch is the perfect reply.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.cat_slow_blink",
     "any": ["slow blink*", "blink", "blinks", "blinking", "blinked", "slowly blink*"],
     "also": [_CATS],
     "not": ["infection*", "discharge", "squint*", "swollen", "red", "watery", "goop*", "crust*", "third eyelid",
             "cloudy", "one eye", "keeps blinking", "blinking a lot", "will not open", "half closed"],
     "answers": [_say(cat="A slow blink is a cat's sign of trust and affection, sometimes called a cat kiss: "
                          "closing her eyes around you shows she feels safe. Blink slowly back at her, which studies "
                          "show cats respond to, and she may come over for some attention. A hard, unblinking stare "
                          "is the opposite, a sign she's wary.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.cat_gifts",
     "any": ["dead mouse", "dead mice", "dead bird", "dead birds", "dead animal*", "dead lizard*", "dead rat*",
             "dead bugs", "dead things", "prey", "gift", "gifts", "presents", "mouse", "mice", "bird", "birds",
             "lizard*", "rat", "rats", "frog*", "squirrel*", "toy", "toys"],
     "also": [_CATS, ["brings", "bring", "bringing", "brought", "leaves", "leave", "leaving", "left", "drops",
                      "dropping", "dropped", "carries", "carrying", "dead", "kill*", "hunt*"]],
     "not": ["get a cat", "getting a cat", "adopt*", "mouser*", "rid of", "buy*", "shop*", "gift idea*",
             "gift for", "gifts for", "present for", "presents for", "christmas", "birthday", "alone", "feeder",
             "chatter*"],
     "answers": [_say(cat="Bringing you prey is your cat's hunting instinct at work: mother cats bring catches home "
                          "to teach their kittens, so she may be sharing with you, or bringing it somewhere she "
                          "feels safe. Don't scold her, since she won't connect it with the gift; just remove it "
                          "calmly. A bell on her collar, keeping her in at dawn and dusk, and daily play with a wand "
                          "toy mean fewer real catches.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_knocking",
     "any": ["knock", "knocks", "knocking", "knocked", "push things", "pushes things", "pushing things",
             "pushes stuff", "pushing stuff", "throws things"],
     "also": [_CATS, ["off", "over", "things", "stuff", "everything", "table*", "counter*", "shelf", "shelves",
                      "desk", "glass*", "cup*", "mug*", "floor"]],
     "not": ["door", "knocks on", "knocking on", "knocked out", "litter"],
     "answers": [_say(cat="Cats knock things off tables to test them and play, the same paw-batting they'd use on "
                          "prey, and because it reliably gets your attention. Give her more play with wand toys, "
                          "especially before you leave and in the evening, put breakables away for now, and stay "
                          "calm when something falls, so it stops working as a way to call you.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_boxes",
     "any": ["box", "boxes", "cardboard", "paper bag*", "bags"],
     "also": [_CATS, ["love*", "like*", "why", "obsess*", "sit in", "sits in", "sitting in", "sleep in", "sleeps in",
                      "sleeping in", "hide in", "hides in", "hiding in", "squeeze*", "fit in", "get in", "gets in",
                      "climb* in", "into"]],
     "not": ["litter*", "subscription*", "carrier*", "juice box*", "box spring", "toy box", "lunch box", "shipping",
             "mail", "buy*", "monthly"],
     "answers": [_say(cat="Boxes make cats feel safe: with walls on every side, nothing can sneak up on them, and "
                          "they make a perfect spot to watch and ambush from. Cardboard also holds body heat, and "
                          "cats like it warmer than we keep our homes. Hiding in a box is how many cats cope with "
                          "stress, so a few boxes help a lot in a new home or after a move.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_chatter",
     "any": ["chatter", "chatters", "chattering", "chattered", "chirp", "chirps", "chirping", "clicking",
             "clicks", "cackl*", "teeth chatter*"],
     "also": [_CATS, ["bird*", "squirrel*", "window*", "bugs", "fly", "flies", "prey", "outside"]],
     "not": ["cold", "shiver*", "feeder for"],
     "answers": [_say(cat="That chattering at birds or squirrels through the window is excitement mixed with "
                          "frustration: your cat's hunting instinct is switched on, but she can't reach her prey. "
                          "Some experts think it rehearses the killing bite, or even mimics bird calls. It's normal "
                          "and harmless, and a bird feeder to watch plus a feather-wand game afterward gives that "
                          "drive an outlet.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_belly",
     "any": ["belly", "tummy", "bellies", "tummies"],
     "also": [_CATS, ["show*", "expos*", "roll* over", "rolls onto", "rolled over", "on her back", "on his back",
                      "flop*", "rub*", "touch*", "petting", "pet her", "pet him", "stroke*", "attack*", "bite*",
                      "bites", "grab*", "kick*", "belly up"]],
     "not": _MEDICAL + ["lick* her belly", "licking her belly", "licks her belly", "overgroom*", "fur", "hair"],
     "answers": [_say(cat="A cat rolling over to show her belly is showing trust, since it's her most vulnerable "
                          "spot, but it's usually not an invitation to rub it. Many cats grab, kick or bite when "
                          "touched there, a reflex to protect it, so reply with a chin or cheek scratch instead. "
                          "Some cats do love belly rubs; you'll know yours if she stays relaxed when you try.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_belly_pouch",
     "any": ["primordial pouch", "belly flap", "flap of skin", "loose skin", "saggy belly", "belly sag*",
             "belly hang*", "belly swing*", "belly is hanging", "belly hangs", "flabby belly", "belly pouch"],
     "also": [_CATS],
     "not": ["swollen", "hard", "bloat*", "distended", "pregnan*", "lump*", "pain"],
     "answers": [_say(cat="That loose flap of skin swinging under your cat's belly is the primordial pouch, and most "
                          "cats have one, big or small, whatever their weight. It's thought to protect the belly in "
                          "fights and give extra stretch for running and jumping. It's soft and empty; a belly that "
                          "feels hard, swollen or tender is different and needs a vet.")],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.signals.cat_licks_you",
     "any": ["licks me", "licking me", "lick me", "licked me", "licks my", "licking my", "lick my", "licked my",
             "licks us", "licking us", "licks you", "licks your", "grooms me", "grooming me", "grooms my"],
     "also": [_CATS],
     "not": ["herself", "himself", "itself", "bald", "plastic", "blanket", "walls", "floor"],
     "answers": [_say(cat="Licking you is your cat's way of grooming you as family, the way cats in a group groom "
                          "each other, so it means she's bonded to you. Her tongue feels rough because it's covered "
                          "in tiny backward-facing hooks. If the licking turns into nibbling, she's getting "
                          "overstimulated, so pause the petting.")],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.signals.cat_petting_bites",
     "any": ["bite", "bites", "biting", "bit me", "nip", "nips", "nipping", "attack", "attacks", "attacking",
             "grab", "grabs", "grabbing", "swat", "swats", "swatting", "scratches me", "scratched me",
             "scratching me", "scratch me", "turns on me", "lashes out"],
     "also": [_CATS, ["pet her", "pet him", "pet it", "petting", "pet them", "stroke*", "stroking", "rub*",
                      "touch*", "cuddl*", "on my lap", "in my lap", "love bite*", "out of nowhere"]],
     "not": ["tail", "toy", "toys", "food", "litter", "vet", "nail*", "teeth", "teething", "other cat*", "dog", "dogs",
             "feet", "ankles"],
     "answers": [_say(cat="Biting during petting is usually overstimulation: what feels nice at first becomes too "
                          "much, especially on the belly, the base of the tail or along the back. Watch for the "
                          "warning signs, a twitching tail, ears turning back, rippling skin or sudden stillness, "
                          "and stop before she bites. Short sessions focused on her cheeks and chin, where most "
                          "cats like it best, keep it friendly.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_hiding",
     "any": ["hide", "hides", "hiding", "hid", "under the bed"],
     "also": [_CATS, ["why", "all the time", "always", "a lot", "so much", "constantly", "every day", "come out",
                      "stopped", "started", "suddenly", "new", "visitors", "guests", "from me", "from us",
                      "normal"]],
     "not": ["toy*", "treat*", "food", "litter", "hiding spot*", "hiding place*", "box", "boxes", "pill*",
             "medicine", "thunder*", "storm*", "firework*"],
     "answers": [_say(cat="Hiding is how cats cope with stress: a new home, visitors, another pet or loud noises can "
                          "send a cat under the bed for hours or even days, so give her a quiet room with a hiding "
                          "box, food, water and litter, and let her come out on her own. If a settled cat suddenly "
                          "starts hiding, especially if she's eating less, see a vet, since cats hide pain and "
                          "illness.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_water",
     "any": ["water", "wet", "bath", "baths", "getting wet", "get wet"],
     "also": [_CATS, ["hate*", "afraid", "scared", "fear*", "dislike*", "do not like", "does not like",
                      "not like", "terrified", "freak*", "panic*"]],
     "not": ["drink*", "fountain*", "bowl*", "thirst*", "dehydrat*", "food", "wet food", "litter", "carrier", "car",
             "vet", "vacuum*"],
     "not_qtypes": ["howto"],
     "answers": [_say(cat="Most cats dislike getting wet because their coat soaks up water and dries slowly, "
                          "leaving them cold and heavy, and a bath washes off the scent they spend hours grooming "
                          "in. Their ancestors lived in dry deserts and never needed to swim. A few breeds, like the "
                          "Turkish Van, Maine Coon and Bengal, actually enjoy water, and most cats rarely need a "
                          "bath at all.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_laptop",
     "any": ["laptop", "laptops", "keyboard", "keyboards", "computer", "my papers", "my book", "my homework",
             "my desk"],
     "also": [_CATS, ["sit*", "sits", "lie*", "lay*", "sleep*", "walk* on", "walks on", "walking on", "step* on",
                      "lying on", "laying on", "on my", "on the"]],
     "not": ["game*", "screensaver", "wallpaper", "app", "apps", "video*", "buy*", "deal*", "cat 6", "cat6",
             "cable*", "scan*"],
     "answers": [_say(cat="Your laptop is warm, it's where your attention is, and it smells like you, so it's the "
                          "perfect spot for a cat who wants all three. Put a cozy bed or folded blanket right next "
                          "to your desk, ideally in a sunny spot, and give her a few minutes of play or a fuss "
                          "before you start working, so she's ready to nap.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_happy",
     "any": ["happy", "content", "contented", "loves me", "love me", "likes me", "like me", "trusts me", "trust me",
             "comfortable"],
     "also": [_CATS, _SIGNS],
     "not": ["unhappy", "not happy", "upset", "angry", "mad", "stressed", "sick", "pain", "ill", "illness",
             "depressed", "lonely", "food", "litter"],
     "answers": [_say(cat="A happy cat has a relaxed body, greets you with her tail held up, slow blinks at you, and "
                          "purrs, kneads or rubs her head against you. She eats well, grooms herself, plays, and "
                          "naps in open, comfy spots instead of hiding. Showing you her belly, following you from "
                          "room to room and sleeping near you are all signs she trusts you.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_upset",
     "any": ["angry", "mad", "upset", "annoyed", "irritated", "stressed", "scared", "afraid", "frightened",
             "unhappy", "not happy", "anxious", "nervous", "uncomfortable", "grumpy"],
     "also": [_CATS, _SIGNS],
     "not": ["pain", "hurting", "sick", "ill", "illness", "i am", "i feel", "i get", "makes me"],
     "answers": [_say(cat="An upset cat gives clear warnings: ears flattened or turned sideways, a twitching or "
                          "lashing tail, big pupils, a crouched or puffed-up body, and hissing or growling, which "
                          "all mean give her space. A stressed cat may also hide, overgroom, eat less or pee outside "
                          "the litter box. A quiet hiding spot and a steady routine help, and if the signs last, "
                          "check what's changed at home or see your vet.")],
     "ask": "",
     "weight": 0.05},
    {"id": "pets.signals.cat_body_language",
     "any": ["body language", "cat language"],
     "also": [_CATS],
     "answers": [_say(cat="Watch the tail, ears and eyes together: a tail held up, ears forward and slow blinks mean "
                          "a happy, relaxed cat, while ears turned sideways or flat, a lashing tail, big pupils and "
                          "a crouched or puffed-up body mean she's scared or annoyed. Kneading, purring and head "
                          "rubs are affection, and rolling over to show her belly is trust, not always a request "
                          "for a belly rub.")],
     "ask": "",
     "weight": 0.1},
]
