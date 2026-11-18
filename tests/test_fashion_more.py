import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry or row each should reach.
ROUTES = [
    # accessories.py
    ("I've never really worn jewelry. What basic pieces should a beginner start with?",
     "fashion.accessory.jewelry_start"),
    ("Any tricks for stacking rings without it looking messy?", "fashion.accessory.layering_jewelry"),
    ("How do you layer gold necklaces of different lengths?", "fashion.accessory.layering_jewelry"),
    ("I bought a chunky statement necklace. What tops should I wear it with?", "fashion.accessory.statement_piece"),
    ("What accessories should every guy own?", "fashion.accessory.mens"),
    ("How should I accessorize a little black dress for a party?", "fashion.accessory.accessorize"),
    ("Which watch looks best with a navy suit at a wedding?", "fashion.accessory.watch"),
    ("What's the easiest way to fold a pocket square for a wedding?", "fashion.accessory.pocket_square"),
    ("Where should my tie end, at the belt or higher?", "fashion.accessory.tie_length"),
    ("I have a square face. Which hats suit me?", "fashion.accessory.hat_face_shape"),
    # wardrobe.py
    ("How many items do you need in a capsule wardrobe?", "fashion.wardrobe.capsule_size"),
    ("I keep impulse buying clothes online. How do I stop?", "fashion.wardrobe.buy_less"),
    ("Is renting a designer dress for a gala a good idea? How does it work?", "fashion.wardrobe.rental"),
    ("What can I do so my clothes don't wear out so fast?", "fashion.wardrobe.last_longer"),
    ("I only wear black. How can I start wearing more color?", "fashion.wardrobe.more_color"),
    ("Do you have any style tips for women in their twenties?", "fashion.wardrobe.style_tips"),
    ("How can I look more professional at the office?", "fashion.wardrobe.professional"),
    ("What do you wear when you work from home all week?", "fashion.wardrobe.work_from_home"),
    ("What colors look good on a Zoom call?", "fashion.wardrobe.video_call"),
    ("Is the rule about wearing white after Labor Day still a thing?", "fashion.wardrobe.white_after_labor_day"),
    ("Can I pull off a denim jacket and jeans together?", "fashion.wardrobe.denim_on_denim"),
    ("How can I upcycle a pile of old t-shirts?", "hobbies.upcycling.clothes"),  # the T-shirt craft list
    ("Is there a way to shorten my jeans without sewing them?", "fashion.wardrobe.hem_no_sew"),
    ("How do I fold t-shirts so my drawers fit more?", "fashion.wardrobe.fold"),
    ("Moths ate a hole in my wool cardigan. Can it be fixed?", "fashion.wardrobe.moth_holes"),
    ("Which pieces never go out of style?", "fashion.wardrobe.timeless"),
    # events.py
    ("What do people wear to an art gallery opening night?", "fashion.occasion.gallery"),
    ("What should I wear to a career fair next week?", "fashion.occasion.networking"),
    ("I'm giving a talk at a tech conference. What should I wear on stage?", "fashion.occasion.conference"),
    ("What's comfortable to wear on a twelve hour flight?", "fashion.occasion.flight"),
    ("What do people wear to a rodeo?", "fashion.occasion.western"),
    ("My cousin's quince is next month. What do guests wear?", "fashion.occasion.quinceanera"),
    ("What should a man wear to a Hindu wedding ceremony?", "fashion.occasion.south_asian_wedding"),
    ("We're going to a winery in Napa. What should I wear?", "fashion.occasion.wine_tasting"),
    ("What should I wear to a casino in Las Vegas?", "fashion.occasion.casino"),
    ("What do I wear to a Fourth of July cookout?", "fashion.occasion.outdoor_party"),
    ("What should I wear to my brother's rehearsal dinner?", "fashion.occasion.pre_wedding"),
    ("What should I wear on my first day of college?", "fashion.occasion.school"),
    ("The invitation says black tie optional. What should I wear?", "fashion.occasion.black_tie_optional"),
    ("I've never been to a gala before. Any tips?", "fashion.occasion.first_formal"),
    # interview.py
    ("Are loafers okay for a job interview?", "fashion.interview.shoes"),
    ("Can I wear sneakers to an interview at a startup?", "fashion.interview.casual_piece"),
    ("What clothes should I avoid wearing to a job interview?", "fashion.interview.avoid"),
    ("What's the best color shirt for an interview?", "fashion.interview.color"),
    ("Do I need a tie for a job interview at a bank?", "fashion.interview.tie"),
    # fabrics.py
    ("Which fabrics keep you coolest in humid weather?", "fashion.fabric.hot_weather"),
    ("What's the warmest fabric for a winter sweater?", "fashion.fabric.cold_weather"),
    ("I sweat a lot. What kind of shirts should I wear?", "fashion.fabric.sweat"),
    ("What material should a suit for a beach wedding in July be?", "fashion.fabric.summer_suit"),
    # stains.py
    ("I dripped olive oil on my favorite shirt. How do I get it out?", "fashion.stain.grease"),
    ("How do I get coffee out of a white blouse?", "fashion.stain.coffee"),
    ("My son got grass stains on his jeans. What removes them?", "fashion.stain.grass"),
    ("How do I remove lipstick from a shirt collar?", "fashion.stain.makeup"),
    ("There's gum stuck to my pants. How do I get it off?", "fashion.stain.gum"),
    ("How do I get a stain out of a silk dress?", "fashion.aspect.silk_stain"),  # silk: no warm wash
    # culture.py
    ("Who were the most famous fashion designers of the 20th century?", "fashion.culture.designers"),
    ("Who are the best dressed celebrities?", "fashion.culture.icons"),
    ("Which designer brand is the most expensive?", "fashion.culture.most_expensive"),
    # outfits.py and later additions
    ("Which shirt colors work with a charcoal suit?", "fashion.style.shirt_for_suit"),
    ("My cousin's wedding is next month. Do I need to wear a tie?", "fashion.occasion.wedding_tie"),
    ("What kind of shoes should a guest wear to an outdoor wedding?", "fashion.occasion.wedding_shoes"),
    ("How can I make more outfits out of the clothes I already own?", "fashion.style.mix_and_match"),
    ("Can you give me some easy outfit ideas for running errands?", "fashion.style.casual_outfits"),
    ("How should a woman over 60 dress to look modern?", "fashion.wardrobe.style_by_age"),
    ("How can I figure out which styles look good on me?", "fashion.style.what_suits_me"),
    ("I want to refresh my wardrobe for fall. What should I buy first?", "fashion.style.update_wardrobe"),
    ("What are some comfortable but professional pieces for the office?", "fashion.style.comfortable_work"),
    ("Which jeans flatter an hourglass figure?", "fashion.fit.jeans_body"),
    ("What's the best fabric for pajamas if I get hot at night?", "fashion.fabric.sleepwear"),
    ("Where's a good place to buy vintage clothes online?", "fashion.wardrobe.vintage_where"),
    ("What does dress down Friday usually mean at an office?", "fashion.wardrobe.casual_friday"),
    ("Any outfit ideas for an anniversary dinner date?", "fashion.occasion.date"),
    ("We're spending a week at a beach resort. What should I wear?", "fashion.occasion.outdoor_party"),
    ("What are comfy clothes to work out in at the gym?", "fashion.style.exercise_clothes"),
    ("What should I wear for running in the morning? I want comfortable clothes.", "fashion.style.exercise_clothes"),
    ("What are comfortable clothes for a week of sightseeing on a trip?", "fashion.style.travel_clothes"),
    ("Which dresses are appropriate for the office?", "fashion.style.work_dresses"),
    ("How do I keep my dress looking nice at a long outdoor party?", "fashion.wardrobe.event_dress"),
    ("How do I mix trendy pieces into a classic wardrobe?", "fashion.style.trends_into_style"),
    ("What are some popular brands of hiking boots?", "fashion.item_brands"),
    ("Which streetwear brands are worth knowing about?", "fashion.streetwear_brands"),
    # etiquette.py and why/how-many asks
    ("Do white sneakers go with a linen suit?", "fashion.etiquette.sneakers_with_suit"),
    ("Should guys take off their caps indoors?", "fashion.etiquette.hat_indoors"),
    ("Is it bad manners to keep sunglasses on indoors?", "fashion.etiquette.sunglasses_indoors"),
    ("Does my handbag have to match my shoes?", "fashion.etiquette.shoes_match_bag"),
    ("Is it okay for a guy to wear a lavender shirt?", "fashion.etiquette.men_pink"),
    ("Should a polo shirt be tucked in or untucked?", "fashion.etiquette.tuck"),
    ("What's the right way to roll up shirt sleeves?", "fashion.etiquette.roll_sleeves"),
    ("Why do brides traditionally wear a white dress?", "fashion.culture.brides_white"),
    ("Why do we wear black clothes when mourning?", "fashion.culture.black_funerals"),
    ("When were women first allowed to wear pants?", "fashion.culture.women_trousers"),
    ("Why do designer bags cost so much?", "fashion.culture.designer_prices"),
    ("How often should you replace your bras and underwear?", "fashion.wardrobe.how_often_buy"),
    ("How many shoes does a woman really need?", "fashion.wardrobe.shoe_count"),
    ("How do I know if a parka fits me right?", "fashion.fit.coat"),
    ("Is a skirt okay for a job interview?", "fashion.interview.dress"),
    ("How do I keep linen pants from creasing so much?", "fashion.care.linen"),
    ("My gym clothes still stink after washing. What helps?", "fashion.care.smell_fresh"),
    # buying.py
    ("Thinking about buying a leather tote. Which color is the most versatile?", "fashion.buy.color"),
    ("I want a winter parka that's really warm. What material should I look at?", "fashion.buy.material"),
    ("How much should I budget for a decent first watch?", "fashion.buy.budget"),
    ("I need new sneakers for everyday wear. What should I consider before buying?", "fashion.buy.guide_sneakers"),
    ("Shopping for a cardigan this weekend. Any advice?", "fashion.buy.guide_sweater"),
    ("Buying my first pair of oxfords. What should I know?", "fashion.buy.guide_dress_shoes"),
    ("I'm getting a new suit for my promotion. Any tips?", "fashion.shop.suit"),
    # news.py: statements only
    ("Finally bought myself a tailored navy suit!", "fashion.news.suit"),
    ("My mom gave me a beautiful vintage watch for my birthday.", "fashion.news.watch"),
    ("Just picked up the cutest pair of ankle boots on sale!", "fashion.news.boots"),
    ("I splurged on a cashmere coat this weekend.", "fashion.news.coat"),
    ("I'm learning how to sew and made my first skirt!", "fashion.news.sewing"),
    # lists/fashion.py rows
    ("I'm shopping for a new belt. Any suggestions?", "fashion.belts"),
    ("What are some popular kinds of neckties?", "fashion.ties"),
    ("I need some shorts for summer. What are some good options?", "fashion.shorts"),
    ("What are some popular gloves for cold weather?", "fashion.gloves"),
    ("I'm looking for some comfy slippers. What are some popular ones?", "fashion.slippers"),
    ("I want a new pair of heels for work. Any suggestions?", "fashion.heels"),
    ("I'm shopping for a cardigan. Any suggestions?", "fashion.knitwear"),
    ("I'm looking for a new jean jacket. What are some good options?", "fashion.denim_jackets"),
    ("What are some popular styles of eyeglasses?", "fashion.eyeglasses"),
    ("What are the main types of necklines on dresses?", "fashion.necklines"),
    ("What are some good fashion schools in Europe?", "fashion.schools"),
]

