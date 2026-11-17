"""Pet species x aspect: "I have a hamster. How often should I clean the cage?"

Finds a pet species anywhere in the message and the part of its care the ask is about (food,
housing, lifespan, grooming, vet visits...), then answers from a species x aspect table. The
tables are SPECIES lists in pybot/knowledge/pets/species_*.py, imported in TABLES below (data
only; add a species or a cell there):

    {"id": "hamster", "names": ["hamster", "hamsters"], "parent": "small_pet",
     "food": "...", "housing": "...", "overview": "..."}

    names   whole words after normalize(), with a possessive "'s" dropped first, so list the
            singular and plural only
    parent  row whose cells answer the aspects this one lacks (kitten -> cat, budgie -> bird)
    cue     True for names that also mean food, a pest, a wild animal or a gadget (chicken,
            rat, mouse, fish, bird, snake): they count only with a keeping cue in the message
            ("my", "pet", "backyard", a cage, a tank, a vet...)
    anti    words that veto a cue name unless a keeping word (a cage, a tank, "pet") is there too
            ("cook", "recipe" for chicken; "trap" for rats)
    keep    extra words that make a cue name a kept animal anywhere in the message (a coop, hens)
    not     phrases that mean it is not the pet ("rabbit hole", "cat 6 cable", "sea turtle")

Aspects are the names in ASPECTS plus "overview" (a generic care ask: "Any tips?", "What should
I know?", "I just got a rabbit!"). A missing aspect falls back along FALLBACK, then to the
parent row. A cell set to "" stops the search: the asks it covers are answered elsewhere (dog
knowledge entries, the cat lists in pybot/knowledge/lists/family_pets.py), so the module stays
silent there, and also when no cell is found. See docs/pets.md.
"""

import re

from ..core.types import Candidate
from ..compose.text import pick
from ..knowledge.pets import (species_birds, species_cats, species_fish, species_horses,
                              species_pets, species_reptiles, species_small)
from ..understanding import senses
from ..understanding.normalize import normalize

TABLES = (species_cats, species_small, species_birds, species_fish, species_reptiles, species_horses, species_pets)

# Aspect detectors, run on the normalized ask clause, then on the whole message when the ask
# defers to its context ("My hamster won't eat. Should I be worried?"). The aspect whose match
# starts first wins, then the longer match, then the earlier entry.
_FOODS = (r"(fruits?|vegetables?|veggies?|apples?|bananas?|carrots?|lettuce|grapes?|raisins?|berries"
          r"|strawberr\w*|blueberr\w*|watermelon|melon|cheese|bread|peanut butter|nuts?|seeds?|eggs?"
          r"|meat|chicken|tuna|rice|cucumbers?|celery|spinach|kale|broccoli|tomato\w*|corn|peas"
          r"|pumpkin|oranges?|citrus|avocados?|chocolate|onions?|garlic|human food|people food"
          r"|table scraps|leftovers|parsley|cilantro|herbs?|grass|clover|dandelions?|fish|salmon|shrimp|turkey"
          r"|ham|bacon|yogh?urt|ice cream|popcorn|cereal|oatmeal|pasta|beans|potato\w*|sweet potato\w*|mango\w*"
          r"|pineapple|peaches|pears?|cherr\w+|kiwi|zucchini|squash|bell peppers?|peppers?|mushrooms?|rhubarb"
          r"|ivy|lil(y|ies)|tulips?|daffodils?|plants?|flowers?|leaves|mint|basil|rosemary|plums?|almonds?|walnuts?"
          r"|peanuts?|cashews?|crackers?|chips|cookies?|cake|candy|sugar|salt|honey|coffee|tea|bones?|crickets"
          r"|mealworms|worms|insects|bugs|hay|grass|straw|apple seeds)")
_FILL = (r"((a|an|some|any|the|little|bit|of|few|piece|pieces|small|amount|tiny|slice|slices|bite|bites|raw|cooked"
         r"|plain|fresh|frozen|dried|canned|boiled|baked|unseasoned|human|my|our) ){0,5}")
# Things a "what kind of ..." ask can be about that are not a breed or species.
_NOT_BREED = (r"(?! of (toys?|foods?|treats?|cages?|bedding|litter|tanks?|hay|pellets?|seeds?|substrate|lights?|lamps?|filters?"
              r"|bowls?|beds?|brush\w*|shampoo\w*|leash\w*|collars?|harness\w*|carriers?|crates?|hutch\w*|enclosures?|perch\w*"
              r"|wheels?|chews?|vets?|insurance|supplies|accessories|things|stuff|games?|activities|exercises?|plants?"
              r"|vegetables?|veggies|fruits?|diets?|kibble|wet food|dry food|care|grooming|training|clothes|houses?|music"
              r"|scratch\w*|posts?|trees?|habitats?|homes?|setups?|heat\w*|water|nutrition|supplements?|vitamins?|exercise)\b)")
