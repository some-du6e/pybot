"""Hats and bags (hats_bags.py), clothing and shoe fixes (fixes.py), pairings (pairings.py) and other
angles (angles.py) in pybot/knowledge/fashion/. Every message here is invented for the test.

The test indexes only these four files and the fashion files whose entries compete with them (care,
styling, outfits, fit, vintage), so it loads in a fraction of a second instead of walking every knowledge
file, and stays under the gate's test time limit on a loaded machine. The entries that must outrank other
modules (sports takes "joggers" and running-shoe asks at 0.8) carry the weight noted in angles.py, and
test_outranks_other_areas checks those scores."""

import unittest

from pybot.core import registry
from pybot.core.types import Context
from pybot.knowledge.fashion import angles, care, fit, fixes, hats_bags, outfits, pairings, styling, vintage
from pybot.modules.knowledge import Knowledge
from pybot.understanding.normalize import make_turn

_FILES = (hats_bags, fixes, pairings, angles, care, styling, outfits, fit, vintage)


def _index():
    """A knowledge module over _FILES only."""
    entries = [dict(e, source=m.__name__) for m in _FILES for e in m.ENTRIES]
    k = Knowledge()
    saved = registry.knowledge_entries
    registry.knowledge_entries = lambda: entries
    try:
        k.warm()
    finally:
        registry.knowledge_entries = saved
    return k


_K = _index()


def pick(msg):
    found = _K.propose(make_turn(msg), Context(1, {}, []))
    return found[0] if found else None