COMPARE = [
    ("Is a cardigan the same thing as a sweater?", "clothes.cardigan_sweater"),
    ("Parka vs puffer: which is warmer?", "clothes.parka_puffer"),
    ("What's the difference between Chelsea boots and desert boots?", "shoes.chelsea_chukka"),
    ("Midi or maxi skirt, what's the difference?", "dress.lengths"),
    ("How is semi-formal different from formal attire?", "dress.formal_semi_formal"),
    ("What's the difference between a trench coat and a raincoat?", "clothes.trench_raincoat"),
    ("Are tights and leggings the same?", "clothes.tights_leggings"),
    ("What's the difference between slim fit and classic fit suits?", "clothes.suit_fits"),
    ("Dress shirt vs casual shirt: what's the difference?", "clothes.dress_casual_shirt"),
]

GLOSSARY = ["What is white tie?", "What does festive attire mean?", "What is resort wear?", "What is a fascinator?",
            "What is seersucker?", "What are kitten heels?", "What is a peplum?", "What is gorpcore?"]

# Messages from other areas that share these words but must not get an answer from the new files.
MINE = ("fashion.accessory.", "fashion.wardrobe.", "fashion.interview.", "fashion.fabric.", "fashion.stain.",
        "fashion.belts", "fashion.ties", "fashion.shorts", "fashion.socks", "fashion.gloves", "fashion.vests",
        "fashion.jumpsuits", "fashion.slippers", "fashion.heels", "fashion.flats", "fashion.rings", "fashion.polos",
        "fashion.knitwear", "fashion.eyeglasses", "fashion.leggings", "fashion.raincoats",
        "fashion.occasion.gallery", "fashion.occasion.networking", "fashion.occasion.conference",
        "fashion.occasion.flight", "fashion.occasion.western",
        "fashion.occasion.school", "fashion.occasion.outdoor_party", "fashion.culture.designer_job",
        "fashion.culture.most_expensive", "clothes.", "dress.lengths", "dress.formal_semi_formal",
        "fashion.occasion.wedding_shoes", "fashion.style.casual_outfits", "fashion.style.mix_and_match",
        "fashion.style.exercise_clothes", "fashion.style.travel_clothes", "fashion.style.work_dresses",
        "fashion.etiquette.", "fashion.culture.designer_prices", "fashion.care.smell_fresh",
        "fashion.wardrobe.shoe_count", "fashion.buy.", "fashion.news.")
