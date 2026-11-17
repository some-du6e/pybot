"""Adopting from a shelter or rescue: why it's worth it. Without this, "What are the benefits of
adopting a shelter pet?" got the examples list on owning any pet. Benefits of a senior pet or of a
pet for kids keep their own answers (pet_species, the examples lists), so this vetoes those words.
Fees, where to adopt, questions for the shelter and the process are pet_species cells (pet row)."""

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
]
