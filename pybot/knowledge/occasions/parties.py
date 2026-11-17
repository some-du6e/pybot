"""Party aspects (games, decorations, food, gifts) for showers, milestones, graduations,
retirements, engagements and condolences. Ways to plan or celebrate them are family.celebrate."""

CELLS = {
    ("baby_shower", "games"):
        "Popular baby shower games are guess the baby food, baby photo match (guess which guest is in each "
        "baby picture), measure mom's belly with string, the price is right with baby items, a diaper raffle, "
        "and don't say 'baby' with clothespins. Two or three short games with small prizes like candles or "
        "chocolates are plenty.",
    ("baby_shower", "decor"):
        "Pick a color palette and a simple theme, like 'oh baby', little bear or a floral garden, then add a "
        "balloon garland, a 'welcome baby' banner, a diaper cake as the centerpiece, fresh flowers on the "
        "tables and a photo backdrop. Baby photos of the parents-to-be make it personal.",
    ("baby_shower", "food"):
        "Brunch or finger food works best: mini sandwiches, a fruit platter, veggies and dip, quiche or egg "
        "bites, a cheese board, sausage rolls and cupcakes, with lemonade or a mocktail punch. Skip raw fish, "
        "unpasteurized cheese and boozy drinks so the mom-to-be can enjoy everything.",
    ("bridal_shower", "games"):
        "Crowd favorites are a how-well-do-you-know-the-bride quiz, toilet paper wedding dresses in teams, "
        "bridal bingo while she opens gifts, he said, she said, and a scavenger hunt for things in guests' "
        "purses. Keep it to two or three games of about 15 minutes, with small prizes.",
    ("bridal_shower", "decor"):
        "Use the wedding colors with a theme like a garden party or brunch and bubbly: fresh flowers or "
        "greenery on the tables, a balloon garland, a 'Bride to Be' banner, a photo wall of the couple and "
        "pretty table settings. A mimosa bar doubles as decoration.",
    ("bridal_shower", "food"):
        "Most bridal showers are a brunch or afternoon tea: mini quiches, finger sandwiches, a fruit or "
        "grazing board, a big salad, macarons and cupcakes, plus a mimosa bar or sparkling punch. Plan on "
        "five or six bites per guest for an afternoon party.",
    ("bridal_shower", "gift"):
        "Buy from the registry if there is one, usually a mid-priced item like kitchen tools, linens or "
        "serving pieces, around $50 to $75. Off-registry favorites are a personalized cutting board, a recipe "
        "book of family favorites, a robe or a pretty set of glasses for the new home.",
    ("milestone_birthday", "games"):
        "For a {n}th, try baby-photo 'guess who' with pictures of the guest of honor, trivia about the year "
        "they were born, a how-well-do-you-know-them quiz, a memory jar of notes, and name-that-tune with hits "
        "from their teens. A photo booth with props keeps everyone laughing.",
    ("milestone_birthday", "decor"):
        "Build it around the number: gold or black-and-gold balloons with big {n} number balloons, a 'Cheers "
        "to {n} Years' banner, a photo timeline of the guest of honor through the decades, flowers and photos "
        "as centerpieces, and string lights. A theme from the decade they were born ties it together.",
    ("milestone_birthday", "food"):
        "Keep it easy to mingle with a buffet or grazing table: sliders, a taco or pasta bar, a cheese and "
        "charcuterie board, skewers and a big salad, then their favorite cake or a dessert table. A signature "
        "cocktail named after the guest of honor adds a personal touch.",
    ("graduation", "games"):
        "Graduation party favorites are a baby-photo-to-cap-and-gown board, a 'where will they be in 10 years' "
        "prediction card, trivia about the graduate, advice cards for guests to fill out, a photo booth with "
        "grad props, and lawn games like cornhole in the school colors.",
    ("graduation", "decor"):
        "Decorate in the school colors: balloon garlands, streamers, a 'Congrats Grad' banner, a photo board "
        "of the graduate from kindergarten to now, mini caps and diplomas or 'class of' confetti on the "
        "tables, and a photo backdrop with props. Their jersey, awards or art add a personal touch.",
    ("graduation", "food"):
        "Graduation parties are usually casual and buffet-style: a taco, nacho or slider bar, pulled pork "
        "sandwiches, pasta salad, fruit and veggie trays, chips and dip, and a sheet cake or cupcakes in the "
        "school colors. Guests come and go, so pick food that holds well at room temperature.",
    ("retirement", "games"):
        "Fun retirement party activities are trivia about the retiree's career, a this-is-your-life "
        "slideshow, a memory jar or advice cards for retirement, short speeches or a gentle roast, "
        "retirement bingo with squares like 'naps' and 'golf', and a bucket-list board where guests add ideas.",
    ("retirement", "decor"):
        "Theme it around what comes next, like travel, golf, gardening or the beach, with a 'Happy Retirement' "
        "banner, balloons, a photo timeline of their career and centerpieces from their hobby. A memory board "
        "where guests write notes doubles as decoration and a keepsake.",
    ("engagement", "gift"):
        "Engagement gifts are optional and modest, often $25 to $50: champagne with engraved flutes, a "
        "wedding planner book, a framed photo of the couple, matching mugs, or an experience like a dinner "
        "out. If the engagement party has a registry, pick from that.",
    ("engagement", "celebrate"):
        "Popular ways are an engagement party with family and friends, a dinner where the two families meet, "
        "an engagement photo shoot, or a toast at a favorite restaurant. Traditionally the bride's parents "
        "host the party, but anyone close can, usually within a few months of the proposal.",
    ("sympathy", "gift"):
        "Thoughtful sympathy gifts are flowers or a plant, a meal or a food delivery gift card, a memorial "
        "candle, a framed photo or memory book of the person, or a donation to a charity they cared about. "
        "Practical help, like walking their dog or running errands, often means the most.",
    ("get_well", "gift"):
        "Good get-well gifts are cozy socks or a soft blanket, a book, puzzle book or audiobook, lip balm and "
        "hand cream (hospitals are dry), a long phone charger, healthy snacks, or a meal for their family. "
        "Check before sending flowers, since some hospital wards don't allow them.",
    ("housewarming", "food"):
        "Keep it casual and easy: a grazing board with cheese, crackers and fruit, a trio of dips, sliders or "
        "a taco bar, pizza from a local favorite, and brownies or cupcakes, plus a cooler of drinks. Guests "
        "drop in over a few hours, so pick food that sits well at room temperature.",
    ("kids_birthday", "food"):
        "Keep it simple and kid-friendly: pizza, mini sandwiches or hot dogs, chicken nuggets, fruit skewers, "
        "veggie sticks with dip, popcorn and chips, then cake or cupcakes, with juice boxes and water. Serve "
        "food about an hour in, after the first games, and ask parents about allergies.",
    ("kids_birthday", "decor"):
        "Pick one theme they love, like dinosaurs, unicorns, superheroes or space, and carry it through the "
        "balloons, a banner with their name, themed plates and tablecloth, and a matching cake. A balloon "
        "arch by the door and a photo spot with props make the biggest splash for the least money.",
    ("kids_birthday", "favors"):
        "Kids love simple party favors: bubbles, stickers, glow sticks, mini play-dough, bouncy balls, "
        "crayons and a coloring book, or a small toy that fits the theme. One nicer item, like a book, a kite "
        "or a seed kit, often beats a bag of plastic trinkets and candy.",
    ("baby_shower", "favors"):
        "Popular baby shower favors are mini succulents, candles, little jars of honey ('sweet as can be'), "
        "cookies iced like onesies, seed packets ('watch me grow') and mini hand creams. Budget about $2 to "
        "$5 a guest, and set them by the door so people grab one on the way out.",
    ("baby_shower", "celebrate"):
        "Most baby showers are a brunch or afternoon party, 4 to 8 weeks before the due date: guests mingle "
        "over finger food, play two or three games like guess the baby food or baby photo match, write "
        "advice cards for the parents, and watch the mom-to-be open gifts, often from her registry.",
    ("wedding", "etiquette"):
        "The golden rule for guests is to bring only the people named on the invitation, so no kids or "
        "plus-one unless they're listed. Beyond that, RSVP by the deadline, skip white and anything that "
        "upstages the couple, arrive 15 to 30 minutes early, keep your phone away during the ceremony, and "
        "send a gift within a few months.",
    ("wedding", "rsvp"):
        "Reply by the date on the invitation in the way it asks: mail back the reply card, use the wedding "
        "website, or call or text if that's what they list. Include the names of everyone attending (only "
        "those invited) and your meal choice if asked. If you can't go, decline promptly with a short, warm "
        "note.",
    ("wedding", "timeline"):
        "Most couples plan 12 to 18 months ahead: book the venue and photographer first, send save-the-dates "
        "6 to 8 months before (8 to 12 for a destination wedding), and mail invitations 6 to 8 weeks before, "
        "with the RSVP deadline 3 to 4 weeks before the day.",
    ("bridal_shower", "etiquette"):
        "Yes, if you go to both, it's customary to give two gifts: a smaller one at the shower, often $25 to "
        "$75 from the registry, and your main wedding gift. Only people invited to the wedding should be "
        "invited to the shower, and guests don't usually bring a plus-one.",
}
