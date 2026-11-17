"""Everyday care asks about cats, small pets, birds and "my pet" that human-advice rows used to
answer: stress, teeth and bad breath, how much pets sleep, car sickness, sneezing and colds,
itching, first aid kits and disaster plans. Before these, "My cat seems stressed since we moved"
got health.stress (slow breathing), "How do I keep my pet's teeth healthy?" got fluoride
toothpaste, "How much sleep does my pet need?" got adult sleep hours, "My pet gets carsick" got
the car's motion sickness cell (sit in the front seat), "My cat sneezes a lot" got health.immune
and a pet first aid kit got the human cuts-and-burns tip.

Dogs have their own entries for most of these (dog_health.py, dog_behavior.py), so entries that
would shadow them veto DOG. Each answer is worded for the species the message names (`for_kind`):
a cat, a small pet (rabbit, guinea pig, hamster...), a pet bird, or any pet. Bare "bird", "rat",
"mouse" and "fish" are not kept animals here ("bird watching", "the rat race"): only with "my" or
"pet". pet_species answers many of these for a named species at 0.62 to 0.70, so entries that a
species cell covers keep a low weight and only fill the gaps."""

import re

from .words import CAT, CAT_MORE, DOG, NOT_DOG, PET

# Kept small mammals. "rabbit" is also a meat ("rabbit stew"), but not next to these asks.
# Rodents and rabbits, whose teeth never stop growing and who can't vomit.
SMALL = ["rabbit", "rabbits", "rabbit's", "bunny", "bunnies", "bunny's", "guinea pig*", "hamster*", "gerbil*",
         "chinchilla*", "degu*", "pet rat*", "my rat", "my rats", "our rats", "pet mice", "pet mouse", "my mice",
         "my mouse"]
# Other small pets, answered with the any-pet wording.
OTHER_SMALL = ["ferret*", "hedgehog*", "sugar glider*"]
BIRDS = ["my bird", "my birds", "our bird", "our birds", "pet bird*", "parrot*", "budgie*", "parakeet*", "cockatiel*",
         "cockatoo*", "lovebird*", "conure*", "macaw*", "african grey*"]
# Any kept animal but a dog: the group for entries whose dog side lives in the dog files.
NOT_DOG_PETS = CAT + CAT_MORE + ["pet", "pets", "pet's"] + SMALL + OTHER_SMALL + BIRDS
ALL_PETS = PET + CAT_MORE + SMALL + OTHER_SMALL + BIRDS
NOT_PET = NOT_DOG + ["teacher's pet", "pet peeve*", "pet project*", "rabbit hole*"]


def _rx(phrases):
    """Whole-word regex for knowledge-style phrases (a trailing * matches any ending)."""
    parts = [re.escape(p[:-1]) + r"[a-z0-9']*" if p.endswith("*") else re.escape(p) for p in phrases]
    return re.compile(r"(?:^| )(" + "|".join(parts) + r")(?= |$)")


_KINDS = (("cat", _rx(CAT + CAT_MORE)), ("small", _rx(SMALL)), ("bird", _rx(BIRDS)), ("dog", _rx(DOG)))
# What a small pet is called in a reply, from the word the message used.
_SMALL_NAMES = (("guinea pig", "guinea pig"), ("hamster", "hamster"), ("gerbil", "gerbil"), ("chinchilla", "chinchilla"),
                ("degu", "degu"), ("rat", "rat"), ("mice", "mouse"), ("mouse", "mouse"), ("bunn", "rabbit"),
                ("rabbit", "rabbit"))


def kind(turn):
    """"cat", "small", "bird" or "dog" when the message names only that kind of pet, else "pet"."""
    found = [name for name, rx in _KINDS if rx.search(turn.text)]
    return found[0] if len(found) == 1 else "pet"


def small_name(turn):
    m = _KINDS[1][1].search(turn.text)
    word = m.group(1) if m else ""
    for stem, name in _SMALL_NAMES:
        if stem in word:
            return name
    return "small pet"


def for_kind(pet, cat=None, small=None, bird=None, dog=None):
    """An answer worded for the kind of pet the message names; a missing wording falls back to
    `pet`. A small-pet wording may say {pet} for the species ("rabbit", "guinea pig")."""
    texts = {"pet": pet, "cat": cat or pet, "small": small or pet, "bird": bird or pet, "dog": dog or pet}

    def answer(turn, ctx):
        k = kind(turn)
        text = texts[k]
        return text.replace("{pet}", small_name(turn)) if k == "small" else text
    return answer


