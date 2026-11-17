"""African countries for pybot/modules/places.py. One row per country:

    (display name, continent, where, languages, currency)

display name  exactly as in pybot/knowledge/geography/capitals.py COUNTRIES, whose aliases it shares
continent     "Africa", or a whole sentence (ending in ".") for a country that spans two continents
where         completes "<Country> is ...": region, coast and neighbors; a whole sentence if it ends in "."
languages     completes "In <Country>, people speak ..."; a whole sentence if it ends in "."
currency      completes "<Country> uses ..."; a whole sentence if it ends in "."
"""

COUNTRIES = [
    ("Algeria", "Africa",
     "in North Africa, on the Mediterranean coast between Morocco and Tunisia, and it is the largest country in Africa",
     "Arabic and Tamazight (Berber), and French is widely used in business", "the Algerian dinar (DZD)"),
    ("Angola", "Africa", "in southern Africa, on the Atlantic coast north of Namibia",
     "Portuguese, along with local languages such as Umbundu and Kimbundu", "the Angolan kwanza (AOA)"),
    ("Benin", "Africa", "in West Africa, a narrow country between Togo and Nigeria with a short coast on the Gulf of Guinea",
     "French, plus local languages such as Fon and Yoruba", "the West African CFA franc (XOF)"),
    ("Botswana", "Africa",
     "a landlocked country in southern Africa, north of South Africa, home to the Kalahari Desert and the Okavango Delta",
     "English and Setswana", "the Botswana pula (BWP)"),
    ("Burkina Faso", "Africa", "a landlocked country in West Africa, between Mali, Niger, Ghana and Côte d'Ivoire",
     "Mooré, Dyula and Fula, and French is widely used in government and schools", "the West African CFA franc (XOF)"),
    ("Burundi", "Africa",
     "a small landlocked country in East Africa, on Lake Tanganyika between Rwanda, Tanzania and the Democratic "
     "Republic of the Congo", "Kirundi, French and English", "the Burundian franc (BIF)"),
    ("Cape Verde", "Africa", "an island country in the Atlantic Ocean, about 570 km (350 miles) off the coast of Senegal",
     "Portuguese and Cape Verdean Creole (Kriolu)", "the Cape Verdean escudo (CVE)"),
    ("Cameroon", "Africa", "in Central Africa, on the Gulf of Guinea between Nigeria and Gabon",
     "French and English, both official, plus more than 200 local languages", "the Central African CFA franc (XAF)"),
    ("the Central African Republic", "Africa",
     "a landlocked country in the middle of Africa, between Chad, Sudan, South Sudan, the Democratic Republic of the "
     "Congo and Cameroon", "Sango and French", "the Central African CFA franc (XAF)"),
    ("Chad", "Africa", "a large landlocked country in north-central Africa, south of Libya, with Lake Chad on its western edge",
     "French and Arabic, plus more than 100 local languages", "the Central African CFA franc (XAF)"),
    ("the Comoros", "Africa", "a group of islands in the Indian Ocean, between Mozambique and Madagascar",
     "Comorian (Shikomori), Arabic and French", "the Comorian franc (KMF)"),
    ("the Democratic Republic of the Congo", "Africa",
     "in Central Africa, the second-largest country on the continent, straddling the equator with a short Atlantic "
     "coast at the mouth of the Congo River", "French, plus Lingala, Swahili, Kikongo and Tshiluba",
     "the Congolese franc (CDF)"),
    ("the Republic of the Congo", "Africa",
     "in Central Africa, just west of the Congo River across from the Democratic Republic of the Congo, with a short "
     "Atlantic coast", "French, plus Lingala and Kituba", "the Central African CFA franc (XAF)"),
    ("the Congo", "Africa",
     "There are two Congos, side by side in Central Africa: the large Democratic Republic of the Congo, with its "
     "capital at Kinshasa, and the smaller Republic of the Congo just across the Congo River, with its capital at "
     "Brazzaville.",
     "Both Congos use French as their official language, and Lingala is widely spoken in each.",
     "The Democratic Republic of the Congo uses the Congolese franc, and the Republic of the Congo uses the Central "
     "African CFA franc."),
    ("Côte d'Ivoire", "Africa", "in West Africa, on the Gulf of Guinea between Liberia and Ghana",
     "French, plus about 70 local languages such as Dyula and Baoulé", "the West African CFA franc (XOF)"),
    ("Djibouti", "Africa", "in the Horn of Africa, on the Gulf of Aden and the Red Sea, between Eritrea, Ethiopia and Somalia",
     "French and Arabic, plus Somali and Afar", "the Djiboutian franc (DJF)"),
    ("Egypt",
     "Egypt is in Africa, in the northeast corner of the continent, and its Sinai Peninsula reaches across into Asia.",
     "in the northeast corner of Africa, on the Mediterranean and Red Sea coasts, with the Sinai Peninsula reaching into "
     "Asia and the Nile running its whole length",
     "Arabic, and Egyptian Arabic is the everyday dialect", "the Egyptian pound (EGP)"),
    ("Equatorial Guinea", "Africa",
     "in Central Africa: a mainland strip between Cameroon and Gabon plus Bioko Island in the Gulf of Guinea",
     "Spanish, French and Portuguese, and it is the only African country with Spanish as an official language",
     "the Central African CFA franc (XAF)"),
    ("Eritrea", "Africa", "in the Horn of Africa, on the Red Sea coast north of Ethiopia",
     "Tigrinya, Arabic and English, its main working languages", "the Eritrean nakfa (ERN)"),
    ("Eswatini", "Africa", "a small landlocked kingdom in southern Africa, between South Africa and Mozambique",
     "Swazi (siSwati) and English", "the lilangeni (SZL), and the South African rand is accepted too"),
    ("Ethiopia", "Africa", "a landlocked country in the Horn of Africa, west of Somalia and south of Eritrea",
     "Amharic as the federal working language, plus Oromo, Tigrinya, Somali and Afar", "the Ethiopian birr (ETB)"),
    ("Gabon", "Africa",
     "in Central Africa, on the Atlantic coast right on the equator, between Equatorial Guinea, Cameroon and the "
     "Republic of the Congo", "French, plus Fang and other local languages", "the Central African CFA franc (XAF)"),
    ("the Gambia", "Africa",
     "in West Africa, the smallest country on the African mainland: a thin strip along the Gambia River, surrounded by "
     "Senegal except for its Atlantic coast", "English, plus Mandinka, Wolof and Fula", "the Gambian dalasi (GMD)"),
    ("Ghana", "Africa", "in West Africa, on the Gulf of Guinea between Côte d'Ivoire and Togo",
     "English, plus Akan (Twi), Ewe, Ga and other local languages", "the Ghanaian cedi (GHS)"),
    ("Guinea", "Africa", "in West Africa, on the Atlantic coast between Guinea-Bissau and Sierra Leone",
     "French, plus Fula (Pular), Mandinka and Susu", "the Guinean franc (GNF)"),
    ("Guinea-Bissau", "Africa", "a small country in West Africa, on the Atlantic coast between Senegal and Guinea",
     "Portuguese, and Guinea-Bissau Creole (Kriol) is the everyday language", "the West African CFA franc (XOF)"),
    ("Kenya", "Africa",
     "in East Africa, on the Indian Ocean coast, straddling the equator between Tanzania, Uganda, South Sudan, "
     "Ethiopia and Somalia", "Swahili and English", "the Kenyan shilling (KES)"),
    ("Lesotho", "Africa", "a small mountain kingdom in southern Africa, completely surrounded by South Africa",
     "Sesotho and English", "the Lesotho loti (LSL), and the South African rand is accepted too"),
    ("Liberia", "Africa", "in West Africa, on the Atlantic coast between Sierra Leone, Guinea and Côte d'Ivoire",
     "English, plus about 20 local languages such as Kpelle", "the Liberian dollar (LRD), and US dollars are widely used too"),
    ("Libya", "Africa", "in North Africa, on the Mediterranean coast between Egypt and Tunisia, and most of it is Sahara Desert",
     "Arabic, and Tamazight (Berber) is spoken in some communities", "the Libyan dinar (LYD)"),
    ("Madagascar", "Africa",
     "a large island in the Indian Ocean, about 400 km (250 miles) off the southeast coast of Africa across the "
     "Mozambique Channel, and the fourth-largest island in the world", "Malagasy and French", "the Malagasy ariary (MGA)"),
    ("Malawi", "Africa", "a landlocked country in southeast Africa, along Lake Malawi between Zambia, Tanzania and Mozambique",
     "English and Chichewa", "the Malawian kwacha (MWK)"),
    ("Mali", "Africa", "a large landlocked country in West Africa, stretching from the Sahara south to the Niger River",
     "Bambara most widely, alongside a dozen other national languages, and French is used in government and schools",
     "the West African CFA franc (XOF)"),
    ("Mauritania", "Africa", "in northwest Africa, on the Atlantic coast between Western Sahara and Senegal, and mostly desert",
     "Arabic, plus Pulaar, Soninke and Wolof, and French is widely used", "the Mauritanian ouguiya (MRU)"),
    ("Mauritius", "Africa",
     "an island country in the Indian Ocean, about 2,000 km (1,200 miles) off the southeast coast of Africa, east of "
     "Madagascar", "Mauritian Creole in everyday life, with English and French in government and schools",
     "the Mauritian rupee (MUR)"),
    ("Morocco", "Africa",
     "in northwest Africa, on the Atlantic and Mediterranean coasts, just 14 km (9 miles) across the Strait of "
     "Gibraltar from Spain", "Arabic and Tamazight (Berber), and French is widely used in business",
     "the Moroccan dirham (MAD)"),
    ("Mozambique", "Africa", "in southeast Africa, on a long Indian Ocean coast across from Madagascar",
     "Portuguese, plus local languages such as Makhuwa, Sena and Tsonga", "the Mozambican metical (MZN)"),
    ("Namibia", "Africa", "in southwest Africa, on the Atlantic coast between Angola and South Africa, home to the Namib Desert",
     "English, plus Oshiwambo, Afrikaans, German and other local languages",
     "the Namibian dollar (NAD), which is pegged to the South African rand, also accepted there"),
    ("Niger", "Africa",
     "a large landlocked country in West Africa, between Algeria, Libya, Chad, Nigeria and Mali, and mostly Sahara Desert",
     "Hausa most widely, plus Zarma and other local languages, and French is also used", "the West African CFA franc (XOF)"),
    ("Nigeria", "Africa", "in West Africa, on the Gulf of Guinea between Benin and Cameroon, and it is Africa's most populous country",
     "English, plus Hausa, Yoruba, Igbo and more than 500 other languages", "the Nigerian naira (NGN)"),
    ("Rwanda", "Africa",
     "a small landlocked country in East Africa, just south of the equator, between Uganda, Tanzania, Burundi and the "
     "Democratic Republic of the Congo", "Kinyarwanda, English, French and Swahili", "the Rwandan franc (RWF)"),
    ("São Tomé and Príncipe", "Africa", "a small island country in the Gulf of Guinea, off the west coast of Central Africa near Gabon",
     "Portuguese", "the São Tomé and Príncipe dobra (STN)"),
    ("Senegal", "Africa", "in West Africa, on the Atlantic coast at the continent's westernmost point, wrapped around the Gambia",
     "French, and Wolof is the most widely spoken language", "the West African CFA franc (XOF)"),
    ("Seychelles", "Africa", "an island country of 115 islands in the Indian Ocean, about 1,500 km (930 miles) east of Kenya",
     "Seychellois Creole, English and French", "the Seychellois rupee (SCR)"),
    ("Sierra Leone", "Africa", "in West Africa, on the Atlantic coast between Guinea and Liberia",
     "English, and Krio is the everyday language most people share", "the Sierra Leonean leone (SLE)"),
    ("Somalia", "Africa",
     "in the Horn of Africa, on the continent's eastern tip, with a long coast on the Gulf of Aden and the Indian Ocean",
     "Somali and Arabic", "the Somali shilling (SOS), and US dollars are widely used too"),
    ("South Africa", "Africa", "at the southern tip of Africa, between the Atlantic and Indian Oceans",
     "South Africa has 12 official languages, including Zulu, Xhosa, Afrikaans, English and South African Sign "
     "Language. Zulu is the most common home language, and English is widely used in business and government.",
     "the South African rand (ZAR)"),
    ("South Sudan", "Africa", "a landlocked country in east-central Africa, south of Sudan, and the world's newest country, since 2011",
     "English, plus Juba Arabic and local languages such as Dinka and Nuer", "the South Sudanese pound (SSP)"),
    ("Sudan", "Africa", "in northeast Africa, on the Red Sea south of Egypt, with the Nile running through it",
     "Arabic and English", "the Sudanese pound (SDG)"),
    ("Tanzania", "Africa",
     "in East Africa, on the Indian Ocean coast south of Kenya, home to Mount Kilimanjaro and the islands of Zanzibar",
     "Swahili and English", "the Tanzanian shilling (TZS)"),
    ("Togo", "Africa", "a narrow country in West Africa, between Ghana and Benin, with a short coast on the Gulf of Guinea",
     "French, plus Ewe and Kabiye", "the West African CFA franc (XOF)"),
    ("Tunisia", "Africa", "in North Africa, on the Mediterranean coast between Algeria and Libya, and the northernmost country in Africa",
     "Arabic (Tunisian Arabic in everyday life), and French is widely used", "the Tunisian dinar (TND)"),
    ("Uganda", "Africa",
     "a landlocked country in East Africa, on the equator and on Lake Victoria, between Kenya, Tanzania, Rwanda, the "
     "Democratic Republic of the Congo and South Sudan", "English and Swahili, and Luganda is widely spoken",
     "the Ugandan shilling (UGX)"),
    ("Zambia", "Africa",
     "a landlocked country in southern Africa, between the Democratic Republic of the Congo, Tanzania, Malawi, "
     "Mozambique, Zimbabwe, Botswana, Namibia and Angola", "English, plus Bemba, Nyanja, Tonga and Lozi",
     "the Zambian kwacha (ZMW)"),
    ("Zimbabwe", "Africa",
     "a landlocked country in southern Africa, between Zambia, Mozambique, South Africa and Botswana, home to Victoria Falls",
     "Zimbabwe has 16 official languages. Shona is the most widely spoken, followed by Ndebele, and English is used in "
     "government, business and schools.",
     "the Zimbabwe Gold (ZiG), introduced in 2024, and US dollars are widely used too"),
]
