import unittest

from pybot import Bot

# Invented messages (none taken from eval data) and the shopping entry each should reach.
ROUTES = [
    # trips
    ("Heading out to buy a few new outfits on Saturday. How should I prepare?", "shopping.trip.clothes_prep"),
    ("I need to refresh my wardrobe this spring. Where do I start before hitting the stores?",
     "shopping.trip.clothes_prep"),
    ("Any tips for clothes shopping at a department store?", "shopping.trip.clothes_tips"),
    ("Taking my sister to the mall on Sunday. Any advice?", "shopping.trip.mall_tips"),
    ("We're doing a big shopping trip next week. How should we plan the day?", "shopping.trip.mall_tips"),
    ("We're spending Saturday at a big shopping center. What else is there besides shopping?",
     "shopping.trip.things_to_do"),
    ("My cousin is taking me to the high street in London. What can we do there?", "shopping.trip.things_to_do"),
    ("Are factory outlets actually worth it?", "shopping.trip.outlet"),
    ("Driving to the premium outlets tomorrow. What should I watch out for?", "shopping.trip.outlet"),
    ("How do I get ready for Cyber Monday?", "shopping.trip.black_friday"),
    ("First time doing Black Friday in person. Any tips?", "shopping.trip.black_friday"),
    ("How can I keep my Christmas shopping from getting so stressful?", "shopping.trip.holiday"),
    ("Never been to a farmers market before. What should I bring?", "shopping.trip.farmers_market"),
    ("What's worth buying at a farmers' market in the fall?", "shopping.trip.farmers_market"),
    ("How do you haggle at a swap meet without being rude?", "shopping.trip.flea_market"),
    ("Going to some estate sales this weekend. How do I get a good deal?", "shopping.trip.flea_market"),
    ("Heading to the shopping center Saturday. When is it least busy?", "shopping.trip.mall_best_time"),
    ("Visiting a huge mall on my trip. What stores are worth checking out? Which stores should I visit?",
     "shopping.trip.mall_stores"),
    ("Spending the afternoon at the mall with a friend. What should I take with me?", "shopping.trip.mall_bring"),
    ("This mall is enormous. How do I find my way around?", "shopping.trip.mall_find_store"),
    ("What if my son wanders off at the mall?", "shopping.trip.lost_child"),
    ("Any tips for finding a parking spot at the mall during the holidays?", "shopping.trip.mall_parking"),
    ("I think I dropped my sunglasses in a store at the mall. What now?", "shopping.trip.lost_item"),
    ("Going to the mall on a tight budget. How can I spend less?", "shopping.trip.mall_save"),
    # shopping lists
    ("What's the smartest way to organize a grocery list?", "shopping.list.method"),
    ("How should I organize my shopping list so I get through the store faster?", "shopping.list.method"),
    ("I love shopping a bit too much. Is there an app to track my spending?", "shopping.money.budget_apps"),
    ("I always forget things at the supermarket even with a list. How do I remember everything?",
     "shopping.list.method"),
    # timing
    ("When do TVs usually get cheaper?", "shopping.buy.best_time"),
    ("What month is best to buy a new couch?", "shopping.buy.best_time"),
    ("Should I wait to buy a washing machine? When do they go on sale?", "shopping.buy.best_time"),
    ("When's the cheapest time of year to buy a bike?", "shopping.buy.best_time"),
    ("Is there a best time of the year to buy an iPhone?", "shopping.buy.best_time"),
    # orders
    ("My new lamp came cracked in the box. What do I do?", "shopping.order.damaged"),
    ("The order I got is the wrong item. How do I sort it out?", "shopping.order.damaged"),
    ("Tracking says my parcel was delivered but it's not on my porch.", "shopping.order.missing"),
    ("My online order still hasn't arrived after two weeks.", "shopping.order.missing"),
    ("Can I exchange a jacket if I lost the receipt?", "shopping.order.no_receipt"),
    ("The cashier offered me a protection plan for my new TV. Do I need it?", "shopping.buy.extended_warranty"),
    ("Is Walmart Plus worth the money?", "shopping.buy.membership"),
    ("Would a Sam's Club membership save me money?", "shopping.buy.membership"),
    # money
    ("How many months of expenses should my emergency fund cover?", "shopping.money.emergency_fund"),
    ("How much of my paycheck should go toward rent?", "shopping.money.housing_share"),
    ("I want to put aside $1,800 for a new laptop within nine months. How much a month is that?",
     "shopping.money.save_goal"),
    ("We're saving up for our wedding. How much should we save each month?", "shopping.money.save_goal"),
    ("What's a good app to keep track of my spending?", "shopping.money.budget_apps"),
    ("What should go in a monthly budget? I've never made one.", "shopping.money.budget_categories"),
    ("Paying off three credit cards. Is it worth moving them to a balance transfer card?",
     "shopping.money.debt_ask"),
    ("Does clearing my student loans hurt my credit score or help it? Will it help my credit?",
     "shopping.money.debt_ask"),
    ("I have a bunch of credit card debt. Which card should I pay off first?", "shopping.money.debt_ask"),
    ("What happens if I only pay the minimum on my credit card each month?", "shopping.money.debt_ask"),
    ("Making my first budget ever. Where should I start?", "shopping.money.budget_ask"),
    ("I keep failing at my budget. How do I stick to it this time?", "shopping.money.budget_ask"),
    ("With my budget, should I put extra money toward debt or savings first? Debt or savings?",
     "shopping.money.budget_ask"),
    # returns
    ("Bought boots online last week. How long do I have to send them back?", "shopping.returns.ask"),
    ("I returned a jacket ten days ago. How long until the refund shows up?", "shopping.returns.ask"),
    ("Who pays the shipping when I return a dress I ordered?", "shopping.returns.ask"),
    ("Can I return jeans I already washed?", "shopping.returns.ask"),
    ("Can I take an online order back to the store in person for a refund?", "shopping.returns.ask"),
    # sale events, comparing prices, list help
    ("Do stores have good deals on couches over Labor Day weekend? Any good sales?", "shopping.buy.sale_event"),
    ("Are Boxing Day sales any good for winter coats?", "shopping.buy.sale_event"),
    ("Thinking of getting a TV soon and want to compare prices across stores. Any advice?",
     "shopping.buy.compare_prices"),
    ("How do I find the lowest price on a phone before I buy it?", "shopping.buy.compare_prices"),
    ("Heading to the supermarket later. Could you help me make a shopping list?", "shopping.list.help"),
    ("Big grocery run tomorrow and I have to write a list. Could you help me out?", "shopping.list.help_bare"),
    ("Writing my grocery list now. What healthy options should go on it?", "shopping.list.healthy"),
    # registries
    ("Where can I find my brother's wedding registry?", "shopping.gift.find_registry"),
    ("We're expecting our first child. What are the must haves for a baby registry?", "shopping.gift.baby_registry"),
    ("We just got engaged. What should we put on our registry?", "shopping.gift.wedding_registry"),
    ("Do I have to buy from the registry, or can I get something else?", "shopping.gift.off_registry"),
    # gifts by interest, recipient and occasion
    ("My aunt is a huge bookworm. What present would she like?", "shopping.gift.readers"),
    ("Need a birthday gift for my roommate who loves baking.", "shopping.gift.cooks"),
    ("What's a good present for a plant lover?", "shopping.gift.gardeners"),
    ("Gift ideas for my uncle? He's a total coffee snob.", "shopping.gift.coffee"),
    ("What can I get my brother? He's obsessed with video games.", "shopping.gift.gamers"),
    ("Any present ideas for a friend who is into rock climbing?", "shopping.gift.outdoors"),
    ("What should I buy my cousin? She's a film buff.", "shopping.gift.movie_lovers"),
    ("What do you get a sixteen year old for Christmas?", "shopping.gift.teens"),
    ("My son is off to college in the fall. What gifts would help?", "shopping.gift.college"),
    ("Is it weird to get my manager a Christmas gift?", "shopping.gift.boss"),
    ("What can I send a friend who's on bed rest? I want to send a gift.", "shopping.gift.get_well"),
    ("We're staying with friends for a week. What's a good host gift?", "shopping.gift.host"),
    ("Our neighbor is moving overseas. Any farewell gift ideas?", "shopping.gift.farewell"),
    ("What gift do you give someone who has everything?", "shopping.gift.experiences"),
    ("What should I get my wife for her birthday? I'm stuck.", "shopping.gift.for_person"),
    ("Can you help me pick something for my uncle's birthday? I want to get him a gift.",
     "shopping.gift.for_person"),
    ("What's a fun present for my nephew's 8th birthday?", "shopping.gift.kids"),
    ("We drew names for secret santa at work. What should I buy?", "shopping.gift.coworker"),
    ("How much is too much for a gift for my girlfriend?", "shopping.gift.how_much"),
    ("What's the neatest way to wrap a present without a box?", "shopping.gift.wrapping"),
    ("Is regifting a bottle of wine tacky?", "shopping.gift.regift"),
    ("My aunt gave me a scarf I'll never wear. Can I exchange it?", "shopping.gift.return_gift"),
    ("Do gift cards ever expire?", "shopping.gift.gift_cards"),
    ("Is it lazy to give my cousin a gift card instead of a real present?", "shopping.gift.card_or_gift"),
    ("What are the best gift cards to give a teenager? Which gift card is most popular?", "shopping.gift.card_ideas"),
    # where to buy
    ("Where is a good place to get a sofa that won't fall apart?", "shopping.where.furniture"),
    ("Which websites are good for buying dresses?", "shopping.where.clothes"),
    ("Where do you recommend I buy a tent and a sleeping bag?", "shopping.where.sports_gear"),
    ("Best place to buy a new mattress online?", "shopping.where.mattress"),
    ("What stores sell good cookware?", "shopping.where.kitchenware"),
    ("Where can I get cheap paperbacks?", "shopping.where.books"),
    ("Which store is best for skincare?", "shopping.where.beauty"),
    ("Where should I buy a crib and a stroller?", "shopping.where.baby"),
    ("Where do people buy prescription glasses online?", "shopping.where.glasses"),
    ("Where can I buy yarn for knitting?", "shopping.where.crafts"),
    ("Where is the best place to buy a washing machine?", "shopping.where.appliances"),
    ("Which store has the best prices on dog food?", "shopping.where.pet_supplies"),
]

