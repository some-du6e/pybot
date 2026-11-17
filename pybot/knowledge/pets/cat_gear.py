"""Gear for cats, the counterpart of dog_gear.py: litter (brands, odor), litter boxes (covered or
open, self-cleaning), carriers and getting a cat into one, water fountains and getting a pet to
drink more, harnesses and leash walks, beds, bowls, automatic feeders, pet cameras, GPS trackers
and cat flaps. Without these, "a good brand of cat litter" got cat food brands, a water fountain
got "cats make great pets", and carriers, harnesses, beds and covered boxes got the
ask-for-details reply.

Product asks need a shopping word (SHOP) so that care and behavior asks ("My cat stopped using
her litter box") stay with cats.py and pet_species. Fountains, bowls and drinking work for dogs
too (by_species); the other entries are cat-only and leave dogs to dog_gear.py."""

from .pet_food import EATERS, NOT_EATERS, by_species
from .pet_toys import SHOP
from .words import CAT, CAT_MORE, DOG

CATS = CAT + CAT_MORE
# A litter box problem is a behavior or health ask, not shopping.
_TOILET = ["stopped using", "not using", "will not use", "won't use", "does not use", "refuses to use",
           "outside the", "outside of the", "peeing", "pooping", "pees", "poops", "peed", "pooped", "accident*",
           "spraying", "train*"]