# (message, entry id, a word the answer must contain so the right variant was picked)
ROUTES = [
    ("My new baseball cap is way too tight. What size should I be getting?", "fashion.hat.size_tight", "tape"),
    ("Every hat I own pinches and gives me a headache. How do I find my size?", "fashion.hat.size_tight", "cm"),
    ("How do I pack a straw sun hat in my suitcase without crushing it?", "fashion.hat.store", "suitcase"),
    ("Where should I keep my wool fedora so it doesn't lose its shape? How should I store it?",
     "fashion.hat.store", "crown"),
    ("My felt hat got bent out of shape in the rain. How do I fix the brim?", "fashion.hat.reshape", "steam"),
    ("My leather tote bag is starting to sag. How should I store it?", "fashion.bag.store", "tissue"),
    ("My sneakers squeak every time I walk on tile. How do I fix it?", "fashion.shoes.squeak", "powder"),
    ("How do I stop my Jordans from creasing?", "fashion.shoes.creases", "shoe trees"),
    ("My heels keep slipping out of my pumps when I walk. Any fix?", "fashion.shoes.heel_slip", "heel grips"),
    ("My loafers keep sliding off at the back. How do I make them fit better?", "fashion.shoes.heel_slip",
     "insole"),
    ("I bought a t-shirt that's too big. How can I shrink it in the dryer?", "fashion.care.shrink_on_purpose",
     "hottest"),
    ("My running leggings stink even straight out of the wash. What am I doing wrong?",
     "fashion.care.gym_clothes_smell", "vinegar"),
    ("There's a shiny mark on my wool trousers from the iron. Can I get rid of the shine?",
     "fashion.care.iron_shine", "press cloth"),
    ("How do I keep my white shirts from getting yellow armpit stains?", "fashion.care.prevent_sweat_stains",
     "aluminum"),
    ("Do stretchy jeans loosen up over time? Should I size down?", "fashion.fit.jeans_stretch", "snug"),
    ("My grandma's 1960s coat is labeled size 14 but it's tiny. Why are vintage sizes so small?",
     "fashion.vintage.sizing", "measurements"),
    ("What shoes go with an emerald green bridesmaid dress?", "fashion.pair.shoes_dress_color", "gold"),
    ("I'm wearing a red dress to a gala. Should my heels be black or nude?", "fashion.pair.shoes_dress_color",
     "nude"),
    ("Can I wear combat boots with a floral dress?", "fashion.pair.boots_with_dress", "yes"),
    ("What boots look best with a knit midi dress?", "fashion.pair.boots_with_dress", "ankle"),
    ("Do Chelsea boots go with straight leg jeans?", "fashion.pair.boots_with_jeans", "straight"),
    ("Which boots should I wear with flared jeans?", "fashion.pair.boots_with_jeans", "over the boot"),
    ("Should my pocket square be the same color as my tie?", "fashion.style.pocket_square_tie", "secondary"),
    ("How do I wear a tie clip correctly?", "fashion.style.tie_bar", "buttons"),
    ("What's the best way to wear a button-down under a crewneck sweater?",
     "fashion.style.collar_under_sweater", "collar"),
    ("How can I make my sleeveless dresses work for autumn?", "fashion.style.summer_into_fall", "tights"),
    ("How do I know if the cargo pants trend will work for me?", "fashion.style.trend_suits_me", "costume"),
    ("Which fabrics are kindest to the environment? What's the most sustainable fabric?",
     "fashion.material.sustainable", "linen"),
    ("Is bamboo fabric actually eco-friendly?", "fashion.material.sustainable", "viscose"),
    ("My mechanical watch loses time if I don't wear it for a day. Is that normal?",
     "fashion.watch.automatic_stops", "winder"),
    ("We're staying at an all-inclusive resort. Is there a dress code at dinner?",
     "fashion.occasion.resort_dinner", "trousers"),
    ("What are some budget clothing brands that look high end?", "fashion.shop.look_expensive", "uniqlo"),
    ("Is a celebrity clothing line ever worth the money?", "fashion.shop.celebrity_brand_worth", "factories"),
    ("I'm apple-shaped. What kind of dresses work best for me?", "fashion.fit.body_shape", "waist"),
    # angles.py
    ("Can I swim laps with a watch that's water resistant to 100 meters?", "fashion.watch.water_resistance",
     "snorkel"),
    ("The metal band on my new watch slides around. How do I get it resized?", "fashion.watch.band_fit",
     "links"),
    ("How do I wear a beanie without getting hat hair?", "fashion.hat.beanie_hair", "satin"),
    ("How wide should my tie be for a slim-fit suit?", "fashion.style.tie_width", "lapels"),
    ("Should I wear a bow tie or a regular tie to an evening wedding?", "fashion.style.bow_tie_or_tie",
     "tuxedo"),
    ("Should I button my suit jacket when I sit down?", "fashion.suit.buttons", "bottom"),
    ("How do I get lint and pet hair off my suit before a wedding?", "fashion.suit.lint_hair", "roller"),
    ("How should I store my suit between wears so it stays sharp?", "fashion.suit.store", "hanger"),
    ("My dress shoes are too tight across the toes. Can I stretch them?", "fashion.shoes.stretch_tight",
     "stretcher"),
    ("How long should a good pair of leather dress shoes last? Can they be resoled?", "fashion.shoes.lifespan",
     "resoled"),
    ("How do I stop my scarf from slipping off my shoulders?", "fashion.scarf.wear_secure", "brooch"),
    ("Can I wear leggings to the office if I wear a long top?", "fashion.leggings.office", "opaque"),
    ("How do I stop my leggings from rolling down at the waist when I work out?", "fashion.leggings.roll_down",
     "waistband"),
    ("What shoes go with joggers for a casual look?", "fashion.shoes.with_joggers", "sneakers"),
    ("How do I keep my white clothes from turning gray?", "fashion.care.whites_gray", "oxygen bleach"),
    ("What kind of bra works under a strapless sundress?", "fashion.bra.strapless_dress", "silicone"),
    ("How do I clean my running shoes without ruining them?", "fashion.care.running_shoes", "insoles"),
    ("What's the difference between running shoes and walking shoes?", "fashion.shoes.running_vs_walking",
     "cushioning"),
    ("How should loafers fit when you try them on?", "fashion.shoes.loafer_fit", "snug"),
    ("What's the difference between penny loafers and horsebit loafers?", "fashion.shoes.penny_horsebit",
     "gucci"),
    ("How can I soften a pair of stiff new jeans?", "fashion.jeans.soften", "vinegar"),
    ("The zipper on my jeans keeps sliding down. How do I fix it?", "fashion.care.zipper_slides", "pliers"),
    ("Can I wear black to a cocktail party?", "fashion.occasion.cocktail_black", "yes"),
    ("What should I wear over a cocktail dress when it's cold?", "fashion.occasion.cover_up_cold", "coat"),
    ("How do I break in a new leather jacket?", "fashion.care.leather_jacket", "conditioner"),
    ("My leather jacket smells strongly of chemicals. How do I get the smell out?", "fashion.care.leather_jacket",
     "baking soda"),
    ("What socks should I wear with boots?", "fashion.socks.with_boots", "merino"),
    ("How do I keep my clothes from smelling musty in the closet?", "fashion.care.musty_closet", "dry"),
    ("My sweater has stretched out at the cuffs. Can I fix it?", "fashion.care.stretched_cuffs", "hot water"),
    ("How has K-pop influenced fashion around the world?", "fashion.culture.kpop_influence", "ambassadors"),
    ("What's the eco-friendly way to get rid of old clothes I don't wear?", "fashion.wardrobe.get_rid_eco",
     "take-back"),
    ("How long do running shoes last before you need new ones?", "fashion.shoes.replace_running", "miles"),
]

