"""Laptop brands: what each maker is known for, brand-vs-brand asks and which brand is most reliable.

    "What's the difference between Dell and HP?"     "Is Acer a good laptop brand?"
    "Lenovo or Asus for a work laptop?"              "Which laptop brand is the most reliable?"
    "What is Lenovo known for?"                      "I'm not sure which brand of laptop to choose."

Two brands with a comparison cue get both makers' strengths and who each suits (0.84, above the
device and compare pairs at 0.82); one brand with a quality ask ("good", "reliable", "known for",
"worth it") gets a verdict and what the brand is known for (0.78); a laptop brand ask that names
no brand gets the reliability or best-brand overview (0.8, above laptop.popular at 0.74).

The brand must be about a computer: the message names a laptop or PC, a product line (ThinkPad,
XPS, MacBook), or a maker that only sells computers (Dell, Lenovo, Acer, Asus, MSI). Printers,
phones, TVs, troubleshooting and the companies as employers or stocks are left to other modules.
"""

import re

from ..core.types import Candidate

PAIR_SCORE = 0.84
RANK_SCORE = 0.8
ONE_SCORE = 0.78

# key: (display name, aliases, short blurb for pairs, long blurb, verdict, pick)
_BRANDS = (
    ("dell", "Dell", ("dell", "dells", "xps", "inspiron", "inspirons", "latitude laptop", "dell latitude"),
     "Dell is known for dependable business laptops (Latitude), the premium XPS and good support",
     "Dell covers every budget, from Inspiron everyday laptops to the premium XPS with sharp screens and slim "
     "aluminum builds, and its Latitude business line and warranty options have a good reputation for support",
     "Yes, Dell is a solid, reliable choice.", "Dell for a work laptop or strong support"),
    ("hp", "HP", ("hp", "hewlett packard", "elitebook", "elitebooks", "probook", "spectre", "pavilion laptop",
                  "hp pavilion", "hp envy", "envy x360", "omen laptop", "hp omen", "victus"),
     "HP has a wider consumer range, with stylish Envy and Spectre 2-in-1s and cheap everyday models",
     "HP has the widest consumer range, from cheap everyday models and the Pavilion to the stylish Envy and Spectre "
     "x360 2-in-1s, plus EliteBook for business and Omen and Victus for gaming",
     "Yes, HP makes good laptops, especially its mid-range and premium lines.", "HP for style and touchscreen 2-in-1s"),
    ("lenovo", "Lenovo", ("lenovo", "lenovos", "thinkpad", "thinkpads", "ideapad", "ideapads", "yoga laptop",
                          "lenovo yoga", "legion laptop", "lenovo legion"),
     "Lenovo is known for ThinkPads with the best keyboards and tough builds, and for good value",
     "Lenovo, the world's biggest PC maker, is best known for ThinkPads, with the best keyboards and tough, "
     "easy-to-repair builds, plus flexible Yoga 2-in-1s, budget IdeaPads and Legion gaming laptops at fair prices",
     "Yes, Lenovo is one of the most dependable laptop brands.", "Lenovo for the best keyboard and value"),
    ("asus", "Asus", ("asus", "zenbook", "zenbooks", "vivobook", "vivobooks", "rog", "asus rog", "asus tuf",
                      "tuf gaming", "republic of gamers"),
     "Asus gives you more power for the money, from thin Zenbooks to ROG gaming laptops",
     "Asus packs a lot of power into the price, with thin Zenbooks (often with OLED screens), budget Vivobooks "
     "and ROG and TUF gaming laptops, though its customer support has a weaker reputation",
     "Yes, Asus makes good laptops, especially for the price.", "Asus for the most performance per dollar"),
    ("acer", "Acer", ("acer", "acer aspire", "acer swift", "acer nitro", "predator laptop", "acer predator"),
     "Acer is the budget pick, with cheap Aspires, Swifts and Chromebooks but more basic build quality",
     "Acer focuses on low prices: its Aspire and Swift laptops and Chromebooks cover everyday use cheaply, and "
     "Nitro and Predator are its gaming lines, though the build quality is more basic",
     "Acer is a good budget brand: fine for everyday use, but less sturdy than pricier makes.",
     "Acer for the lowest price"),
    ("apple", "Apple", ("apple", "macbook", "macbooks", "macbook air", "macbook pro", "mac", "macs"),
     "Apple's MacBooks have the best build quality, battery life and resale value, but cost more and run macOS",
     "Apple's MacBook Air and Pro have excellent build quality, all-day battery life from Apple's own M-series "
     "chips, long software support and strong resale value, but they cost more and can't be upgraded later",
     "Yes, Apple's MacBooks are among the most reliable laptops you can buy.",
     "a MacBook for battery life and build quality, especially if you have an iPhone"),
    ("microsoft", "Microsoft", ("microsoft", "surface laptop", "surface laptops", "surface pro", "surface book",
                                "microsoft surface"),
     "Microsoft's Surface laptops have premium designs and great touchscreens, but are pricey and short on ports",
     "Microsoft's Surface Laptop and Surface Pro 2-in-1 have premium designs, sharp touchscreens and a clean "
     "Windows setup with no extra bloatware, but they're pricey and light on ports",
     "Yes, Surface laptops are well made, if pricey.", "a Surface for a premium touchscreen Windows machine"),
    ("samsung", "Samsung", ("samsung", "galaxy book", "galaxy books"),
     "Samsung's Galaxy Books are thin, with bright OLED screens, and pair well with Galaxy phones",
     "Samsung's Galaxy Book laptops are thin and light, with bright OLED screens, and work smoothly with Galaxy "
     "phones and tablets",
     "Yes, Samsung's laptops are well made, though less common than its phones.", "Samsung if you have a Galaxy phone"),
    ("msi", "MSI", ("msi",),
     "MSI is mainly about gaming, with powerful graphics and cooling in heavier bodies",
     "MSI focuses on gaming and creator laptops, with powerful graphics cards and strong cooling, though many are "
     "heavy and loud under load",
     "Yes, MSI is a respected gaming brand.", "MSI for gaming performance"),
    ("razer", "Razer", ("razer", "razer blade"),
     "Razer makes sleek, premium Blade gaming laptops at premium prices",
     "Razer makes premium Blade gaming laptops with sleek aluminum bodies and fast screens, at premium prices",
     "Yes, Razer makes well-built gaming laptops, though they're expensive.", "Razer for a sleek, high-end gaming laptop"),
    ("alienware", "Alienware", ("alienware",),
     "Alienware is Dell's high-end gaming brand, powerful and flashy but expensive",
     "Alienware is Dell's gaming brand, known for powerful, flashy laptops with strong cooling and high prices",
     "Alienware makes powerful gaming laptops, though you pay extra for the name.", "Alienware for high-end gaming"),
    ("lg", "LG", ("lg gram", "lg laptop", "lg laptops"),
     "LG's Gram laptops are remarkably light for their screen size, with long battery life",
     "LG's Gram laptops are famous for being remarkably light for their screen size, with long battery life",
     "Yes, LG's Gram laptops are well regarded.", "LG for the lightest big-screen laptop"),
    ("framework", "Framework", ("framework laptop", "framework laptops"),
     "Framework makes modular laptops you can repair and upgrade yourself",
     "Framework makes modular laptops you can repair and upgrade yourself, swapping ports, memory, storage and "
     "even the mainboard",
     "Yes, Framework is well regarded, especially if you value repairs and upgrades.",
     "Framework if you want to repair and upgrade it yourself"),
)