ASPECTS = [
    ("rental", [r"pet friendly (apartments?|rentals?|housing|homes?|places?|buildings?|hotels?|condos?|flats?|cities)",
                r"landlords?", r"\blease\b", r"\brent(al|als|ing)?\b", r"(apartments?|rentals?|buildings?|places?) (that|which)"
                r" allow", r"allow (pets|dogs|cats)"]),
    # Before "choosing", which also matches "cheapest pet": the pet row answers which pets cost least.
    ("budget", [r"(cheap|cheapest|cheaper|affordable|inexpensive|low cost|budget friendly) (\w+ )?(pets?|animals?|options?)\b"
                r"(?! (food|insurance|toys?|supplies|beds?|carriers?|sitters?))",
                r"(tight|small|limited|low|student) budget", r"on a budget",
                r"(cheap|cheapest|cheaper|inexpensive|affordable) to (own|keep|have|care for|look after|feed|maintain)",
                r"(do not|can not) (have|spend|afford) (a lot of|much|lots of) money"]),
    ("choosing", [r"(what|which) (kind |type |sort |breed )?(of )?(pets?|animals?)\b(?! (food|insurance|sitter|toys?))",
                  r"\bbest pets?\b", r"(good|great|right|ideal|perfect|best) pets? for (me|us|someone|a|my|our|people)",
                  r"(cheap|cheapest|affordable|inexpensive|low cost) (\w+ )?(pets?|animals?|options?)",
                  r"pets? (that are |which are )?(cheap|affordable|inexpensive|easy)"]),
    ("benefits", [r"benefits?\b", r"advantages?\b", r"\bpros\b", r"good things about",
                  r"why (should|would) (i|we|you|someone|people) (get|adopt|have|own)"]),
    ("insurance", [r"insur\w*"]),
    ("microchip", [r"micro ?chip\w*"]),
    ("vet_choose", [r"(choose|choosing|find|finding|pick|picking|look\w* for|search\w* for|switch\w*|change|changing|new"
                    r"|good|best|right|reputable|trust\w*) (\w+ ){0,2}(vets?|veterinarians?|animal (hospital|clinic)s?)\b"]),
    ("groomer", [r"groomers?\b", r"grooming (salon|service|appointment)s?", r"(professional|mobile) groom\w*"]),
    ("foster", [r"\bfoster\w*"]),
    # Adoption asks the pet row answers one by one; the catch-all "adopt" below has a "" cell.
    ("adopt_fee", [r"adoption (fees?|costs?|prices?)", r"(fees?|costs?|price) (of|for|to) adopt\w*",
                   r"how much (\w+ ){0,3}(to adopt|adopting|adoption)", r"(adopt\w*|adoption) (\w+ ){0,3}(cost|costs|expensive|free)\b",
                   r"what (does|do) (the |an |a )?(adoption )?fees? (cover|include|pay for)"]),
    ("adopt_where", [r"where (can|do|should|could|would) (i|we) (find|get|look for|go to|look) (a |an |some |the )?(\w+ )?"
                     r"(pets?|dogs?|cats?|puppy|puppies|kittens?|rabbits?|bunny|bunnies|animals?|rescues?|shelters?)\b"
                     r"(?! (food|toys?|supplies|friendly|insurance|sitters?|groom\w*|vets?|beds?|treats?|clothes|products?"
                     r"|stores?|shops?|parks?|trainers?|walkers?))",
                     r"where (can|do|should|could|would) (i|we) adopt", r"where to (adopt|find (a |an )?(pet|rescue|shelter))",
                     r"(pets?|animals?|dogs?|cats?|puppies|kittens|rabbits?) (that are )?(up )?for adoption",
                     r"adoption (websites?|sites?|centers?|centres?|agenc\w+)",
                     r"(find|finding) (a |the |good |local )?(animal )?(shelters?|rescues?|rescue groups?)"]),
    ("adopt_questions", [r"questions? (should |to |do |can |would |must |might )?(i |we )?(ask|be asking|bring up)"
                         r"(?! (\w+ ){0,3}(vets?|veterinarians?|groomers?|sitters?|trainers?|walkers?|breeders?|doctor))",
                         r"what (should|do|can|would) (i|we) ask (the |a |an )?(shelter|rescue|staff|foster|adoption)"]),
    ("adopt_process", [r"how (do|can|would|should|could) (i|we) (go about )?adopt\w*",
                       r"adoption process", r"process (of|for|to) adopt\w*", r"(steps|requirements?) (of|for|to) adopt\w*",
                       r"adoption (applications?|requirements?|steps)", r"how (does|do|would|will) (the )?(adoption|adopting)"
                       r"( process)? work", r"(what|how) (is|does) (the )?adoption (like|work|involve)",
                       r"what (does|do|is) adopt\w* (\w+ ){0,3}(involve|like)", r"(apply|application) (to|for) adopt\w*",
                       r"home (visits?|checks?|inspections?)"]),
    # "I'm not sure if I'm ready" as well as "Am I ready?".
    ("ready", [r"(am|are) (i|we) ready", r"(know|tell) (if|whether|when) (i am|we are|i will be|we will be) ready",
               r"(if|whether) (i am|we are|i will be|we will be|i would be|we would be) (really |truly |actually )?ready",
               r"ready (for|to (get|adopt|have|own|take care of|care for)) (a |an |my first |our first )?(\w+ )?(pets?|dogs?|cats?"
               r"|puppy|kitten|animal)", r"(right|good) time to (get|adopt)",
               r"responsib\w+ (enough )?(for|to (have|own|get|take care of)) (a |an )?(pet|dog|cat|puppy|kitten)"]),
    ("adopt", [r"(where|how) (can|do|should|would|could) (i|we) (go to )?adopt", r"adoption (process|fees?|application\w*"
               r"|requirements?|websites?|sites?|agenc\w+|centers?|centres?)", r"adopt\w* (from|at|through) (a |the |an )?"
               r"(shelter|rescue|humane society|spca|website|site)", r"(adopt or buy|buy or adopt|adopting or buying|buying or"
               r" adopting)", r"\bshelters?\b", r"\brescues?\b(?! (dog|cat|puppy|kitten))", r"humane society|spca"]),
    ("proofing", [r"(pet|puppy|kitten|cat|dog|bunny|rabbit|ferret|bird|baby) ?proof\w*", r"(make|making|keep|keeping|get"
                  r"|getting) (my |our |the )?(home|house|apartment|place|yard|garden) (safe|ready|pet friendly)",
                  r"prepare (my |our |the )?(home|house|apartment|place)", r"(home|house|apartment) (safe|ready) for",
                  r"dangers? (in|around) the (home|house)"]),
    ("aging", [r"getting (old|older)", r"old age", r"\baging\b", r"(senior|older|elderly|old) (pet|pets|animal|animals)\b",
               r"slowing down", r"(golden|twilight) years"]),
    ("allergies", [r"(i|we|my (husband|wife|son|daughter|kid|kids|child|partner|boyfriend|girlfriend|family|mom|dad|roommate))"
                   r" (am|are|is|have|has|get|gets) (\w+ )?(allergic|allergies)", r"\ballergic to (cats?|dogs?|pets?|animals?"
                   r"|fur|dander|pet hair)", r"(pet|cat|dog|animal|fur|dander) allerg\w*",
                   r"hypoallergenic (cats?|dogs?|pets?|breeds?|animals?)\b", r"allergy friendly", r"\bmy allergies\b",
                   r"\ballergies (are|is|act up|flare)",
                   r"(cats?|dogs?|pets?|breeds?) (that are |which are )?hypoallergenic"]),
    ("happy", [r"(is|are) (\w+ ){0,2}happy\b", r"signs? (of|that) (a |my |your )?(\w+ )?(is |are )?(happy|content)",
               r"tell if (\w+ ){1,3}(is|are) happy", r"how (do|can|will) (i|you) know (if|whether) (\w+ ){1,3}happy"]),
    ("keep_happy", [r"make (\w+ ){0,2}happy", r"happier", r"keep (\w+ ){0,2}happy"]),
    ("lifespan", [r"how long (do|does|will|can|would|could|did|should|might) (\w+ ){0,4}(live|last|survive)\w*",
                  r"life ?spans?", r"life expectancy", r"how old (do|does|can|will|could|would) (\w+ ){0,3}(get|live|grow)",
                  r"(average|typical|normal|usual) (age|life)\b", r"how many years (do|does|will|can|would|could)",
                  r"(live|lives|living) (for )?how (long|many years)", r"(live|lives|living) (to be|until|till) \w+"]),
    ("cost", [r"how much (does|do|will|would|is|are|did|should|might) (it|they|a|an|one|owning|keeping|having"
              r"|\w+)( \w+){0,4} cost", r"costs?\b", r"costly", r"expensive", r"pricey", r"\bprices?\b",
              r"afford\w*", r"\bbudget\w*", r"how much money", r"(monthly|yearly|annual|weekly) (costs?|expenses?|bills?)",
              r"expenses?", r"how much (do|does|will|would|should) (i|we|you) (spend|pay|budget)"]),
    ("toxic", [r"toxic\w*", r"poison\w*", r"(foods?|plants?|things?|flowers?|houseplants?|fruits?|vegetables?|veggies?)"
               r" (that )?(are |is )?(bad|unsafe|harmful|dangerous|deadly|off limits|to avoid)",
               r"(bad|unsafe|harmful|dangerous|deadly) (foods?|plants?|things|flowers?|houseplants?)",
               r"(should not|can not|must not|never) (eat|be fed|have|be given)\b", r"not (allowed|supposed|safe) to (eat|have)",
               r"(foods?|plants?) (should (i|we) |to |do i need to )?avoid", r"avoid (feeding|giving)",
               r"(should|do) (i|we|you) not (feed|give)", r"(i|we|you) (should|must|can) not (feed|give)",
               r"(never|not) to (feed|give)", r"safe (plants?|flowers?|houseplants?)",
               r"(is|are) (\w+ ){0,2}" + _FOODS + r" (\w+ )?(dangerous|harmful|toxic|poisonous|deadly) (for|to)"]),
    ("vet_visit", [r"(expect|prepare|prep|ready|nervous|anxious|scared|stress\w*|calm) (\w+ ){0,4}(vet|veterinar\w*"
                   r"|check ?up|appointment|visit)", r"what (happens|will happen|do they do|will they do) (at|during)",
                   r"(vet|veterinar\w*|check ?up) (visit|appointment|trip)s? (\w+ ){0,3}(expect|prepare|nervous|stress\w*)",
                   r"(upcoming|first|next) (vet|check ?up)", r"carriers?\b",
                   r"(vet|veterinar\w*) (visit|appointment|trip|exam)s?\b", r"(taking|bringing|took|brought) (\w+ ){0,3}to"
                   r" the vet", r"vet for the first time", r"first (vet|veterinary) (visit|appointment|trip|check ?up)"]),
    ("vomiting", [r"vomit\w*", r"throw\w* up", r"cough\w* up", r"threw up", r"puk\w*", r"hair ?balls?", r"regurgitat\w*",
                  r"being sick", r"sick (on|all over|everywhere)"]),
    ("not_eating", [r"(not|stopped|stop|quit|refus\w*|will not|does not|do not|did not|has not|have not|had not"
                    r"|is not|are not|won t) (\w+ ){0,2}(eat|eating|ate|eaten)\b(?! (\w+ )?(enough|too|it|that|this|them|grapes|chocolate)\b)",
                    r"(lost|losing|loss of|no|lack of|poor|decreased|reduced|off (his|her|its|their)) (\w+ )?appetite",
                    r"off (his|her|its|their) food", r"not (interested in|touching|touched|eaten|finished|finishing) (\w+ ){0,2}(food|meals?|dinner|breakfast|bowl)",
                    r"(not|stopped|is not|has not) drinking", r"hunger strike", r"skipping meals",
                    r"(not|has not|have not|had not|stopped|no) (\w+ )?(pooped|pooping|poop|poops|droppings|pooed)\b"]),
    # "My cat seems sad lately": mood, before illness (a row without a sad cell falls back to it).
    ("sad", [r"(seems?|is|looks?|been|acting|feels?|getting) (so |really |very |a bit |a little |kind of )?(sad|unhappy"
             r"|depressed|down|mopey|blue|withdrawn)\b", r"\bmoping\b", r"cheer (\w+ ){0,2}up\b"]),
    ("fleas", [r"(keeps?|always|constantly|will not stop|won't stop|cannot stop) (\w+ )?scratch\w*(?! (\w+ )?(the|my|our|at the"
               r"|on the) (\w+ ){0,4}(furniture|couch|sofa|doors?|carpet|rug|chairs?|armchairs?|ottoman|post|walls?|bed"
               r"|mattress|upholstery|recliner|curtains?))", r"fleas?\b", r"\bticks?\b", r"\bmites?\b", r"\blice\b", r"parasites?", r"(has|got|have|had) worms",
               r"de ?worm\w*", r"(tape|round|heart|hook)worms?", r"itch\w*", r"scratch\w* (\w+ ){0,2}(a lot|constantly"
               r"|non ?stop|himself|herself|itself|themselves|at (his|her|its|their)|ears?|skin)",
               r"bald (spots?|patches?)|(losing|lost|losing his|losing her) (fur|hair)|hair loss|fur loss|scabs?\b"]),
    ("illness", [r"signs? (of|that|he is|she is|it is|they are|my) (\w+ ){0,3}(ill|sick|illness|disease|pain|unwell|dying"
                 r"|stress\w*|unhappy|depress\w*)", r"\bsick\b", r"\bill\b", r"illness\w*", r"symptoms?", r"unwell",
                 r"letharg\w*", r"(not|is not|does not|has not been) (acting|looking|feeling|seem\w*) (well|right|herself"
                 r"|himself|itself|normal|like)", r"acting (weird|strange|odd|funny|different\w*|off|sick|unusual\w*)",
                 r"(weird|strange|odd|unusual) (behaviou?r|lately|recently)", r"diarrh\w*", r"sneez\w*", r"cough\w*",
                 r"wheez\w*", r"discharge", r"\blumps?\b", r"\bbumps?\b", r"swollen|swelling", r"\blimp\w*",
                 r"bleed\w*|\bblood", r"(runny|crusty|cloudy|watery|swollen|red) (eyes?|nose)",
                 r"(breath\w* (hard|heavy|fast|weird|funny|loud))|trouble breathing|open mouth breathing|tail bobbing",
                 r"(is|seems|looks|been) (\w+ )?(weak|depressed|wobbly|bloated|puffed up|fluffed up)", r"emergenc\w*",
                 r"(fluff|puff)\w* up", r"(sitting|sits|lying|lies|staying) (on|at) the (bottom|floor)",
                 r"white spots?|fin rot|\bich\b|swim bladder|floating|upside down|gasping|clamped fins",
                 r"is (he|she|it|my \w+) (going to be )?(dying|ok|okay|alright|all right|sick|in pain)( \?|$)",
                 r"something (is )?wrong",
                 r"(how|when) (do|can|will|would) (i|you) (know|tell) (if|when|whether) (\w+ ){0,3}(sick|ill|unwell|in pain|dying)"]),
    ("health", [r"health (problems?|issues?|concerns?|risks?|conditions?)", r"(medical|common) (problems?|issues?|conditions?)",
                r"diseases?", r"prone to", r"(keep|stay) (\w+ ){0,2}healthy", r"\bhealth\b"]),
    ("teeth", [r"\bteeth\b", r"\btooth\b", r"dental", r"(brush\w*|clean\w*) (\w+ ){0,3}teeth", r"bad breath", r"\bgums?\b"]),
    # Before "vet", which also matches these: a row without a spay cell falls back to its vet cell.
    ("spay", [r"spay\w*", r"neuter\w*", r"castrat\w*", r"desex\w*", r"(get|getting|got|have|having) (\w+ ){0,2}fixed\b"]),
    ("vet", [r"how often (\w+ ){0,8}(vets?|veterinar\w*|check ?ups?)\b", r"\bvets?\b", r"veterinar\w*", r"check ?ups?", r"vaccin\w*", r"\bshots?\b", r"\bjabs?\b", r"boosters?",
             r"spay\w*", r"neuter\w*", r"castrat\w*", r"\bfixed\b"]),
    ("weight", [r"over ?weight", r"\bobes\w*", r"\bfat\b", r"chubby", r"(gain\w*|put on|putting on|lose|losing|lost) (\w+ )?weight",
                r"weight (loss|gain|problems?|issues?)", r"too (heavy|thin|skinny)", r"\bskinny\b", r"underweight",
                r"(ideal|healthy|right|normal) weight", r"how much should (he|she|it|my \w+) weigh",
                # "I'm worried about my cat's weight. She's been gaining a lot lately."
                r"(worried|concerned|worry|asking) about (\w+ ){1,2}weight", r"gain\w* (a lot|so much|pounds|a few pounds)(?! of\b)"]),
    ("feeding", [r"how (much|often|many times|frequently|many meals) (\w+ ){0,4}(feed|give|eat|food)",
                 r"how (much|often) (food|should (he|she|it|they) eat)", r"how much (\w+ ){1,8}(a|each|per|every) (day|week|meal)", r"how many (pellets|flakes|crickets|insects|mice|worms)",
                 r"feeding (schedule|routine|times?|guide\w*|amounts?|plan|chart|frequency)", r"portions?\b",
                 r"(times|meals) (a|per|each) (day|week)", r"over ?feed\w*", r"under ?feed\w*", r"(feed|feeding) too much",
                 r"(is|are|seems|always) (\w+ )?hungry", r"(begs?|begging) for food"]),
    ("brand", [r"((dog|cat|kitten|puppy|pet|rabbit|bird|fish) )?((wet|dry) )?(food|feed|kibble) brands?\b", r"\bbrands?\b"]),
    ("milk", [r"\bmilk\b", r"dairy", r"lactose"]),
    ("treats", [r"treats?\b", r"snacks?\b", r"(can|could|should|do|does|may) (i |we |you )?(give|feed|offer) (\w+ ){0,3}"
                + _FILL + _FOODS, r"(can|could|do|does|should|may|will) (\w+ ){1,3}(eat|have|drink) " + _FILL + _FOODS,
                r"(is|are) (\w+ ){0,2}" + _FOODS + r" (\w+ )?(safe|ok|okay|good|bad|fine|healthy|alright) (for|to)",
                r"(is|are) (it|they|this|that) (\w+ )?(safe|ok|okay|good|bad|fine|alright|healthy) (for (\w+ ){1,3})?to"
                r" (eat|have|give|feed|drink)", r"human food", r"people food", r"table scraps", r"fruits?",
                r"vegetables?|veggies"]),
    ("food", [r"\bfeed\w*", r"\bfoods?\b", r"\bdiets?\b", r"what (do|does|can|should|will|would|to) (\w+ ){0,3}eat\b",
              r"\beat\b", r"\beating\b", r"nutrition\w*", r"nutrients?", r"\bhay\b", r"pellets?", r"kibble",
              r"wet or dry|dry or wet|wet food|dry food|canned food", r"crickets|mealworms|superworms|insects|live (food|bugs)",
              r"frozen (mice|food)|thaw\w*", r"supplements?|vitamins?|calcium"]),
    ("nails", [r"\bnails?\b", r"\bclaws?\b", r"declaw\w*", r"nail (trim|clip|cut)\w*", r"(trim|clip|cut)\w* (\w+ ){0,2}(nails|claws)"]),
    ("bathing", [r"\bbath\b", r"\bbaths\b", r"\bbathe\w*", r"\bbathing\b", r"\bwash\w*", r"shampoo\w*", r"\bsoak\w*"]),
    ("grooming", [r"groom\w*", r"brush\w*", r"shed(s|ding)?\b", r"\bmolt\w*|moult\w*", r"\bfur\b", r"\bcoat\b",
                  r"mat(s|ted|ting)\b", r"tangle\w*", r"hooves|hoof|farrier", r"\bbeaks?\b", r"dust bath\w*",
                  r"clean\w* (\w+ ){0,3}(ears?|eyes?|fur|coat|bottom|butt|feet|paws|shell|scales)", r"ears? (clean\w*|wax)",
                  r"stuck shed", r"\btrim\w*", r"\bclip\w*"]),
    ("cleaning", [r"clean\w*", r"water changes?", r"change (\w+ ){0,2}water", r"smell\w*", r"stink\w*", r"odou?r\w*",
                  r"\bpoop\w*|droppings|\bpee\b|urine", r"scoop\w*", r"algae", r"(dirty|cloudy|murky|green|foamy|smelly)"
                  r" (water|tank|cage|hutch|coop)", r"(water|tank) (\w+ ){0,2}(dirty|cloudy|murky|green|foamy|smelly)", r"disinfect\w*", r"messy|\bmess\b"]),
    ("temperature", [r"temperatures?", r"\btemps?\b", r"how (warm|hot|cold)", r"too (cold|hot|warm)",
                     r"\b(cold|hot|warm) (enough|weather|room|house|night|nights|days?)", r"heat (lamp|mat|pad|bulb|light"
                     r"|source|rock|wave)s?", r"heaters?", r"\buvb?\b", r"uv (light|lamp|bulb)s?", r"basking", r"humidity",
                     r"\bwinter\w*", r"\bsummer\b", r"heat ?stroke", r"overheat\w*", r"freez\w*", r"(keep|stay) (\w+ ){0,2}(warm|cool)",
                     r"heatwave"]),
    ("litter", [r"litter\w*"]),
    ("scratching", [r"scratch\w*"]),
    ("sitter", [r"(someone|somebody|a person|a friend|anyone) to (watch|look after|take care of|feed|check on|care for"
                r"|mind|sit|stay with)", r"who (can|could|will|would|should) (watch|look after|take care of|feed|care for"
                r"|mind|sit|check on)", r"pet ?sitt\w*", r"\bsitters?\b", r"kennels?\b", r"\bboarding\b", r"\bboard (him|her|it|them|my|our)\b",
                r"daycare", r"(dog|pet) walkers?"]),
    ("vacation", [r"(planning|plan|planned|taking|take|booked|booking) (a |an |our |my )?(\w+ )?(trip|vacation|holiday"
                  r"|cruise|getaway)\b",
                  r"(go|going|went|be|being|am|are|is) (on (a |an )?(vacation|holiday|trip|business trip|cruise)|away|out of town"
                  r"|abroad)", r"\bvacation\w*", r"\bholidays?\b", r"while (i am|we are|i will be|we will be) (away|gone"
                  r"|traveling|travelling|on vacation|on holiday)", r"(leave|leaving|left) (\w+ ){0,3}for (a|the|\w+) "
                  r"(weekend|week|few days|days|nights|vacation|holiday|trip)", r"(off|heading|headed|flying|traveling"
                  r"|travelling) (to|abroad)\b", r"(for|on) (a |our |my |the )?(trip|honeymoon|cruise|business trip)\b"]),
    ("left_alone", [r"(leave|leaving|left) (\w+ ){0,3}(alone|home alone|on (his|her|its|their) own|by (him|her|it|them)sel\w*)",
                    r"while (i am|we are) (at work|working|gone|out)", r"(work|working) (long hours|full time|all day)",
                    r"how long can (\w+ ){0,3}(be|stay) (alone|by)", r"home alone", r"alone (all day|during the day|while)"]),
    # Who has little time for a pet; mostly a refinement of "which pet?" (see _REFINE).
    ("busy", [r"(does not|do not|will not|won't|doesn't|don't) need (\w+ )?(much|a lot of|lots of|constant|too much) (attention"
              r"|time|care|work)", r"(work|working) (long hours|full time|all day|late|nights|double shifts)", r"long (work |working )?hours",
              r"busy (schedule|life|lifestyle|person|people|professional|family|job|week|days)",
              r"(i am|we are) (very |really |pretty |always |quite )?busy", r"travel (a lot|often|frequently|for work|constantly)",
              r"(away|gone|out) (a lot|all day|most of the day|often|for work)", r"not (home|around) (much|a lot|often)",
              r"(little|not much|no) (free )?time"]),
    ("moving", [r"\bmov(e|ing|ed) (to|into|house|home|homes|apartment|apartments|out|across|states?|countries|cities|"
                r"to a new)", r"new (house|home|apartment|place)", r"relocat\w*"]),
    ("travel", [r"car (ride|rides|trip|trips|travel|journey)s?", r"road trips?", r"\bfly\w* with", r"on (a|the) plane",
                r"airlines?", r"travel\w* with", r"take (\w+ ){0,2}(on (a|the) (trip|plane|road)|with (me|us))",
                r"(bring|take|taking|bringing) (\w+ ){0,3}(with (me|us)|along|on (the|a|our|my) (trip|vacation|holiday|flight"
                r"|plane|cruise|road trip))", r"(can|should|could|may) (i|we) (bring|take) (my|our|the|him|her|them)\b(?!.*\bto the (vet|groomer|doctor)\b)"]),
    ("introduce", [r"introduc\w*", r"(meet|meeting) (\w+ ){0,2}(new|other)"]),
    ("indoor_outdoor", [r"(indoors?|inside) or (outdoors?|outside)", r"(outdoors?|outside) or (indoors?|inside)",
                        r"\bgo outside", r"let (\w+ ){0,2}(go )?out(side|doors)?\b",
                        r"keep (\w+ ){0,3}(outside|outdoors|inside|indoors|in the garden|in the yard)"]),
    ("companionship", [r"\balone\b", r"lonely|loneliness", r"(a|another|second|new) (friend|companion|buddy|one|playmate)\b",
                       r"in pairs?", r"\bpairs?\b", r"together", r"same (cage|tank|hutch|enclosure|pen)", r"tank ?mates?",
                       r"cage ?mates?", r"companions?", r"companionship", r"\bsocial\b", r"get along", r"bonded",
                       r"\bherd\b", r"\bflock\b", r"how many (should|can|do) (i|we) (get|have|keep)",
                       r"(get|getting|adopt|adopting|have|having|keep|keeping) (two|2|a pair|both)(?= ?\?|$| (of them|instead"
                       r"|or (just )?one|together|at once|at the same time|kittens|cats|puppies|rabbits|bunnies|guinea pigs"
                       r"|rats|gerbils|mice|budgies|birds|ferrets)\b)", r"(one|1) or (two|2)\b",
                       r"(by|on) (him|her|it|them)(self|selves)? ?(own)?"]),
    ("sleep", [r"sleep\w*", r"nocturnal", r"(awake|active|up|noisy|loud) (at|all) night", r"at night", r"hibernat\w*",
               r"brumat\w*", r"\bnaps?\b|napping"]),
    ("chewing", [r"\bchew\w*", r"gnaw\w*"]),
    ("noise", [r"\bnois\w*", r"\bloud\w*", r"scream\w*", r"squawk\w*", r"\bsing\w*", r"chirp\w*", r"meow\w*"]),
    ("training", [r"\btrain\w*", r"\btame\w*|\btaming", r"handl\w*(?! (being )?(alone|left alone|home alone|on (his|her|its|their) own))",
                  r"\bhold\w*", r"pick\w* (\w+ ){0,2}up|lift\w* (\w+ ){0,2}up",
                  r"\bbit(e|es|ing|ten)\b", r"\bnip\w*", r"\bbond(ing)? with", r"\bbonding\b",
                  r"\btrusts? (me|us|people|humans|my)\b", r"(gain|earn|build\w*|win) (\w+ ){0,2}trust", r"(?<!the )tricks?\b(?! (to|for|of) )", r"\bteach\w*",
                  r"commands?", r"potty|house ?train\w*|toilet train\w*", r"\btalk\w*|\bspeak\w*|mimic\w*|\bwords\b|whistl\w*",
                  r"friendl\w*|sociali[sz]\w*|cuddl\w*|affection\w*|\bpet (him|her|it|them)\b|\bpetting\b",
                  r"(scared|afraid|frightened|terrified|nervous|skittish|shy) (of|around) (me|us|people|humans|my hand|being held)",
                  r"runs? (away )?from (me|us)|hides from (me|us)", r"aggress\w*|attack\w*|hiss\w*|lunges?|growl\w*|charg(e|es|ing) at",
                  r"respond to (his|her|its|their) name|learn (his|her|its|their) name|come when called"]),
    ("toys", [r"toys?\b", r"enrich\w*", r"\bbored\w*", r"boredom", r"entertain\w*", r"keep (\w+ ){0,3}(busy|occupied"
              r"|stimulated|entertained|amused)", r"(things|ways|stuff) to (do|play) with", r"play with", r"\bplay\b",
              r"games?\b", r"stimulat\w*", r"puzzles?", r"forag\w*", r"(swing|ladder|mirror|bell)s?\b"]),
    ("exercise", [r"exercis\w*", r"\bwalk\w*", r"\bruns?\b|\brunning\b", r"wheels?\b", r"out of (the |its |his |her |their )?"
                  r"(cage|hutch|tank|enclosure|pen)", r"free (roam\w*|range|time)", r"floor time", r"play ?time",
                  r"(enough|much) (activity|exercise|play|time out)", r"\bactive\b", r"energy", r"\bride\b|\briding\b",
                  r"\bswim\w*", r"(time|let (\w+ ){0,2}) (to )?fly|flying time|flight time|out of (the|his|her|its) cage",
                  r"\blazy\b|sedentary"]),
    ("housing", [r"cages?\b", r"hutch\w*", r"\btanks?\b", r"aquarium\w*", r"enclosure\w*", r"terrarium\w*", r"vivarium\w*",
                 r"habitat\w*", r"\bset ?ups?\b", r"setting up", r"bedding", r"substrate", r"\bcoops?\b", r"\bstables?\b",
                 r"\bstalls?\b", r"paddock\w*", r"pasture\w*", r"\bbarn\b", r"\bbowls?\b", r"how (big|large|tall) (of )?(a |an |the |should (the|my|a|an) |does (the|my|a|an) )?(\w+ )?(cage|tank|hutch|enclosure|pen|coop|aquarium|bowl|habitat|terrarium|vivarium)", r"how much (space|room)",
                 r"what size", r"\bspace\b", r"room to", r"where (should|do|can|will|would) (\w+ ){0,3}(live|sleep|keep|stay|put)",
                 r"(lamp|lights?|lighting|filters?|hides?|hideouts?|hiding spots?|perch\w*|nest\w*|ramps?)\b", r"\bpens?\b",
                 r"playpen", r"\bbrooder\w*", r"how many gallons", r"\bgallons?\b", r"(tank|cage|enclosure|hutch) size"]),
    ("supplies", [r"suppl(y|ies)\b", r"what (do|will|would|should) (i|we) (need|buy|get|have)( to| for| before| \?|$)",
                  r"what (to|should i|should we) (buy|get) (for|before)", r"things (i|we|you) (need|should (buy|get|have))",
                  r"essentials", r"shopping list", r"check ?list", r"equipment", r"\bgear\b", r"starter kit"]),
    ("naming", [r"\bnames?\b", r"\bnaming\b", r"what (should|can|do) (i|we) call"]),
    ("eggs", [r"\beggs?\b", r"\blay(s|ing)?\b", r"\blaid\b"]),
    # "What kind of cage/toys/food" names a product, not a breed: the lookahead leaves it to that aspect.
    ("breeds", [r"breeds?\b", r"(types|kinds|species|varieties|sorts) of" + _NOT_BREED,
                r"(which|what) (type|kind|species|breed|variety|sort)" + _NOT_BREED,
                r"(which|what) (fish|birds?|reptiles?|lizards?|snakes?|turtles?|rodents?|small pets?) (are|is|would|make"
                r"|makes|do|should|can)\b"]),
    ("kids", [r"(for|with|around|to) (my |our |a |the |young |small |little |your )?(kids?|children|child|toddlers?|son|daughter"
              r"|grandkids?|grandchildren|grandson|granddaughter|family|families|\d+ year olds?|teenagers?|teens?)\b",
              r"(kids?|children|child|toddlers?|family) (friendly|safe|pets?)\b",
              r"(a|an|my|our) (one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\d+) (year|yr) olds?"
              r"(?= ?\?|$| (son|daughter|kid|child|boy|girl|twins)\b)"]),
    ("seniors", [r"(for|with|to) (a |an |my |our |the )?(senior|seniors|elderly|older|aging|retired|old) (person|people|adults?"
                 r"|owners?|citizens?|folks|mom|mother|dad|father|parents?|relatives?|neighbou?rs?|man|woman|lady|couple)\b",
                 r"(for|with) (the )?(elderly|seniors|retirees)\b", r"\bretire(d|es|ment)\b", r"grandm\w*|grandp\w*",
                 r"nursing home|assisted living"]),
    ("apartment", [r"apartments?\b", r"\bflat\b", r"small (space|home|house|place|room)", r"condo\w*", r"\bstudio\b",
                   r"no (yard|garden)", r"without a (yard|garden)", r"\bdorm\w*", r"live in a (small|tiny)"]),
    ("good_pet", [r"(good|great|ideal|easy|hard|difficult|best|right|bad|nice|starter|beginner) (\w+ ){0,2}pets?\b"
                  r"(?! (groomers?|sitters?|sitting|food|insurance|stores?|shops?|supplies|products?|toys?|beds?|carriers?"
                  r"|friendly|owners?|hair|care|names?|doors?|gates?|cameras?|fountains?|parents?|vets?|trainers?|treats?"
                  r"|adoption|shelters?|rescues?|sitting|stores?))",
                  r"(make|makes) (a )?(good|great|nice|bad|decent) (pets?|companions?)", r"low maintenance|high maintenance",
                  r"(easy|hard|difficult|easier|harder) to (care for|take care of|look after|keep|own|raise|handle)",
                  r"beginners?|first time owners?|novice", r"worth (it|getting|owning)", r"should (i|we) get(?! (my|our|him|her|them|it|his|their)\b)",
                  r"pros and cons|downsides?|drawbacks?|disadvantages?|advantages", r"how much (work|care|time|effort|attention)",
                  r"(a lot of|much) (work|care|attention|time|effort)",
                  # Not "Is it a good idea to get my rabbit neutered?", which is about the pet the user has.
                  r"(good|bad|great|smart|wise) idea(?! to (get|have|take) (my|our|him|her|them|it)\b)",
                  # "Does it make sense to get a cat?", "Is it wise to get a rabbit?", "Would you recommend that I get one?"
                  r"(make|makes) sense to (get|have|own|adopt)(?! (my|our|him|her|them|it)\b)",
                  r"(smart|wise|sensible) to (get|have|own|adopt)(?! (my|our|him|her|them|it)\b)",
                  r"(recommend|suggest) (that )?(i|we) (get|adopt|own)(?! (my|our|him|her|them|it)\b)",
                  r"think (that )?(i|we) should (get|adopt)(?! (my|our|him|her|them|it|his|their)\b)"]),
    # After good_pet, which keeps "good pet for beginners" and refines it to this (see _REFINE).
    ("first_time", [r"first (pet|time (pet )?owners?)", r"(my|our|a) first (\w+ )?(pet|dog|cat|animal)\b",
                    r"(never|not) (had|owned|kept|have had|have owned) (a |any )?(pets?|animals?)", r"beginners?",
                    r"\bnovice", r"new to (owning |having )?pets"]),
    # "What should I consider?": the pet row's checklist; any other aspect in the ask wins (see propose).
    ("consider", [r"(what|which) (things |factors )?(should|do|must|would|could|can) (i|we) (consider|think about|keep in mind"
                  r"|know|be aware of)\b", r"(things|factors|what) to (consider|think about|keep in mind)",
                  r"\bconsiderations?\b", r"before (adopting|getting|buying|bringing home|taking on|(i|we) (adopt|get|buy))\b"]),
]

