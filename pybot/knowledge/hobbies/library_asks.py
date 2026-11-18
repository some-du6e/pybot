"""Getting a library card: what to bring and how to sign up. Whether cards are free and what a library
offers are school.community.library_card and hobbies.reading.library_offers."""

ENTRIES = [
    {"id": "hobbies.reading.library_card_needs",
     "any": ["library card", "library cards", "library membership", "join the library", "join my local library",
             "join a library", "join the public library", "sign up for the library", "sign up at the library",
             "register at the library", "register with the library"],
     "also": [["what do i need", "what do you need", "need to bring", "what to bring", "what should i bring",
               "requirement*", "required", "documents", "id", "proof of address", "proof of residence",
               "how do i get", "how to get", "how can i get", "how do i sign up", "how to sign up", "apply",
               "get one", "sign up", "register", "need to get", "usually need", "what will i need",
               "what would i need", "what does it take", "need to have", "need to show"]],
     "not": ["lost", "stolen", "renew*", "fine", "fines", "pin", "password", "libby", "e book*", "ebook*", "overdue",
             "replace*", "expired"],
     "answers": ["You'll typically need two things: a photo ID and proof that you live, work or study in the area, "
                 "like a recent bill, rental agreement or official letter with your address. Many libraries take an "
                 "online application first and hand over the card at the desk, cards are usually free for locals, "
                 "and children can join with a parent or guardian."],
     "ask": ""},
]
