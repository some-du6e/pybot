"""Repairing gadgets: can I fix it myself (screens, batteries, keyboard keys), what a screen repair costs,
and whether to repair or replace. The answer follows the device named: phone, tablet or laptop.
First aid for a cracked screen stays in troubleshooting.py."""

PHONE = ["phone", "phones", "phone's", "smartphone*", "iphone*", "android", "samsung", "galaxy", "pixel", "cell",
         "cellphone*", "mobile"]
TABLET = ["tablet*", "ipad*", "kindle", "fire tablet*", "galaxy tab*"]
LAPTOP = ["laptop*", "macbook*", "chromebook*", "notebook", "computer*", "pc", "pcs"]
GADGET = PHONE + TABLET + LAPTOP
DIY = ["myself", "my self", "yourself", "on my own", "diy", "do it yourself", "self repair", "fix it at home",
       "repair it at home", "replace it at home", "fix at home", "repair at home", "replace at home",
       "without a repair shop", "without going to a shop", "by hand"]
SCREEN = ["screen", "screens", "display", "glass", "lcd", "oled"]
BROKEN = ["crack*", "broken", "broke", "break", "shatter*", "smash*", "replac*", "fix*", "repair*", "swap*",
          "chang*", "dead pixel*", "lines on"]
NOT_GADGET = ["tv", "tvs", "television*", "car", "cars", "windshield*", "window*", "door*", "shower", "mirror*",
              "table", "tables", "oven", "stove", "cooktop", "fireplace", "frame*", "watch", "watches", "glasses",
              "camera lens*", "screen door*", "window screen*", "protector*"]


def _device(turn):
    if turn.has_any(["tablet", "tablets", "ipad", "ipads", "kindle", "galaxy tab"]):
        return "tablet"
    if turn.has_any(["laptop", "laptops", "macbook", "macbooks", "chromebook", "computer", "notebook", "pc"]):
        return "laptop"
    return "phone"


_HARD = ("hard", "harder", "difficult", "tricky", "complicated")


def _by_device(table, hard=None):
    """The table's answer for the device named. hard: openers for "is it hard to...?" asks, which
    replace the text before the first colon ("Yes, if you're handy:" would read as "yes, it's hard")."""
    def answer(turn, ctx):
        dev = _device(turn)
        text = table[dev]
        if hard and dev in hard and any(w in (turn.focus or "").split() for w in _HARD):
            text = hard[dev] + text[text.index(":"):]
        return text
    return answer


_DIY_SCREEN = {
    "phone": "Yes, if you're patient and handy: iFixit sells kits with the new screen, tools and a step-by-step "
             "guide for most phones, usually $40 to $150 versus $100 to $300 at a shop. Expect an hour or two of "
             "fiddly work, softening the glue with heat and reconnecting tiny ribbon cables. You risk damaging "
             "other parts, losing water resistance and voiding the warranty, so for a new or pricey phone a shop "
             "is safer.",
    "tablet": "It's possible but tricky: tablet glass is thin and glued on, so you heat the edges, pry slowly and "
              "try not to crack the display underneath. iFixit has kits and guides for iPads and Galaxy Tabs, with "
              "parts usually $40 to $150. On a newer iPad, a repair shop or Apple is safer, and AppleCare+ cuts "
              "the fee to $49.",
    "laptop": "Often, yes: on many Windows laptops the display is a separate panel held in by a few screws and one "
              "cable, and a replacement costs about $50 to $150 online if you match the part number on the back "
              "of the old panel. Watch an iFixit or YouTube guide for your model first. MacBooks and touchscreen "
              "laptops are much harder, since the screen is one glued unit, so a repair shop is the better bet.",
}

_DIY_BATTERY = {
    "phone": "Yes, with care: kits from iFixit ($30 to $60) include the battery, tools and a guide, but on most "
             "phones the battery is glued in and the screen or back has to come off first, so allow about an hour. "
             "Never bend or puncture the old battery, since lithium cells can catch fire. The manufacturer or a "
             "repair shop does it for about $50 to $100, often while you wait.",
    "tablet": "It's one of the harder DIY jobs: tablet batteries are glued in behind the screen, so you have to "
              "take the glass off first without cracking it. iFixit sells kits and guides if you want to try. "
              "For an iPad, Apple's battery service or a good repair shop is usually worth the $100 or so.",
    "laptop": "Usually yes: on many Windows laptops it's a few screws on the bottom panel and one connector, about "
              "15 to 30 minutes with a small screwdriver. Buy a battery that matches your exact model number from "
              "the maker or a trusted seller, not the cheapest listing, and unplug the laptop first. MacBooks and "
              "some thin laptops have glued-in batteries that a repair shop or Apple should handle.",
}