_FOOD_RX = re.compile(r"\b" + _FOODS + r"(?![a-z])")


_AVOID = re.compile(r"\b(?:never|avoid|skip|don't|do not)\b")
_FILLERS = frozenset("a an some any the little bit of few piece pieces small amount tiny slice slices bite bites eat "
                     "feed give have drink offer".split())


def _says(cell_text, phrase):
    """True when a cell names the food: "grapes" finds "grapes and raisins", "lettuce" finds
    "iceberg lettuce"."""
    if not cell_text:
        return False
    if not isinstance(cell_text, str):
        cell_text = " ".join(cell_text)
    stem = phrase[:-1] if phrase.endswith("s") and not phrase.endswith("ss") else phrase
    return stem in cell_text.lower()


def food_aspect(sid, focus, aspect, yesno=False):
    """Treats or toxic for "Can my rabbit eat iceberg lettuce?": the toxic cell when it names the
    food and the treats cell does not recommend it, else the treats cell. A food aspect becomes
    treats only for a yes/no ask; "How much hay should my rabbit get?" stays a diet ask."""
    m = _FOOD_RX.search(focus)
    if m is None or aspect not in ("treats", "toxic", "food"):
        return aspect
    food = m.group(0)
    before = focus[:m.start()].split()
    if before and before[-1] not in _GENERIC and before[-1] not in _FILLERS:
        food = before[-1] + " " + food
    tox, treat = cell(sid, "toxic")[0], cell(sid, "treats")[0]
    if treat and not isinstance(treat, str):
        treat = " ".join(treat)
    good = _AVOID.split(treat.lower())[0] if treat else ""  # what the treats cell recommends
    if _says(tox, food) and not _says(good, food):
        return "toxic"
    if (aspect == "food" and yesno) or (aspect == "toxic" and _says(good, food) and not _says(tox, food)):
        return "treats"
    return aspect


