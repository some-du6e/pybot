"""Gear sizes: "What size basketball does a 10 year old need?", "How heavy should a bowling ball
be?", "What size bike frame do I need?", "How do I pick a surfboard?". Each entry extends the
sport with the same id (no "names": see pybot/modules/sports.py) with a `size` cell, or an
`equipment` cell where the sport had none; a sport without a size cell falls back to equipment."""

SPORTS = [
    {"id": "basketball",
     "size": "Basketballs come in size 7 (29.5 inches around) for men and boys 15 and up, size 6 (28.5 inches) for "
             "women and boys 12 to 14, size 5 (27.5 inches) for kids 9 to 11, and size 4 or smaller for younger "
             "children. Youth leagues usually say which size they use."},
    {"id": "bowling",
     "size": "Pick a ball about 10% of your body weight, up to the 16-pound maximum: most adult men bowl with 14 to 16 "
             "pounds, most women 12 to 14 and kids 6 to 10. The right one is the heaviest you can swing smoothly for a "
             "whole game, with finger holes that let your thumb slip out cleanly."},
    {"id": "cycling",
     "aka": ["bike frame", "bike frames", "bicycle frame", "bicycle frames", "bike size", "bike sizes", "bike sizing"],
     "size": "Frame size goes mainly by your height: road bikes run roughly 47 to 50 cm for 5'0\" to 5'3\", 50 to 53 cm "
             "up to 5'6\", 53 to 55 cm up to 5'9\", 55 to 57 cm up to 6'0\" and 58 cm or more above that, while mountain "
             "and hybrid bikes use S, M and L charts. Test-ride, make sure you can stand over the top tube, and have a "
             "shop set the saddle height."},
    {"id": "surfing",
     "size": "Beginners do best on a soft-top foam board about 8 to 9 feet long, longer if you're heavier, since length "
             "and volume make it stable and easy to paddle; a common rule is 2 to 3 feet taller than you. Move to a "
             "shorter fiberglass board once you're catching waves consistently."},
    {"id": "volleyball",
     "size": "Indoor volleyballs are size 5, about 65 to 67 cm around and 260 to 280 grams; kids under 12 often use a "
             "lighter youth ball of the same size. Beach volleyballs are the same size but softer and slightly "
             "heavier-feeling."},
    {"id": "american_football",
     "size": "Footballs come in sizes by age: pee wee for about ages 6 to 9, junior for 9 to 12, youth for 12 to 14, "
             "and the official full size from 14 up, used in high school, college and the NFL."},
    {"id": "golf",
     "size": "Standard-length clubs fit golfers from about 5'9\" to 6'0\"; taller or shorter players often need clubs "
             "about half an inch longer or shorter, and kids' sets are sized by height. A fitting at a golf shop checks "
             "length, lie angle and shaft flex, which matters more than the brand."},
    {"id": "skateboarding",
     "size": "Most adults ride decks 8 to 8.5 inches wide: go narrower (7.5 to 8) for technical street tricks or "
             "smaller feet, and wider (8.5 and up) for ramps, pools and cruising. Kids under about 10 usually ride 7 to "
             "7.5 inch decks."},
    {"id": "snowboarding",
     "size": "A beginner snowboard should stand somewhere between your chin and nose, a little longer if you're heavy, "
             "and your boots shouldn't hang far over the edges. The maker's weight chart is more accurate than height "
             "alone."},
    {"id": "baseball",
     "equipment": "A beginner needs a glove, a bat sized to their height and league rules, a batting helmet, cleats and "
                  "a few baseballs; catchers add a mask, chest protector and shin guards. Infielders like smaller gloves, "
                  "11 to 11.75 inches, for quick transfers, outfielders 12 to 12.75 inches, and kids' gloves run 9 to 11 "
                  "inches."},
]
