"""Yes/no verdicts for pets, family and home topics (format in __init__.py)."""

YESNO = {
    "pets.dog_exercise": {
        "enough": "Yes, for many dogs, though it depends on breed and age: most adult dogs need 30 minutes to 2 hours of "
                  "activity a day, so high-energy breeds like Border Collies, Labradors and Huskies need more than one "
                  "short walk.",
    },
    "pets.dog_training": {
        "late": "No, dogs learn at any age, and older dogs often focus better than puppies. Keep sessions short and "
                "upbeat, 5 to 10 minutes with treats and praise, and be patient with long-standing habits.",
        "can:old*|older|senior|adult|year old*": "Yes, dogs learn at any age, and older dogs often focus better than "
            "puppies. Keep sessions short and upbeat, 5 to 10 minutes with treats and praise, and be patient with "
            "long-standing habits.",
    },
    "pets.adopt_senior": {
        "idea": "Yes, senior pets are often calm, house-trained and past the chewing stage, and you know their "
                "personality from day one. Budget a little more for vet care, and you give an older animal a loving "
                "home.",
    },
    "pets.vet_visit": {
        "need": "Yes, a yearly checkup with vaccines is the norm for adult dogs and cats, and twice a year for seniors; "
                "it catches problems like dental disease, weight gain or lumps early, when they're easier to treat.",
    },
    "pets.parasites": {
        "need": "Yes, even indoor pets can pick up fleas from other pets, people or visitors, and worms from fleas or "
                "food, so most vets recommend year-round flea, tick and worm prevention. Ask yours which product fits "
                "your pet.",
    },
    "pets.grooming": {
        "need:cat|cats|kitten*": "Usually not: cats groom themselves, so a bath is only needed if they get into "
            "something sticky or smelly, or for some long-haired and hairless breeds. Regular brushing does more.",
        "need:dog|dogs|pupp*": "Yes, now and then: most dogs need a bath about once a month, or when they're dirty or "
            "smelly, with a dog shampoo. Brush them weekly, more often for long or double coats.",
    },
    "pets.fish": {
        "hard": "No, fish are fairly easy once the tank is set up: cycle the filter for 2 to 4 weeks before adding "
                "fish, feed a pinch once a day, and change about 25% of the water every week or two.",
    },
    "pets.small_pets": {
        "can:together|share|pair*|alone|friend|companion*|with another|two": "It depends on the animal: rabbits and "
            "guinea pigs are social and do best in pairs, while Syrian hamsters must live alone and fight if housed "
            "together. Dwarf hamsters can share, but often fall out.",
    },
    "family.celebrations": {
        "polite:leav*|go home early|head home early|duck out": "Yes, leaving early is fine as long as you thank the host "
            "and say goodbye rather than slipping out; a quick heads-up when you arrive makes it smoother, and an "
            "early exit beats not coming at all.",
    },
    "family.screen_time": {
        "okay": "Yes, in moderation: the AAP suggests no screens except video chat before 18 months, about an hour a "
                "day of quality shows for ages 2 to 5, and steady limits for older kids, with screens off an hour "
                "before bed.",
        "good": "Yes, in moderation: some games and shows build problem-solving, reading and teamwork skills, "
                "especially ones you share. Stick to age ratings, set time limits and keep screens out of bedrooms "
                "at night.",
    },
    "home.painting_walls": {
        "need:primer|prime|priming": "Not always: over clean, sound paint of a similar color you can skip it, "
            "especially with a paint-and-primer product. Use primer on bare drywall, patched spots, glossy surfaces, "
            "stains, or when going from a dark color to a light one.",
    },
    "home.solar": {
        "worth": "Usually, yes, if you own your home, have a sunny, unshaded roof and plan to stay 8 or more years: "
                 "panels typically pay for themselves in 6 to 10 years and last 25 or more. Get two or three quotes "
                 "and check local incentives.",
    },
    "home.compost": {
        "worth": "Yes, composting can cut your household waste by up to a third and turns kitchen scraps into free, "
                 "rich soil for your garden. A simple bin or tumbler with a mix of greens and browns is all you need.",
        "hard": "No, it's easy: mix kitchen scraps (greens) with dry leaves, cardboard or paper (browns), keep the pile "
                "about as damp as a wrung-out sponge and turn it every week or two.",
    },
    "home.garden_start": {
        "hard": "No, especially if you start small: a few containers or one raised bed with easy crops like lettuce, "
                "herbs, radishes, beans and cherry tomatoes, in a spot with 6 or more hours of sun a day.",
    },
    "home.houseplants": {
        "need:light|sun*|window": "Yes, all plants need light to make their food, but how much varies: snake plants, "
            "pothos and ZZ plants cope with low light, while succulents, cacti and herbs want a bright, sunny window.",
        "hard": "No, if you start with easy ones: snake plant, pothos, ZZ plant and spider plant tolerate low light and "
                "missed waterings. Overwatering is the most common killer, so water only when the top inch of soil "
                "is dry.",
    },
    "home.tomatoes": {
        "late": "Probably not: tomatoes take about 60 to 85 days from transplant to harvest, so in most places you can "
                "plant until early summer. Buy young plants rather than seed, and pick a fast variety like Early Girl "
                "or a cherry tomato.",
    },
    "home.air": {
        "works:purifier*": "Yes, a HEPA air purifier sized for your room removes most dust, pollen, pet dander and "
            "smoke particles. It won't clear gases like cooking smells, and the filter needs changing every 6 to 12 "
            "months.",
        "worth:purifier*": "Yes, if you have allergies, asthma, pets or smoke nearby: a HEPA air purifier sized for "
            "your room removes most dust, pollen and dander. Run it on low all day, and change the filter every 6 to "
            "12 months.",
    },
}
