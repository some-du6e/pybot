"""Crafts: yarn and needlework, paper, clay, candles and soap, jewelry, resin, wood, leather and
models (format in __init__.py)."""

_WEAR = ["sweater", "sweaters", "cardigan", "dress", "top", "tops", "fabric", "outfit", "wear", "beanie for sale"]

HOBBIES = [
    {"id": "knitting",
     "names": ["knitting", "to knit", "knitter", "knitters"],
     "not": _WEAR,
     "take": "Knitting is a great creative hobby: it's relaxing, portable and cheap to start, and you end up with "
             "scarves, hats and gifts you made yourself. Start with medium-weight yarn, a pair of 5 mm needles and a "
             "simple garter-stitch scarf.",
     "start": "Get a ball of smooth, light-colored worsted-weight yarn and 5 mm (US 8) needles, then learn to cast on, "
              "knit and bind off from a beginner video, such as VeryPink Knits on YouTube. Practice on a garter-stitch "
              "scarf or dishcloth, then add the purl stitch.",
     "supplies": "To start knitting you need a pair of 5 mm (US 8) needles, two or three balls of smooth "
                 "worsted-weight yarn in a light color, scissors and a blunt tapestry needle for weaving in the ends. "
                 "Bamboo needles are less slippery for beginners, and stitch markers help later.",
     "first": "Good first knitting projects are a garter-stitch scarf, a dishcloth or a simple headband: they use only "
              "the knit stitch and no shaping. Next, try a hat, which teaches purling, ribbing and decreasing.",
     "hard": "Not really: most people can knit a simple scarf within a week or two. The first rows feel awkward, but "
             "the knit and purl stitches are all you need for most patterns, and a beginner video makes it much easier.",
     "cost": "No, knitting is cheap to start: a pair of needles and a couple of balls of acrylic or wool-blend yarn "
             "cost about $15 to $25. Merino, alpaca and hand-dyed yarns cost more, but basic yarn goes a long way.",
     "time": "A simple scarf takes a beginner about 10 to 20 hours, so a week or two of evenings; a hat takes a few "
             "evenings and a sweater 40 to 80 hours. Chunky yarn on big needles goes much faster.",
     "ask": "What would you like to knit first?"},
    {"id": "crochet",
     "names": ["crochet", "crocheting", "to crochet", "amigurumi"],
     "not": _WEAR,
     "take": "Crochet is a great creative hobby: it's cheap, portable and a little quicker to learn than knitting, "
             "since you work with one hook and one live loop. Start with a 5 mm hook, medium-weight yarn and a "
             "dishcloth or granny square.",
     "start": "Get a 5 mm (H-8) hook and smooth, light-colored worsted-weight yarn, then learn the slip knot, chain and "
              "single crochet from a beginner video, such as Bella Coco on YouTube. Practice rows on a dishcloth, then "
              "add double crochet and try a granny square.",
     "supplies": "To start crochet you need a 5 mm (H-8) hook, a few balls of smooth worsted-weight yarn in light "
                 "colors, scissors and a blunt tapestry needle for weaving in ends. Stitch markers mark the start of a "
                 "round, and an ergonomic hook is kinder to your hands.",
     "first": "Good first crochet projects are a dishcloth, a simple scarf, a granny square or a beanie worked in "
              "rows. Amigurumi, small stuffed toys, are a fun next step once single crochet in the round feels easy.",
     "hard": "Not really: most people learn the basic stitches in a weekend. Even tension takes a few weeks of "
             "practice, but many find crochet a little easier than knitting because there's only one live loop.",
     "cost": "No, crochet is one of the cheapest hobbies: a hook costs a few dollars and a ball of acrylic yarn about "
             "$3 to $8, so you can start for under $15.",
     "time": "A beginner scarf takes about 6 to 12 hours, a beanie an evening or two, and a blanket 30 to 60 hours, "
             "depending on the yarn weight and stitch. Crochet usually goes a little faster than knitting.",
     "ask": "What would you like to make first?"},
    {"id": "sewing",
     "names": ["sewing", "learn to sew", "learning to sew", "sew my own clothes", "sewing my own clothes",
               "make my own clothes", "making my own clothes", "make your own clothes", "making your own clothes",
               "make clothes", "making clothes", "sew clothes", "sewing clothes", "dressmaking"],
     "not": ["button", "buttons", "hem", "repair", "rip", "tear", "hole", "patch"],
     "take": "Sewing is a really useful creative hobby: you can make and alter your own clothes, mend things and sew "
             "gifts and home decor. Start with simple straight-seam projects like a tote bag, a pillow cover or "
             "pajama pants.",
     "start": "Learn to thread your machine, wind a bobbin and sew straight seams on scrap fabric, then make a simple "
              "project like a tote bag, a pillow cover or elastic-waist pajama pants. Quilting cotton is the easiest "
              "fabric to sew, and beginner patterns explain every step.",
     "first": "Good first sewing projects are a tote bag, a pillow cover, a zipper pouch or elastic-waist pajama "
              "pants. They use straight seams and quilting cotton, the easiest fabric to handle.",
     "hard": "Not really: you can sew a tote bag or pillow cover in your first weekend. Fitted clothes take longer to "
             "master, but straight seams on cotton are easy, and a beginner class or videos speed things up.",
     "supplies": "A beginner sewing machine like the Brother CS7000X or Singer Heavy Duty 4423, sharp "
                 "fabric scissors, pins, a seam ripper, a measuring tape, an iron, cotton fabric and "
                 "all-purpose polyester thread are all you need. Start with straight-seam projects like "
                 "pillowcases and tote bags.",
     "cost": "A beginner sewing machine like the Brother CS7000X or Singer Heavy Duty 4423 costs about "
             "$150 to $250, plus about $30 for scissors, pins, a seam ripper and thread. Cotton fabric "
             "costs $5 to $15 a yard, and thrifted sheets and clothes are cheap practice material.",
     "time": "You can sew a simple pillowcase or tote bag in your first afternoon, and most beginners "
             "make a basic skirt or pajama pants within a month. Fitted garments like collared shirts "
             "take several months of practice.",
     "ask": "Do you have a sewing machine yet?"},
    {"id": "embroidery",
     "names": ["embroidery", "embroider", "embroidering", "hand embroidery"],
     "take": "Embroidery is a relaxing, cheap creative hobby: a hoop, needles, cotton fabric and a few skeins of floss "
             "cost very little. Learn a handful of stitches like backstitch, satin stitch and French knots and you can "
             "stitch flowers, lettering or patches on clothes.",
     "start": "Get a 6-inch hoop, plain cotton or linen fabric, embroidery needles and a few skeins of DMC floss, and "
              "trace a simple design with a water-soluble pen. Learn backstitch, stem stitch, satin stitch and French "
              "knots first; a beginner kit includes a pattern and everything else.",
     "supplies": "For embroidery you need a hoop (6 inches is a good size), cotton or linen fabric, embroidery needles, "
                 "six-strand floss such as DMC, small sharp scissors and a water-soluble pen to trace your design. A "
                 "beginner kit bundles all of these with a pattern.",
     "first": "Good first embroidery projects are a simple flower or leaf, your initials or a short word in "
              "backstitch, or a small design on a denim jacket or tote bag. Kits with a printed pattern are easiest.",
     "hard": "No, embroidery is easy to start: the basic stitches take minutes to learn and a few weeks to get neat. "
             "Begin with backstitch and satin stitch on a simple printed pattern.",
     "techniques": "The basic embroidery stitches are the running stitch, backstitch and split stitch for lines, "
                   "the stem stitch for curves, the satin stitch for filling shapes, and French knots and lazy "
                   "daisies for dots and petals. A stitch sampler on one hoop is the quickest way to learn them.",
     "ask": "What would you like to stitch first?"},
    {"id": "cross_stitch",
     "names": ["cross stitch", "cross stitching", "counted cross stitch", "needlepoint"],
     "take": "Cross-stitch is a great relaxing hobby: it's easy to learn because every stitch is the same X, and a kit "
             "gives you the pattern, fabric and thread. Start with a small kit on 14-count Aida fabric.",
     "start": "Buy a small beginner kit with 14-count Aida fabric, floss, a needle and a chart, and add a hoop. Each "
              "square on the chart is one X: stitch half the X along a row, then come back to complete it, and start "
              "and end threads by weaving them under stitches on the back instead of knotting.",
     "supplies": "For cross-stitch you need 14-count Aida fabric, six-strand embroidery floss, a blunt size 24 tapestry "
                 "needle, a hoop, small scissors and a chart. A beginner kit includes almost all of these.",
     "first": "Start with a small kit, about 10 to 15 cm across, with only a few colors: a simple flower, a short quote "
              "or a little animal. Bookmarks and small framed pieces are quick wins.",
     "hard": "No, cross-stitch is one of the easiest needlecrafts: every stitch is the same X, and you just follow the "
             "chart. Beginners can finish a small kit in a few evenings.",
     "ask": "What would you like to stitch first?"},
    {"id": "quilting",
     "names": ["quilting", "quilter", "quilters", "make a quilt", "making a quilt", "make quilts", "making quilts"],
     "take": "Quilting is a rewarding creative hobby: you combine fabrics and colors into something warm that lasts "
             "for generations, and quilting groups make it social. Start with a simple patchwork of squares, like a "
             "baby quilt or a table runner.",
     "start": "Get a rotary cutter, a cutting mat and an acrylic ruler to go with your sewing machine, and make a "
              "simple patchwork of squares, such as a baby quilt or table runner. Pre-cut bundles like charm packs and "
              "jelly rolls save a lot of cutting.",
     "first": "Good first quilting projects are a table runner, a pot holder or a baby quilt of simple squares, made "
              "from a pack of pre-cut 5-inch charm squares.",
     "hard": "Not really, if you start simple: a patchwork of squares needs only straight seams. Matching corners "
             "neatly takes practice, but most beginners finish a small quilt in a few weekends.",
     "ask": "Do you have a sewing machine yet?"},
    {"id": "macrame",
     "names": ["macrame", "macram", "macrame plant hanger"],
     "take": "Macrame is a fun, relaxing hobby: with a few knots and some cotton cord you can make plant hangers, wall "
             "hangings and keychains. It's cheap to start and needs almost no tools.",
     "start": "Get 3 to 5 mm single-strand cotton cord, a wooden dowel or ring, scissors and a tape measure. Learn the "
              "lark's head, square knot, half hitch and spiral knot from a beginner video, then make a keychain or a "
              "simple plant hanger.",
     "supplies": "For macrame you need cotton macrame cord (3 to 5 mm single-strand is easiest), a wooden dowel or "
                 "metal ring, sharp scissors, a tape measure and a comb to fringe the ends. A clothing rack or "
                 "clipboard holds your work while you knot.",
     "first": "Good first macrame projects are a keychain, a feather, a simple plant hanger or a small wall hanging on "
              "a dowel, which use only the square knot and half hitch.",
     "hard": "No, macrame is easy: most projects use just three or four knots, like the square knot and half hitch, "
             "and you can finish a plant hanger in an afternoon.",
     "ask": "What would you like to make first?"},
    {"id": "pottery",
     "names": ["pottery", "ceramics", "wheel throwing", "throwing pots", "potter's wheel", "pottery wheel",
               "hand building", "clay sculpting", "sculpting clay"],
     "not": ["pottery barn"],
     "take": "Pottery is a wonderful creative hobby: working clay is hands-on and calming, and you end up with mugs and "
             "bowls you actually use. Most people start with a beginner wheel class at a local studio, and air-dry "
             "clay lets you try hand-building at home.",
     "start": "The easiest way in is a beginner class at a pottery studio or community center: you learn wedging, "
              "centering and throwing on the wheel, and they fire your pieces in their kiln. To try it at home first, "
              "hand-build pinch pots and coil bowls with air-dry clay.",
     "supplies": "If you take a class, the studio provides clay, wheels, glazes and kiln firing. At home, start "
                 "hand-building with air-dry clay, a basic tool kit (wire cutter, needle tool, wooden ribs, loop tools "
                 "and a sponge) and a bowl of water; a wheel and kiln can come much later.",
     "first": "Start with hand-building: pinch pots, coil pots and slab dishes teach you how clay behaves. On the "
              "wheel, your first goals are centering the clay and throwing a small cylinder, which becomes a cup or a "
              "simple bowl.",
     "hard": "Hand-building is easy, but the wheel takes practice: centering the clay is tricky at first, and most "
             "people need several classes before throwing a decent bowl. A teacher speeds that up a lot.",
     "cost": "It can be: a multi-week beginner course, with clay and firing included, often costs a couple of hundred "
             "dollars, and a wheel and kiln at home cost much more, so most hobbyists use a studio. Air-dry clay at "
             "home costs very little.",
     "time": "Learning to center clay and throw basic cylinders usually takes 6 to 10 weekly classes. Each piece takes 2 "
             "to 4 weeks from wet clay to finished, since it has to dry, be bisque fired, glazed and fired again.",
     "ask": "Would you like to try the wheel or hand-building first?"},
    {"id": "polymer_clay",
     "names": ["polymer clay", "fimo", "sculpey", "clay earrings"],
     "take": "Polymer clay is a great hobby: it stays soft until you bake it in a home oven, so you can make earrings, "
             "charms and figurines without a kiln. Start with a sampler pack of Sculpey or Fimo, a blade, an acrylic "
             "roller and some cutters.",
     "start": "Get a sampler pack of Sculpey, Premo or Fimo, a tissue blade, an acrylic roller, cutters and a ceramic "
              "tile to work on. Knead the clay until soft, shape your piece, then bake it on the tile at the "
              "temperature on the pack, usually 110 to 135 °C (230 to 275 °F).",
     "supplies": "For polymer clay you need the clay itself (Sculpey, Premo or Fimo), a tissue blade, an acrylic "
                 "roller, cutters, a ceramic tile or baking sheet, and an oven thermometer, since home ovens run hot. "
                 "Earring findings and a hand drill are handy for jewelry.",
     "first": "Good first polymer clay projects are simple earrings, beads, charms, small animals or a trinket dish "
              "shaped over an oven-safe bowl. Cutters make neat earring shapes easy.",
     "hard": "No, polymer clay is very beginner-friendly: it stays soft until you bake it, so you can rework a piece as "
             "long as you like.",
     "time": "Bake it at the temperature on the pack, usually 110 to 135 °C (230 to 275 °F), for about 15 minutes per "
             "6 mm (1/4 inch) of thickness; many crafters bake 30 minutes or more for extra strength. Use an oven "
             "thermometer, and let pieces cool fully before handling.",
     "ask": "What would you like to make first?"},
    {"id": "candle_making",
     "names": ["candle making", "candlemaking", "making candles", "make candles", "make my own candles",
               "homemade candles", "candle makers", "candle maker", "soy candles", "my candles", "candle wax",
               "candle wicks"],
     "take": "Candle making is a fun, practical hobby: you choose your own scents and colors, and candles make great "
             "gifts. It's easy to start with soy wax, pre-tabbed cotton wicks, a pouring pitcher, fragrance oil and a "
             "few jars or tins.",
     "start": "Start with a beginner soy candle kit, or soy wax flakes, pre-tabbed wicks, a pouring pitcher, a "
              "thermometer, fragrance oil and jars. Melt the wax in a double boiler to about 85 °C (185 °F), stir in "
              "the fragrance, pour once it cools a little, and let the candles cure for a week or two.",
     "supplies": "For candle making you need wax (soy wax is easiest), pre-tabbed cotton wicks sized to your jar, wick "
                 "stickers and a centering bar, a pouring pitcher set in a pan of water, a thermometer, candle "
                 "fragrance oil and heatproof jars or tins. Dye chips are optional.",
     "first": "A simple container candle in a glass jar or tin is the best first project: soy wax, one wick, one "
              "scent. Then try layered colors, wooden wicks or pillar candles in molds.",
     "hard": "No, candle making is easy to start: container candles with soy wax are very forgiving. Getting the wick "
             "size right and avoiding sinkholes takes a little trial and error, so keep notes on each batch.",
     "cost": "Not very: a beginner soy candle kit costs about $25 to $40 and makes several candles, and after that each "
             "candle costs a few dollars in wax, wick and fragrance.",
     "time": "Let candles set for at least 24 hours before trimming the wick, then cure soy candles for one to two weeks "
             "so the fragrance binds with the wax and the scent is stronger; paraffin needs only a day or two.",
     "ask": "What scents would you like to try?"},
    {"id": "soap_making",
     "names": ["soap making", "soapmaking", "making soap", "make soap", "homemade soap", "make my own soap"],
     "take": "Soap making is a fun, useful hobby: you choose the scents, colors and ingredients, and the bars make "
             "lovely gifts. Start with melt-and-pour soap base, which needs no lye; cold-process soap with lye comes "
             "later, with gloves and goggles.",
     "start": "Start with melt-and-pour soap: melt a glycerin or shea butter base in short bursts in the microwave, add "
              "a little skin-safe fragrance and colorant, pour into silicone molds, and it sets in about an hour. "
              "Cold-process soap uses lye, so learn it later from a class or a tested recipe.",
     "supplies": "For melt-and-pour soap you need a soap base (glycerin, goat milk or shea), silicone molds, a "
                 "microwave-safe jug, skin-safe fragrance or essential oils, soap colorants and rubbing alcohol in a "
                 "spray bottle to pop bubbles. Cold-process also needs lye, oils, a scale, a stick blender, gloves and "
                 "goggles.",
     "hard": "Melt-and-pour soap is very easy: melt, scent, pour and wait an hour. Cold-process soap is harder and "
             "needs care, because lye is caustic: follow a tested recipe, weigh everything and wear gloves and goggles.",
     "time": "Melt-and-pour soap sets in about an hour and is ready the same day. Cold-process soap needs 24 to 48 hours "
             "in the mold, then 4 to 6 weeks of curing on a rack to become hard and mild.",
     "ask": ""},
    {"id": "jewelry_making",
     "names": ["jewelry making", "jewellery making", "making jewelry", "making jewellery", "make jewelry",
               "make jewellery", "make my own jewelry", "beading", "beadwork", "wire wrapping", "jewelry design"],
     "take": "Jewelry making is a fun creative hobby that's easy to start: with beads, wire, a few findings and three "
             "pliers you can make earrings and bracelets in an afternoon, and they make great gifts.",
     "start": "Start with simple strung pieces: a stretch-cord bracelet, then a necklace on beading wire and earrings "
              "made with head pins. Get round-nose pliers, chain-nose pliers and flush cutters, a bead mix and some "
              "findings (jump rings, clasps, ear wires), and learn to make a simple wire loop.",
     "supplies": "For jewelry making you need three basic tools (round-nose pliers, chain-nose pliers and flush "
                 "cutters), beads, beading wire or stretch cord, crimp beads, and findings like jump rings, clasps, "
                 "head pins and ear wires. A bead mat keeps beads from rolling away.",
     "first": "Good first jewelry projects are a stretch bracelet, a beaded necklace on beading wire with crimp beads, "
              "or simple drop earrings made with head pins and ear wires.",
     "hard": "No, basic jewelry making is easy: stringing beads and making simple wire loops take an afternoon to "
             "learn. Wire wrapping, metalsmithing and soldering take longer.",
     "ask": "What kind of jewelry would you like to make?"},
    {"id": "scrapbooking",
     "names": ["scrapbooking", "scrapbook", "scrapbooks", "scrap booking"],
     "take": "Scrapbooking is a lovely creative hobby: you turn photos, tickets and memories into a keepsake album, and "
             "it's very relaxing. Start with an album, acid-free cardstock, a glue runner, scissors and some stickers "
             "or washi tape, and build pages around one event at a time.",
     "start": "Pick one event, like a trip or a birthday, print the photos, and get a 12 x 12 inch album with acid-free "
              "cardstock. Arrange the photos first, then add a title, a few lines of journaling and some stickers or "
              "washi tape, and stick everything down with photo-safe adhesive.",
     "supplies": "For scrapbooking you need an album (12 x 12 inch is standard), acid-free cardstock and patterned "
                 "paper, a photo-safe tape runner, a paper trimmer and scissors, pens for journaling, and "
                 "embellishments like stickers, washi tape and die-cuts.",
     "first": "A great first project is a short album about one event, like a holiday or a birthday, with one or two "
              "photos per page. A mini album or a pocket-page album is even quicker.",
     "hard": "No, scrapbooking is easy to start: you arrange photos on a page and add titles and decorations, and "
             "there are no rules. Pocket-page albums make it even simpler.",
     "ask": "What memories would you like to scrapbook first?"},
    {"id": "origami",
     "names": ["origami", "paper folding", "folding paper"],
     "take": "Origami is a great cheap hobby: all you need is paper, it builds patience and focus, and you can fold "
             "something beautiful in minutes. Start with 15 cm square paper and simple models like a crane, a jumping "
             "frog or a paper boat.",
     "start": "Get a pack of 15 cm (6 inch) square origami paper and start with easy models like a boat, a fox face and "
              "a jumping frog, then the classic crane. Learn the basic folds and bases, such as valley and mountain "
              "folds and the square base, from diagrams or videos like Jo Nakashima's on YouTube.",
     "supplies": "Origami needs very little: a pack of 15 cm (6 inch) square origami paper and a flat surface. A bone "
                 "folder makes crisp creases, and a beginner book or free online diagrams give you the models.",
     "first": "Good first origami models are a paper cup, a boat, a fox face, a jumping frog, a heart and the "
              "traditional crane. Modular pieces like a star or a kusudama ball are a fun next step.",
     "hard": "Not at all for simple models: a boat or a frog takes minutes. Complex models take practice, but learning "
             "to read diagrams and a few basic bases gets you most of the way.",
     "ask": ""},
    {"id": "calligraphy",
     "names": ["calligraphy", "hand lettering", "brush lettering", "modern calligraphy", "lettering"],
     "take": "Calligraphy is a calming creative hobby: you can make cards, signs and journals look beautiful, and "
             "progress comes quickly with practice. Start with a brush pen like the Tombow Fudenosuke for modern "
             "lettering, or a dip pen with a pointed nib for traditional scripts.",
     "start": "Start with a small brush pen like the Tombow Fudenosuke and smooth paper, such as a Rhodia pad or laser "
              "printer paper, which won't fray the tip. Practice the basic strokes first (thin upstrokes, thick "
              "downstrokes, ovals and loops) on printable worksheets, then join them into letters and words.",
     "supplies": "For modern calligraphy you need a small brush pen like the Tombow Fudenosuke, smooth paper such as a "
                 "Rhodia pad, and practice worksheets. For traditional pointed-pen calligraphy, add an oblique holder, "
                 "a Nikko G nib and sumi or walnut ink.",
     "first": "Start with drills of the basic strokes, then the lowercase alphabet, then short words like your name, "
              "'thank you' or 'hello'. Greeting cards and place cards are nice first projects.",
     "hard": "It takes practice, but it's easy to start: brush pens make thick and thin strokes come naturally, and "
             "most people see big progress after a few weeks of 15-minute daily drills.",
     "cost": "No, it's cheap to start: a couple of brush pens and a pad of smooth paper cost about $15 to $25. A dip "
             "pen set with a holder, nibs and ink costs about the same.",
     "time": "With 15 to 20 minutes of practice a day, most people get comfortable with the basic strokes in two "
             "to four weeks and write a whole alphabet that looks good in two to three months. Daily drills of "
             "upstrokes, downstrokes and ovals are the fastest way to improve.",
     "ask": ""},
    {"id": "woodworking",
     "names": ["woodworking", "woodwork", "woodworker", "woodworkers", "working with wood", "build furniture",
               "building furniture"],
     "take": "Woodworking is a very rewarding hobby: you build real, useful things like shelves, boxes and cutting "
             "boards, and your skills grow with every project. Start with a few basic tools, such as a saw, a drill, "
             "clamps and a square, and simple projects like a birdhouse or a small box.",
     "start": "Take a beginner class at a makerspace or community college if you can, to learn tool safety. Then start "
              "with a cordless drill, a saw, clamps and sandpaper, and build simple projects like a cutting board, a "
              "birdhouse or a planter box from pine. Always wear eye and ear protection.",
     "first": "Good first woodworking projects are a cutting board, a birdhouse, a planter box, a simple bookshelf or a "
              "step stool. They use straight cuts, screws or glue and teach measuring, cutting square and sanding.",
     "hard": "It's easy to start with simple projects like a cutting board or a box, and the skills build steadily: "
             "measuring accurately, cutting square and finishing well. Fine joinery takes years, and power tool "
             "safety matters from day one.",
     "supplies": "A tape measure, combination square and pencil, a good handsaw or circular saw, a "
                 "cordless drill and driver, a few clamps, a set of chisels, sandpaper or a random orbit "
                 "sander, wood glue, and safety glasses and hearing protection cover most beginner "
                 "projects. Buy tools as projects need them rather than all at once.",
     "cost": "You can start for about $200 to $300 with hand tools, a cordless drill, a few clamps and "
             "sandpaper, and pine boards are cheap for practice. A table saw, router and dust collection "
             "cost much more, so many beginners use the big tools at a makerspace or community workshop "
             "first.",
     "time": "A simple first project like a cutting board or a box takes a weekend, and most beginners "
             "can build a small shelf or side table within a few months. Fine joinery like dovetails "
             "takes a year or more of practice.",
     "ask": "What would you like to build first?"},
    {"id": "whittling",
     "names": ["whittling", "whittle", "wood carving", "woodcarving", "carving wood", "spoon carving", "carve wood"],
     "take": "Whittling is a relaxing, cheap hobby: a sharp knife, a block of basswood and a cut-resistant glove are all "
             "you need, and you can carve spoons, birds and little figures by hand.",
     "start": "Get a whittling knife (Flexcut and Morakniv make good beginner ones), basswood blocks, a cut-resistant "
              "glove and a thumb guard. Learn the push, pull and stop cuts, carve with the grain, keep the blade sharp, "
              "and start with a simple egg, spoon or small bird.",
     "supplies": "For whittling you need a sharp carving knife such as a Flexcut or Mora, soft basswood blocks, a "
                 "cut-resistant glove for the hand holding the wood, a thumb guard, and a strop with honing compound "
                 "to keep the blade sharp.",
     "first": "Good first carving projects are a simple egg, a heart, a spoon, a small bird or a 'wood spirit' face, in "
              "basswood, which is soft and has a fine, even grain.",
     "hard": "No, whittling is easy to start with soft basswood and a sharp knife. The key skills are carving with the "
             "grain and keeping the blade sharp, and a cut-resistant glove keeps you safe while you learn.",
     "ask": ""},
    {"id": "leathercraft",
     "names": ["leathercraft", "leather craft", "leather crafting", "leatherworking", "leather working",
               "leatherwork", "leather work"],
     "take": "Leathercraft is a rewarding hobby: you make wallets, belts and bags that last for years, and hand "
             "stitching is calming. Start with a beginner kit that includes leather, a stitching chisel, needles and "
             "waxed thread.",
     "start": "Start with a beginner kit, or a few basics: vegetable-tanned leather, a sharp knife, a steel ruler, a "
              "stitching chisel, two harness needles, waxed thread and a cutting mat. Learn the saddle stitch on a "
              "card holder or keychain, then make a simple wallet.",
     "supplies": "For leathercraft you need vegetable-tanned leather, a sharp knife and steel ruler, a cutting mat, a "
                 "stitching chisel or pricking iron, a mallet, harness needles, waxed thread, an edge beveler and some "
                 "burnishing gum. A beginner kit bundles most of these.",
     "first": "Good first leather projects are a keychain, a card holder, a coaster or a simple bifold wallet, which "
              "teach cutting, punching holes and the saddle stitch.",
     "ask": "What would you like to make first?"},
    {"id": "resin_art",
     "names": ["resin art", "epoxy resin art", "epoxy art", "resin crafts", "resin crafting", "resin jewelry",
               "resin pouring", "working with resin"],
     "loose": ["resin", "epoxy resin"],
     "not": ["driveway", "floor", "flooring", "garage", "countertop", "countertops", "patio", "furniture"],
     "take": "Resin art is a fun, eye-catching hobby: you can make coasters, jewelry and trays with pigments, glitter "
             "and dried flowers set in glass-clear resin. It needs care, though: work in a well-ventilated room and "
             "wear nitrile gloves.",
     "start": "Start with a beginner epoxy resin kit, silicone molds for coasters or jewelry, mixing cups, stir sticks, "
              "nitrile gloves and some mica powder. Measure resin and hardener exactly, stir slowly for about 3 "
              "minutes, pour, pop bubbles with a heat gun, and let it cure 24 to 72 hours in a warm room.",
     "supplies": "For resin art you need epoxy resin and hardener, silicone molds, measuring cups and stir sticks, "
                 "nitrile gloves, good ventilation or a respirator, a heat gun or small torch for bubbles, and "
                 "colorants like mica powder or alcohol inks. Cover your table with plastic.",
     "hard": "It's easy to start but takes practice: measure exactly, mix thoroughly and work in a warm room, or the "
             "resin stays tacky or cloudy. Wear gloves and ventilate the room every time.",
     "time": "Most epoxy resins are dry to the touch in about 24 hours and fully cured in about 72, faster in a warm room "
             "around 24 °C (75 °F). Check your brand's instructions, and cover pieces against dust while they cure.",
     "ask": "What would you like to make first?"},
    {"id": "cake_decorating",
     "names": ["cake decorating", "decorating cakes", "cookie decorating", "decorating cookies", "cake decoration",
               "cupcake decorating", "decorating cupcakes", "piping"],
     "not": ["pipe", "pipes", "plumbing", "piping hot"],
     "take": "Cake decorating is a fun creative hobby: it combines baking with design, and every birthday becomes a "
             "project. Start with buttercream, a turntable, an offset spatula and a few piping tips, like an open star "
             "and a round tip.",
     "start": "Start with a sturdy cake and a batch of American buttercream, plus a turntable, an offset spatula, a "
              "bench scraper, piping bags and a few tips (round, open star and petal). Practice a crumb coat and a "
              "smooth final coat, and pipe shells, rosettes and borders on a plate before the cake.",
     "supplies": "For cake decorating you need a turntable, an offset spatula, a bench scraper, piping bags and "
                 "couplers, a few tips (round, an open star like the Wilton 1M, and petal), gel food coloring and cake "
                 "boards. Fondant tools and stencils can come later.",
     "hard": "It's easy to start with buttercream and a star tip, which hides small mistakes. Smooth sides, sharp edges "
             "and fondant take practice, so pipe on a plate before you try the cake.",
     "ask": ""},
    {"id": "model_building",
     "names": ["model building", "scale models", "scale model", "model kits", "model kit", "plastic models",
               "plastic model", "gunpla", "model making", "building models", "build models", "miniature painting",
               "painting miniatures", "warhammer"],
     "take": "Model building is a great absorbing hobby: you research, assemble and paint detailed miniatures of "
             "planes, cars, ships or tanks. Start with a beginner kit from Airfix, Revell or Tamiya, plus side "
             "cutters, a hobby knife and a few acrylic paints.",
     "start": "Pick a skill-level-1 kit from Airfix, Revell or Tamiya, or a snap-fit Gunpla kit that needs no glue. Get "
              "sprue cutters, a hobby knife, sanding sticks, plastic cement and a few acrylic paints, read the "
              "instructions all the way through, and paint small parts while they're still on the sprue.",
     "supplies": "For model building you need sprue cutters, a sharp hobby knife, sanding sticks, plastic cement "
                 "(Tamiya Extra Thin is a favorite), tweezers, fine brushes and acrylic paints, plus a cutting mat. "
                 "An airbrush is optional and can come much later.",
     "first": "A skill-level-1 kit from Airfix, Revell or Tamiya, or a snap-fit Gunpla kit, makes the best first model: "
              "few parts, clear instructions and little or no glue.",
     "ask": "What kind of models interest you most?"},
]