# An aspect no row in the parent chain has a cell for borrows this one's.
FALLBACK = {"spay": "vet", "sad": "illness", "choosing": "good_pet", "vacation": "left_alone", "sitter": "vacation", "keep_happy": "toys", "brand": "food", "feeding": "food", "treats": "food", "milk": "treats", "toxic": "treats", "not_eating": "illness",
            "vomiting": "illness", "health": "illness", "fleas": "health", "teeth": "health", "weight": "feeding",
            "temperature": "housing", "cleaning": "housing", "supplies": "housing", "nails": "grooming",
            "bathing": "grooming", "chewing": "toys", "toys": "exercise", "exercise": "toys", "litter": "training",
            "kids": "good_pet", "seniors": "good_pet", "apartment": "good_pet", "vet_visit": "vet",
            "indoor_outdoor": "housing", "noise": "training", "scratching": "fleas", "budget": "cost",
            "busy": "left_alone", "first_time": "good_pet", "ready": "good_pet", "consider": "overview"}

# Asks any pet shares: for every species but dogs (whose entries cover them), a row without its
# own cell borrows the generic pet row's. No dog entry covers the ADOPTION asks or choosing a
# groomer (pets.dogs.professional_grooming says how often) or fostering, so dogs borrow those (DOG_BORROWS).
ADOPTION = frozenset(("adopt_fee", "adopt_where", "adopt_questions", "adopt_process"))
DOG_BORROWS = ADOPTION | {"groomer", "foster"}
ANY_PET = frozenset(("vet_choose", "sitter", "microchip", "insurance", "adopt", "foster", "proofing", "groomer",
                     "moving")) | ADOPTION
