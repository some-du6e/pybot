"""Which kinds of animal are popular pets, or popular to adopt: "What are some popular types of pets?",
"Which pets are the most common?", "What pets do people adopt from shelters?". These want species
(dogs, cats, fish, small animals, birds, reptiles), but got lists of dog breeds (pets.choosing,
pets.adoption_breeds) or the generic pet tips. Breed, name, toy and food asks keep their own lists,
and asks for a pet that suits someone (kids, seniors, an apartment) keep pet_species' refined cells."""

_POPULAR = ["popular pets", "popular types of pets", "popular kinds of pets", "popular type of pet", "popular kind of pet",
            "most popular pets", "most popular pet", "most common pets", "most common pet", "common pets",
            "common types of pets", "common kinds of pets", "popular household pets", "common household pets",
            "pets are popular", "pets are the most popular", "pets are most popular", "pets are the most common",
            "pets are most common", "pets are common", "pets people have", "pets do people have",
            "pets people usually have", "pets do most people have", "pets people adopt", "pets do people adopt",
            "animals people adopt", "animals do people adopt", "pets adopted from shelters", "most adopted pets",
            "most commonly adopted", "popular pets to adopt", "popular pets people adopt", "popular animals to adopt",
            "adopt from a shelter besides", "adopt from shelters besides", "pets can you adopt",
            "animals can you adopt", "animals can i adopt", "pets can i adopt"]
_ADOPT = ("adopt", "adopts", "adopted", "adopting", "adoption", "shelter", "shelters", "rescue", "rescues")


def _answer(turn, ctx):
    if any(w in _ADOPT for w in turn.text.split(" ")):
        return ("Dogs and cats are by far the most adopted shelter pets, many of them friendly mixed breeds, but "
                "shelters and rescues also rehome rabbits, guinea pigs, hamsters, birds and even reptiles. Adult "
                "animals are often already house-trained or litter-trained, and staff can match you with one whose "
                "energy fits your home.")
    return ("The most popular pets are dogs and cats by far, followed by freshwater fish, small animals like rabbits, "
            "guinea pigs and hamsters, birds such as budgies and cockatiels, and reptiles like bearded dragons and "
            "leopard geckos. Dogs need the most time and exercise, while cats, fish and small pets suit busier "
            "people and smaller homes.")


ENTRIES = [
    {"id": "pets.popular_types",
     "any": _POPULAR,
     "not": ["breed*", "name*", "toy*", "food*", "treat*", "insurance", "product*", "accessor*", "costume*", "app",
             "apps", "for kids", "for children", "for a child", "for my kids", "for my son", "for my daughter",
             "for seniors", "for older", "for apartment*", "in an apartment", "allerg*", "beginner*", "first time",
             "low maintenance", "history", "ancient", "egypt*", "victorian", "medieval"],
     "answers": [_answer],
     "ask": "",
     "weight": 0.15},
]
