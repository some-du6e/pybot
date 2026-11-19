import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the fashion entry each should reach.
ROUTES = [
    ("What do I wear to my uncle's funeral on Saturday?", "fashion.occasion.funeral"),
    ("Is it disrespectful to wear jeans to a memorial service?", "fashion.occasion.funeral"),
    ("Is a charcoal outfit fine for a funeral?", "fashion.occasion.funeral"),
    ("We got an invite to a black-tie gala. What should my husband wear?", "fashion.occasion.black_tie"),
    ("Is a regular suit okay for a black tie dinner?", "fashion.occasion.black_tie"),
    ("My company is hosting an awards ceremony. What's appropriate to wear?", "fashion.occasion.formal"),
    ("The invitation says semi-formal. What outfit works for that?", "fashion.occasion.cocktail"),
    ("I've been invited to a dinner party at my boss's house. What should I wear?", "fashion.occasion.cocktail"),
    ("What do people usually wear to a work Christmas party?", "fashion.occasion.holiday_party"),
    ("What's a good outfit for a coffee date?", "fashion.occasion.date"),
    ("Are sneakers okay for a first date?", "fashion.occasion.date"),
    ("What should I wear to an outdoor rock concert?", "fashion.occasion.concert"),
    ("What do you wear to a music festival like Coachella?", "fashion.occasion.concert"),
    ("My daughter graduates next week. What should I wear to the commencement?", "fashion.occasion.graduation"),
    ("What do guys usually wear to homecoming?", "fashion.occasion.prom"),
    ("My friend is having a destination wedding in Mexico. What do I wear?", "fashion.occasion.wedding_guest"),
    ("What dress should I wear to my coworker's wedding?", "fashion.occasion.wedding_guest"),
    ("Is wearing a white dress to a wedding rude?", "fashion.occasion.wedding_white"),
    ("Is it okay to wear all black to a summer wedding?", "fashion.occasion.wedding_black"),
    ("Can men wear dark jeans to a wedding reception?", "fashion.occasion.wedding_jeans"),
    ("Is wearing red to an Indian wedding a bad idea?", "fashion.occasion.wedding_red"),
    ("I'm visiting a mosque for the first time. What should I wear?", "fashion.occasion.religious"),
    ("What should a guest wear to a bar mitzvah?", "fashion.occasion.religious"),
    ("Any outfit ideas for a garden party?", "fashion.occasion.daytime"),
    ("What do I wear to a nightclub in Miami?", "fashion.occasion.night_out"),
    ("What should I wear to a house party?", "fashion.occasion.party"),
    ("How dressy should I be for the ballet?", "fashion.occasion.theater"),
    ("What colors should our family wear for holiday photos?", "fashion.occasion.photos"),
    ("Is there a dress code at a fine dining restaurant?", "fashion.occasion.restaurant"),
    ("Which tie works with a grey suit and a white shirt?", "fashion.style.tie_color"),
    ("I have a navy blue suit. What color tie should I get?", "fashion.style.tie_color"),
    ("What tie looks good with a light blue shirt?", "fashion.style.tie_color"),
    ("Do brown shoes go with a charcoal suit?", "fashion.style.shoes_with"),
    ("What shoes look good with khaki chinos?", "fashion.style.shoes_with"),
    ("Should my belt be the same color as my shoes?", "fashion.style.belt"),
    ("Do socks need to match my trousers or my shoes?", "fashion.style.socks"),
    ("What colors look good with a mustard yellow top?", "fashion.style.colors_with"),
    ("What color pants go with a burgundy shirt?", "fashion.style.colors_with"),
    ("Can you wear brown and black together?", "fashion.style.color_pair"),
    ("Can you teach me how to tie a Windsor knot?", "fashion.style.tie_knot"),
    ("What's the trick to tying a bow tie?", "fashion.style.bow_tie_knot"),
    ("How should I tie a silk scarf?", "fashion.style.scarf"),
    ("Is it okay to wear stripes and florals together, or is mixing prints a bad idea?", "fashion.style.patterns"),
    ("Is mixing metals in jewelry still a fashion faux pas?", "fashion.style.metals"),
    ("How do I figure out which colors flatter my complexion?", "fashion.style.skin_tone"),
    ("How can I keep up with fashion trends without losing my own style?", "fashion.style.trends_into_style"),
    ("How can I make my wardrobe more eco-friendly?", "fashion.style.sustainable"),
    ("I want to look more put together at work. Where do I start?", "fashion.style.dress_better"),
    # care
    ("My kid's white sneakers are covered in mud. How do I clean them?", "fashion.care.sneakers"),
    ("Rain left water marks on my suede boots. Can I fix them?", "fashion.care.suede"),
    ("What's the proper way to polish my oxfords?", "fashion.care.leather_shoes"),
    ("How do I condition a leather jacket so it doesn't crack?", "fashion.care.leather_jacket"),
    ("Why does my cardigan get bobbles, and how do I remove them?", "fashion.care.pilling"),
    ("Can I put a cashmere sweater in the washing machine?", "fashion.care.knits"),
    ("My wool jumper shrank in the dryer. Is there any way to stretch it back?", "fashion.care.unshrink"),
    ("How do I stop my cotton t-shirts from shrinking?", "fashion.care.prevent_shrinking"),
    ("What's the best way to pack away sweaters so moths don't get them?", "fashion.care.storage"),
    ("I don't own an iron. How can I get the creases out of my shirt?", "fashion.care.wrinkles"),
    ("Can you show me how to iron trousers?", "fashion.care.ironing"),
    ("Should I wash raw denim or not?", "fashion.care.jeans"),
    ("My new Doc Martens are giving me blisters. How do I break them in?", "fashion.care.break_in"),
    ("My son's sneakers stink. How do I get the smell out?", "fashion.care.shoe_odor"),
    ("How do I remove deodorant stains from a black top?", "fashion.care.sweat_stains"),
    ("Can I wash my puffer jacket at home?", "fashion.care.down_jacket"),
    ("How do I keep my black jeans from fading in the wash?", "fashion.care.fading"),
    ("How can I make dingy white shirts look new again?", "fashion.care.whites"),
    ("How do I get cat hair off my black pants?", "fashion.suit.lint_hair"),
    ("The zipper on my jacket is stuck. How do I fix it?", "fashion.care.zipper"),
    ("Can I wash a baseball cap without ruining it?", "fashion.care.cap"),
    ("How do I wash a silk blouse at home?", "fashion.care.silk"),
    ("How often should a suit be dry cleaned?", "fashion.wash_often"),
    # fit
    ("My blazer feels too tight in the shoulders. How should it fit?", "fashion.fit.suit"),
    ("How do I know if a button-down fits me properly?", "fashion.fit.dress_shirt"),
    ("How long should my dress pants be?", "fashion.fit.trousers"),
    ("What cup size am I if I measure 34 under and 37 around?", "fashion.fit.bra"),
    ("How do I know what size to order from a clothing website?", "fashion.fit.measure"),
    ("If I'm in between sizes on jeans, do I size up or down?", "fashion.fit.between_sizes"),
    ("I have wide hips and a small waist. Which dresses flatter my shape?", "fashion.fit.body_shape"),
    ("I'm petite. How do I keep outfits from swallowing me?", "fashion.fit.look_taller"),
    ("Which colors and cuts are the most slimming?", "fashion.fit.look_slimmer"),
    ("I'm 6 foot 5 and sleeves are always short on me. Where should I shop?", "fashion.fit.tall"),
    ("Where can a plus size woman find stylish jeans?", "fashion.fit.plus_size"),
    ("Is it worth getting my dress hemmed by a tailor?", "fashion.fit.tailor"),
    ("How much room should I leave at the toe when buying shoes?", "fashion.fit.shoes"),
    # shopping
    ("Which brands make t-shirts that actually last?", "fashion.shop.quality_brands"),
    ("Is a lambskin leather jacket worth buying?", "fashion.shop.leather_jacket"),
    ("I need a coat for winter in Chicago. What should I look for?", "fashion.shop.winter_coat"),
    ("What kind of suit should I get for my first office job?", "fashion.shop.suit"),
    ("How can I dress well without spending much money?", "fashion.shop.budget"),
    ("Any tricks for finding good clothes at Goodwill?", "fashion.shop.thrift"),
    ("What's the best app to sell clothes I don't wear anymore?", "technology.apps.secondhand"),
    ("How do I build a streetwear wardrobe as a beginner?", "fashion.shop.streetwear"),
    ("How do I spot well made clothes when I'm shopping?", "fashion.shop.quality"),
    ("My closet is overflowing. How do I decide which clothes to keep?", "fashion.shop.declutter"),
    ("What are the must have pieces for a woman's capsule wardrobe?", "fashion.shop.essentials"),
    ("I'm a nurse on my feet all day. Which shoes are comfortable?", "fashion.shop.comfortable_shoes"),
    ("Which flats are comfortable enough to wear all day?", "fashion.shop.comfortable_shoes"),
    ("What are some comfortable sneakers I can wear all day?", "fashion.shop.comfortable_shoes"),
    # list rows
    ("I need new sandals for my trip to Greece. Any suggestions?", "fashion.sandals"),
    ("Can you recommend some backpacks for college?", "fashion.backpacks"),
    ("What are some popular styles of winter coats?", "fashion.winter_coats"),
    ("My husband needs a new wallet. Any ideas?", "fashion.wallets"),
    ("Can you suggest a nice cologne for my boyfriend?", "fashion.fragrances"),
    ("I want to buy a nice watch for my dad. Any recommendations?", "fashion.watches"),
    # round 3: more occasions
    ("What do people wear on formal night on a cruise?", "fashion.occasion.cruise"),
    ("Can I wear jeans on a golf course?", "fashion.occasion.golf"),
    ("I have a court hearing next week. What should I wear?", "fashion.occasion.court"),
    ("What's a good outfit for a baseball game?", "fashion.occasion.sports_game"),
    ("What should my family wear to Disney World in July?", "fashion.occasion.theme_park"),
    ("What should I wear to meet my boyfriend's parents?", "fashion.occasion.family_gathering"),
    # styling pieces, face shape, maternity
    ("What can I wear with black jeans?", "fashion.style.style_piece"),
    ("How do I style a turtleneck for work?", "fashion.style.style_piece"),
    ("Which glasses frames look good on a square face?", "fashion.fit.face_shape"),
    ("My bump is growing. What clothes should I get?", "fashion.fit.maternity"),
    # buying advice
    ("Are expensive sunglasses worth it, or do cheap ones protect my eyes?", "fashion.shop.sunglasses"),
    ("Should my first watch be automatic or quartz?", "fashion.watch.automatic_vs_quartz"),
    ("What should I look for when choosing jeans?", "fashion.shop.jeans"),
    ("What should I look for in snow boots for Minnesota winters?", "fashion.shop.boots"),
    ("What should I consider before buying a designer bag?", "fashion.shop.handbag"),
    ("How do I choose a swimsuit that gives good support?", "fashion.shop.swimsuit"),
    ("What makes a good rain jacket for walking to work?", "fashion.shop.rain_jacket"),
    # culture
    ("Where are the big fashion weeks held each year?", "fashion.culture.fashion_week"),
    ("Which city is the fashion capital of the world?", "fashion.culture.capitals"),
    ("What is the Met Gala?", "fashion.culture.met_gala"),
    ("When were blue jeans invented?", "fashion.culture.jeans_history"),
    ("What did women wear in the 1950s?", "fashion.culture.decades"),
    ("What was 90s grunge fashion like?", "fashion.culture.decades"),
    ("Who made the little black dress famous?", "fashion.culture.little_black_dress"),
    ("Where did neckties come from?", "fashion.culture.tie_history"),
    ("When was the bikini invented?", "fashion.culture.origins"),
    ("Why is fast fashion bad for the environment?", "fashion.culture.fast_fashion"),
    ("How do I dress like a French woman?", "fashion.culture.national_style"),
    ("What are some popular fashion magazines?", "fashion.magazines"),
    ("Which luxury fashion houses are the most famous?", "fashion.luxury_brands"),
    # brand asks get brands, not styles
    ("My old purse broke. Which handbag brands are worth looking at?", "fashion.item_brands"),
    ("I need new boots for fall. Any good brands?", "fashion.item_brands"),
    ("Can you recommend some swimsuit brands for swimming laps?", "fashion.item_brands"),
    ("What are some good brands for cozy pajamas?", "fashion.item_brands"),
    # dress codes for men or women
    ("What does business casual look like for a woman?", "fashion.occasion.business_gendered"),
    ("What is business professional attire for men?", "fashion.occasion.business_gendered"),
    ("What should my husband wear to a cocktail party?", "fashion.occasion.cocktail"),
]

