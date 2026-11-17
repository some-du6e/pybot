"""Souvenir cells: {place id: {"souvenirs": text}}, merged into the places tables by
modules/travel_destinations.py, for places whose region tables had none. They answer "What are
some popular souvenirs from Germany?" or "What should I bring back from Seoul?" with the place's
own foods, drinks and crafts by name, plus one buying tip."""

CELLS = {
    "europe": {
        "souvenirs": "Europe's best souvenirs are local specialties: chocolate from Belgium or Switzerland, "
                     "olive oil and limoncello from Italy, wine, macarons or perfume from France, Delft blue "
                     "pottery from the Netherlands, Bohemian crystal from Prague, and leather goods from Florence "
                     "or Spain. Markets beat airport shops on price.",
    },
    "scotland": {
        "souvenirs": "Popular Scottish souvenirs are a tartan scarf or blanket, cashmere or Harris Tweed (look for "
                     "the orb label), a bottle of single malt whisky, shortbread and tablet, a fudge-like sweet, "
                     "and Celtic silver jewelry. Distillery shops sell bottles you can't find at home.",
    },
    "germany": {
        "souvenirs": "Popular German souvenirs are a Black Forest cuckoo clock, carved nutcrackers and Christmas "
                     "ornaments, a beer stein, Nuremberg Lebkuchen gingerbread, Ritter Sport and Haribo, a bottle "
                     "of Riesling, and a Steiff teddy bear. Christmas markets and Rothenburg's shops are full of "
                     "handmade pieces.",
    },
    "switzerland": {
        "souvenirs": "The classic Swiss souvenirs are chocolate (Läderach, Sprüngli or Lindt), a Victorinox Swiss "
                     "Army knife, a Swiss watch, vacuum-packed Gruyère or Appenzeller cheese, a cowbell, and "
                     "Ricola sweets. Supermarkets like Coop and Migros sell good chocolate for much less than "
                     "tourist shops.",
    },
    "prague": {
        "souvenirs": "Good Prague souvenirs are Bohemian crystal and glass, red Czech garnet jewelry, a wooden "
                     "marionette, Becherovka herbal liqueur, Mucha art prints, and spa wafers from Karlovy Vary. "
                     "Buy crystal and garnets from reputable shops like Moser or Granát Turnov rather than street "
                     "stalls.",
    },
    "croatia": {
        "souvenirs": "Popular Croatian souvenirs are Istrian olive oil and truffles, Hvar lavender, Pag lace and "
                     "cheese, red licitar gingerbread hearts, Maraschino cherry liqueur from Zadar, and a silk "
                     "necktie, since the cravat was invented in Croatia (Croata sells the classics).",
    },
    "istanbul": {
        "souvenirs": "The best Istanbul souvenirs are Turkish delight and baklava, Turkish coffee with a copper "
                     "cezve pot, spices and teas from the Spice Bazaar, evil eye (nazar) charms, Iznik-style "
                     "ceramics, cotton peshtemal towels, and kilims or rugs. Haggle in the Grand Bazaar: start at "
                     "about half the first price.",
    },
    "china": {
        "souvenirs": "Popular Chinese souvenirs are silk scarves from Suzhou or Hangzhou, tea like Longjing green "
                     "or pu'er with a small clay teapot, chopsticks, paper cuttings, calligraphy brushes, cloisonné "
                     "and panda goods from Chengdu. Bargain hard at markets, and buy jade only from reputable "
                     "stores.",
    },
    "india": {
        "souvenirs": "Popular Indian souvenirs are pashmina shawls, block-printed textiles from Jaipur, spices and "
                     "masala chai, Darjeeling or Assam tea, silver jewelry, sandalwood carvings and brassware. "
                     "Government emporiums have fair fixed prices; elsewhere, bargain with a smile.",
    },
    "vietnam": {
        "souvenirs": "Great Vietnamese souvenirs are a conical nón lá hat, lacquerware, silk, Bat Trang ceramics, "
                     "Vietnamese coffee with a phin filter, and embroidery. In Hoi An, a tailor can make a suit or "
                     "dress to measure in a day or two, so it's worth planning for a fitting.",
    },
    "korea": {
        "souvenirs": "Popular Korean souvenirs are skincare and sheet masks from Olive Young or Myeongdong, red "
                     "ginseng, K-pop merch, celadon pottery, hanbok-inspired accessories and fans from Insadong, "
                     "and snacks like honey butter chips. Tourists get a VAT refund on bigger purchases.",
    },
    "singapore": {
        "souvenirs": "Popular Singapore souvenirs are kaya coconut jam, TWG tea, Bengawan Solo cookies, Tiger "
                     "Balm, Peranakan tiles and beaded slippers, a gold-dipped orchid from RISIS, and bak kwa "
                     "barbecued pork jerky (check your country's rules on meat).",
    },
    "dubai": {
        "souvenirs": "The best Dubai souvenirs are dates from Bateel, Arabic coffee with a brass dallah pot, oud "
                     "perfume and attar from the Perfume Souk, saffron and spices, camel milk chocolate, pashminas "
                     "and Arabic lanterns. Gold Souk prices go by weight plus a making charge, and the charge is "
                     "negotiable.",
    },
    "maldives": {
        "souvenirs": "Good Maldives souvenirs are a model dhoni boat, lacquered wooden boxes, woven thundu kunaa "
                     "mats, coconut and coir crafts, and Maldivian hot sauce or dried tuna from Malé's markets. "
                     "Don't buy coral, shells or turtle shell: taking them out of the country is illegal.",
    },
    "las_vegas": {
        "souvenirs": "Fun Las Vegas souvenirs are a real casino chip from your favorite casino, anything with the "
                     "'Welcome to Fabulous Las Vegas' sign, Ethel M chocolates, a deck of used casino cards, and "
                     "M&M's World goodies. The shops on Fremont Street are cheaper than the Strip.",
    },
    "disney_world": {
        "souvenirs": "Favorite Disney World souvenirs are Mickey ears, trading pins, a Spirit Jersey, a refillable "
                     "popcorn bucket and your MagicBand, plus gifts from the 11 country pavilions at EPCOT. Shop "
                     "near the end of the day and have bags sent to the front of the park so you don't carry "
                     "them.",
    },
    "san_francisco": {
        "souvenirs": "Popular San Francisco souvenirs are Ghirardelli chocolate, a Boudin sourdough loaf, See's "
                     "Candies, Golden Gate Bridge and Alcatraz gear, a cable car ornament, and fortune cookies from "
                     "the Golden Gate Fortune Cookie Factory in Chinatown. The Ferry Building has local treats to "
                     "take home.",
    },
    "los_angeles": {
        "souvenirs": "Popular Los Angeles souvenirs are Hollywood keepsakes like a Walk of Fame star or Oscar "
                     "replica, a Dodgers cap, See's Candies, studio-tour merch, In-N-Out gear, and surf wear from "
                     "Venice Beach. The Original Farmers Market has local treats.",
    },
    "washington_dc": {
        "souvenirs": "Good Washington, D.C. souvenirs come from the museum shops: astronaut ice cream from Air and "
                     "Space, a copy of the Declaration of Independence from the National Archives, the official "
                     "White House Christmas ornament, presidential books, and cherry blossom gifts.",
    },
    "chicago": {
        "souvenirs": "Popular Chicago souvenirs are a tin of Garrett Popcorn's Chicago Mix, Frango mints, a frozen "
                     "Lou Malnati's deep-dish pizza (they ship), Cubs or Bulls gear, anything with the Chicago "
                     "flag's four red stars, and Cloud Gate (the Bean) keepsakes.",
    },
    "new_orleans": {
        "souvenirs": "Popular New Orleans souvenirs are pralines, beignet mix and chicory coffee from Café du "
                     "Monde, Louisiana hot sauce, Mardi Gras beads and masks, a jazz record from Frenchmen Street, "
                     "and art from the painters around Jackson Square.",
    },
    "alaska": {
        "souvenirs": "Popular Alaska souvenirs are smoked salmon, an ulu knife, birch syrup, a qiviut (musk ox "
                     "wool) scarf, gold nugget jewelry and Alaska Native art. For authentic Native crafts, look "
                     "for the Silver Hand tag.",
    },
    "miami": {
        "souvenirs": "Popular Miami souvenirs are Cuban coffee and a stovetop cafetera, hand-rolled cigars and a "
                     "guayabera shirt from Little Havana, Art Deco prints from South Beach, and from the Keys, key "
                     "lime treats and hot sauce.",
    },
    "caribbean": {
        "souvenirs": "Popular Caribbean souvenirs are local rum (Appleton from Jamaica, Mount Gay from Barbados), "
                     "Jamaican Blue Mountain coffee, hot sauces, spices from Grenada, Larimar jewelry from the "
                     "Dominican Republic and Bahamian straw work. Buy rum on the island; it's cheaper than at the "
                     "airport.",
    },
    "costa_rica": {
        "souvenirs": "Popular Costa Rican souvenirs are coffee from a farm tour or Café Britt, Salsa Lizano, a "
                     "painted oxcart from Sarchí, Boruca masks, local chocolate, and wooden bowls. Supermarkets "
                     "sell the same coffee and sauce for less than souvenir shops.",
    },
    "canada": {
        "souvenirs": "Popular Canadian souvenirs are maple syrup and maple candy, icewine from Niagara, smoked "
                     "salmon from British Columbia, Inuit art (look for the igloo tag), and snacks like Coffee "
                     "Crisp bars and ketchup chips.",
    },
    "south_africa": {
        "souvenirs": "Popular South African souvenirs are rooibos tea, biltong, Amarula cream liqueur, Cape "
                     "Winelands wine, Zulu beadwork and baskets, wire art and shweshwe fabric. Markets like "
                     "Greenmarket Square in Cape Town are good for crafts; bargain politely.",
    },
    "new_zealand": {
        "souvenirs": "Popular New Zealand souvenirs are mānuka honey, a carved pounamu (greenstone) pendant, merino "
                     "or possum-merino knitwear, Whittaker's chocolate, Marlborough wine, and Hobbiton gifts. Buy "
                     "pounamu from a shop that guarantees it's New Zealand stone.",
    },
    "grand_canyon": {
        "souvenirs": "The best Grand Canyon souvenirs are Native American crafts like Navajo rugs, Hopi kachina "
                     "dolls and Zuni silver jewelry at Hopi House and Desert View, a National Parks passport stamp, "
                     "and books and maps from the Grand Canyon Conservancy stores.",
    },
    "yellowstone": {
        "souvenirs": "Popular Yellowstone souvenirs are huckleberry treats (jam, taffy and chocolate), a National "
                     "Parks passport stamp, bison and bear plush toys, and Old Faithful mugs and pins. The "
                     "Yellowstone Forever park stores fund the park's programs.",
    },
}