ENTRIES = [
    {"id": "pets.care.stress",
     "any": ["stress*", "anxious", "anxiety", "nervous", "on edge", "skittish", "uneasy", "unsettled", "calm her down",
             "calm him down", "calm them down", "calm down", "help her relax", "help him relax", "help them relax",
             "relax", "more relaxed", "hiding all the time", "hides all the time", "keeps hiding"],
     "also": [NOT_DOG_PETS],
     # Noise fear has its own fallback row (pets.fear); separation anxiety its own entry below.
     # The owner's own nerves ("I'm nervous about her surgery") are not the pet's stress.
     "not": NOT_PET + DOG + ["firework*", "thunder*", "storm*", "vacuum*", "separation", "litter*", "i am stressed",
                             "i am so stressed", "i am really stressed", "i am anxious", "i am so anxious", "i am nervous",
                             "i am a little nervous", "i am a bit nervous", "i am really nervous", "i feel stressed",
                             "i feel anxious", "i feel nervous", "stressing me", "stresses me", "stressed me",
                             "makes me anxious", "makes me nervous", "nervous about", "anxious about", "vet",
                             "vets", "vet's", "veterinarian*", "vet visit*", "appointment*"],
     "weight": -0.1,
     "answers": [for_kind(
         pet=("Pets show stress by hiding, pacing, eating less, overgrooming or having accidents. Keep their routine "
              "steady, with meals and play at the same times, give them a quiet den to retreat to, and spend calm time "
              "together. A pheromone diffuser (Feliway for cats, Adaptil for dogs) helps after a move or a new "
              "arrival, and see your vet if it lasts more than a couple of weeks."),
         cat=("A stressed cat often hides, overgrooms, eats less or pees outside the litter box. Give her a quiet room "
              "with her bed, food, water and litter box, keep meals and play at the same times every day, and add "
              "hiding spots and high perches so she feels safe. A Feliway diffuser helps too, and call your vet if she "
              "stops eating for a day or the litter problems last."),
         small=("A stressed {pet} needs a calm, predictable space: put the cage or pen in a quiet room away from the "
                "TV, loud noises and other pets, and give her hides and tunnels to retreat into. Keep a steady routine, "
                "sit nearby talking softly and offer treats rather than picking her up, and see an exotics vet if she "
                "stops eating or pooping for more than 12 hours."),
         bird=("Stressed birds often pluck feathers, scream more or stop eating. Keep the cage in a calm spot against a "
               "wall rather than in a busy doorway or facing a window, cover it at night for 10 to 12 hours of dark "
               "sleep, and give her foraging toys and time out with you every day. If she plucks or stops eating, see "
               "an avian vet."))],
     "ask": "Did anything change around the time it started?"},
    {"id": "pets.care.separation_anxiety",
     "any": ["separation anxiety", "separation distress", "separation issues", "cries when i leave", "meows when i leave",
             "yowls when i leave", "cries when we leave", "meows when we leave"],
     "also": [CAT + CAT_MORE + SMALL + BIRDS],
     "not": NOT_PET + DOG,
     "answers": [for_kind(
         pet=("Pets with separation anxiety do best when leaving is boring: skip long goodbyes, give a treat or puzzle "
              "toy as you go, and practice short absences that slowly get longer. Leave a radio or a window view, keep "
              "a steady daily routine, and ask your vet about a pheromone diffuser or medication if it doesn't ease."),
         cat=("Cats can get separation anxiety too, with meowing at the door, overgrooming or peeing on your bed while "
              "you're out. Keep departures and returns low-key, leave a puzzle feeder, a window perch and a worn T-shirt "
              "in her bed, and play with her for 10 minutes before you go. A Feliway diffuser helps, and your vet can "
              "suggest medication if it doesn't ease."),
         bird=("Parrots and other pet birds are flock animals and can scream or pluck when left alone. Leave foraging "
               "toys and treats to find, a radio on low, and a calm goodbye, keep a steady daily routine, and give her "
               "plenty of time out of the cage with you when you're home."))],
     "ask": "How long is she usually on her own?"},
    {"id": "pets.care.dental",
     "any": ["teeth", "tooth", "dental", "gums", "toothbrush*", "toothpaste", "tartar", "plaque"],
     "also": [NOT_DOG_PETS],
     # Food for teeth and vet dental cleanings have their own entries (pet_feeding.py, pet_vet.py).
     "not": NOT_PET + DOG + ["food", "foods", "diet", "diets", "kibble", "anesthesia", "anaesthesia", "teething",
                             "baby teeth", "bad breath", "dental cleaning*", "teeth cleaned", "cost*", "insurance", "broke*",
                             "broken", "chipped", "cracked"],
     "weight": -0.05,
     "answers": [for_kind(
         pet=("Brush your pet's teeth a few times a week with a pet toothbrush or finger brush and pet toothpaste, never "
              "human toothpaste, which can contain fluoride or xylitol. Dental chews or diets with the VOHC seal help "
              "between brushings, and a yearly vet check catches tartar and sore gums early. Bad breath, drooling or "
              "chewing on one side mean it's time for a dental visit."),
         cat=("Brush your cat's teeth a few times a week with a cat toothbrush or finger brush and pet toothpaste, never "
              "human toothpaste, starting with just a taste of the paste and a few seconds along the gum line. Dental "
              "treats or a dental diet with the VOHC seal help between brushings, and bad breath, red gums or dropping "
              "food mean it's time for a vet dental check."),
         small=("A {pet}'s teeth never stop growing, so they don't need brushing: unlimited hay (for rabbits, guinea "
                "pigs and chinchillas) and safe chews like apple or willow sticks wear them down. Check the front teeth "
                "every week or two, and see an exotics vet if you notice drooling, dropped food, weight loss or teeth "
                "that look long or crooked."))],
     "ask": "Have you noticed any bad breath or red gums?"},
    {"id": "pets.care.bad_breath",
     "any": ["bad breath", "breath smells", "breath stinks", "smelly breath", "stinky breath", "breath smell*",
             "breath is awful", "breath is terrible", "halitosis", "mouth smells"],
     "also": [ALL_PETS],
     "not": NOT_PET,
     "answers": [for_kind(
         pet=("Bad breath in pets is usually dental disease: tartar and sore gums trap smelly bacteria, and most cats and "
              "dogs have some by age three. Book a vet check, since a professional cleaning may be needed, then brush a "
              "few times a week with pet toothpaste. A sweet smell can mean diabetes and an ammonia smell kidney "
              "disease, so mention any change in drinking or appetite too."),
         small=("Bad breath in a {pet} often points to overgrown or infected teeth or an abscess, since their teeth "
                "keep growing all their life. See an exotics vet soon, especially if she drools, drops food or eats "
                "less, and make sure she always has hay or safe chews to wear her teeth down."))],
     "ask": "When did you first notice it?"},
    {"id": "pets.care.sleep_hours",
     "any": ["how much sleep", "how many hours", "enough sleep", "hours of sleep", "sleep so much", "sleeps so much",
             "sleeping so much", "sleep a lot", "sleeps a lot", "sleeping a lot", "sleep all day", "sleeps all day",
             "sleeping all day", "sleep too much", "sleeps too much", "sleeping too much", "normal to sleep"],
     "also": [NOT_DOG_PETS, ["sleep*", "slept", "asleep", "nap*"]],
     "not": NOT_PET + DOG,
     # pet_species has sleep cells for cats, rabbits, guinea pigs, hamsters and ferrets (0.62 to 0.70):
     # this entry fills in for "my pet" and birds.
     "weight": -0.2,
     "answers": [for_kind(
         pet=("Most pets sleep far more than people: dogs about 12 to 14 hours a day, cats 12 to 16, and hamsters, "
              "ferrets and rabbits much of the day, while birds need 10 to 12 hours of dark, quiet night. Young and old "
              "animals sleep even more, so lots of napping is normal; a sudden change in sleep, or sleepiness with less "
              "eating or play, is worth a vet check."),
         cat=("Cats sleep 12 to 16 hours a day, and kittens and seniors up to 20, so lots of napping is normal. They're "
              "most active at dawn and dusk; a cat that suddenly sleeps more and eats or plays less should see the vet."),
         bird=("Most pet birds need 10 to 12 hours of sleep a night in a dark, quiet room, plus a nap or two in the day. "
               "Cover the cage or move it away from the TV and lights at bedtime, since too little sleep makes birds "
               "cranky and can lead to feather plucking."))],
     "ask": ""},
    {"id": "pets.care.car_sickness",
     "any": ["carsick", "car sick", "car sickness", "motion sick*", "travel sick*", "sick in the car",
             "throws up in the car", "threw up in the car", "throw up in the car", "vomits in the car",
             "vomited in the car", "pukes in the car", "drools in the car", "nauseous", "nausea"],
     "also": [NOT_DOG_PETS],
     "not": NOT_PET + DOG,
     # Above transport_modes' car cell (0.68), which gives the human tips (sit in front, look ahead).
     "weight": 0.15,
     "answers": [for_kind(
         pet=("For a pet that gets carsick, skip food for 3 to 4 hours before the trip, use a carrier or crate secured "
              "on the back seat facing forward, and keep the car cool with a window cracked. Short practice drives that "
              "end somewhere fun help, and for long trips your vet can prescribe anti-nausea medicine like Cerenia "
              "(maropitant)."),
         cat=("Car sickness in cats is mostly fear plus motion, so skip food for 3 to 4 hours before the trip and use a "
              "carrier covered with a light towel, belted onto the back seat facing forward. Keep the car cool and "
              "quiet, practice with short drives that end in a treat at home, and for long trips ask your vet about "
              "anti-nausea medicine like Cerenia or a calming medication."),
         small=("Rabbits, guinea pigs and hamsters can't vomit, so car trips are more about stress: never fast them, put "
                "hay and a hide in a small, secure carrier, keep it belted in out of sun and drafts, and drive smoothly "
                "with the radio low. On long trips, stop to offer water and fresh greens."))],
     "ask": "How long are the trips you're planning?"},
    {"id": "pets.care.sneezing",
     "any": ["sneez*", "a cold", "runny nose", "stuffy nose", "congest*", "snotty", "snot", "nasal discharge",
             "upper respiratory", "respiratory infection*", "snuffles"],
     "also": [NOT_DOG_PETS],
     "not": NOT_PET + DOG + ["allerg*"],
     "answers": [for_kind(
         pet=("Occasional sneezing is normal, from dust or a tickle, but sneezing with a runny nose or eyes, especially "
              "if your pet eats less, often means a respiratory infection. Keep them warm and eating, wipe the nose "
              "gently, and see your vet if it lasts more than a few days, the discharge turns yellow or green, or they "
              "breathe hard."),
         cat=("Sneezing in cats is most often an upper respiratory infection, the cat version of a cold, usually from "
              "feline herpesvirus or calicivirus, and it tends to clear in one to three weeks. Keep her eating (warmed, "
              "smelly wet food helps when her nose is blocked), wipe her eyes and nose, and see your vet if she stops "
              "eating for a day, has green discharge or breathes with her mouth open."),
         small=("Sneezing in a {pet} is often a respiratory infection, and in small pets it can turn into pneumonia "
                "quickly, so see an exotics vet within a day or two, sooner if she eats less or breathes noisily. "
                "Meanwhile, switch to dust-free paper or fleece bedding (not cedar or pine) and keep the cage out of "
                "drafts."),
         bird=("A bird that sneezes now and then is usually clearing dust, but sneezing with wet or crusty nostrils, "
               "watery eyes, tail bobbing or fluffed-up feathers can mean a respiratory infection. Birds hide illness "
               "well, so see an avian vet soon, keep her warm, and keep smoke, scented candles and nonstick-pan fumes "
               "away from her."))],
     "ask": "Is she still eating normally?"},
    {"id": "pets.care.cat_itching",
     "any": ["scratching herself", "scratching himself", "scratches herself", "scratches himself", "scratching itself",
             "scratch herself", "scratch himself", "itch*", "overgroom*", "licking herself", "licking himself",
             "licks herself", "licks himself", "scabs", "skin allerg*", "allergic"],
     "also": [CAT + CAT_MORE],
     "weight": 0.05,
     "not": NOT_PET + DOG + ["food allerg*", "allergic to cats", "allergic to my cat", "allergic to her cat",
                             "allergic to his cat", "i am allergic", "my allergies", "ear", "ears"],
     "answers": ["Constant scratching in cats is most often fleas, even in indoor cats, so look for flea dirt (black "
                 "specks that turn red on a damp tissue) and use a vet-recommended monthly treatment on every pet in "
                 "the home. Next come food and environmental allergies, which show up as scabs around the head and "
                 "neck or a bald, overgroomed belly; your vet can rule out mites and ringworm."],
     "ask": "Have you checked her for fleas?"},
    {"id": "pets.care.noise_fear",
     "any": ["firework*", "thunder*", "storm*", "loud noise*", "loud bang*", "bangs", "vacuum*", "siren*", "tornado*",
             "fourth of july", "4th of july", "new year's eve", "new years eve", "bonfire night", "noise phobia"],
     "also": [NOT_DOG_PETS, ["afraid", "scared", "fear*", "terrified", "panic*", "shak*", "trembl*", "hide", "hides",
                             "hiding", "anxious", "anxiety", "nervous", "freak*", "upset", "stress*", "cower*", "calm",
                             "cope", "coping", "what can i do", "what should i do"]],
     "not": NOT_PET + DOG + ["brainstorm*", "storm drain*"],
     "answers": [for_kind(
         pet=("Give your pet a quiet den away from windows, like an inner room or a covered crate or carrier with a "
              "favorite blanket, close the curtains and play white noise or calm music to mask the bangs. Stay calm and "
              "comfort them if they come to you, and for severe fear ask your vet about calming medication well before "
              "the next fireworks night or storm season."),
         cat=("Let her hide: a scared cat feels safest under a bed, in a closet or in a covered carrier, so don't pull "
              "her out. Before the noise starts, keep her indoors with the curtains shut, food, water and a litter box "
              "nearby, and play soft music or white noise. A Feliway diffuser helps, and for severe fear your vet can "
              "prescribe a calming medication like gabapentin."),
         small=("Bring a {pet}'s hutch or cage indoors or into a quiet garage for fireworks nights, cover part of it "
                "with a blanket while leaving gaps for air, and add extra hay and hides to burrow into. Soft music masks "
                "the bangs; leave her in her hiding spot rather than picking her up, which adds stress."),
         bird=("Move the cage to an inner room away from windows, cover part of it, and leave a small night light on so "
               "a sudden bang doesn't make her thrash around in the dark. Soft music or the TV masks the noise, and "
               "talking calmly to her helps more than taking her out."))],
     "ask": "How does she react: hiding, shaking, or trying to escape?"},
    {"id": "pets.care.fleas_home",
     "any": ["flea", "fleas", "flea infestation*", "infested with fleas"],
     "also": [["house", "home", "apartment", "flat", "carpet*", "rug", "rugs", "couch", "sofa", "furniture", "bed",
               "beds", "bedding", "yard", "garden", "everywhere", "room", "rooms"]],
     "not": NOT_PET + ["flea market*", "flea markets", "flea collar*", "collar", "collars", "shampoo*"],
     "answers": ["Treat every pet in the home with a vet-recommended flea product first, since most of a flea "
                 "problem is eggs and larvae in the house rather than adults on the pet. Vacuum carpets, furniture "
                 "and floor cracks every day for two to three weeks and empty the vacuum outside, wash bedding in hot "
                 "water, and use a home spray with an insect growth regulator. Keep treating the pets monthly, since "
                 "breaking the life cycle takes about three months."],
     "ask": ""},
    {"id": "pets.care.first_aid_kit",
     "any": ["first aid kit", "first aid kits", "emergency kit", "emergency kits", "first aid supplies"],
     "also": [ALL_PETS],
     "not": NOT_PET,
     "answers": ["A pet first aid kit should hold gauze pads, a non-stick bandage and self-adhesive wrap (it won't "
                 "stick to fur), blunt scissors, tweezers and a tick remover, saline to flush eyes and wounds, a "
                 "digital thermometer, disposable gloves, a towel, and a spare leash or carrier. Add your vet's number, "
                 "the nearest 24-hour emergency clinic and the ASPCA Animal Poison Control line (888-426-4435)."],
     "ask": ""},
    {"id": "pets.care.disaster_plan",
     "any": ["hurricane*", "evacuat*", "wildfire*", "earthquake*", "tornado*", "flood*", "natural disaster*",
             "disaster*", "emergency plan*", "go bag*", "bug out bag*", "emergency prep*", "power outage*"],
     "also": [ALL_PETS],
     "not": NOT_PET + ["scared", "afraid", "fear*", "panic*", "anxious", "anxiety", "shak*", "trembl*", "hid*",
                       "insurance"],
     "answers": ["Pack a go-bag for each pet with a week of food and bottled water, bowls, any medicines, copies of "
                 "vaccine records, a recent photo of you together, a leash and a carrier, plus litter or poop bags and "
                 "a familiar toy. Check that the microchip has your current phone number, find pet-friendly shelters "
                 "or hotels along your evacuation route now, and take your pets with you if you leave."],
     "ask": ""},
]