# Makers that sell little besides computers, so naming one is context enough.
_PC_ONLY = frozenset(("dell", "lenovo", "asus", "acer", "msi", "alienware"))

_CONTEXT = re.compile(r"\b(?:laptops?|notebooks?|computers?|pcs?|chromebooks?|ultrabooks?|2 in 1s?|two in ones?"
                      r"|macbooks?|thinkpads?|xps|zenbooks?|vivobooks?|elitebooks?|ideapads?|inspirons?)\b")
# Other devices the same makers sell: these rule a message out unless it also names a computer.
_OTHER_DEVICE = re.compile(r"\b(?:printers?|ink|toner|monitors?|phones?|iphones?|android|smartphones?|tablets?|ipads?"
                           r"|tvs?|televisions?|fridges?|washers?|dryers?|appliances?|headphones?|earbuds?|airpods"
                           r"|apple watch|smartwatch\w*|mouse|mice|routers?|speakers?|cameras?)\b")
# Troubleshooting, accessories and the companies as employers or investments, even with a computer named.
_NOT = re.compile(r"\b(?:stocks?|shares|invest\w*|jobs?|career\w*|interview\w*|internships?|employer|work at"
                  r"|working at|work for|working for|fix|fixing|broken|broke|repair shop|not working|won't|will not|keeps|crash\w*"
                  r"|freez\w*|overheat\w*|reset|virus\w*|warranty claim|transfer|sync|connect\w*|charger|charging"
                  r"|laptop bags?|laptop cases?|laptop sleeves?|sticker\w*|make (?:it|them|my \w+|the \w+|a \w+) last|extend)\b")
