import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the entry or verdict each should reach.
ROUTES = [
    # groceries
    ("Money is tight this month. How do I spend less at the supermarket?", "food.grocery.save"),
    ("Are supermarket own brands really as good as the big names?", "food.grocery.store_brands"),
    ("Is it worth buying generic groceries to save money?", "food.grocery.store_brands"),
    ("What does the unit price on a shelf tag tell me?", "food.grocery.unit_price"),
    ("Which things are worth buying in bulk for a family of five?", "food.grocery.bulk_items"),
    ("I'm a student with little money. What healthy foods can I buy cheaply?", "food.grocery.cheap_healthy"),
    ("What are the cheapest foods to stock up on when you're broke?", "food.grocery.cheap_staples"),
    ("Is a supermarket loyalty card worth signing up for?", "food.grocery.loyalty"),
    ("Which day of the week is best for grocery shopping?", "food.grocery.best_time"),
    ("Does ordering groceries online actually save money?", "food.grocery.online"),
    ("Is shopping at Lidl cheaper than a regular supermarket?", "food.grocery.discount_stores"),
    ("How do I stop buying junk I don't need at the grocery store?", "food.grocery.impulse"),
    ("How much should a couple spend on groceries each month?", "food.grocery.how_much"),
    # labels
    ("What's the best way to read the nutrition facts on a package?", "food.labels.read"),
    ("What does the % daily value on a label actually mean?", "food.labels.daily_value"),
    ("How much added sugar is okay per day?", "food.labels.sugar"),
    ("I want to quit sugar. Where do I begin?", "food.labels.sugar"),
    ("Is 3,000 mg of sodium a day too much?", "food.labels.sodium"),
    # portions
    ("How do I know what a normal portion size looks like?", "food.portions.hand_guide"),
    ("How much rice should I make per person?", "food.portions.pasta_rice"),
    ("How much chicken should I buy for six people?", "food.portions.meat"),
    ("How many servings of vegetables should an adult eat a day?", "food.portions.fruit_veg"),
    ("How much protein should I eat each day?", "food.portions.protein_needs"),
    # healthy eating
    ("I want to start eating better. What small changes should I make first?", "food.nutrition.start"),
    ("I'm trying to eat healthier. Which foods should I stay away from?", "food.nutrition.eat_less"),
    ("I keep hearing about clean eating. Is it worth trying?", "food.nutrition.eat_clean"),
    ("Which foods count as whole grains?", "food.nutrition.whole_grains"),
    ("How much fiber do I need every day?", "food.nutrition.fiber"),
    ("I want to cut back on meat. What should I eat instead?", "food.nutrition.less_meat"),
    ("Is organic produce worth the extra money?", "food.nutrition.organic"),
    ("Is it better to eat three meals a day or several small ones?", "food.nutrition.meals_a_day"),
    ("Should I be counting calories to eat better?", "food.nutrition.count_calories"),
    ("I'm always hungry an hour after lunch. What keeps you full longer?", "food.nutrition.filling"),
    ("What healthy staples should I keep in my pantry?", "food.nutrition.pantry"),
    ("We order takeout too much. How can we cut back on takeout?", "food.nutrition.less_fast_food"),
    # storage and safety
    ("Should tomatoes be refrigerated or left on the counter?", "food.storage.fridge_or_not"),
    ("My lettuce keeps wilting in two days. How do I store it?", "food.storage.produce_fresh"),
    ("Where should I keep potatoes so they don't sprout?", "food.storage.potatoes_onions"),
    ("How can I stop my bananas ripening so fast?", "food.storage.bananas"),
    ("How long can I keep ground beef in the freezer?", "food.storage.freezer"),
    ("Is freezer burn safe to eat?", "food.storage.freezer"),
    ("Can I still drink milk a few days after the sell by date?", "food.storage.past_date"),
    ("Which foods don't freeze well?", "food.storage.what_freezes"),
    ("Is it safe to eat from a dented can?", "food.storage.canned"),
    ("There's a bit of mold on my cheddar. Can I cut it off?", "food.storage.mold"),
    ("We throw away so much food every week. How can we waste less?", "food.storage.waste"),
    ("What are the basic rules of food safety at home?", "food.safety.basics"),
    # "is it healthy?" verdicts
    ("Are avocados actually good for you?", "verdict.avocado"),
    ("Are sweet potatoes healthy?", "verdict.sweet potato"),
    ("I eat a lot of cheese. Is that bad for me?", "verdict.cheese"),
    ("How healthy is quinoa?", "verdict.quinoa"),
    ("What's the healthiest kind of yogurt?", "verdict.yogurt"),
    ("Is it bad to drink soda every day?", "verdict.soda"),
    ("Is salmon good for you?", "verdict.fish"),
    ("Is it okay to eat eggs every day?", "verdict.eggs"),
    # healthier alternatives
    ("What's a better alternative to potato chips for a snack?", "swap.potato chips"),
    ("I eat ice cream every night. Is there a lighter option?", "swap.ice cream"),
    ("What could I snack on instead of candy?", "swap.candy"),
    ("I'm hooked on energy drinks. What's a healthier replacement?", "swap.energy drinks"),
    ("Are there healthier substitutes for white bread?", "swap.bread"),
    # how long a food keeps
    ("How long is an opened carton of milk good for?", "food.keeps.milk"),
    ("How long does parmesan keep in the fridge?", "food.keeps.cheese"),
    ("How long do blueberries stay fresh?", "food.keeps.berries"),
    ("How long does an opened jar of marinara last?", "food.keeps.salsa"),
    ("Does ketchup go bad once it's opened?", "food.keeps.condiments"),
    ("How long does pizza keep in the fridge?", "food.keeps.pizza"),
    ("I love pizza but I'm trying to cut calories. Any healthier versions of pizza?", "swap.pizza"),
    # nutrient amounts
    ("How many calories does a medium apple have?", "amount.apple"),
    ("How much fiber is in a cup of lentils?", "amount.lentils"),
    ("Does peanut butter have a lot of protein?", "amount.peanut butter"),
    ("Calories in a glazed donut?", "amount.donut"),
    # food lists (examples module)
    ("What are the most popular soft drinks?", "food.soft_drinks"),
    ("I want to try some tropical fruits I've never had. Any suggestions?", "food.exotic_fruits"),
    ("What are the best toppings for a burger?", "food.burger_toppings"),
    ("What are good toppings for waffles?", "food.pancake_toppings"),
    ("Which fast food chains are the most popular?", "food.fast_food_chains"),
    ("What are some popular hot sauces?", "food.hot_sauces"),
    ("What sushi rolls are good for a first-timer?", "food.sushi_rolls"),
    ("I'm trying to eat more seafood. What kinds of fish are good to eat?", "food.fish_to_eat"),
    ("What kinds of rice are there?", "food.rice_varieties"),
    ("What are some popular apple varieties?", "food.apple_varieties"),
    ("What are some popular candy bars?", "food.candy"),
    ("What are the most popular chip flavors?", "food.chip_flavors"),
    ("I really want something spicy tonight. Any suggestions?", "food.craving_spicy"),
    ("I'm in the mood for something savory. What do you suggest?", "food.craving_savory"),
    # drinks with a food
    ("What's the best drink to have with sushi?", "food.pairing.drinks"),
    ("Which drinks go well with barbecue ribs?", "food.pairing.drinks"),
    ("Is spicy food actually good for you?", "verdict.spicy food"),
    # choosing where to eat
    ("We like eating out but never know where to go. How do we choose a restaurant?", "food.eating_out.find_good"),
    ("What are the signs of a good restaurant?", "food.eating_out.good_signs"),
    ("Where should we eat for our anniversary dinner? What kind of restaurant?", "food.eating_out.date"),
    ("What kind of restaurant is easiest with toddlers?", "food.eating_out.kids"),
    ("We're a big group of 12. What sort of restaurant should we book?", "food.eating_out.group"),
    ("Do I need a reservation for a restaurant on a Saturday?", "food.eating_out.reservation"),
    ("Are all you can eat places worth the money?", "food.eating_out.buffet"),
    ("How can I save money when eating out?", "food.eating_out.cheap"),
    ("Which kinds of restaurants are best for vegans?", "food.eating_out.vegetarian"),
    ("Can you trust online reviews of restaurants?", "food.eating_out.reviews"),
]