NEW = ("fashion.hat.", "fashion.bag.", "fashion.shoes.", "fashion.care.shrink_on_purpose",
       "fashion.care.gym_clothes_smell", "fashion.care.iron_shine", "fashion.care.prevent_sweat_stains",
       "fashion.fit.jeans_stretch", "fashion.vintage.sizing", "fashion.pair.", "fashion.style.pocket_square_tie",
       "fashion.style.tie_bar", "fashion.style.collar_under_sweater", "fashion.style.summer_into_fall",
       "fashion.style.trend_suits_me", "fashion.material.sustainable", "fashion.watch.automatic_stops",
       "fashion.occasion.resort_dinner", "fashion.shop.look_expensive", "fashion.shop.celebrity_brand_worth",
       # angles.py
       "fashion.watch.water_resistance", "fashion.watch.band_fit", "fashion.style.tie_width",
       "fashion.style.bow_tie_or_tie", "fashion.suit.", "fashion.scarf.", "fashion.leggings.",
       "fashion.care.whites_gray", "fashion.bra.", "fashion.care.running_shoes", "fashion.jeans.soften",
       "fashion.care.zipper_slides", "fashion.occasion.cocktail_black", "fashion.occasion.cover_up_cold",
       "fashion.care.leather_jacket", "fashion.socks.", "fashion.care.musty_closet", "fashion.care.stretched_cuffs",
       "fashion.culture.kpop_influence", "fashion.wardrobe.get_rid_eco")

NEAR_MISSES = [
    "What hat should I pack for a beach trip to Mexico?",
    "How do I stop my bike brakes from squeaking?",
    "My wooden floor creaks when I walk. How do I fix it?",
    "How do I get creases out of my suit while traveling?",
    "My toddler's shoes keep slipping off. What should I do?",
    "How do I keep my jeans from shrinking in the wash?",
    "My dog smells even after a bath. What can I do?",
    "How do I make my leather shoes shine?",
    "How do I get yellow sweat stains out of a white shirt?",
    "How do I stretch out jeans that are too tight?",
    "What's the most popular type of vintage clothing?",
    "What color dress goes with black heels?",
    "What dress boots are good for men?",
    "How do I fold a pocket square?",
    "How do I install Fedora Linux on my laptop?",
    "My cat's collar keeps slipping off. What should I do?",
    "What are some eco-friendly materials for a kitchen remodel?",
    "My quartz watch stopped. Do I need a new battery?",
    "What should I pack for an all-inclusive resort in Cancun?",
    "Is it worth buying cheap clothes from fast fashion stores?",
    "What tea bags are best for iced tea?",
    "What can I watch at the beach this weekend?",
    "How wide should my suit trousers be at the hem?",
    "Do gray socks go with white shirts?",
    "How do I clean my white sneakers?",
    "Is it hard to hem jeans at home?",
    "Are baggy sleeves on sweaters in style right now?",
    "What's the best way to get rid of wrinkles in my clothes?",
    "How do I tie a bow tie?",
    "What color scarf goes with my camel coat?",
    "I need new running shoes. Which brands do you recommend?",
    "My dryer lint trap is full. How often should I clean it?",
    "How do I stretch my hamstrings after running?",
    "What should I wear to a cocktail party?",
]


class FashionFixesPairingsTest(unittest.TestCase):

    def test_routes(self):
        for msg, entry, word in ROUTES:
            with self.subTest(msg=msg):
                c = pick(msg)
                self.assertEqual(c.note if c else "", entry)
                self.assertIn(word, c.text.lower())

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                c = pick(msg)
                note = (c.note or "") if c else ""
                self.assertFalse(note.startswith(NEW), note)

    def test_outranks_other_areas(self):
        # sports.running.skill (joggers) and compare (running vs walking) answer at 0.82
        for msg in ["What shoes go with joggers for a casual look?",
                    "What's the difference between running shoes and walking shoes?",
                    "How do I clean my running shoes without ruining them?"]:
            with self.subTest(msg=msg):
                self.assertGreater(pick(msg).score, 0.82)

    def test_work_dresses_keep_office_asks(self):
        self.assertEqual(pick("What dresses are good for the office?").note, "fashion.style.work_dresses")


if __name__ == "__main__":
    unittest.main()
