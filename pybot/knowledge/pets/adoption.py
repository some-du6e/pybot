"""Adopting from a shelter or rescue: why it's worth it. Without this, "What are the benefits of
adopting a shelter pet?" got the examples list on owning any pet. Benefits of a senior pet or of a
pet for kids keep their own answers (pet_species, the examples lists), so this vetoes those words.
Fees, where to adopt, questions for the shelter and the process are pet_species cells (pet row).
Getting the home ready for a newly adopted pet and how a rescue differs from a shelter got the
pets.choosing fallback row (which pet suits you)."""

from .pet_food import by_species
from .words import NOT_DOG

ENTRIES = [
    {"id": "pets.adopt.benefits",
     "any": ["benefit*", "advantage*", "pros", "good thing*", "why should i adopt", "why should we adopt", "why adopt",
             "reason* to adopt", "why is adopting", "why people adopt", "worth adopting"],
     "also": [["adopt*", "shelter*", "rescue*", "rescuing"]],
     "not": ["senior", "older", "elderly", "adult", "old dog", "old cat", "kid", "kids", "child", "children", "son",
             "daughter", "toddler*", "family", "families", "baby", "babies", "foster care", "adopting a child",
             "adopt a child", "adoption agency", "orphan*", "highway", "road"],
     "answers": ["Adopting a shelter pet saves a life and frees up space for another animal. The fee, usually $50 to "
                 "$300, often covers spaying or neutering, vaccines and a microchip, which would cost far more on "
                 "their own, and staff can tell you each animal's personality so you find a good match. Many adult "
                 "shelter pets are already house-trained, and mixed breeds often have fewer inherited health "
                 "problems."],
     "ask": "Are you thinking of a dog or a cat?",
     "weight": 0.1},
    {"id": "pets.adopt.prepare_home",
     "any": ["prepare*", "get ready", "before bringing", "before i bring", "before we bring", "set up", "setting up",
             "ready for her", "ready for him", "ready for it", "ready for them", "need to buy", "need to get",
             "first day", "first few days"],
     "also": [["adopt*", "new pet", "new cat", "new kitten", "new dog", "new puppy", "rescue*", "shelter*",
               "bringing home", "bring home", "bring it home", "bring her home", "bring him home", "coming home",
               "comes home"]],
     "not": NOT_DOG + ["adopting a child", "adopt a child", "adoption agency", "baby", "fee*", "cost*", "interview",
                       "application", "vet visit*", "trip", "flight"],
     "answers": [by_species(
         cat=("Before your new cat comes home, set up one quiet room with a litter box, food and water bowls, a bed, a "
              "scratching post and a hiding spot like a box or covered carrier. Get the food the shelter used so you "
              "can switch slowly, hide cords and toxic plants such as lilies, and book a vet check for the first week "
              "or two. Let her explore the rest of the house over a few days."),
         dog=("Before your new dog comes home, get a crate or bed, food and water bowls, the food the shelter used, a "
              "collar with an ID tag, a leash, poop bags and a few chew toys. Pick the potty spot, hide cords, shoes "
              "and cleaning products, book a vet check for the first week or two, and keep the first few days calm "
              "and routine."),
         pet=("Before your new pet comes home, set up a quiet spot with a bed, food and water bowls and a crate or "
              "litter box, and get the food the shelter used so you can switch slowly. Pet-proof by hiding cords, "
              "cleaning products and toxic plants, book a vet check for the first week or two, and plan a calm first "
              "few days so they can settle in."))],
     "ask": "Are you adopting a dog or a cat?"},
    {"id": "pets.adopt.rescue_vs_shelter",
     "any": ["rescue and a shelter", "shelter and a rescue", "rescue or a shelter", "shelter or a rescue",
             "rescue vs", "shelter vs", "different from a shelter", "different from a rescue", "rescue different",
             "shelter different", "rescue group or", "rescue organization or"],
     "not": NOT_DOG,
     "answers": ["Shelters are usually run by a city, county or a big nonprofit like a humane society, with animals "
                 "housed on site and quick adoptions for a lower fee. Rescues are often volunteer networks that keep "
                 "animals in foster homes, so they can tell you how a pet behaves in a house, but they tend to have "
                 "longer applications, home checks and higher fees. Both usually spay, neuter and vaccinate first."],
     "ask": "Are you looking for a dog or a cat?"},
]