ENTRIES = [
    {"id": "pets.cats.litter_brand",
     "any": ["litter", "cat litter", "kitty litter", "litters"],
     "also": [SHOP + ["brand*", "type*", "kind*", "clumping", "non clumping", "dust free", "low dust", "unscented",
                      "scented", "natural", "eco friendly", "biodegradable", "flushable", "crystal*", "pine", "corn",
                      "wheat", "tofu", "tracking", "tracks"]],
     "not": NOT_EATERS + DOG + _TOILET + ["box", "boxes", "tray*", "pan", "pans", "smell*", "stink*", "odor*", "odour*",
                                          "how often", "change the litter", "changing the litter", "scoop*",
                                          "of kittens", "litter of", "litter mate*", "littermate*", "picking up litter",
                                          "pick up litter", "litter picking", "litter on the", "street*", "park"],
     "answers": ["Most cats prefer a fine, unscented clumping litter. Well-reviewed picks are Dr. Elsey's Ultra (low "
                 "dust), Arm & Hammer Clump & Seal and Fresh Step (strong odor control) and Tidy Cats, while World's "
                 "Best (corn), sWheat Scoop (wheat) and Feline Pine are good natural options. Switch by mixing the new "
                 "litter into the old over a week, since some cats refuse a sudden change."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.litter_odor",
     "any": ["smell*", "stink*", "odor*", "odour*", "ammonia"],
     "also": [["litter", "litter box*", "litter tray*", "cat litter", "kitty litter", "litter pan*"]],
     "not": NOT_EATERS + DOG + ["love the smell", "smells nice", "smells good", "fresh smell"],
     "answers": ["A smelly litter box usually needs more scooping: scoop at least once a day, keep 2 to 3 inches of "
                 "unscented clumping litter, and empty and wash the box with mild, unscented soap every week or two. "
                 "Litters with activated charcoal, like Arm & Hammer Clump & Seal, help, and old plastic boxes hold "
                 "smells in their scratches, so replace them yearly. A strong ammonia smell can also mean a urinary "
                 "problem."],
     "ask": "How many cats share the box?",
     "weight": 0.1},
    {"id": "pets.cats.litter_box_type",
     "any": ["litter box*", "litter tray*", "litter pan*", "covered box*", "hooded box*", "covered litter",
             "hooded litter", "top entry", "open box*", "open litter"],
     "also": [SHOP + ["covered", "hooded", "open", "enclosed", "top entry", "size", "how big", "better", "type", "kind",
                      "or not", "lid"]],
     "not": NOT_EATERS + DOG + _TOILET + ["self cleaning", "automatic", "litter robot*", "smell*", "stink*", "odor*",
                                          "odour*", "how often", "clean*", "scoop*", "where should", "where to put",
                                          "how many"],
     "answers": ["Most cats do best with a large, open box, about one and a half times their length; an under-bed "
                 "storage tub works well. Covered boxes hide the mess and cut litter scatter, but they trap odors and "
                 "some cats avoid them, so if you try one, keep it extra clean. Top-entry boxes stop dogs from "
                 "getting in but are hard for older cats. Plan one box per cat, plus one."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.self_cleaning_box",
     "any": ["self cleaning", "automatic litter*", "litter robot*", "auto cleaning", "self scooping",
             "automatic box*", "electric litter*", "smart litter*"],
     "also": [CATS + ["litter", "litter box*"]],
     "not": NOT_EATERS + DOG + ["oven", "toilet", "house", "bowl*", "fountain*"],
     "answers": ["A self-cleaning litter box can be worth it if you have several cats or travel a lot: the "
                 "Litter-Robot is the most reliable, while cheaper rake-style boxes like the PetSafe ScoopFree jam "
                 "more often. Expect $150 to $700, keep a regular box out while your cat gets used to the motor, and "
                 "keep an eye on her urine and stool, since an automatic box hides early signs of illness."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.carrier",
     "any": ["carrier*", "cat carrier*", "pet carrier*", "travel crate*", "cat crate*"],
     "also": [CATS + ["cat carrier*"], SHOP + ["size", "hard", "soft", "airline*", "top loading", "type", "kind"]],
     "not": NOT_EATERS + DOG + ["hate*", "scared", "afraid", "terrified", "get her in*", "get him in*", "into the",
                                "into her", "into his", "into it", "get my cat in*", "go in", "put her in", "put him in",
                                "used to", "train*", "panic*", "cry*", "meow*", "fight*", "phone", "mail", "airline fee*"],
     "answers": ["A sturdy hard-sided carrier with a top door and a removable lid, like the Petmate Two Door Top Load, "
                 "is easiest for vet visits: you can lower your cat in from above, and the vet can examine her in the "
                 "bottom half. Soft carriers like the Sherpa are lighter and fit under airline seats. Pick one big "
                 "enough for her to stand and turn around, and leave it out at home so it isn't scary."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.carrier_training",
     "any": ["carrier*", "cat carrier*", "pet carrier*"],
     "also": [CATS + ["cat carrier*"],
              ["hate*", "scared", "afraid", "terrified", "get her in*", "get him in*", "into the", "into her", "into his",
               "into it", "get my cat in*", "will not go", "won't go", "put her in", "put him in", "used to", "train*",
               "panic*", "cry*", "meow*", "fight*", "freaks out", "hides when"]],
     "not": NOT_EATERS + DOG + ["phone", "mail"],
     "answers": ["Make the carrier part of the furniture: leave it out with the door open, a soft blanket and a few "
                 "treats inside, and feed her near it, then in it. On vet day, take the top off if it unscrews and "
                 "lower her in from above, back end first, then cover it with a towel. A spritz of Feliway on the "
                 "blanket 15 minutes before helps many cats stay calm."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.water_fountain",
     "any": ["water fountain*", "fountain*", "drinking fountain*", "pet fountain*", "cat fountain*", "dog fountain*"],
     "also": [EATERS],
     "not": NOT_EATERS + ["park", "chocolate", "soda", "fountain pen*"],
     "answers": [by_species(
         cat=("A fountain is worth it for many cats: moving water tempts them to drink more, which helps prevent "
              "urinary and kidney problems. The Catit Flower Fountain and PetSafe Drinkwell are popular, and "
              "stainless steel or ceramic models are easiest to keep clean. Wash it weekly, change the filter every "
              "few weeks, and keep it away from the food bowl and litter box."),
         dog=("A fountain can help a dog who doesn't drink enough, since many prefer fresh, moving water. Pick a big, "
              "sturdy stainless steel one like the PetSafe Drinkwell 360 for medium and large dogs, wash it weekly and "
              "change the filter every few weeks. A plain stainless bowl refilled twice a day works fine for most "
              "dogs."),
         pet=("A fountain is worth it for many pets, especially cats: moving water tempts them to drink more, which "
              "helps prevent urinary and kidney problems. The Catit Flower Fountain and PetSafe Drinkwell are popular, "
              "and stainless steel models are easiest to clean. Wash it weekly and change the filter every few "
              "weeks."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.drinking_more",
     "any": ["drink more", "drinking more water", "drink enough", "drinking enough", "drinks enough", "not drinking",
             "will not drink", "won't drink", "does not drink", "doesn't drink", "barely drinks", "hardly drinks",
             "hydrat*", "dehydrat*", "water intake", "more water"],
     "also": [EATERS],
     # Drinking far more than usual is a health ask (pets.dogs.thirst, pet_species).
     "not": NOT_EATERS + ["a lot", "so much", "too much", "excessive*", "more than usual", "all the time", "constantly",
                          "drinking more than", "more and more", "peeing more", "pees more", "for me", "myself",
                          "i need to drink", "i should drink", "vomit*", "diarrh*"],
     "answers": [by_species(
         cat=("To get your cat drinking more, add wet food, which is about 75 to 80% water, try a fountain, since many "
              "cats prefer moving water, and use wide, shallow bowls away from her food and litter box, refreshed "
              "daily. A splash of water or tuna water in her food helps too. A cat that suddenly drinks a lot more "
              "than usual should see a vet, since that can mean kidney disease, diabetes or an overactive thyroid."),
         dog=("To get your dog drinking more, keep fresh water in a few spots around the house, add water or "
              "low-sodium broth to kibble, mix in wet food, and offer ice cubes as treats; carry water on walks and "
              "hot days. A dog that stops drinking for a day, or suddenly drinks far more than usual, needs a vet."),
         pet=("To get your pet drinking more, add wet food or a splash of water to meals, keep fresh water in a few "
              "spots, and try a fountain, since many cats prefer moving water. A pet that stops drinking, or suddenly "
              "drinks far more than usual, should see a vet."))],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.harness_leash",
     "any": ["harness*", "leash*", "lead", "walk my cat", "walking my cat", "walk a cat", "walking a cat",
             "walk her outside", "walk him outside", "take my cat for a walk", "take her for walks",
             "take him for walks", "cat stroller*", "backpack*"],
     "also": [CATS],
     "not": NOT_EATERS + DOG + ["lead to", "leads to", "lead poisoning", "harness the"],
     "answers": ["Many cats can learn to walk on a leash, especially young, confident ones. Use an escape-proof vest "
                 "harness like the Kitty Holster or PetSafe Come With Me Kitty, let her wear it indoors for short, "
                 "treat-filled sessions first, then add a light leash and let her lead in a quiet yard. Never walk a "
                 "cat on a collar, and skip it if she stays fearful."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.bed",
     "any": ["bed", "beds", "cat bed*", "heated bed*", "cave bed*", "cat cave*", "hideaway*", "cozy spot*",
             "place to sleep", "somewhere to sleep"],
     "also": [CATS, SHOP + ["like", "prefer", "favorite", "warm", "heated", "type", "kind"]],
     "not": NOT_EATERS + DOG + ["my bed", "our bed", "in bed", "the bed", "under the bed", "on the bed", "bed time",
                                "bedtime", "flower bed*", "garden bed*", "wet*", "pee*", "poop*", "sleep with",
                                "sleeps with", "sleeping with", "how much", "how many hours"],
     "answers": ["Cats like warm, enclosed spots up high: a cave or donut bed with raised sides, a window perch, or a "
                 "heated pad like the K&H Thermo-Kitty, which older cats especially love. Many will still pick a "
                 "cardboard box or a basket with your old sweater, so put the bed somewhere quiet and sunny, add a "
                 "familiar-smelling blanket, and try a couple of spots."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.bowls",
     "any": ["bowl", "bowls", "dish", "dishes", "water bowl*", "food bowl*", "slow feeder*", "raised bowl*",
             "elevated bowl*", "whisker fatigue"],
     "also": [EATERS, SHOP + ["stainless", "ceramic", "plastic", "glass", "type", "kind", "material*", "raised",
                              "elevated", "shallow", "whisker*"]],
     "not": NOT_EATERS + ["toilet", "bowl movement", "fish bowl*", "fishbowl*", "super bowl", "litter*", "dishwasher",
                          "dish soap", "side dish*", "dishes for", "dish for dinner", "cook*", "recipe*"],
     "answers": [by_species(
         cat=("Stainless steel or ceramic bowls are best for cats: they're easy to clean and don't hold bacteria in "
              "scratches like plastic, which can also cause chin acne. Pick wide, shallow dishes so her whiskers don't "
              "brush the sides, and keep the water bowl away from her food and litter box, since many cats drink more "
              "that way."),
         dog=("Stainless steel is the best everyday bowl for dogs: tough, dishwasher-safe and free of the scratches "
              "where bacteria hide in plastic. Heavy ceramic works if it's lead-free and uncracked, a slow-feeder bowl "
              "like the Outward Hound Fun Feeder helps dogs that gulp, and a raised bowl suits older dogs with stiff "
              "necks."),
         pet=("Stainless steel or ceramic bowls are best: they're easy to clean and don't hold bacteria in scratches "
              "like plastic. Cats prefer wide, shallow dishes that don't brush their whiskers, and a slow-feeder bowl "
              "helps dogs that gulp their food."))],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.cats.auto_feeder",
     "any": ["automatic feeder*", "auto feeder*", "automatic food dispenser*", "food dispenser*", "timed feeder*",
             "smart feeder*", "microchip feeder*", "feeder*"],
     "also": [CATS],
     "not": NOT_EATERS + DOG + ["bird feeder*", "puzzle feeder*", "slow feeder*"],
     "answers": ["Automatic feeders work well for cats on dry food: the PetSafe Smart Feed and Petlibro Granary let you "
                 "schedule portions from your phone, and a battery backup keeps meals coming in a power cut. For "
                 "wet food, pick one with ice-pack trays. In a multi-cat home, a SureFeed microchip feeder opens only "
                 "for the right cat. Test it for a few days before you rely on it."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.camera",
     "any": ["pet camera*", "pet cam", "camera*", "cam", "furbo", "petcube", "webcam*", "monitor"],
     "also": [CATS, SHOP + ["watch", "check on", "keep an eye", "see what", "while i am", "worth"]],
     "not": NOT_EATERS + DOG + ["photo*", "picture*", "instagram", "phone camera"],
     "answers": ["Popular cat cameras are the Petcube Cam and Furbo 360 Cat Camera, which add two-way audio and night "
                 "vision, and the Petcube Bites or Furbo models can toss treats from your phone. A cheap home camera "
                 "like a Wyze Cam works fine if you just want to check on her. Mount it up high, since curious cats "
                 "knock things over."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.gps_tracker",
     "any": ["gps", "tracker*", "tracking device*", "airtag*", "air tag*", "locator*", "tracking collar*"],
     "also": [CATS],
     "not": NOT_EATERS + DOG + ["fitness tracker*", "for me", "my phone"],
     "answers": ["GPS trackers made for cats, like the Tractive GPS Cat, show where your cat is on your phone and work "
                 "anywhere with mobile signal, for a small monthly fee. An AirTag isn't GPS: it only shows up near "
                 "other Apple devices, so it's a backup at best. Fit any tracker on a breakaway collar, and keep her "
                 "microchip details up to date too."],
     "ask": "",
     "weight": 0.15},
    {"id": "pets.cats.cat_flap",
     "any": ["cat flap*", "cat door*", "pet door*", "pet flap*", "microchip flap*", "microchip door*", "doggy door*"],
     "also": [CATS + ["cat flap*", "cat door*"]],
     "not": NOT_EATERS + DOG + ["doorbell"],
     "answers": ["A microchip cat flap, like the SureFlap or Cat Mate microchip models, is the best pick: it opens only "
                 "for your cat's chip, which keeps neighborhood cats and wildlife out, and most can lock to in-only or "
                 "out-only at night. Measure your cat's shoulder width and check the flap fits your door, wall or "
                 "window, and prop it open with treats while she learns."],
     "ask": "",
     "weight": 0.15},
]