NEAR_MISSES = [
    "How long does it take to earn a black belt in judo?",
    "What's the best way to replace a timing belt on my car?",
    "The game ended in a tie. Who wins the tiebreaker?",
    "How do I make crispy onion rings at home?",
    "We're looking for flats to rent in Manchester. Any tips?",
    "What are the rules of water polo?",
    "Which ring light is best for video calls?",
    "What are the best hiking trails in Colorado?",
    "How do I get a red wine stain out of my carpet?",
    "How do I remove grease from my kitchen cabinets?",
    "What's the best roofing material for hot climates?",
    "How do I keep my dog cool when it's really hot outside?",
    "Which bed sheets are best for people who sleep hot?",
    "What should I watch on TV tonight?",
    "How do I tie my tomato plants to a stake?",
    "How do I start a networking conversation at a conference?",
    "What's the difference between a formal and an informal letter?",
    "What is a mini split air conditioner?",
    "Should I buy a Mac mini or an iMac?",
    "What do I need to pack for a flight with a baby?",
    "How do I wash eggs from my backyard chickens?",
    "My kid's school has a uniform. Where can I buy one?",
    "What is the spinal cord made of?",
    "What is a modal verb?",
    "How do I stop impulse buying groceries?",
    "Can you recommend some good books about fashion history?",
    "How do I layer a cake with buttercream?",
    "We're getting senior class photos taken. What do people usually wear?",
    "What are some fun date night ideas at home?",
    "Can you suggest some fun things to do on the weekend?",
    "What should the groom wear with a gray suit?",
    "Which workout clothes brands are the most affordable?",
    "What should I pack for a two week trip to Japan?",
    "How do I tuck my toddler into bed without a fight?",
    "Why is my basement so musty?",
    "Why do flamingos look pink?",
    "How many pairs of running shoes should I rotate for marathon training?",
    "Why are luxury cars so expensive?",
    "How much should I spend on a used car?",
    "What color should I paint my front door?",
    "How much should I budget for a trip to Paris?",
    "What material is best for a kitchen countertop?",
    "I just got a new ring light for my videos.",
    "I just got a new puppy and he chewed my shoes.",
    "I just got a new coat of paint on my fence.",
    "I just bought a new bag of dog food.",
    "What should I avoid saying in a job interview?",
]


class FashionMoreTest(unittest.TestCase):

    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES + COMPARE:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_glossary_terms(self):
        for msg in GLOSSARY:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).module, "glossary")

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(MINE), note)

    def test_yes_no_opens_with_the_answer(self):
        self.assertTrue(self.ask("Is it okay to wear jeans to a job interview?").text.startswith("Usually not"))
        self.assertTrue(self.ask("Can I wear white after Labor Day?").text.startswith("Yes"))
        self.assertTrue(self.ask("Should I wear a tie to my job interview?").text.startswith("Yes"))

    def test_hat_answer_follows_the_face_shape(self):
        self.assertIn("round face", self.ask("Which hats look good on a round face?").text)
        self.assertIn("long face", self.ask("What hat suits a long face?").text)

    def test_empty_answer_gives_no_bare_question(self):
        # An answer function that steps aside must not leave only the follow-up question behind.
        text = self.ask("Is it okay to wear white after Labor Day?").text
        self.assertFalse(text.startswith(" "))
        self.assertGreater(len(text), 80)

    def test_answers_stay_short(self):
        for msg, _ in ROUTES + COMPARE:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 450)


if __name__ == "__main__":
    unittest.main()