# Openers follow the polarity of the ask.
OPENERS = [
    ("Are eggs healthy?", "Yes, "),
    ("Are eggs bad for you?", "No, "),
    ("Is bacon healthy?", "Not really."),
    ("Is bacon bad for you?", "In large amounts, yes."),
    ("Is peanut butter healthy?", "In moderation, yes."),
    ("I heard potatoes are fattening. Is that true?", "No, "),
]

# Messages near these topics that belong elsewhere.
NEAR_MISSES = [
    "Are generic painkillers as good as brand name ones?",
    "I'm trying to save money on my phone bill. Any tips?",
    "What's the best day to book a flight?",
    "How do I get mold off my bathroom ceiling?",
    "Is chocolate bad for dogs?",
    "What are some healthy treats for my puppy?",
    "Is it okay to give my baby peanut butter?",
    "Which vitamins should I take in winter?",
    "Are vitamin supplements worth it?",
    "What portion of my paycheck should I save?",
    "How do I read the care label on a wool sweater?",
    "How much salt goes in pasta water?",
    "Is brown rice healthier than white rice?",
    "What's the healthiest way to cook broccoli?",
    "Is fiber internet worth it?",
    "What's the best protein powder for building muscle?",
    "My bananas are going brown. What can I bake with them?",
    "I'm pregnant. Is tuna safe to eat?",
    "How do I grow organic vegetables in pots?",
    "I'm trying to reduce my plastic waste. Any ideas?",
    "I think I have food poisoning. Should I see a doctor?",
    "How long should I let the steak rest?",
    "How long should a red wine breathe?",
    "I keep buying bread and it goes stale before I finish it.",
    "What's a healthy alternative to soda?",
    "Is there a healthier version of mac and cheese?",
    "How long does cooked chicken last in the fridge?",
]

