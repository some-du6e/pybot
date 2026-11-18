"""Art movements by painter: "What style did Van Gogh paint in?", "How do I paint like Bob Ross?",
"Which movement is Dali part of?". Each row names the
movement in the first sentence and gives the paint and technique to try it. A message has to name the
painter or the movement and ask about style, look or how to paint like it, so "Who painted the Mona
Lisa?" and biography asks stay with the school modules."""

# Words that make a painter's name an ask about their style rather than their life or works.
_STYLE = ["style", "styles", "look", "looks", "looks like", "look like", "get that", "how can i get",
          "how do i get", "achieve", "get the same", "technique", "techniques", "paint like", "painting like", "paints like",
          "draw like", "art like", "artwork like", "paintings like", "in the style", "movement", "movements",
          "inspired by", "recreate", "imitate", "copy his", "copy her", "copy their", "what paint", "which paint",
          "what paints", "which paints", "kind of paint", "type of paint", "what kind of paint", "brushstroke*",
          "brush strokes", "brushwork", "aesthetic", "kind of art", "type of art", "school of", "art style*",
          "painting style*", "genre", "what is that called", "what is it called", "how did he paint",
          "how did she paint", "how do i paint", "how can i paint", "how would i paint", "try it", "try that",
          "try this", "try painting"]

_NOT = ["tattoo*", "haircut*", "hairstyle*", "nails", "makeup", "outfit*", "costume*", "font", "fonts", "logo",
        "recipe*", "fish", "fillet*", "cook*", "bake*", "fried", "fry", "turtle*", "ninja*", "mutant", "tickets",
        "ticket", "auction*", "price", "steal", "stolen", "born", "died", "death", "married", "look at", "looking at",
        "look up", "look for", "looking for", "look into", "where can i see", "where to see", "see them",
        "see his", "see her", "see the original*", "exhibit*", "exhibition*", "gallery", "galleries"]

# Narrower movements whose names contain a broader one's.
_NOT_ROW = {"impressionism": ["post impressionis*"], "expressionism": ["abstract expressionis*"]}

