"""Gaming hardware: consoles, handhelds, building a PC, keyboards, mice and webcams.
Format: docs/technology.md."""

IGNORE = ["console table", "console tables", "control panel", "game controller app"]

DEVICES = [
    {"id": "console",
     "types": ["There are home consoles that plug into a TV, the PlayStation 5 and Xbox Series X and S; hybrids like the"
                " Nintendo Switch 2 and Switch that play on the TV or in your hands; handheld gaming PCs such as the "
                "Steam Deck, ROG Ally and Lenovo Legion Go; and retro mini consoles preloaded with classic games. Cloud "
                "gaming services let you play without a console at all."],
     "names": ["game console", "gaming console", "video game console", "console", "playstation", "playstation 5",
               "ps5", "ps4", "xbox", "xbox series x", "xbox series s", "nintendo switch", "switch 2",
               "nintendo switch 2", "nintendo", "steam deck", "handheld console", "gaming handheld"],
     "not": ["console him", "console her", "console them", "console someone", "console a friend", "console my",
             "center console", "car console"],
     "popular": ["The big three are Sony's PlayStation 5 (the best exclusives, like God of War and Spider-Man), "
                 "Microsoft's Xbox Series X and cheaper Series S (great value with Game Pass), and Nintendo's "
                 "Switch 2, a handheld-and-TV hybrid with Mario and Zelda that also plays most Switch games. The "
                 "Steam Deck is the favorite handheld for playing PC games."],
     "choose": ["Choose by the games and friends you want to play with: PlayStation 5 for blockbuster exclusives, "
                "Xbox Series X or S if you want Game Pass's big library for a monthly fee, and Nintendo Switch 2 for "
                "family-friendly Mario, Zelda and Pokemon games you can play on the TV or on the go. For young kids, "
                "the Switch is usually the easiest pick."],
     "about": ["A game console is a computer built just for gaming that plugs into your TV: you buy games on disc "
               "or download them, and play with a controller, online or with friends on the couch. The main ones "
               "are PlayStation 5, Xbox Series X|S and the Nintendo Switch 2, which also works as a handheld."],
     "tips": ["Have fun with it! Run the system update first, set up parental controls and spending limits in the "
              "family app if kids will play, and turn on two-step verification for the account. A subscription "
              "like PlayStation Plus, Game Pass or Nintendo Switch Online adds online play and a library of games."]},
    {"id": "build_pc",
     "names": ["custom pc", "pc build", "own pc", "own computer", "own gaming pc"],
     "about": ["Building your own PC is like adult Lego: you pick a case, motherboard, processor (CPU), graphics card "
               "(GPU), RAM, SSD and power supply, then screw and plug them together in an afternoon. Use PCPartPicker "
               "to check compatibility and prices, and follow a build guide video step by step; it usually costs "
               "less than a prebuilt PC with the same parts."]},
    {"id": "webcam",
     "names": ["webcam", "web cam", "web camera", "usb camera", "streaming camera"],
     "popular": ["The Logitech C920 is the classic reliable webcam for clear 1080p video calls, and the Logitech "
                 "Brio, Anker PowerConf C200 and Razer Kiyo Pro are good upgrades with better low-light performance. "
                 "Good lighting from a window or a small lamp in front of you improves the picture more than a "
                 "pricier camera."]},
    {"id": "keyboard_mouse",
     "names": ["computer keyboard", "mechanical keyboard", "wireless keyboard", "gaming keyboard",
               "ergonomic keyboard", "keyboard and mouse", "computer mouse", "wireless mouse", "gaming mouse",
               "ergonomic mouse", "trackball"],
     "not": ["piano", "lessons", "musical", "music"],
     "popular": ["For everyday work, Logitech's MX Keys keyboard and MX Master mouse are favorites for comfort and "
                 "switching between computers. Gamers like Logitech G, Razer and Corsair, and mechanical keyboards "
                 "from Keychron are popular for their satisfying typing feel. For wrist pain, try a vertical mouse "
                 "like the Logitech Lift or a split ergonomic keyboard."]},
]

PAIRS = [
    {"id": "gaming.console_vs_pc",
     "a": ["@console", "console", "consoles"], "b": ["pc", "pcs", "gaming pc", "computer", "gaming computer", "gaming laptop"],
     "answers": ["A console is cheaper up front, plugs straight into your TV and just works, with great exclusives and "
                 "easy couch multiplayer. A gaming PC costs more, often twice as much, but it's more powerful and "
                 "upgradable, games are often cheaper in Steam sales, and it doubles as a computer for work and mods. "
                 "Pick a console for simplicity, a PC for flexibility and top performance."]},
    {"id": "gaming.playstation_vs_xbox",
     "a": ["playstation", "ps5", "ps4", "sony"], "b": ["xbox", "series x", "series s", "microsoft"],
     "answers": ["PlayStation 5 has the stronger exclusive games, like God of War, Spider-Man and Gran Turismo, and "
                 "is the console most of your friends probably own. Xbox Series X|S has Game Pass, a monthly "
                 "subscription with hundreds of games including new Microsoft releases, and the Series S is the "
                 "cheapest way into current games. Both play most big multiplatform titles."]},
    {"id": "gaming.switch_vs_others",
     "a": ["switch", "nintendo", "switch 2"], "b": ["playstation", "ps5", "xbox", "steam deck"],
     "also": [["@console", "console", "consoles", "gaming", "games", "nintendo"]],
     "answers": ["The Nintendo Switch 2 is a hybrid you can play on the TV or as a handheld, with family-friendly "
                 "exclusives like Mario, Zelda and Pokemon. PlayStation 5 and Xbox Series X are more powerful, with "
                 "better graphics and more mature blockbusters and shooters, but they only play on a TV. Many "
                 "families pair a Switch for the kids with a PS5 or PC for older players."]},
]

FACETS = [
    {"id": "gaming.console_kids",
     "any": ["kid", "kids", "child", "children", "son", "daughter", "family", "year old", "grandkids", "toddler"],
     "also": [["@console"]],
     "intent": ["popular", "choose", "about"],
     "answers": ["For kids, the Nintendo Switch 2 is usually the best pick: lots of family-friendly games like Mario "
                 "Kart and Animal Crossing, local multiplayer, and it works on the TV or as a handheld. Set it up with "
                 "the free Nintendo Switch Parental Controls app to limit play time and spending; on PlayStation or "
                 "Xbox, the family settings do the same."]},
    {"id": "gaming.build_pc",
     "any": ["build a pc", "build my own pc", "build a computer", "build my own computer", "build a gaming pc",
             "building a pc", "building my own pc", "building a computer", "building a gaming pc", "pc building",
             "build my first pc", "building my first pc", "build a gaming computer"],
     "answers": ["To build a PC, pick a case, motherboard, processor (CPU), graphics card (GPU), RAM, SSD and power "
                 "supply, then check that they fit together on PCPartPicker. For a solid gaming build, aim for a "
                 "Ryzen 5 or Core i5, 16 to 32 GB of RAM, a 1 TB NVMe SSD and an RTX 60-class card, and follow a "
                 "step-by-step build video; it usually takes an afternoon."]},
]