OURS = ("food.grocery.", "food.labels.", "food.portions.", "food.nutrition.", "food.storage.", "food.safety.",
        "food.keeps.", "verdict.", "swap.")


class FoodHealthTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_openers_follow_polarity(self):
        for msg, opener in OPENERS:
            with self.subTest(msg=msg):
                self.assertTrue(self.ask(msg).text.startswith(opener), self.ask(msg).text[:60])

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                note = self.ask(msg).note or ""
                self.assertFalse(note.startswith(OURS), note)

    def test_answers_name_real_things(self):
        self.assertIn("2,300 mg", self.ask("How much sodium should I have a day?").text)
        self.assertIn("20%", self.ask("How do I read a food label?").text)
        self.assertIn("palm", self.ask("How big should a portion of food be?").text)
        self.assertIn("Aldi", self.ask("What's the cheapest supermarket to shop at?").text)
        self.assertIn("165 F", self.ask("How do I prevent food poisoning at home?").text)

    def test_amount_leads_with_the_nutrient_asked(self):
        self.assertTrue(self.ask("How much protein is in a can of tuna?").text.startswith(
            "A drained 5 oz (142 g) can of tuna in water has about 26 g of protein"))
        self.assertIn("no sugar", self.ask("How much sugar is in a diet soda?").text)
        self.assertNotEqual(self.ask("Which has more protein, tofu or eggs?").note or "", "amount.tofu")

    def test_lists_stay_in_their_lane(self):
        self.assertNotEqual(self.ask("What fish are easy to keep in an aquarium?").note, "food.fish_to_eat")
        self.assertNotEqual(self.ask("Which pop songs are popular right now?").note, "food.soft_drinks")
        self.assertNotEqual(self.ask("How do I make sushi rice at home?").note, "food.sushi_rolls")
        self.assertNotEqual(self.ask("What dips should I bring to a party?").note, "food.sauces")
        self.assertNotEqual(self.ask("What goes well with spaghetti?").note, "food.pairing.drinks")
        self.assertNotEqual(self.ask("How do I make my curry less spicy?").note, "food.craving_spicy")
        for msg in ("What's a good restaurant near me?", "I want to open a restaurant. Where do I start?",
                    "Should I book a hotel reservation early?", "What should I cook for a date at home?"):
            self.assertFalse((self.ask(msg).note or "").startswith("food.eating_out."), msg)

    def test_pronoun_needs_one_food(self):
        self.assertEqual(self.ask("I love pasta, but is it bad for you?").note, "verdict.pasta")
        self.assertNotEqual(self.ask("I love pasta and cheese, but is it bad for you?").note or "", "verdict.pasta")


if __name__ == "__main__":
    unittest.main()