# Asks that count only in the ask clause: "I'm adopting a kitten next week. Any tips?" wants
# kitten care, not how to adopt.
_ASK_ONLY = frozenset(("adopt", "foster"))

# Adoption as context counts only for process asks: "I want to adopt a pet. Where should I start?"
# (not "I'm thinking about adopting a pet. How do I choose?", which is about which pet).
_PROCESS = re.compile(r"\b(where (do|should|can|would) (i|we) (start|begin|go|look)|how (does|do) (it|this|that|adoption|the"
                      r" process) work|what is the process|what (are|is) the (steps|process)|how do (i|we) (start|begin|go"
                      r" about it)|what (does|would|will) (it|that|this) (involve|entail|take))\b")

# Asks that defer to their context: "My rabbit stopped eating. Should I be worried?", "What should
# I do?". They take the context's aspect even when they name one of their own (a vet visit).
_DEFER = re.compile(r"\b(should (i|we) (be )?(worried|concerned|panic\w*)|is (that|this|it) (normal|ok|okay|bad|serious"
                    r"|a problem|a concern|something to worry about|common|dangerous|an emergency)|what (should|can|do|could)"
                    r" (i|we) do|what do you (think|suggest|recommend)|why (is|does|would|do) (he|she|it|they|this|that)\b"
                    r"|how (can|do|should) (i|we) (help|fix|stop|handle|deal with) (him|her|it|them|this|that)"
                    r"|(should|do|must) (i|we) (need to )?(take|bring|call) (\w+ ){0,2}(to )?(the|a) vet"
                    r"|(does|do) (he|she|it|they) need (a|to see a|the) vet|is there anything (i|we) can do"
                    r"|what does (that|this|it) mean|any idea why|(make|get) (him|her|it|them|this) (to )?stop"
                    r"|(is|would) (it|that|this) (be )?worth (it|the money|the cost)"
                    r"|(stop|prevent) (this|that|it)( \?|$))")

