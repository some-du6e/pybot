"""What to bring when you adopt a cat or dog: to the shelter, rescue or adoption event, on the
day you pick the pet up, and the documents shelters ask for. Without this, "What should I bring
to the adoption event?" got the travel packing tips, a cat-shelter ask got pet_species' cat
travel cell, and "What paperwork do I need to adopt a cat?" got the pets.choosing fallback row.
How long adopting takes ("Can I take the dog home the same day?") got the bare fallback.

The requirements, the process and the fees stay with pet_species' adopt cells, and getting the
home ready with pets.adopt.prepare_home (adoption.py). Triggers are "what" asks ("what should I
bring", "what documents"), not bare "should I bring", so "Should I bring my dog to meet the new
one?" is left alone, and outings with a pet already adopted (park, hike, vet) are vetoed."""

from .pet_food import species
from .words import CAT_MORE, NOT_DOG, PET

# Asks for what to bring along or which papers to show.
_BRING = ["what should i bring", "what should we bring", "what do i bring", "what do we bring", "what to bring",
          "what should i take", "what should we take", "what to take", "what do i need to bring",
          "what do we need to bring", "what i need to bring", "what we need to bring", "what i should bring",
          "what we should bring", "anything i should bring", "anything we should bring", "anything to bring",
          "anything i need to bring", "anything we need to bring", "things to bring", "items to bring",
          "stuff to bring", "bring with me", "bring with us", "bring along", "take with me", "take with us",
          "what documents", "which documents", "what paperwork", "documents do i need", "documents do we need",
          "paperwork do i need", "paperwork do we need", "documents needed", "documents required",
          "paperwork needed", "paperwork required", "need any documents", "need any paperwork",
          "proof of address", "proof of residence", "proof of residency", "photo id", "identification",
          "id to adopt", "need id", "need an id", "need my id", "bring id", "bring my id", "bring an id",
          "what do i need to adopt", "what do we need to adopt", "what will i need to adopt",
          "what will we need to adopt", "what is needed to adopt", "what i need to adopt"]

# The pet comes from a shelter, a rescue or an adoption event.
_ADOPT = ["adopt*", "shelter*", "rescue*", "humane society", "spca", "aspca", "the pound"]

# The animal: a cat or dog word, "pet", or a small pet that also leaves in a carrier. An adoption
# event or fair, or a shelter (people's shelters are vetoed below), is a pet one even when the
# message names no animal.
_ANIMAL = PET + CAT_MORE + ["animal", "animals", "animal's", "rabbit", "rabbits", "bunny", "bunnies",
                            "guinea pig*", "adoption event*", "adoption fair*", "shelter*", "humane society", "spca",
                            "aspca", "the pound"]

_NOT = NOT_DOG + [
    # adopting a child
    "adopt a child", "adopting a child", "adopt a baby", "adopting a baby", "adoption agency", "foster care",
    "orphan*", "home study", "birth mother", "birth parent*",
    # helping a shelter rather than adopting from it
    "volunteer*", "donat*", "shift", "shifts",
    # shelters for people
    "homeless", "storm", "hurricane*", "tornado*", "evacuat*", "wildfire*", "disaster*", "emergency", "flood*",
    "earthquake*", "red cross", "refugee*", "women*", "domestic", "abuse*", "youth shelter*", "family shelter*",
    "night shelter*",
    # outings and visits with a pet you already have
    "vet", "vets", "vet's", "veterinarian*", "trip", "trips", "flight*", "vacation*", "camping", "hike", "hikes",
    "hiking", "beach", "hotel*", "airport*", "plane", "dog park*", "daycare", "day care", "boarding", "groomer*",
    "grooming", "obedience", "puppy class*", "training class*", "moving",
    # supplies to have at home, which pets.adopt.prepare_home and pet_species' supplies cells answer
    "what should i bring home", "what should we bring home", "what to bring home", "what do i bring home"]

_PAPERS = ("your driver's license or another photo ID, a lease or utility bill that shows your address, and "
           "your landlord's written OK if you rent")

_TEXTS = {
    "cat": _PAPERS + ". Adoption fees for a cat usually run $50 to $150, so have a card or some cash, and take a "
                     "hard-sided carrier lined with a towel for the ride home. Ask for the vaccine and vet records "
                     "before you leave.",
    "dog": _PAPERS + ". Adoption fees for a dog usually run $100 to $300, so have a card or some cash, and take a "
                     "collar or harness, a leash and an old towel or crate for the car. Ask for the vaccine and vet "
                     "records before you leave.",
    "pet": _PAPERS + ". Fees usually run $50 to $300, so have a card or some cash, and take a carrier for a cat or "
                     "small pet, or a collar and leash for a dog. Ask for the vaccine and vet records before you "
                     "leave.",
}


def _answer(turn, ctx):
    """The papers and the ride-home gear for the species named. A yes-no ask ("Do I need proof of
    address to adopt a cat?") opens with the yes."""
    text = _TEXTS[species(turn)]
    if turn.qtype == "yesno":
        return "Yes, most shelters ask for " + text
    return "Bring " + text


# How long adopting takes, whether the pet can go home that day, and what happens at an event.
_HOW_LONG = ["same day", "that day", "on the spot", "how long does it take to adopt", "how long does adoption take",
             "how long does adopting take", "how long does the adoption", "how long is the adoption",
             "how long do adoptions take", "how long will adoption take", "how long will the adoption",
             "adoption process take", "approval take", "application take", "to get approved", "get approved",
             "take home today", "take him home today", "take her home today", "take it home today",
             "bring home today", "happens at", "expect at", "adoption events work", "adoption event work",
             "adoption fairs work", "adoption fair work"]

# Settling in after adoption has its own answers (pets.dogs.rescue_first_weeks and others), and
# "What happens at shelters to dogs nobody adopts?" is not about adopting one.
_NOT_SETTLING = ["decompress*", "adjust*", "settl*", "bond*", "used to", "trust*", "potty", "house train*",
                 "spay*", "neuter*", "recover*", "heal*", "not adopted", "not get adopted", "never adopted",
                 "never get adopted", "nobody adopts", "no one adopts", "euthan*", "put down", "put to sleep",
                 "kill shelter*", "no kill"]

ENTRIES = [
    {"id": "pets.adopt.what_to_bring",
     "any": _BRING,
     "also": [_ADOPT, _ANIMAL],
     "not": _NOT,
     "answers": [_answer],
     "ask": "Do you have other pets at home?",
     "weight": 0.1},
    {"id": "pets.adopt.how_long",
     "any": _HOW_LONG,
     "also": [_ADOPT, _ANIMAL],
     "not": _NOT + _NOT_SETTLING,
     "answers": ["Many shelters and adoption events let you meet a pet, fill out an application and take them home "
                 "the same day once you're approved and the fee is paid. Rescues that keep animals in foster homes "
                 "usually take a few days to two weeks, since they call references, may check with your landlord "
                 "and sometimes visit your home first, so ask the group about its steps before you go."],
     "ask": "Have you found a pet you like yet?",
     "weight": 0.1},
]
