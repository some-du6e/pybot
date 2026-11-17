"""Services and outings with a pet: dog daycare, pet-friendly restaurants and hotels. Without
these, "pet daycare" got the vacation sitter cell and "pet-friendly restaurants" got kinds of
restaurant. Live asks (near me, open now, tonight) stay with the live module, and pet photo tips
are hobby_talk's (hobby.skill.photo.pets)."""

from .pet_food import EATERS, NOT_EATERS

# The place takes pets.
_FRIENDLY = ["pet friendly", "dog friendly", "cat friendly", "with my dog", "with our dog", "with my pet",
             "with our pet", "bring my dog", "bring our dog", "bring my pet", "take my dog", "take our dog",
             "dogs allowed", "pets allowed", "allow dogs", "allows dogs", "allow pets", "allows pets", "accept pets",
             "accept dogs", "accepts pets", "accepts dogs"]
_LIVE = ["near me", "nearby", "open now", "tonight", "right now", "today"]

ENTRIES = [
    {"id": "pets.dogs.daycare",
     "any": ["daycare*", "day care*", "doggy daycare*", "doggie daycare*", "dog daycare*", "pet daycare*"],
     "also": [EATERS],
     "not": NOT_EATERS + _LIVE + ["child*", "kid", "kids", "baby", "babies", "toddler*", "son", "daughter",
                                  "grandkid*"],
     "answers": ["A good dog daycare asks for vaccine records and a temperament test, separates dogs by size and play "
                 "style, keeps about one staff member for every 10 to 15 dogs, and lets you tour the play areas; "
                 "webcams are a bonus. Start with a half day to see how your dog copes, and expect about $25 to $45 a "
                 "day. Shy or older dogs may be happier with a dog walker or sitter."],
     "ask": "How does your dog usually get on with other dogs?",
     "weight": 0.1},
    {"id": "pets.friendly_restaurants",
     "any": ["restaurant*", "cafe", "cafes", "coffee shop*", "brewer*", "bar", "bars", "patio*", "eat out", "eating out",
             "dining", "brunch"],
     "also": [_FRIENDLY],
     "not": NOT_EATERS + _LIVE,
     "answers": ["To find dog-friendly restaurants, search BringFido or Google Maps for \"dog-friendly patio\", or use "
                 "Yelp's Dogs Allowed filter, then call ahead, since most places allow dogs only on outdoor patios. "
                 "Bring water and a mat, keep your dog leashed and settled under the table, and try a quieter time "
                 "for the first visit."],
     "ask": "",
     "weight": 0.1},
    {"id": "pets.friendly_hotels",
     "any": ["hotel*", "motel*", "inn", "inns", "lodging", "accommodation*", "airbnb*", "vrbo", "place to stay",
             "places to stay", "stay with"],
     "also": [_FRIENDLY],
     "not": NOT_EATERS + _LIVE + ["pet hotel*", "dog hotel*", "boarding", "kennel*"],
     "answers": ["Kimpton hotels take pets with no fee, and La Quinta, Red Roof Inn and many Best Western, Hilton and "
                 "Marriott hotels welcome them too, usually for a fee of $25 to $100. BringFido lists pet-friendly "
                 "hotels and their rules, and Airbnb and Vrbo let you filter for pets allowed. Call ahead to confirm "
                 "weight limits and fees, and pack a familiar blanket and bowls."],
     "ask": "",
     "weight": 0.1},
]