# Near misses: the shopping entries must stay out of these.
NEAR_MISSES = [
    "I love window shopping as a hobby. Is that weird?",
    "My coworkers always talk shop at lunch. How do I change the subject?",
    "The outlet by my desk keeps sparking. Is that dangerous?",
    "Painting has become my creative outlet. Any tips to improve?",
    "I'm hosting a yard sale next weekend. How should I price everything?",
    "I'd like to sell homemade bread at the farmers market. Any tips?",
    "Why is it called Black Friday?",
    "When is the best time to visit Iceland?",
    "When should I plant garlic?",
    "What's the best time of day to work out?",
    "My heart is broken after a breakup. What should I do?",
    "My car is damaged after a fender bender. What should I do?",
    "I lost the receipt for a work lunch. How do I get reimbursed?",
    "What should I pack in my car for emergencies?",
    "How much does it cost to rent a car for a week?",
    "My landlord wants to raise the rent. What can I do?",
    "I need to register for a 10k race. Any tips?",
    "How do I clean up the Windows registry?",
    "I'm looking for a Christmas present for my grandpa. Any ideas?",
    "My daughter loves to read. How do I get her to read more?",
    "I love to cook. What should I buy for my kitchen?",
    "My husband loves golf but I don't. How do we spend more time together?",
    "My mom is recovering from surgery. How can I help her?",
    "I'm planning my retirement. How much should I save?",
    "My friend is moving away and I'm sad. How do I cope?",
    "My teacher gave me a bad grade. What should I do?",
    "My kids want to bake cookies. What recipe should we try?",
    "I'm going to the store for my mom. What should I get?",
    "Which website should I use to book flights?",
    "Where can I find a good personal trainer?",
    "Where can I find dishes to make for a potluck?",
    "Where can I buy shoes near me?",
    "Where should I go on vacation this summer?",
    "Where can I buy paint for my bedroom walls?",
    "My kid got lost at the park. What should I do?",
    "How much does it cost to park at the mall?",
    "I need to make a packing list for camping. Where do I start?",
    "I owe my friend an apology. How do I make it up fast?",
    "How do I file my tax return?",
    "When I return from my trip, how do I get over jet lag?",
    "I need to return my library books. How long can I keep them?",
    "When is Cyber Monday this year?",
    "How do I compare prices for flights to Rome?",
    "What's the best price for a used car?",
    "Can you help me make a packing list for a beach trip?",
    "I need to write a list of pros and cons about moving. Can you help me?",
]


