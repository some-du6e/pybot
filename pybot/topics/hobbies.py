"""Fallback topics: hobby subtopics, one aspect of a hobby each.

The area default (hobbies.general) and one broad topic per hobby live in leisure.py. A slot
there that answered one question ("display a collection in shadow boxes") was the reply to
every ask on the hobby, so that text lives here with its own triggers. Format in
pybot/topics/__init__.py."""

COLLECTION = ["collection*", "collect", "collects", "collecting", "collected", "collectible*", "collector*",
              "memorabilia", "figurine*", "action figure*", "vintage toys", "model cars", "trading cards",
              "baseball cards", "pokemon cards", "coins", "stamps", "comics", "comic books"]

TOPICS = [
    {"id": "hobbies.collection_display",
     "any": ["display*", "show off", "showcase*", "shelf", "shelves", "cabinet*", "shadow box*", "arrange",
             "arranging", "exhibit"],
     "also": [COLLECTION],
     "tip": "Display a collection where it's protected but visible, in shadow boxes, glass-front cabinets or floating shelves, grouped by color, theme or era and out of direct sunlight to prevent fading. For valuable pieces, keep a simple inventory with photos.",
     "ask": "What do you collect?"},
    {"id": "hobbies.collection_value",
     "any": ["sell", "selling", "worth anything", "worth much", "worth a lot", "worth money", "worth something",
             "how much is it worth", "how much are they worth", "what it is worth", "what they are worth", "value",
             "valuable", "appraise*", "appraisal", "insure", "duplicates"],
     "also": [COLLECTION],
     "not": ["worth it", "worth the"],
     "tip": "Check recent sold prices, not asking prices, on eBay or in a price guide or app for your hobby, and have valuable pieces graded or appraised first, like PSA for cards or PCGS for coins. Condition and rarity drive the price, so sell duplicates online or at a collectors' show.",
     "ask": "What do you collect?"},
    {"id": "hobbies.read_more",
     "any": ["read more", "reading more", "reading habit*", "read every day", "time to read", "time for reading",
             "get back into reading", "back into reading", "get into reading", "love of reading", "enjoy reading",
             "concentrate when reading", "focus when reading", "read faster", "speed reading", "reading slump"],
     "tip": "Read a little every day at a set time, like 20 minutes before bed or on your commute, keep a book or e-reader with you, and pick books you actually enjoy; it's fine to quit one that drags. A library card, audiobooks and a book club make it easier to keep going.",
     "ask": "What kinds of books do you like?"},
    {"id": "hobbies.book_club",
     "any": ["book club*", "reading group*", "book group*"],
     "tip": "Invite five to ten people who read at a similar pace, meet monthly at someone's home, a cafe or online, and take turns choosing the book, with the host bringing a few open questions. Books under 400 pages get finished more often, and good snacks help.",
     "ask": "Is it with friends or open to anyone?"},
    {"id": "hobbies.sewing_repair",
     "any": ["sew a button", "sew on a button", "sew the button", "sew back on", "button fell off", "button came off",
             "replace a button", "reattach a button", "hem", "hems", "hemming", "ripped seam", "torn seam",
             "fix a hole", "mending clothes", "mend clothes", "mend my clothes"],
     "tip": "Most clothing fixes need only a needle, thread and a few stitches: for a hem, fold it up, pin it and sew a small slip stitch or use iron-on hem tape; for a button, stitch through its holes six to eight times, wind the thread under it and knot it on the back.",
     "ask": "What are you fixing?"},
    {"id": "hobbies.poetry",
     "any": ["poem", "poems", "poetry", "haiku*", "sonnet*", "limerick*", "write a poem", "writing poems"],
     "tip": "Start with something specific you saw or felt, write it down plainly, then cut every word that doesn't earn its place and read it aloud to hear the rhythm. Poems don't have to rhyme, and short forms like haiku, three lines of 5, 7 and 5 syllables, are a good way in.",
     "ask": "What would you like to write about?"},
]