MINE = ("fashion.occasion.", "fashion.style.", "fashion.care.", "fashion.fit.", "fashion.shop.")

# Messages from other areas that share fashion words but must not get an answer from these files.
NEAR_MISSES = [
    "My grandmother passed away. How do I write a eulogy for her funeral?",
    "I'm going to a funeral tomorrow. How can I comfort my friend?",
    "What should I bring to a baby shower as a gift?",
    "How do I plan a cocktail party for 20 people?",
    "What snacks should I bring to my son's birthday party?",
    "How do you make an old fashioned cocktail?",
    "I want to study fashion design. Which degree should I get?",
    "My kid's soccer team tied the game. How do I cheer them up?",
    "How do I tie my shoelaces so they don't come undone?",
    "What colors go well together in a living room?",
    "What color should I paint my bedroom to go with gray furniture?",
    "Does red wine go with fish?",
    "What's the safest car seat belt for a toddler?",
    "How long does it take to get a black belt in karate?",
    "Which socks keep your feet warm on long hikes?",
    "How do I make a bow tie pasta salad?",
    "What should I wear to my job interview?",
    "What should I wear on my first day at a new job?",
    "What's the history of the opera?",
    "I'm going to a concert next week. How early should I get there?",
    "Can you recommend some songs for a party playlist?",
    "What does black tie mean?",
    "What are we doing for Memorial Day weekend?",
    "My kids have a playdate this afternoon. What games can they play?",
    "Does this green go with that blue in my logo design?",
    "What foods match well with a cabernet?",
    "How do I tie up my tomato plants?",
    "I'm going to the theater for the first time, any etiquette tips?",
    "How do I clean my kitchen floor without streaks?",
    "What's the best way to iron out problems with my roommate?",
    "How do I break in a new baseball glove?",
    "Someone tried to break in to my car last night. What should I do?",
    "How do I take a pill without gagging?",
    "My dog is shedding a lot. How do I get the hair off my sofa?",
    "How do I tailor my resume for a marketing job?",
    "Will my suit fit in a carry-on bag?",
    "Is this job a good fit for my skills?",
    "How do I fix a stuck zipper on my tent?",
    "How do I keep moths out of my pantry?",
    "What's the best budget laptop for students?",
    "Where can I sell my old phone?",
    "What are some good quality brands of coffee?",
    "How do I shrink a PDF file?",
    "Let me size up the competition before I open my shop.",
    "I'm short on time tonight. What's a quick dinner idea?",
    "My figure skating outfit needs more sparkle. Any ideas?",
    "These jeans don't fit me anymore. Where can I buy new ones?",
    "What should I pack for a hiking trip in the mountains?",
    "Can you recommend a good hiking backpack?",
    "How do I set up a digital wallet on my phone?",
    "Is this scented candle safe for my cat?",
    "What's a good movie to watch tonight?",
    "I'm judging the science fair this year. Any tips for scoring projects?",
    "We're hosting a game night. What board games are fun for adults?",
    "What music was popular in the 1980s?",
    "I'm in my 50s and want to start running. Any tips?",
    "How do I make French toast?",
    "What's the best Italian pizza dough recipe?",
    "What should I look for when I watch a horror movie for the first time?",
    "What haircut suits a round face?",
    "I'm pregnant. Which foods should I avoid?",
    "Is it fair that my sister gets a bigger allowance?",
    "What's the history of Korean food?",
    "What should I pack for a cruise to Alaska?",
]