# What a bare ask is made of ("Any tips?", "What should I do?"): it takes its aspect from the
# context. An ask with words of its own ("What should I wear?") does not.
_GENERIC = frozenset("""
    ? a about advice am an and any anything are as at be been being best bring can could do does doing
    for from get getting go going good got had has have he help her him his how i ideas if in info
    information is it its just know let like look looking me mean might more most much my need new
    normal now of okay ok on or our please really recommend recommendations should so some something
    start suggest suggestions take taking tell thanks that the their them there these they things
    think this tips to up us vet was we well were what whats when where which who why will with worried
    concerned wondering worry would you your yet any else first time tip way ways best right
    adjust adjusting settle settling cope coping handle prepare ready comfortable calm safe happy easier
    transition used stop fix deal sure choose choosing pick find finding one ones select search choice
    choices option options idea keep keeping make help involve involves mean entail require expect like ask
    people usually typically normally generally others owners work works happen happens process
    having issue issues problem problems trouble troubles question questions concern concerns little bit
    age time healthy healthier healthiest nutritious ideal important
""".split())

# A care ask with no aspect: "What should I know?", "How do I take care of a rabbit?"
_CARE = re.compile(r"\b(take care of|taking care of|care for|caring for|look after|looking after|care tips|tips on caring"
                   r"|what (should|do) (i|we) (know|consider|expect|keep in mind)|(tips|advice|guide) (for|on|about)"
                   r"|first time (\w+ )?(owner|owners|parent)|new (\w+ )?(owner|owners|parent|parents)|basic care|how to care"
                   r"|need to know|should know|any tips|any advice|where (do|should) (i|we) (start|begin)"
                   r"|what (do|does) (\w+ ){0,3}need)\b")