class ShoppingKnowledgeTest(unittest.TestCase):
    def ask(self, msg):
        return Bot(seed=3).respond(msg)

    def test_routes(self):
        for msg, entry in ROUTES:
            with self.subTest(msg=msg):
                self.assertEqual(self.ask(msg).note, entry)

    def test_near_misses(self):
        for msg in NEAR_MISSES:
            with self.subTest(msg=msg):
                self.assertFalse((self.ask(msg).note or "").startswith("shopping."), self.ask(msg).note)

    def test_answers_follow_the_item(self):
        self.assertIn("Super Bowl", self.ask("When is the best time to buy a television?").text)
        self.assertIn("January", self.ask("When are winter coats cheapest? I want to wait for a sale.").text)
        self.assertIn("model year", self.ask("What's the best time to buy a used car?").text)

    def test_saving_goal_uses_the_users_numbers(self):
        text = self.ask("I need $2,400 for a trip in 12 months. How much should I save each month?").text
        self.assertIn("$200 a month", text)
        text = self.ask("How much should I save each month to have 3000 dollars in 6 months for a car?").text
        self.assertIn("$500 a month", text)

    def test_registry_answer_names_the_right_person(self):
        self.assertIn("Ask him", self.ask("How do I find my dad's birthday wish list on Amazon?").text)
        self.assertIn("Ask the couple", self.ask("How can I look up a couple's wedding registry?").text)

    def test_sale_event_follows_event_and_kind(self):
        text = self.ask("Are there any good Memorial Day sales on mattresses?").text
        self.assertTrue(text.startswith("Yes, Memorial Day weekend"), text)
        self.assertIn("mattress", text)
        self.assertIn("Black Friday", self.ask("What kind of Black Friday deals do TVs get?").text)

    def test_list_help_follows_the_goal(self):
        text = self.ask("Trying to eat better this month. Could you help me make a grocery list?").text
        self.assertIn("healthier week", text)

    def test_verdict_leads_yes_no_asks(self):
        self.assertTrue(self.ask("Are outlet malls really cheaper?").text.startswith("Often, but not always"))
        self.assertTrue(self.ask("Is an extended warranty on a laptop worth it?").text.startswith("Usually not"))


if __name__ == "__main__":
    unittest.main()
