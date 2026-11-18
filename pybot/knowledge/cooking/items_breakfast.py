"""Breakfast staples and wraps by aspect, for modules/cook_items.py (layout in that module's docstring):
waffles, oatmeal and overnight oats, tortillas, and fresh juice (freezing and making it ahead only, so
how long juice keeps stays with food.keeps.juice)."""

ITEMS = [
    {"id": "waffles", "keys": "waffle waffles", "dish": True,
     "names": [r"(belgian |homemade |frozen |eggo )?waffles?"],
     "not": [r"waffle (knit|weave|stitch|pattern|towels?|shirts?|fries|cones?)", r"waffl(e|es|ing) (on|about)"],
     "words": "batter iron maker toaster",
     "freeze": "Waffles freeze very well for up to 3 months: cool them on a wire rack so they don't steam, freeze "
               "them in a single layer on a tray for an hour, then bag them. Reheat them straight from frozen in "
               "the toaster or a 375 F (190 C) oven for 5 to 10 minutes, and they come back crisp.",
     "reheat": "Reheat waffles in the toaster or straight on the rack of a 375 F (190 C) oven for 5 to 10 minutes "
               "until crisp again. The microwave works in a pinch but leaves them soft and chewy.",
     "store": "Cooked waffles keep 3 to 4 days in the fridge in a sealed bag, or 3 months in the freezer. Let them "
              "cool on a wire rack first, since stacking them warm traps steam and turns them soggy.",
     "ahead": "Make the batter the night before and keep it covered in the fridge, then stir it gently before "
              "cooking; yeasted batters taste even better after a night. Or cook a whole batch on the weekend, "
              "freeze it and toast the waffles on busy mornings.",
     "ingredients": "Basic waffles need 2 cups (250 g) of flour, 1 tablespoon of sugar, 1 tablespoon of baking "
                    "powder, 1/2 teaspoon of salt, 2 eggs, 1 3/4 cups (420 ml) of milk and 1/2 cup (115 g) of melted "
                    "butter or oil. Whisk the wet and dry ingredients separately, then stir them together just until "
                    "combined; the fat is what makes them crisp.",
     "toppings": "Butter and maple syrup are the classic, and fresh berries with whipped cream, sliced banana with "
                 "peanut butter or Nutella, and warm fruit compote are all favorites. For a savory plate, try fried "
                 "chicken with hot honey, or a fried egg with bacon.",
     "time": "Cook each waffle in a fully preheated iron for about 3 to 5 minutes, until the steam coming out of it "
             "slows to almost nothing and it's deep golden. Lifting the lid early tears it in half.",
     "done": "A waffle is done when the steam from the iron slows to almost nothing and it's deep golden, usually "
             "after 3 to 5 minutes. If the lid sticks when you lift it gently, give it another minute."},

    {"id": "oatmeal", "keys": "oatmeal oatmeals oats porridge", "dish": True,
     "names": [r"(overnight |steel cut |rolled |instant |old fashioned |quick )?oats", r"oatmeals?", r"porridge"],
     "not": [r"oat ?milk", r"oatmeal (cookies?|bars?|bath|soap|raisin)", r"oats? (flour|bars?)", r"wild oats",
             r"(horses?|goldilocks)"],
     "words": "overnight jar jars milk",
     "keeps": [(r"overnight",
                "Overnight oats keep 3 to 5 days in sealed jars in the fridge, so you can make several at once. Add "
                "fresh fruit, nuts and crunchy toppings the morning you eat them so they don't go soft."),
               ("", "Cooked oatmeal keeps 4 to 5 days in a sealed container in the fridge; it sets firm, so loosen "
                    "it with a splash of milk when you reheat it. Dry oats last 1 to 2 years in an airtight "
                    "container in a cool pantry.")],
     "freeze": "Cooked oatmeal freezes well for up to 3 months: portion it into a muffin tin or small containers, "
               "freeze it, then reheat a portion in the microwave with a splash of milk, stirring halfway. Overnight "
               "oats can be frozen too, but the fruit turns soft when they thaw.",
     "reheat": "Reheat oatmeal in the microwave or a small pan with a splash of milk or water, stirring every 30 "
               "seconds, since it thickens a lot in the fridge. Overnight oats can be eaten cold or warmed for a "
               "minute.",
     "ahead": "Overnight oats are the easiest make-ahead breakfast: stir 1/2 cup of rolled oats with 1/2 cup of milk, "
              "1/4 cup of yogurt and a spoon of chia seeds in a jar, and they're ready after a night in the fridge "
              "and keep 3 to 5 days. A pot of steel-cut oats or a pan of baked oatmeal also reheats well all week.",
     "texture": [(r"gluey|gummy|mushy|sticky|slimy|creamy|creamier|thick|lumpy|stodgy|bland|boring",
                  "For creamy oatmeal that isn't gluey, use rolled oats at 1 part oats to 2 parts liquid, about half "
                  "of it milk, bring the liquid to a simmer before stirring in the oats, cook about 5 minutes, and "
                  "add a pinch of salt. Take it off the heat while it still looks a little loose; it thickens as it "
                  "stands.")],
     "toppings": "Good oatmeal toppings are sliced banana with peanut butter, berries with honey, apple with cinnamon "
                 "and walnuts, or a spoon of Greek yogurt and chia seeds for extra protein. For savory oats, top them "
                 "with a fried egg, cheese and scallions.",
     "amount": "Use 1 part rolled oats to 2 parts liquid, so 1/2 cup (45 g) of oats to 1 cup (240 ml) of water or "
               "milk makes one serving. Steel-cut oats need about 1 part to 3 or 4, and quick oats about 1 to 1 1/2.",
     "time": [(r"microwav\w*", "Microwave 1/2 cup of rolled oats with 1 cup of water or milk in a large bowl for 2 to "
                               "3 minutes, stirring once, and let it stand a minute; quick oats need about 1 1/2 "
                               "minutes."),
              ("", "Rolled oats take about 5 minutes at a simmer, steel-cut oats 20 to 30 minutes, and quick oats 1 to "
                   "2 minutes. Overnight oats need at least 6 hours in the fridge, so make them the evening "
                   "before.")]},

    {"id": "tortillas", "keys": "tortilla tortillas", "dish": False,
     "names": [r"(corn |flour |wheat |whole wheat |homemade |store bought )?tortillas?"],
     "not": [r"tortilla (chips?|soup|espanola|de patatas)", r"spanish tortillas?", r"potato tortillas?"],
     "words": "tacos taco burritos burrito quesadillas quesadilla enchiladas wraps wrap corn flour fold roll",
     "reheat": "Warm tortillas one at a time in a hot, dry skillet for 30 to 60 seconds a side, until soft and lightly "
               "spotted, then stack them in a clean towel so they steam each other soft. In the microwave, wrap a "
               "stack in a damp paper towel and heat it 30 to 45 seconds. Flour tortillas need only 15 to 20 "
               "seconds a side.",
     "texture": [(r"crack\w*|break\w*|tear\w*|fall\w* apart|falling apart|stiff|hard|dry|crumbl\w*|split\w*",
                  "Corn tortillas crack when they're cold or dry. Warm them first, in a hot dry skillet for 30 to 60 "
                  "seconds a side or wrapped in a damp paper towel in the microwave, and keep them in a towel until "
                  "you fill them. For juicy fillings, double them up the way taquerias do.")],
     "store": "Keep opened store-bought tortillas sealed in their bag: about a week in the pantry, or 2 to 3 weeks in "
              "the fridge for corn tortillas. Homemade ones keep 2 to 3 days. Warm them before using, since cold "
              "tortillas crack.",
     "freeze": "Tortillas freeze well for up to 6 months: put parchment between them so they come apart, seal them in "
               "a freezer bag, and thaw them in the fridge or wrapped in a damp towel in the microwave.",
     "use": [(r"tacos?|corn|flour",
              "Corn tortillas are the traditional pick for street-style tacos like carnitas, al pastor and fish: "
              "they're small, earthy and gluten-free, and taquerias double them up. Flour tortillas are softer and "
              "sturdier, so they're better for burritos, quesadillas, fajitas and Tex-Mex tacos.")]},

    {"id": "juice", "keys": "juice juices", "dish": True,
     "names": [r"(fresh |freshly squeezed |fresh squeezed |homemade |orange |apple |green |carrot |lemon |lime |"
               r"grapefruit |pineapple |beet |celery |cold pressed )?juices?"],
     "not": [r"juicers?", r"(lemon|lime) juice (in|on|for) (my |the |your )?(hair|skin|face)", r"pickle juice",
             r"(clam|tomato) juice", r"juice (box|boxes|cleanse|cleanses|fast|wrld)", r"(meat|pan|chicken|steak) juices",
             r"cranberry juice (for|and) (uti|bladder)"],
     "words": "squeezed pressed batch glass bottle bottles jar jars",
     "freeze": "Yes, fresh juice freezes well for up to 6 months. Leave an inch (2 to 3 cm) of space at the top of "
               "the jar for it to expand, or freeze it in ice cube trays to drop into smoothies. Thaw it in the "
               "fridge and shake it well, since it separates; it loses a little vitamin C but tastes nearly fresh.",
     "ahead": "Fresh juice is best within a day. If you make it the night before, fill a glass jar to the very top so "
              "there's little air, seal it and keep it cold; a squeeze of lemon slows browning. Citrus juice holds "
              "up best, while green and apple juice lose flavor fastest."},
]