# Style asks about the same items keep their style rows.
STYLE_ROWS = [
    ("I need new boots for fall. What styles are popular?", "fashion.boots"),
    ("What are some popular types of swimsuits?", "fashion.swimwear"),
]


class FashionKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_style_asks_keep_style_rows(self):
        for msg, entry in STYLE_ROWS:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(MINE), note)

    def test_tie_color_follows_the_suit(self):
        navy = self.ask("What color tie goes with a navy suit?").text
        black = self.ask("What color tie goes with a black suit?").text
        self.assertIn("navy suit", navy)
        self.assertIn("black suit", black)

    def test_yes_no_opens_with_the_answer(self):
        self.assertTrue(self.ask("Can I wear jeans to a funeral?").text.startswith("Usually not"))
        self.assertTrue(self.ask("Is it okay to wear navy to a funeral?").text.startswith("Yes"))
        self.assertTrue(self.ask("Can I wear black to a wedding?").text.startswith("Yes"))

    def test_dress_codes_answer_for_the_gender_asked(self):
        self.assertTrue(self.ask("What is smart casual for women?").text.startswith("For women"))
        self.assertTrue(self.ask("What should men wear to a black tie gala?").text.startswith("For men"))
        self.assertIn("men should wear", self.ask("What should guys wear to a formal event?").text)

    def test_answers_stay_short(self):
        for msg, _ in ROUTES:
            with self.subTest(msg=msg):
                self.assertLessEqual(len(self.ask(msg).text), 450)


if __name__ == "__main__":
    unittest.main()