# Sharing news: "I just got two guinea pigs!" earns a warm opener before the overview.
_NEWS = re.compile(r"\b(just|finally|recently) (got|adopted|bought|brought home|rescued|took in|picked up|welcomed)\b"
                   r"|\b(got|adopted|bought|brought home|rescued) (my |our |a |an |two |some )?(first |new |baby )")
_WARM = ("How exciting! ", "Congratulations on your new pet! ", "What a fun addition! ")
# Grief, a lost or escaped pet: not a care question.
_LOSS = re.compile(r"\b(died|passed away|passed on|death|put down|put to sleep|euthan\w*|rainbow bridge"
                   r"|grieving|grief|mourning|lost my|lost our|ran away|went missing|is missing|escaped"
                   r"|rehom\w*|surrender\w*|(new|good|loving|forever|another) home for|give (him|her|them|it|my \w+) away)\b")
# Asks where another module answers for pets in general (transport_modes' car trip advice is
# written for dogs; the examples food lists don't lead with brands), so a species-specific cell
# needs to outrank it.
_BONUS = {"travel": 0.08, "brand": 0.05}

# Products a brand ask can be about; anything else ("What's a good brand for my cat?") means food.
_PRODUCTS = frozenset(("litter_brand", "litter", "toys", "grooming", "bathing", "housing", "treats", "fleas", "teeth", "supplies",
                       "insurance", "chewing", "nails"))

# Gear a brand ask can be about; with none of these and no product aspect, a brand ask means food.
_GEAR = re.compile(r"\b(crates?|leash\w*|collars?|harness\w*|beds?|carriers?|toys?|shampoo\w*|brush\w*|clippers?|cages?"
                   r"|tanks?|filters?|bowls?|feeders?|fountains?|gps|trackers?|cameras?|insurance|flea|fleas|tick|ticks"
                   r"|wormer|clothes|coats?|jackets?|boots|gates?|doors?|ramps?|strollers?|scratch\w*|trees?|condos?)\b")

# Curiosity facts, not care: "How fast can a horse run?", "How big do rabbits get?"
_FACT = re.compile(r"\bhow (fast|high|far|strong|smart|heavy|tall|big|large|many teeth|many legs) (can|do|does|is|are|will"
                   r"|would|could)\b")
# Wild animals and how animals work: "What do rabbits eat in the wild?", "How do hamsters store
# food in their cheeks?" (not "How do I...").
_NATURE = re.compile(r"\b(in the wild|in nature|wild (animals?|ones|populations?)|natural habitat)\b"
                     r"|^how (do|does|can|did) (?!i |we |you |my |our |your )(\w+ ){1,2}(store|breathe|see|hear|communicate"
                     r"|survive|find|know|change|swim|fly|climb|jump|move|hunt|catch|digest|make|produce|use|carry|build"
                     r"|purr|meow|bark|sense|navigate|mate|reproduce|regrow|grow back|camouflage|smell things)\b")
# Which-pet asks that name who the pet is for: "Are hamsters good pets for kids?", "I work long
# hours. What pet should I get?". A constraint in the ask wins, then one anywhere in the message,
# in this order ("a good first pet for a child" is about the child).
_REFINABLE = frozenset(("good_pet", "choosing", "consider", "ready"))
_REFINE = ("allergies", "kids", "seniors", "apartment", "busy", "budget", "first_time", "companionship")
_REFINE_CONTEXT = _REFINE[:-1]
# "We're getting our daughter a pet. Which animal?": a child anywhere makes a which-pet ask about kids
# (only there: "My daughter's hamster stopped eating" is not a kids ask).
_FAMILY = re.compile(r"\b(my|our) (kids?|children|child|sons?|daughters?|toddlers?|grandkids?|grandchildren|grandsons?"
                     r"|granddaughters?|little ones)\b")
# "What should I consider when choosing a vet?": any other aspect in the ask is its subject.
_BEYOND_CONSIDER = tuple(name for name, _ in ASPECTS if name not in ("consider", "adopt"))
# A shelter question needs an adoption in the message; "What should I ask the breeder?" is not one.
_ADOPTING = re.compile(r"\b(adopt\w*|shelters?|rescues?|rescued|humane society|spca|foster\w*)\b")
_WHERE = re.compile(r"\bwhere (do|should|can|would|could) (i|we) (go|look|find)\b")

# Keeping cues for names that also mean food, a pest, a wild animal or a gadget: one of these in
# the three words before the name ("my fish", "keeping chickens"), or a strong one anywhere.
_KEEP_WORDS = frozenset((
    "pet", "pets", "my", "our", "his", "her", "their", "your", "adopt", "adopted", "adopting", "keep", "keeping",
    "raise", "raising", "own", "owning", "fancy", "backyard", "feed", "feeding", "two", "three", "new", "baby",
    "pair", "get", "getting", "got", "buy", "buying", "bought", "want", "pick"))
_STRONG_KEEP = frozenset((
    "cage", "cages", "tank", "tanks", "aquarium", "aquariums", "hutch", "terrarium", "vivarium", "enclosure",
    "pet", "pets", "vet", "vets", "filter", "gallon", "gallons", "perch", "pellets", "flakes", "fishbowl", "owner",
    "owners", "breeder"))

# "I have a fish and I'm worried about its health": having one is keeping one (the anti words
# still veto "I have a fish recipe").
_OWNS = re.compile(r"(?:^| )(?:i|we) (?:have|own) (?:a |an |two |three |four |some |a few |a couple of )?"
                   r"(?:little |small |new |young |old |pet )?$")

_CACHE = {}
_FIELDS = frozenset(("id", "names", "parent", "cue", "not", "anti", "keep"))


def _load():
    if _CACHE:
        return _CACHE
    by_id, names, maxn = {}, {}, 1
    for mod in TABLES:
        for row in mod.SPECIES:
            row = dict(row)
            row["_not"] = tuple(" %s " % normalize(n) for n in row.get("not", ()))
            row["_anti"] = frozenset(row.get("anti", ()))
            row["_keep"] = frozenset(row.get("keep", ()))
            by_id[row["id"]] = row
            for n in row.get("names", ()):
                key = normalize(n)
                names[key] = row["id"]
                maxn = max(maxn, len(key.split()))
    assert not set(name for name, _ in ASPECTS) & _FIELDS, "an aspect name is also a row field"
    _CACHE.update(by_id=by_id, names=names, maxn=maxn,
                  aspects=[(name, [re.compile(r"\b(?:%s)(?![a-z0-9])" % rx) for rx in rxs]) for name, rxs in ASPECTS])
    return _CACHE


def find_aspect(text, only=None):
    """The aspect whose first match starts earliest in `text` (among `only`, if given), or None."""
    best = None
    for order, (name, rxs) in enumerate(_load()["aspects"]):
        if only is not None and name not in only:
            continue
        for rx in rxs:
            m = rx.search(text)
            if m and (best is None or (m.start(), -(m.end() - m.start()), order) < best[0]):
                best = ((m.start(), -(m.end() - m.start()), order), name)
    return best[1] if best else None


_CLAUSE = re.compile(r"\b(?:and|but|so|because|although|though)\b")


def context_aspect(turn, focus):
    """The aspect of the context the ask defers to: the last clause that names one, read
    earliest-first, since the background comes first and the problem last ("We just moved and
    need to find a good vet"), while within a clause the verb leads ("how often to clean his cage")."""
    masked = " ".join(_strip(w) for w in senses.mask(turn.focus or "", "pets.species").split())
    clauses = []
    for sent in turn.sentences or (turn.text,):
        sent = " ".join(_strip(w) for w in senses.mask(sent, "pets.species").split())
        for ask in (focus, masked):
            if ask and ask in sent:
                sent = sent.replace(ask, " ")
        clauses.extend(_CLAUSE.split(sent))
    for clause in reversed(clauses):
        found = find_aspect(clause)
        if found is not None:
            return found
    return None


def _strip(word):
    if word.endswith("'s"):
        return word[:-2]
    return word.rstrip("'")