# (key, painter names, movement names, sentence when a painter is named, sentence when only the movement
# is named, how to try it)
_ROWS = [
    ("impressionism",
     ["monet", "monet's", "monets", "claude monet", "renoir", "renoir's", "degas", "degas's", "pissarro", "sisley",
      "morisot", "berthe morisot", "mary cassatt", "cassatt", "manet", "manet's"],
     ["impressionism", "impressionist", "impressionists", "impressionistic"],
     "That's Impressionism, the 1870s French style of Monet, Renoir and Degas, all about light and color.",
     "Impressionism is the 1870s French style of Monet, Renoir and Degas, all about light and color.",
     "To try it, work in oils or slow-drying acrylics with short, broken strokes you leave unblended, setting dabs "
     "of pure color next to each other, and paint outdoors or from a photo in strong sun, chasing the mood over "
     "every detail."),
    ("van_gogh",
     ["van gogh*", "vincent van gogh*", "vincent's"],
     ["post impressionism", "post impressionist", "post impressionists"],
     "Van Gogh's swirling, thickly painted look is Post-Impressionism, which grew out of Impressionism in the "
     "1880s.",
     "Post-Impressionism grew out of Impressionism in the 1880s: Van Gogh, Cezanne and Gauguin kept the bright "
     "color but added bold shapes, outlines and emotion.",
     "To try it, lay on heavy-body acrylic or oil paint thickly (impasto) with a stiff bristle brush or palette "
     "knife, in short strokes that follow each shape, and set bold complementary colors like deep blue against "
     "yellow and orange."),
    ("cezanne_gauguin",
     ["cezanne", "cezanne's", "cézanne", "cézanne's", "paul cezanne", "gauguin", "gauguin's",
      "paul gauguin"],
     [],
     "That's Post-Impressionism: Cezanne built solid forms out of small blocks of color, and Gauguin used flat, "
     "bold color areas with dark outlines.",
     "",
     "To try it, work in acrylics or oils, simplify your subject into planes and flat shapes, and pick colors for "
     "mood rather than realism."),
    ("pointillism",
     ["seurat", "seurat's", "georges seurat", "signac", "paul signac"],
     ["pointillism", "pointillist", "pointillist*", "dot painting*", "painting with dots", "paint with dots"],
     "That's Pointillism, Georges Seurat's 1880s technique of building a picture from small dots of pure color "
     "that blend in the viewer's eye.",
     "Pointillism is Georges Seurat's 1880s technique of building a picture from small dots of pure color that "
     "blend in the viewer's eye.",
     "To try it, use acrylics or gouache with a small round brush or a cotton bud, dot complementary colors side "
     "by side instead of mixing them, and start small, since it's slow work."),
    ("cubism",
     ["picasso", "picasso's", "pablo picasso", "braque", "georges braque", "juan gris"],
     ["cubism", "cubist", "cubists"],
     "That's Cubism, which Picasso and Georges Braque started around 1908: subjects broken into geometric planes "
     "and shown from several viewpoints at once.",
     "Cubism, started by Picasso and Georges Braque around 1908, breaks a subject into geometric planes and shows "
     "it from several viewpoints at once.",
     "To try it, draw a face or a guitar from two or three angles at once, split it into flat shapes with a ruler, "
     "and paint each shape in acrylic with a limited palette of browns, grays and a few bright accents."),
    ("surrealism",
     ["dali", "dali's", "dalí", "dalí's", "salvador dali", "salvador dalí", "magritte",
      "magritte's", "rene magritte", "max ernst"],
     ["surrealism", "surrealist", "surrealists", "surreal art"],
     "That's Surrealism, the 1920s movement of Salvador Dali and Rene Magritte: dreamlike, impossible scenes, like "
     "melting clocks, painted with realistic detail.",
     "Surrealism is the 1920s movement of Salvador Dali and Rene Magritte: dreamlike, impossible scenes painted "
     "with realistic detail.",
     "To try it, combine everyday objects in strange ways or sketch an image from a dream, then paint it smoothly "
     "and precisely in oils or acrylics with fine brushes and soft blending, so the impossible looks real."),
    ("drip",
     ["pollock", "pollock's", "jackson pollock*", "de kooning", "willem de kooning"],
     ["abstract expressionism", "abstract expressionist", "abstract expressionists", "drip painting*",
      "action painting"],
     "That's Abstract Expressionism, the 1940s New York style; Jackson Pollock's version is called action or drip "
     "painting.",
     "Abstract Expressionism is the 1940s New York style of Jackson Pollock and Willem de Kooning, made with big, "
     "energetic gestures.",
     "To try it, lay a canvas or board on the floor over a drop cloth and pour, drip or flick fluid acrylic thinned "
     "with pouring medium from a stick or squeeze bottle, moving your whole arm and building layers of color."),
    ("color_field",
     ["rothko", "rothko's", "mark rothko"],
     ["color field", "colour field"],
     "Rothko's big, glowing blocks of color are Color Field painting, a calm branch of Abstract Expressionism from "
     "the 1950s.",
     "Color Field painting, Mark Rothko's style from the 1950s, uses big, glowing areas of flat color.",
     "To try it, stack two or three soft-edged rectangles of related colors on a large canvas, building each in "
     "thin, layered washes of acrylic and feathering the edges with a dry brush."),
    ("pop_art",
     ["warhol", "warhol's", "andy warhol*", "lichtenstein", "lichtenstein's", "roy lichtenstein", "keith haring",
      "haring's"],
     ["pop art"],
     "That's Pop Art, the 1960s style of Andy Warhol and Roy Lichtenstein: bold flat colors, celebrity and product "
     "images, comic-book dots and repeated prints.",
     "Pop Art is the 1960s style of Andy Warhol and Roy Lichtenstein: bold flat colors, everyday images, comic-book "
     "dots and repeated prints.",
     "To try it, outline simple images in thick black, fill them with bright flat acrylics or paint markers, and "
     "repeat one image in different color schemes, or try screen printing."),
    ("fauvism",
     ["matisse", "matisse's", "henri matisse", "andre derain", "derain"],
     ["fauvism", "fauvist", "fauves", "fauve"],
     "Matisse's wild, flat colors are Fauvism, from about 1905 in France: color chosen for feeling, not realism.",
     "Fauvism, from about 1905 in France, is Matisse's style of wild, flat color chosen for feeling, not realism.",
     "To try it, paint with bright colors straight from the tube, like a green face or a red sky, keep the "
     "brushwork loose, and try his later trick of cutting shapes from painted paper for a collage."),
    ("abstract",
     ["kandinsky", "kandinsky's", "wassily kandinsky"],
     [],
     "Kandinsky was a founder of abstract art: paintings of pure shape, line and color with no real-world subject, "
     "often inspired by music.",
     "",
     "To try it, put on a piece of music and paint circles, lines and triangles in acrylic as it makes you feel, "
     "letting color set the mood."),
    ("de_stijl",
     ["mondrian", "mondrian's", "piet mondrian"],
     ["de stijl", "neoplasticism"],
     "Mondrian's grids of black lines with red, yellow and blue blocks are De Stijl, the Dutch abstract style "
     "from about 1917.",
     "De Stijl is the Dutch abstract style from about 1917 of Piet Mondrian: grids of black lines with blocks of "
     "red, yellow and blue.",
     "To try it, mask straight lines on white canvas with painter's tape, paint them black, then fill a few "
     "rectangles with flat primary colors in acrylic and peel the tape while the paint is still damp."),
    ("art_nouveau",
     ["klimt", "klimt's", "gustav klimt", "mucha", "mucha's", "alphonse mucha"],
     ["art nouveau"],
     "That's Art Nouveau, from around 1900: Klimt's version mixes realistic faces with flat gold patterns, and "
     "Mucha's posters use flowing lines and flowers.",
     "Art Nouveau, from around 1900, mixes flowing lines, flowers and flat decorative patterns, as in Klimt and "
     "Mucha.",
     "To try it, pair a realistically painted face with flat patterns of spirals, circles and leaves, and add "
     "metallic gold acrylic or imitation gold leaf on a smooth panel."),
    ("baroque",
     ["rembrandt", "rembrandt's", "caravaggio", "caravaggio's", "vermeer", "vermeer's", "johannes vermeer",
      "rubens"],
     ["baroque", "chiaroscuro", "dutch golden age"],
     "That's Baroque painting from the 1600s, known for dramatic light against deep shadow, called chiaroscuro.",
     "Baroque painting, from the 1600s, is known for dramatic light against deep shadow, called chiaroscuro.",
     "To try it, light your subject with one lamp from the side in a dark room, start on a dark brown "
     "underpainting, and build the lights in thin layers of oil paint, keeping the shadows soft and warm."),
    ("renaissance",
     ["da vinci", "da vinci's", "leonardo da vinci*", "michelangelo", "michelangelo's", "raphael's",
      "botticelli", "botticelli's", "titian"],
     ["renaissance art", "renaissance painting*", "renaissance style", "sfumato"],
     "That's the Renaissance, the Italian style of the 1400s and 1500s: lifelike anatomy, perspective and soft, "
     "smoky shading that Leonardo called sfumato.",
     "Renaissance painting, from 1400s and 1500s Italy, is known for lifelike anatomy, perspective and soft, smoky "
     "shading that Leonardo called sfumato.",
     "To try it, start with a careful drawing and a one-color underpainting, then build color in thin oil glazes, "
     "softening every edge with a clean, dry brush."),
    ("ukiyo_e",
     ["hokusai", "hokusai's", "hiroshige", "great wave"],
     ["ukiyo e", "ukiyoe", "japanese woodblock*"],
     "That's ukiyo-e, the Japanese woodblock print style of Hokusai and Hiroshige: bold outlines, flat color and "
     "stylized waves and landscapes.",
     "Ukiyo-e is the Japanese woodblock print style of Hokusai and Hiroshige: bold outlines, flat color and "
     "stylized waves and landscapes.",
     "To try it at home, carve a lino or soft rubber block and print with water-based block ink, or paint flat "
     "gouache shapes inside fine black ink lines."),
    ("street_art",
     ["banksy", "banksy's"],
     ["stencil art", "stencil graffiti"],
     "Banksy's style is stencil street art: crisp black-and-white figures sprayed through stencils, usually with a "
     "witty or political twist.",
     "Stencil art, Banksy's style, sprays crisp figures through cut stencils, usually with a witty twist.",
     "To try it legally, cut a stencil from card or acetate with a craft knife and spray it onto canvas, board or "
     "a legal wall, or dab acrylic through it with a sponge."),
    ("bob_ross",
     ["bob ross", "bob ross's", "joy of painting"],
     ["wet on wet", "alla prima"],
     "Bob Ross painted wet-on-wet, also called alla prima: each layer of oil paint goes onto wet paint, so a whole "
     "landscape is finished in one sitting.",
     "Wet-on-wet, or alla prima, means painting each layer of oil onto wet paint, so a whole picture is finished "
     "in one sitting.",
     "To try it, you need oil paints, a liquid white or clear base coat, a 2-inch brush, a fan brush and a palette "
     "knife, and his Joy of Painting episodes are free on YouTube to paint along with."),
    ("realism",
     ["edward hopper", "hopper's", "nighthawks"],
     [],
     "Edward Hopper's style is American Realism: quiet everyday scenes, like diners and empty streets, with strong "
     "light and simple shapes that feel lonely.",
     "",
     "To try it, paint a plain street, diner or room in low morning or evening light, simplify the details into "
     "flat planes and keep to a limited palette."),
    ("okeeffe",
     ["o'keeffe", "o'keeffe's", "okeeffe", "o keeffe", "georgia o'keeffe"],
     [],
     "Georgia O'Keeffe's style is American Modernism: huge close-up flowers, bones and desert hills with smooth "
     "gradients and simplified shapes.",
     "",
     "To try it, zoom in on one flower until it fills the canvas, and blend acrylics or oils softly from light to "
     "dark."),
    ("kahlo",
     ["frida kahlo*", "kahlo", "kahlo's", "frida's"],
     [],
     "Frida Kahlo's style blends Mexican folk art with a touch of Surrealism: flat, vivid colors, symbolic plants "
     "and animals, and frank self-portraits.",
     "",
     "To try it, paint a self-portrait in bright, flat acrylic, then surround yourself with flowers, animals and "
     "objects that stand for your own story."),
    ("expressionism",
     ["edvard munch", "munch's", "the scream"],
     ["expressionism", "expressionist", "expressionists"],
     "That's Expressionism, as in Edvard Munch's The Scream: distorted shapes and intense, unnatural colors that "
     "show a feeling rather than reality.",
     "Expressionism, as in Edvard Munch's The Scream, uses distorted shapes and intense, unnatural colors to show a "
     "feeling rather than reality.",
     "To try it, pick an emotion, then exaggerate the colors and shapes to match it with bold acrylics in "
     "swirling, rhythmic strokes."),
]


def _answer(names, intro_name, intro_style, tip):
    def answer(turn, ctx):
        padded = turn.padded
        named = any(" " + n.rstrip("*") in padded for n in names)
        return (intro_name if named or not intro_style else intro_style) + " " + tip
    return answer


ENTRIES = []
for _key, _names, _styles, _intro_name, _intro_style, _tip in _ROWS:
    ENTRIES.append({"id": "hobbies.art_styles." + _key,
                    "any": _names + _styles,
                    "also": [_STYLE],
                    "not": _NOT + _NOT_ROW.get(_key, []),
                    "answers": [_answer(_names, _intro_name, _intro_style, _tip)],
                    "ask": ""})