# Another side that is not a brand (Mac or Windows, a Chromebook or a Dell) is modules/devices.py's pair.
_NOT_BRAND_SIDE = re.compile(r"\b(?:windows|chromebooks?|linux|pcs?)\b")
_COMPARE = re.compile(r"\b(?:differen\w*|differ|vs|versus|compare\w*|comparison|better|best|which|choose|choosing"
                      r"|decide|deciding|pick|go with|prefer|recommend\w*|should i (?:get|buy)|worth|or)\b")
_QUALITY = re.compile(r"\b(?:good|great|decent|solid|reliable|reliability|dependable|durable|trustworthy|known for"
                      r"|famous for|worth|quality|any good|recommend\w*|thoughts|opinion|reputation|well made"
                      r"|last|lasts|how good|should i (?:get|buy)|a good choice|a good brand|safe bet)\b")
_RELIABLE = re.compile(r"\b(?:reliab\w*|dependab\w*|durab\w*|last(?:s)? (?:the )?long\w*|longest lasting|most solid"
                       r"|least problems|fewest problems|breaks? the least|trustworth\w*)\b")
_BRAND_WORD = re.compile(r"\b(?:brands?|makers?|manufacturers?|companies|company)\b")
_MOST = re.compile(r"\bmost (?:reliable|dependable|durable|trustworthy)\b|\blongest lasting\b|\blasts? the longest\b")
_RANK_CUE = re.compile(r"\b(?:best|reliab\w*|dependab\w*|durab\w*|which|what|recommend\w*|choose|pick|go with|trust"
                       r"|top|good|should i)\b")
_SUPPORT = re.compile(r"\b(?:customer service|customer support|tech support|support line|warranty)\b")
# One brand's verdict answers "is this brand any good". An ask about a part, upkeep or how long one lasts
# ("How long should a MacBook battery last?", "What's a good antivirus for my HP laptop?", "Is it good to
# leave my MacBook plugged in?") is about the machine, not the maker, so other modules answer it.
_ONE_NOT = re.compile(r"\b(?:how long|battery|batteries|antivirus|anti virus|applecare|apple care|warranty|insurance"
                      r"|plugged|plug|ram|memory|storage|ssd|hard drive|upgrad\w*|screen protector|keyboard cover"
                      r"|clean|cleaning|resale|resell\w*|sell my|selling my|trade in|updates?|updating"
                      r"|leave (?:it|them|my \w+|the \w+) on|overnight)\b")
# A gaming or editing ask needs the right specs, which a brand verdict does not give ("Is the MacBook Air good
# for gaming?" is not "Yes, MacBooks are reliable"), except from the makers that build for gaming.
_SPEC_USES = re.compile(r"\b(?:gaming|games|gamer|gamers|editing|edit videos|video editing|photo editing)\b")
_GAMING_MAKERS = frozenset(("msi", "razer", "alienware"))


# "best laptop brand for X": the use decides the brand. Students, gaming and editing are modules/devices.py
# facets (computers.laptop_student, laptop_gaming, editing_machine), so those asks are left to it.
_DEVICE_USES = re.compile(r"\b(?:students?|college|school|university|studying|homework|gaming|games|gamer|gamers"
                          r"|editing|video|photo|photos|design|creative|music production|programming|coding)\b")
_USES = (
    (re.compile(r"\b(?:work|business|office|professional|professionals)\b"),
     "For work, the business lines are the dependable choice: Lenovo ThinkPad, Dell Latitude and HP EliteBook have "
     "great keyboards, tough builds and longer warranties, and a MacBook Air suits a Mac-based office."),
)


