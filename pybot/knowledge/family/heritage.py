"""Family heritage: genealogy, family trees, old photos, heirlooms, family stories and traditions."""

from .words import FAMILY, GRAND, GRANDKIDS, KIDS, PARENTS, RELATIVES

ENTRIES = [
    {"id": "family.history.genealogy",
     "any": ["family history", "genealog*", "ancestry", "ancestors", "ancestor", "family roots", "my roots",
             "where my family comes from", "where my family came from", "family origins", "family heritage",
             "my heritage"],
     "also": [["research*", "trace", "tracing", "find out", "learn about", "learn more", "discover", "start",
               "begin", "how do i", "how can i", "where do i", "look up", "dig into", "tips", "explore"]],
     "not": ["medical", "disease*", "health", "cancer", "diabetes", "heart", "genetic condition*", "risk"],
     "answers": ["Start with what you know: write down names, dates and places for yourself, your parents and "
                 "grandparents, and interview older relatives while you can. Gather birth, marriage and death "
                 "certificates, letters and photos, then search free records on FamilySearch or paid ones on "
                 "Ancestry. A DNA test from AncestryDNA or 23andMe can turn up relatives you never knew about."]},
    {"id": "family.history.family_tree",
     "any": ["family tree*"],
     "also": [["make", "making", "build", "building", "create", "start", "draw", "how do i", "how can i", "how to",
               "tips", "fill", "research", "trace", "project"]],
     "answers": ["Start with yourself and work backward: add your parents, then grandparents and great-grandparents, "
                 "with birth dates and places, and add siblings, aunts, uncles and cousins as branches. Ask older "
                 "relatives to fill the gaps, then draw it on paper or use a free builder like FamilySearch, which "
                 "also suggests matching records."]},
    {"id": "family.history.old_photos",
     "any": ["old photo*", "old pictures", "family photo*", "family pictures", "photo album*", "old photograph*",
             "printed photos", "photo prints", "negatives", "old slides", "box of photos", "boxes of photos"],
     "also": [["preserve*", "preserving", "protect*", "store", "storing", "storage", "digitiz*", "scan", "scanning",
               "organiz*", "keep them safe", "back up", "restore", "damage*", "fading"]],
     "answers": ["Store prints flat in acid-free archival boxes or albums, away from attics, basements and sunlight, "
                 "and handle them by the edges. Scan them at 600 dpi or more, or use a service like Legacybox or "
                 "the free PhotoScan app, and back the files up in two places, like a cloud account and an "
                 "external drive. Write names and dates on the back in soft pencil."]},
    {"id": "family.history.heirloom_care",
     "any": ["inherited", "heirloom*", "passed down", "handed down", "belonged to my"],
     "also": [["store", "storing", "preserve*", "protect*", "clean*", "care for", "take care", "look after",
               "keep it", "display", "restore", "maintain"]],
     "answers": ["Keep heirlooms out of direct sun, damp basements and hot attics, ideally somewhere cool and dry "
                 "with steady humidity. Wrap textiles like quilts in acid-free tissue inside a cotton bag rather "
                 "than plastic, keep papers and photos in archival boxes, and clean gently by hand. Writing down "
                 "each piece's story and who owned it keeps its history alive."]},
    {"id": "family.history.record_stories",
     "any": ["record", "recording", "write down", "preserve", "save", "capture", "document", "remember"],
     "also": [["stories", "story", "memories", "life story", "history"], GRAND + PARENTS + RELATIVES + ["elderly"]],
     "answers": ["Sit down with a voice-recorder or video app and ask open questions: what was your childhood home "
                 "like, how did you meet your partner, what was your first job? Old photos make great prompts. "
                 "Services like StoryWorth email a question a week and turn the answers into a book, and you can "
                 "keep the recordings in a shared family folder."]},
    {"id": "family.history.culture",
     "any": ["family's culture", "my culture", "our culture", "cultural heritage", "family's heritage",
             "family's traditions", "cultural roots", "family's background", "cultural background",
             "family's country", "where my parents are from", "where my grandparents are from"],
     "also": [["learn", "learning", "explore", "connect", "discover", "find out", "start", "embrace", "teach",
               "keep", "pass on", "more about", "interested"]],
     "answers": ["Start by asking older relatives about the traditions, food, music, holidays and language they grew "
                 "up with, and record their stories. Cook family recipes together, learn some of the language, read "
                 "about the history of your family's region, and go to cultural festivals or community centers. "
                 "Visiting the place itself, if you can, ties it all together."]},
    {"id": "family.history.recipes",
     "any": ["learn her recipe", "learn his recipe", "her recipe", "his recipe", "her recipes", "family recipe*",
             "grandma's recipe*", "grandmother's recipe*", "mom's recipe*", "mum's recipe*", "nana's recipe*",
             "secret recipe", "old recipe*"],
     "also": [["learn", "get", "save", "preserve", "write down", "record", "recreate", "keep", "pass down",
               "how can i", "how do i"]],
     "not": ["book", "cookbook", "recipe book"],
     "answers": ["Ask to cook with them and write everything down as they go, since family cooks often measure by "
                 "feel: catch each 'handful' with measuring cups, note oven temperatures and timings, and photograph "
                 "the steps. Then make it on your own and compare, and record them telling the story behind the "
                 "dish for a lovely keepsake."]},
    {"id": "family.traditions.distance",
     "any": ["keep", "continue", "maintain", "alive", "going", "celebrate"],
     "also": [["tradition*"], ["far apart", "far away", "long distance", "different cities", "different states",
                               "different countries", "spread out", "live far", "lives far", "across the country",
                               "apart", "cannot be together", "not together"]],
     "answers": ["Move the traditions online and into the mail: a video call for holiday meals or birthday candles, "
                 "the same family recipe cooked in every kitchen on the same day, a shared photo album or group "
                 "chat, and care packages or cards. One yearly in-person gathering, like a summer reunion, gives "
                 "everyone something to plan around."]},
    {"id": "family.traditions.values",
     "any": ["family values", "good values", "core values", "values"],
     "also": [FAMILY + ["kids", "children", "teach", "raise", "raising"]],
     "not": ["market value", "property value*", "home value*", "value of", "nutritional", "resale"],
     "answers": ["Common family values are honesty, kindness, respect, responsibility, hard work, gratitude and "
                 "loyalty. Kids learn them mostly by watching you, so model them, talk about them when they come "
                 "up in daily life, and praise your kids when they show them. Some families write their top three "
                 "to five on the fridge."]},
    {"id": "family.history.teach_kids",
     "any": ["family history", "family's history", "family heritage", "our heritage", "our roots", "family roots",
             "where we come from", "where our family comes from", "ancestors", "family stories", "family tree",
             "our culture", "family culture"],
     "also": [["teach", "teaching", "tell", "share", "sharing", "learn", "learning", "show", "interested in",
               "pass down", "pass on", "involve"], KIDS + GRANDKIDS],
     "not": ["dna test*", "ancestry dna", "23andme", "school project", "homework"],
     "answers": ["Make it hands-on: look through old photos and tell the story behind each one, cook a family recipe "
                 "together, and build a simple family tree with pictures they can add to. Let them interview a "
                 "grandparent with a few questions, visit places that matter to your family, and keep a box of "
                 "keepsakes they're allowed to explore."],
     "ask": "How old are your kids?"},
    {"id": "family.history.scrapbook",
     "any": ["scrapbook*", "memory book*", "family album*", "photo album*", "photo book*", "memory box*",
             "keepsake box*"],
     "also": [FAMILY + KIDS + GRANDKIDS + ["family", "families", "our trip", "vacation"]],
     "not": ["gift for", "buy", "app", "apps", "digitiz*", "scan*", "old photos", "store photos", "organize photos",
             "wedding album*"],
     "answers": ["Organize it by year, trip or person, and mix photos with keepsakes: ticket stubs, maps, kids' "
                 "drawings, handwritten recipes and funny quotes. Add a family tree page, an 'interview' page with a "
                 "grandparent's answers, and short captions with names, dates and places, which you'll treasure "
                 "later. Shutterfly or Mixbook can print it as a bound book."],
     "ask": ""},
]