_SCREEN_COST = {
    "phone": "A phone screen repair usually costs $100 to $300, with the newest Pro and Ultra models costing up to "
             "about $400 at Apple or Samsung, and independent shops often charging less. AppleCare+ cuts it to "
             "$29, and Samsung Care+ or carrier insurance have similar small fees. A DIY kit runs $40 to $150.",
    "tablet": "An iPad or tablet screen repair usually costs about $100 to $400 depending on the model and shop, and "
              "just $49 with AppleCare+. On an older, cheaper tablet the repair can cost close to a new one, so get "
              "a quote before you commit.",
    "laptop": "A laptop screen replacement usually costs $100 to $300 at a repair shop, more for touchscreens and "
              "high-resolution panels, while a MacBook display costs $400 or more at Apple without AppleCare+ ($99 "
              "with it). If you're handy, many non-touch panels cost $50 to $150 online and swap in with a few "
              "screws.",
}

_FIX_OR_REPLACE = {
    "phone": "Repair it if the fix costs less than about half the price of a new phone and it still gets software "
             "updates: a $150 screen on a two-year-old phone is a good deal. Replace it if it's four or five years "
             "old, no longer gets updates, or the battery and speed are fading too, since you'd soon be paying "
             "again.",
    "tablet": "Repair it if the fix costs less than about half the price of a new tablet and it still gets software "
              "updates. An older tablet with a slow, worn battery is usually better replaced, since a new basic "
              "iPad or Galaxy Tab costs little more than a big repair.",
    "laptop": "Repair it if the fix costs less than about half the price of a new laptop and it still gets updates: "
              "a new battery, charger, keyboard or SSD is usually money well spent. Replace it if it's over five or "
              "six years old, too slow for what you do, or needs a new screen or motherboard, which can cost almost "
              "as much as a new machine.",
}

ENTRIES = [
    {"id": "technology.repair.diy_screen",
     "any": DIY,
     "also": [SCREEN, BROKEN, GADGET],
     "not": NOT_GADGET,
     "answers": [_by_device(_DIY_SCREEN, {"phone": "It's doable but fiddly",
                                          "laptop": "On many laptops it's easier than it looks"})]},
    {"id": "technology.repair.diy_battery",
     "any": DIY,
     "also": [["battery", "batteries"], ["replac*", "chang*", "swap*", "new", "fix*", "install*", "put in"], GADGET],
     "not": ["car", "cars", "watch", "watches", "smoke detector*", "remote*", "key fob*", "fob", "scale", "toy*",
             "ebike*", "e bike*", "scooter*"],
     "answers": [_by_device(_DIY_BATTERY, {"phone": "It's doable with care", "laptop": "Usually not"})]},
    {"id": "technology.repair.screen_cost",
     "any": ["how much does it cost", "how much would it cost", "how much will it cost", "how much is it to",
             "how much to fix", "how much to repair", "how much to replace", "cost to fix", "cost to repair",
             "cost to replace", "price to fix", "price to repair", "repair cost*", "how expensive", "cost of fixing",
             "cost of repairing", "cost of replacing", "screen replacement cost*", "screen repair cost*"],
     "also": [SCREEN, GADGET],
     "not": NOT_GADGET,
     "answers": [_by_device(_SCREEN_COST)]},
    {"id": "technology.repair.fix_or_replace",
     "any": ["worth fixing", "worth repairing", "worth it to fix", "worth it to repair", "worth getting it fixed",
             "worth the repair", "fix or replace", "repair or replace", "replace or repair", "replace or fix",
             "fix it or buy", "repair it or buy", "fix it or get", "repair it or get", "or buy a new one",
             "or just buy a new", "or get a new one", "or should i buy a new", "or should i get a new"],
     "also": [GADGET],
     "not": NOT_GADGET + ["upgrade my plan"],
     "answers": [_by_device(_FIX_OR_REPLACE)]},
    {"id": "technology.repair.keyboard_key",
     "any": ["broken key", "broken keys", "key fell off", "key came off", "key popped off", "keys fell off",
             "keys came off", "missing key", "key is stuck", "keys are stuck", "sticky key*", "stuck key*",
             "key does not work", "keys do not work", "key is not working", "keys are not working",
             "key not working", "keys not working", "keyboard key*", "key cap*", "keycap*"],
     "also": [["laptop*", "keyboard*", "macbook*", "computer*", "chromebook*", "pc"]],
     "not": ["piano", "music*", "car", "house", "door", "lock*", "key fob*", "fob", "shortcut*", "midi"],
     "answers": ["Usually, yes. If a key popped off, line it up and press firmly until it clicks; if its little "
                 "plastic clip broke, a replacement key for your exact model costs a few dollars online. For sticky "
                 "or dead keys, shut the laptop down, tilt it and blow compressed air under the keys, then wipe "
                 "around them with isopropyl alcohol on a swab. If many keys fail at once, the keyboard itself needs "
                 "replacing, a job for a repair shop on most laptops."]},
]