def _build():
    rows = []
    for key, name, aliases, short, long_, verdict, pick in _BRANDS:
        rx = re.compile(r"\b(?:" + "|".join(re.escape(a) for a in sorted(aliases, key=len, reverse=True)) + r")\b")
        rows.append((key, name, rx, short, long_, verdict, pick))
    return rows


_ROWS = _build()

_RANK_RELIABLE = ("Apple tends to top owner-reliability and satisfaction surveys, and the business lines are built "
                  "to last: Lenovo ThinkPad, Dell Latitude and HP EliteBook handle years of daily use. Budget "
                  "consumer models from any brand fail more often, so the model line and the warranty matter more "
                  "than the logo; read reviews of the exact laptop before you buy.")
_RANK_BEST = ("It depends on what you need: a MacBook Air for battery life and build quality, a Lenovo ThinkPad or "
              "Dell Latitude for a tough work laptop, a Dell XPS or HP Spectre for a premium Windows machine, Asus "
              "or Acer for the most laptop for the money, and Asus ROG, Lenovo Legion or MSI for gaming. What will "
              "you mostly use it for?")


class LaptopBrands(object):
    name = "laptop_brands"
    keywords = frozenset(("dell", "dells", "hp", "lenovo", "lenovos", "thinkpad", "thinkpads", "asus", "acer",
                          "apple", "macbook", "macbooks", "mac", "macs", "microsoft", "surface", "samsung", "msi",
                          "razer", "alienware", "lg", "framework", "xps", "inspiron", "zenbook", "vivobook", "rog",
                          "ideapad", "elitebook", "probook", "spectre", "envy", "pavilion", "yoga", "legion",
                          "aspire", "swift", "nitro", "predator", "omen", "victus", "galaxy", "gram", "brand",
                          "brands", "reliable", "reliability", "durable", "dependable", "latitude", "tuf",
                          "inspirons", "zenbooks", "vivobooks", "elitebooks", "ideapads", "hewlett"))
    priority = 0

    def propose(self, turn, ctx):
        text = turn.text
        if _NOT.search(text):
            return []
        context = bool(_CONTEXT.search(text))
        if not context and _OTHER_DEVICE.search(text):
            return []
        found = []
        for row in _ROWS:
            m = row[2].search(text)
            if m:
                found.append((m.start(), row))
        found.sort(key=lambda x: x[0])
        brands = [r for _, r in found]
        if brands and not context and not any(r[0] in _PC_ONLY for r in brands):
            return []
        if len(brands) >= 2:
            if not _COMPARE.search(text):
                return []
            a, b = brands[0], brands[1]
            return [Candidate("%s, while %s. Compare reviews of the exact models at your budget: choose %s, or %s."
                              % (a[3], b[3], a[6], b[6]), PAIR_SCORE, self.name,
                              "laptop_brands.pair." + a[0] + "_" + b[0])]
        if len(brands) == 1:
            r = brands[0]
            if not _QUALITY.search(text) or _NOT_BRAND_SIDE.search(text) or _ONE_NOT.search(text):
                return []
            if r[0] not in _GAMING_MAKERS and _SPEC_USES.search(text):
                return []
            if re.search(r"\b(?:known for|famous for)\b", text):
                return [Candidate("%s. Choose %s." % (r[4], r[6]), ONE_SCORE, self.name, "laptop_brands.known." + r[0])]
            return [Candidate("%s %s. As with any brand, read reviews of the exact model, since budget lines are "
                              "where quality slips." % (r[5], r[4]), ONE_SCORE, self.name, "laptop_brands.one." + r[0])]
        if not context or _SUPPORT.search(text):
            return []
        if not (_BRAND_WORD.search(text) and _RANK_CUE.search(text)) and not _MOST.search(text):
            return []
        if _RELIABLE.search(text):
            return [Candidate(_RANK_RELIABLE, RANK_SCORE, self.name, "laptop_brands.rank.reliable")]
        if _DEVICE_USES.search(text):
            return []
        for rx, answer in _USES:
            if rx.search(text):
                return [Candidate(answer, RANK_SCORE, self.name, "laptop_brands.rank.use")]
        return [Candidate(_RANK_BEST, RANK_SCORE, self.name, "laptop_brands.rank.best")]


MODULE = LaptopBrands()
