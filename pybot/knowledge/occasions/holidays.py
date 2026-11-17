"""Holiday aspects (customs, food, games, decorations, gifts, what to bring or wear). Hosting
Thanksgiving, Christmas or Hanukkah dinner is cooking.host.holiday; Diwali and Hanukkah customs
are family.occasion rows."""

CELLS = {
    ("july_4th", "celebrate"):
        "Americans celebrate the Fourth of July with backyard barbecues of burgers, hot dogs and corn on the "
        "cob, parades, picnics and fireworks after dark. Decorate in red, white and blue, play lawn games like "
        "cornhole, and find a spot early for your town's fireworks show.",
    ("july_4th", "games"):
        "Fourth of July favorites are cornhole, a water balloon toss, sack races, a watermelon-eating contest, "
        "a bike parade with red, white and blue streamers, and sparklers once it's dark, with a bucket of "
        "water nearby. Most towns also have a parade and a fireworks show.",
    ("july_4th", "food"):
        "Classic Fourth of July food is burgers, hot dogs and grilled chicken, corn on the cob, potato or "
        "pasta salad, baked beans, coleslaw and watermelon, with a flag cake, apple pie or a red, white and "
        "blue berry trifle for dessert. Keep anything with mayo in the shade.",
    ("july_4th", "decor"):
        "Go red, white and blue: bunting on the porch, small flags in planters, star garlands, mason jars "
        "with flags or flowers as centerpieces, a striped tablecloth and string lights for the evening. A "
        "bowl of berries and a watermelon on the table double as decoration.",
    ("new_years_eve", "games"):
        "Fun New Year's Eve games are a year-in-review trivia quiz, charades or Pictionary, a resolution "
        "guessing game where everyone writes one and the group guesses whose it is, and balloons with prizes "
        "or dares inside to pop at midnight. Hand out noisemakers and hats for the countdown.",
    ("new_years_eve", "food"):
        "Finger food suits a New Year's Eve party: a cheese and charcuterie board, shrimp cocktail, sliders, "
        "pigs in a blanket, spinach dip, stuffed mushrooms and a chocolate fondue, plus champagne or a "
        "sparkling mocktail for the midnight toast. Black-eyed peas on New Year's Day are said to bring luck.",
    ("new_years_eve", "decor"):
        "Go for gold, silver and black: balloons or a balloon arch, a metallic fringe backdrop for photos, a "
        "big clock or countdown sign, confetti on the tables and string lights, with party hats and "
        "noisemakers ready for midnight.",
    ("lunar_new_year", "celebrate"):
        "Families clean the house to sweep away bad luck, decorate in red with lanterns and couplets, and "
        "gather for a big reunion dinner on New Year's Eve. Children get red envelopes of money, and lion "
        "dances, fireworks and visits to relatives fill the 15 days, ending with the Lantern Festival.",
    ("lunar_new_year", "food"):
        "Lunar New Year foods carry wishes: dumplings for wealth, a whole steamed fish for abundance, long "
        "noodles for long life, spring rolls, nian gao sticky rice cake for a better year, and tangerines "
        "for luck. Koreans eat tteokguk, rice cake soup, and Vietnamese families make banh chung.",
    ("lunar_new_year", "gift"):
        "The classic gift is a red envelope (hongbao) of crisp new bills in even amounts like $8, $20 or $88, "
        "never with a 4, which sounds like 'death'. When visiting, bring tangerines, tea, fruit or a box of "
        "sweets, and avoid clocks, sharp objects and anything wrapped in white or black.",
    ("lunar_new_year", "money"):
        "For children, $10 to $20 in a red envelope is common, and close family or your own kids often get "
        "$50 to $100. Use crisp new bills in even amounts, like $8, $20 or $88, and avoid any 4, which sounds "
        "like 'death' in Chinese.",
    ("lunar_new_year", "wear"):
        "Wear red, the color of luck and joy, or gold, and choose new clothes to start the year fresh; a qipao "
        "or a red top works well. Avoid all-black or all-white outfits, which are linked with mourning.",
    ("eid", "celebrate"):
        "Eid al-Fitr, which ends Ramadan, starts with a special morning prayer at the mosque, then visits to "
        "family and friends in new clothes, big meals and sweets, and Eidi, gifts of money for children. "
        "Giving charity (zakat al-fitr) before the prayer is part of the day, and everyone says 'Eid Mubarak.'",
    ("eid", "gift"):
        "Popular Eid gifts are Eidi, cash for children in a card or envelope, plus dates, baklava or a box of "
        "sweets, perfume or attar, a prayer mat, Islamic art or calligraphy, new clothes and toys for kids. "
        "Wrap it in green or gold with an 'Eid Mubarak' card.",
    ("eid", "food"):
        "Eid tables are full of sweets and shared feasts: dates, sheer khurma (vermicelli pudding) and "
        "biryani in South Asia, maamoul and kahk cookies in the Middle East, plus lamb dishes, samosas and "
        "baklava. During Ramadan, iftar usually starts with dates and water.",
    ("eid_adha", "celebrate"):
        "Eid al-Adha, the Festival of Sacrifice, honors Ibrahim's willingness to sacrifice his son. It starts "
        "with a special prayer, then families who can afford it sacrifice a sheep, goat or cow and share the "
        "meat between family, friends and people in need, followed by visits and feasts.",
    ("easter", "celebrate"):
        "Many Christians go to church on Easter Sunday, often at sunrise, to celebrate the resurrection of "
        "Jesus, then share a big family meal of ham or lamb. Families dye and hunt for eggs, and kids wake up "
        "to Easter baskets of chocolate and small gifts from the Easter Bunny.",
    ("easter", "games"):
        "The classic is an egg hunt with plastic eggs full of candy or coins, plus egg-and-spoon races, egg "
        "rolling down a hill, decorating eggs with dye or stickers, a bunny-hop sack race and a basket "
        "scavenger hunt with clues. Give little ones their own easy area so everyone finds eggs.",
    ("easter", "food"):
        "Easter dinner is often a glazed ham or roast lamb with scalloped potatoes, deviled eggs, asparagus "
        "or green beans, and hot cross buns or braided Easter bread, with carrot cake, lemon desserts and "
        "chocolate eggs to finish. For brunch, a quiche or egg casserole is easy.",
    ("easter", "gift"):
        "Easter baskets usually mix chocolate eggs and bunnies, jelly beans and Peeps with a few non-candy "
        "gifts: bubbles, sidewalk chalk, a book, a stuffed bunny, seed packets or summer clothes. For teens "
        "and adults, a plant, a gift card or nice chocolates work well.",
    ("easter", "decor"):
        "Use pastels and spring flowers: a vase of tulips or daffodils, a bowl of dyed eggs, an egg garland or "
        "egg tree from branches, bunny figurines, a wreath on the door and a pastel tablecloth. Kids can "
        "decorate paper eggs or bunnies to hang in the window.",
    ("valentines", "celebrate"):
        "Popular ideas are a candlelit dinner at home with their favorite meal, recreating your first date, a "
        "picnic or a drive to watch the sunset, a cooking or pottery class together, or breakfast in bed with "
        "a handwritten note. Book restaurants a couple of weeks ahead; February 14 fills up fast.",
    ("diwali", "food"):
        "Diwali is all about sweets (mithai): laddoos, barfi, jalebi, gulab jamun, kaju katli and kheer, "
        "plus snacks like samosas, chakli and namak pare, and a festive dinner of paneer, dal, pulao and "
        "puris. Families swap boxes of sweets and dried fruit with friends and neighbors.",
    ("diwali", "gift"):
        "Classic Diwali gifts are boxes of sweets (mithai) or dried fruits and nuts, diyas and scented "
        "candles, decorative lanterns, silver coins, new clothes and home decor like rangoli kits or torans. "
        "For a host, a box of sweets or a candle set is always welcome.",
    ("diwali", "decor"):
        "Light diyas (small clay oil lamps) and candles in every room and doorway, draw colorful rangoli at "
        "the entrance with powder, rice or flower petals, and hang string lights, paper lanterns and marigold "
        "garlands, with a toran over the door. Flowers floating in brass bowls make simple centerpieces.",
    ("diwali", "wear"):
        "Wear new, bright, festive clothes: women often choose a silk sari, lehenga or salwar kameez in red, "
        "gold, pink or orange, and men a kurta pajama or sherwani. Avoid all-black or all-white outfits, and "
        "add jewelry or embroidery to make it feel special.",
    ("halloween", "games"):
        "Kids love bobbing for apples, a mummy-wrap race with toilet paper, pin the nose on the pumpkin, "
        "monster freeze dance, a pumpkin ring toss and a spooky feel box with peeled grapes and cold "
        "spaghetti. For grown-ups, add a costume contest, a murder mystery or horror movie trivia.",
    ("halloween", "decor"):
        "Carve jack-o'-lanterns, hang fake cobwebs and plastic spiders, put orange and purple lights on the "
        "porch, and add tombstones or skeletons to the lawn. Inside, black candles, paper bats on the walls "
        "and a cauldron for candy set the mood, and a fog machine is a fun extra.",
    ("halloween", "food"):
        "Fun Halloween party food: mummy hot dogs wrapped in pastry, deviled-egg eyeballs, a green witch's "
        "brew punch, spider cupcakes, a pumpkin-shaped cheese ball, caramel apples, and graveyard dirt cups "
        "made with chocolate pudding and crushed cookies.",
    ("thanksgiving", "bring"):
        "Ask the host first, then bring what they need: a side like green bean casserole, mashed potatoes or "
        "rolls, a pie (pumpkin, apple or pecan), or wine, cider or flowers. Bring it ready to serve in a dish "
        "you don't need back, so you won't need their oven at the last minute.",
    ("thanksgiving", "games"):
        "Fun Thanksgiving games are backyard touch football, a gratitude jar or thankful tree, Thanksgiving "
        "trivia or charades, a pie-eating contest, a hunt for paper turkeys for the kids, and board or card "
        "games after dinner. Many families watch the parade in the morning and football later.",
    ("thanksgiving", "decor"):
        "Go for warm fall colors: a table runner with mini pumpkins, gourds, pinecones and candles, a "
        "centerpiece of sunflowers or autumn leaves, a wreath on the door, and place cards or a 'thankful' "
        "tree where guests write what they're grateful for.",
    ("christmas", "bring"):
        "Ask the host what they need, then bring a side or dessert like a pie or cookies, a bottle of wine "
        "or sparkling cider, or a small hostess gift like a candle, chocolates or a poinsettia. Bring it "
        "ready to serve so you won't need their oven.",
    ("christmas", "games"):
        "Fun Christmas games and activities are a white elephant or Secret Santa gift exchange, carol "
        "charades or Pictionary, holiday movie trivia, decorating cookies or a gingerbread house, an ugly "
        "sweater contest, and a walk or drive to see the lights. For a party, a gift exchange with a $20 to "
        "$25 limit is the easiest crowd-pleaser.",
    ("christmas", "celebrate"):
        "Christmas, on December 25, celebrates the birth of Jesus, and many people go to church on Christmas "
        "Eve or morning. Families decorate a tree, exchange gifts, with kids finding presents from Santa in "
        "their stockings, share a big meal of turkey or ham, and bake cookies, sing carols and watch holiday "
        "movies.",
    ("christmas", "food"):
        "In the US and UK, Christmas dinner is often roast turkey or ham with stuffing, roast potatoes, "
        "Brussels sprouts, cranberry sauce and gravy, then Christmas pudding, pie or a Yule log, with cookies, "
        "eggnog and mulled wine all season. Italians have the Feast of the Seven Fishes on Christmas Eve, and "
        "many Mexican families make tamales.",
    ("thanksgiving", "celebrate"):
        "In the US, Thanksgiving falls on the fourth Thursday of November, and families gather for a big meal "
        "of roast turkey, stuffing, mashed potatoes, cranberry sauce and pumpkin pie. Many watch the Macy's "
        "parade and NFL football, share what they're thankful for around the table, and volunteer or donate "
        "food. Canada's Thanksgiving is the second Monday of October.",
    ("thanksgiving", "food"):
        "The classic Thanksgiving dinner is roast turkey with stuffing and gravy, mashed potatoes, cranberry "
        "sauce, green bean casserole, sweet potatoes (often topped with marshmallows), corn and dinner rolls, "
        "with pumpkin, apple and pecan pie for dessert.",
    ("halloween", "celebrate"):
        "On October 31, kids dress up in costumes and go trick-or-treating door to door for candy, while "
        "families carve jack-o'-lanterns, decorate with spooky lights and cobwebs, and go to costume parties, "
        "haunted houses or hayrides. Many towns also hold trunk-or-treat events and parades.",
    ("mothers_day", "gift"):
        "Thoughtful Mother's Day gifts are fresh flowers or a plant, a framed family photo or photo book, a "
        "spa or skincare set, jewelry with the kids' birthstones or initials, her favorite chocolates, or an "
        "experience like brunch or a class together. A handwritten card about what she means to you is the "
        "part she'll keep.",
    ("fathers_day", "gift"):
        "Popular Father's Day gifts are a grill tool set or meat thermometer, a nice wallet or watch, a tool "
        "or gadget for his hobby, golf balls or fishing gear, a good whiskey or craft beer, or an experience "
        "like a ballgame or a round of golf together. A handwritten card or framed photo with the kids makes "
        "it personal.",
    ("valentines", "gift"):
        "Classic Valentine's gifts are flowers (red roses are traditional), good chocolates, jewelry, a framed "
        "photo of the two of you, a handwritten love letter, or an experience like a dinner out, a cooking "
        "class or a weekend away. The most romantic gifts tie into a shared memory or inside joke.",
    ("diwali", "bring"):
        "Bring a box of Indian sweets (mithai) like laddoos or kaju katli, a box of dried fruits and nuts, "
        "a set of diyas or candles, or flowers for the host. Dressing in bright, festive clothes is part of "
        "the fun, and greet everyone with 'Happy Diwali'.",
    ("lunar_new_year", "bring"):
        "Bring a bag of mandarin oranges or tangerines, which stand for good luck, plus a box of sweets, "
        "good tea or a fruit basket, and red envelopes with a little money for the children. Avoid clocks, "
        "sharp objects, and anything in white or black, and greet the hosts with 'Happy New Year'.",
    ("hanukkah", "gift"):
        "Hanukkah gifts are often small ones spread over the eight nights: gelt (chocolate coins), a dreidel, "
        "books, puzzles or art supplies for kids, and candles, a menorah, good olive oil or a donation in "
        "their name for adults. Many families make one night about giving to others.",
    ("st_patricks", "celebrate"):
        "Wear green (or risk a pinch), watch or march in a parade, and gather for Irish food and music: "
        "corned beef and cabbage, soda bread and a pint of Guinness, or green cupcakes for kids. Many cities "
        "dye rivers green, and kids hunt for the gold of a leprechaun.",
    ("st_patricks", "food"):
        "Classic St. Patrick's Day food is corned beef and cabbage, Irish soda bread, shepherd's pie, Irish "
        "stew, colcannon (mashed potatoes with cabbage) and boxty potato pancakes, with green cupcakes, "
        "Irish coffee or a Guinness to finish.",
}

# "Any ideas for ...?" asks: the customs or the games, whichever answers an ideas ask.
for _occ, _asp in (("july_4th", "celebrate"), ("valentines", "celebrate"), ("st_patricks", "celebrate"),
                   ("lunar_new_year", "celebrate"), ("eid", "celebrate"), ("easter", "games")):
    CELLS[(_occ, "ideas")] = CELLS[(_occ, _asp)]