def find_species(text):
    """[(word index, species id, name)] for every species named in `text`, longest names first."""
    c = _load()
    words = [_strip(w) for w in text.split()]
    found, i = [], 0
    while i < len(words):
        for n in range(min(c["maxn"], len(words) - i), 0, -1):
            key = " ".join(words[i:i + n])
            if key in c["names"]:
                found.append((i, c["names"][key], key))
                i += n
                break
        else:
            i += 1
    return found


def _chain(sid):
    """The row and its ancestors, nearest first: kitten -> [kitten, cat]."""
    by_id = _load()["by_id"]
    out = []
    while sid in by_id and sid not in out:
        out.append(sid)
        sid = by_id[sid].get("parent")
    return out


def root(sid):
    """The top ancestor of a row: kitten -> cat, budgie -> bird."""
    return _chain(sid)[-1] if sid in _load()["by_id"] else sid


def cell(sid, aspect):
    """(text, depth, direct) for the aspect on this row or its ancestors (depth = how many parents
    up), then for its FALLBACK aspects the same way, so a kitten's toxic ask gets the cat's toxic
    cell before the kitten's food cell; direct is False when a FALLBACK aspect answered. A ""
    cell stops the search."""
    by_id = _load()["by_id"]
    chain = _chain(sid)
    a, tried = aspect, set()
    while a and a not in tried:
        tried.add(a)
        borrow = chain and chain[-1] != "pet" and (chain[-1] != "dog" or a in DOG_BORROWS)
        rows = chain + ["pet"] if a in ANY_PET and borrow else chain
        for depth, rid in enumerate(rows):
            row = by_id[rid]
            if a in row:
                if not row[a]:
                    return None, 0, False
                return row[a], depth, a == aspect
        a = FALLBACK.get(a)
    return None, 0, False


def _ok(row, padded, idx, words):
    if any(n in padded for n in row["_not"]):
        return False
    cue = row.get("cue")
    if not cue:
        return True
    strong = set(words) & (_STRONG_KEEP | row["_keep"])
    if not strong and set(words) & row["_anti"]:
        return False
    before = set(words[max(0, idx - 3):idx])
    if cue == "strong":
        return bool(before & {"pet", "pets", "fancy"}) or bool(strong - {"owner", "owners"})
    return bool(before & _KEEP_WORDS) or bool(strong) or bool(_OWNS.search(" ".join(words[max(0, idx - 6):idx]) + " "))


def _refine(sid, focus, flat):
    """The first _REFINE constraint the ask names, else the first the message names, else kids when
    the message mentions the user's children, that this row (or its parents and fallbacks) has a cell for."""
    for text, names in ((focus, _REFINE), (flat, _REFINE_CONTEXT)):
        for name in names:
            if find_aspect(text, (name,)) and cell(sid, name)[0]:
                return name
    if _FAMILY.search(flat) and cell(sid, "kids")[0]:
        return "kids"
    return None


def _bare(focus, species_words):
    return all(w in _GENERIC or w in species_words for w in focus.split())


class PetSpecies(object):
    name = "pet_species"
    priority = 3

    def __init__(self):
        c = _load()
        kw = set()
        for name in c["names"]:
            w = max(name.split(), key=len)
            kw.update((w, w + "'s"))
        self.keywords = frozenset(kw)

    def warm(self):
        _load()

    def propose(self, turn, ctx):
        text = senses.mask(turn.text, "pets.species")
        padded = " " + text + " "
        words = [_strip(w) for w in text.split()]
        by_id = _load()["by_id"]
        hits = [(i, sid, name) for i, sid, name in find_species(text) if _ok(by_id[sid], padded, i, words)]
        if any(sid != "pet" for _, sid, _ in hits):
            hits = [h for h in hits if h[1] != "pet"]
        if not hits or turn.qtype == "definition" or _LOSS.search(text):
            return []
        focus = turn.focus or turn.text
        if len(set(root(sid) for _, sid, _ in hits)) > 1:
            # Two kinds of pet: answer only when the ask names one of them and the rest is context.
            in_focus = set(root(sid) for _, sid, name in hits if (" " + name + " ") in (" " + focus + " "))
            if turn.qtype == "comparison" or len(in_focus) != 1:
                return []
            hits = [h for h in hits if root(h[1]) in in_focus]
        # The most specific row named: "my senior cat" -> senior_cat over cat.
        sid = max(hits, key=lambda h: (len(_chain(h[1])), -h[0]))[1]
        species_words = set(w for _, _, name in hits for w in name.split())
        # Aspects match with possessives dropped, so "trim my cat's nails" reads "trim my cat nails".
        focus = " ".join(_strip(w) for w in focus.split())
        flat = " ".join(words)
        aspect, from_context = find_aspect(focus), False
        defer = bool(_DEFER.search(focus))
        if (aspect is None and _bare(focus, species_words)) or defer:
            found = context_aspect(turn, focus)
            # Fostering as context answers a process ask for any species ("I'm thinking about fostering
            # a dog. What does it involve?"); adopting only for the generic pet row: letting "I want to
            # adopt a cat. Where should I start?" take the adoption process lost on val (3 worse, 1 better).
            if found in _ASK_ONLY and not ((sid == "pet" or found == "foster") and _PROCESS.search(focus)):
                found = None
            # "I want to adopt a pet. Where should I start?": adopting is the plan, the ask is how.
            if found is None and sid == "pet" and _PROCESS.search(focus) and re.search(r"\badopt\w*", text):
                found = "adopt"
            if found is not None:
                aspect, from_context = found, True
        # "What's a good brand?" names no product: the product is the context's ("cat litter" -> litter).
        if aspect == "litter" and {"brand", "brands"} & set(focus.split()):
            aspect = "litter_brand"
        if aspect == "brand":
            product = find_aspect(focus.replace("brand", " "), _PRODUCTS) or context_aspect(turn, focus)
            if product in _PRODUCTS:
                # A litter brand is a product ask, not litter training: no row answers it.
                aspect = "litter_brand" if product == "litter" else product
            elif _GEAR.search(flat):
                aspect = "gear_brand"  # "What brand of crate?": no row answers it
        if (_FACT.search(focus) and aspect != "lifespan") or _NATURE.search(focus):
            return []
        if aspect == "adopt" and _PROCESS.search(focus):
            aspect = "adopt_where" if _WHERE.search(focus) else "adopt_process"
        if aspect == "cost" and re.search(r"\badopt\w*", focus):
            aspect = "adopt_fee"  # "How much does adoption cost?" is the fee, not a year of care
        if aspect == "adopt_questions" and not _ADOPTING.search(flat):
            return []
        if aspect == "consider":
            aspect = find_aspect(focus, _BEYOND_CONSIDER) or aspect
        if aspect in _REFINABLE:
            aspect = _refine(sid, focus, flat) or aspect
        aspect = food_aspect(sid, focus, aspect, turn.qtype == "yesno")
        if aspect is None:
            if not (_NEWS.search(text) or (_CARE.search(text) and _bare(focus, species_words | {"care", "know"}))):
                return []
            aspect = "overview"
        body, depth, direct = cell(sid, aspect)
        if not body:
            return []
        body = pick(ctx.rng, body)
        if aspect == "overview":
            score = 0.5 if turn.qtype == "statement" else 0.58
        else:
            score = 0.65 - (0.03 if from_context else 0.0) - (0.0 if direct else 0.03) + _BONUS.get(aspect, 0.0)
            # The ask itself names the pet ("How often should my chinchilla have a dust bath?"): a
            # human or household entry that matched "how often" and "dust" is the wrong topic.
            if any((" " + name + " ") in (" " + focus + " ") for _, _, name in hits):
                score += 0.05
        score -= 0.02 * depth
        if _NEWS.search(text) and aspect in ("overview", "supplies", "housing", "food", "companionship"):
            body = pick(ctx.rng, _WARM) + body
        return [Candidate(body, score, self.name, "%s.%s" % (sid, aspect))]


MODULE = PetSpecies()
