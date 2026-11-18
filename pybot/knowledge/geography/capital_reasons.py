"""Why a country's capital is where it is, for pybot/modules/capital_checks.py ("Why is Canberra the
capital and not Sydney?", "How did Ottawa become the capital?", "Why?" after a capital answer).

REASONS maps a country's display name in pybot/knowledge/geography/capitals.py to the answer. CITIES
names the other cities people expect to be the capital (the rivals, the old capitals, the biggest city),
so "Why isn't Istanbul the capital?" finds Turkey; capitals themselves come from capitals.py. Keep each
answer under about 450 characters, the reason first."""

REASONS = {
    "the United States": (
        "Washington, D.C. was a compromise. In 1790 Congress agreed to build a new federal capital on the "
        "Potomac River, between the Northern and Southern states, in a deal that also had the federal "
        "government take on the states' war debts, and George Washington picked the site. It sits in its own "
        "district so no single state hosts the government; New York and Philadelphia were capitals before 1800."),
    "Canada": (
        "Ottawa was a compromise. In 1857 Queen Victoria chose it over Toronto, Montreal, Quebec City and "
        "Kingston because it sits on the border between English-speaking Ontario and French-speaking Quebec, "
        "and it was farther from the US border, so safer from attack. It became the capital of the new "
        "Dominion of Canada in 1867; Toronto is the largest city."),
    "Australia": (
        "Canberra exists because Sydney and Melbourne could not agree. When the colonies federated in 1901, "
        "both wanted to be the capital, so the constitution called for a new city in New South Wales at least "
        "100 miles (160 km) from Sydney, with Melbourne as the temporary seat. The site was chosen in 1908, "
        "Walter Burley Griffin and Marion Mahony Griffin designed it, and Parliament moved there in 1927."),
    "Brazil": (
        "Brazil moved its capital from Rio de Janeiro to Brasília in 1960 to develop the empty interior and put "
        "the government in the middle of the country. President Juscelino Kubitschek had the city built from "
        "scratch in under four years, planned by Lúcio Costa with buildings by Oscar Niemeyer. São Paulo is "
        "the largest city."),
    "Turkey": (
        "Ankara has been the capital since 1923, when Mustafa Kemal Atatürk founded the Republic. It had been "
        "the base of the independence war, sat safely in the middle of Anatolia, and marked a break from "
        "Istanbul, the old Ottoman capital, which the Allies had occupied after World War I. Istanbul is still "
        "the largest city and the business center."),
    "Switzerland": (
        "Bern has been Switzerland's 'federal city', where the government and parliament sit, since 1848; the "
        "constitution names no capital at all. It was a compromise: central, close to the line between "
        "German- and French-speaking Switzerland, and not one of the big rivals, Zurich or Geneva. Zurich is "
        "the largest city."),
    "Nigeria": (
        "Abuja replaced Lagos as the capital in 1991. It was chosen in 1976 because it sits near the center of "
        "the country, on neutral ground between the main regions (the Hausa-Fulani north, the Yoruba southwest "
        "and the Igbo southeast), while Lagos was crowded and on the coast. Lagos is still the largest city "
        "and the business hub."),
    "Pakistan": (
        "Islamabad was built in the 1960s to replace Karachi, the first capital. The government wanted a "
        "capital away from the crowded port and business hub, next to the army headquarters in Rawalpindi, "
        "closer to Kashmir and with a cooler climate. Karachi is still the largest city."),
    "India": (
        "The British moved India's capital from Calcutta (now Kolkata) to Delhi in 1911, because Delhi was the "
        "historic seat of earlier empires such as the Mughals and sat more centrally in the north. New Delhi "
        "was built as the new capital district, designed by Edwin Lutyens and Herbert Baker, and opened in "
        "1931. Mumbai is the country's financial center."),
    "Kazakhstan": (
        "Kazakhstan moved its capital from Almaty to Astana in 1997. Astana is more central, had room to grow "
        "and is closer to the north, while Almaty sits in an earthquake zone in the far southeast. The city was "
        "renamed Nur-Sultan in 2019 and went back to Astana in 2022; Almaty is still the largest city."),
    "Myanmar": (
        "In 2005 Myanmar's military government moved the capital from Yangon to Naypyidaw, a new city built in "
        "the middle of the country. Officials pointed to its central location, and many observers think "
        "security was a main reason. Yangon is still the largest city."),
    "New Zealand": (
        "Wellington replaced Auckland as the capital in 1865 because it sits in the middle of the country, on "
        "Cook Strait between the North and South Islands. Leaders worried that the fast-growing South Island "
        "might break away if the capital stayed far north in Auckland, which is still the largest city."),
    "China": (
        "Beijing has been China's capital for most of the last 700 years, under the Yuan, Ming and Qing "
        "dynasties, and the People's Republic made it the capital again in 1949. Its imperial past, with the "
        "Forbidden City at its heart, made it the natural seat of government. Shanghai is the largest city and "
        "the financial center."),
    "Vietnam": (
        "Hanoi has been the seat of Vietnamese rulers for about a thousand years, since 1010, when it was "
        "called Thang Long. It was the capital of North Vietnam and stayed the capital when the country "
        "reunified in 1976. Ho Chi Minh City, once Saigon, is the largest city and the business hub."),
    "Morocco": (
        "Rabat became the capital in 1912, when the French made it the seat of their protectorate, and it "
        "stayed the capital after independence in 1956. Casablanca is the largest city and the economic "
        "center, and Fes and Marrakech were capitals in earlier centuries."),
    "Tanzania": (
        "Tanzania chose Dodoma as its capital in 1973 because it lies in the center of the country, to spread "
        "development inland from the coast. Parliament moved there in 1996 and most government offices "
        "followed over the next two decades. Dar es Salaam is still the largest city and the business center."),
    "Germany": (
        "Berlin became the capital of reunified Germany in 1990, and in 1991 parliament voted narrowly to move "
        "the government there from Bonn, West Germany's capital; the move was finished by 1999. Berlin had "
        "been the capital before World War II and is also the largest city."),
    "the Netherlands": (
        "Amsterdam is the capital under the constitution, but the government, the parliament and the Supreme "
        "Court sit in The Hague, where the king works too. The split is centuries old: The Hague was the seat "
        "of the counts of Holland and later of the Dutch Republic's government, while Amsterdam became the "
        "official capital in the 1800s."),
    "Bolivia": (
        "Bolivia has two capitals: Sucre is the constitutional capital and home of the Supreme Court, while La "
        "Paz is the seat of government, with the president and congress. La Paz took over most government "
        "roles after a civil war in 1899. Santa Cruz is the largest city."),
    "South Africa": (
        "South Africa has three capitals, a compromise from when four colonies united in 1910: Pretoria is the "
        "executive capital (the president and cabinet), Cape Town the legislative one (parliament) and "
        "Bloemfontein the judicial one. Johannesburg is the largest city but none of the three."),
    "Japan": (
        "Tokyo became the capital in 1868, when Emperor Meiji moved from Kyoto to Edo and renamed it Tokyo, "
        "'eastern capital'. The shoguns had already ruled Japan from Edo since 1603, so it was the real center "
        "of power. Kyoto had been the imperial capital for more than a thousand years before that."),
    "Russia": (
        "Moscow became the capital again in 1918, when the Bolsheviks moved the government from Petrograd (St. "
        "Petersburg), which was close to the World War I front. Peter the Great had moved the capital to St. "
        "Petersburg in 1712 to face Europe; before that Moscow had been the capital for centuries."),
    "Italy": (
        "Rome became the capital of unified Italy in 1871, after Turin (1861 to 1865) and Florence (1865 to "
        "1871). As the heart of the ancient Roman Empire and of the Catholic Church it was the symbolic choice, "
        "but it only joined the kingdom in 1870, when Italian troops took it from the Pope."),
    "Spain": (
        "Madrid has been Spain's capital since 1561, when King Philip II moved his court there. It sits almost "
        "in the exact middle of the Iberian Peninsula, which made it easy to rule the whole country from; "
        "before that the court moved between cities such as Toledo and Valladolid."),
    "Belize": (
        "Belize moved its capital from Belize City to Belmopan after Hurricane Hattie wrecked the coastal city "
        "in 1961. Belmopan was built about 80 km (50 miles) inland, on higher ground, and became the capital "
        "in 1970. Belize City is still the largest city."),
    "Côte d'Ivoire": (
        "Yamoussoukro became the official capital in 1983 because it was the home village of the country's "
        "first president, Félix Houphouët-Boigny. Abidjan is still the largest city and the economic capital, "
        "where most government offices and embassies remain."),
}

# Cities people expect to be the capital, normalized: {name: country display name}.
CITIES = {
    "new york": "the United States", "new york city": "the United States", "nyc": "the United States",
    "philadelphia": "the United States", "washington": "the United States",
    "toronto": "Canada", "montreal": "Canada", "quebec city": "Canada", "kingston": "Canada",
    "sydney": "Australia", "melbourne": "Australia",
    "rio": "Brazil", "rio de janeiro": "Brazil", "sao paulo": "Brazil", "brasilia": "Brazil",
    "istanbul": "Turkey", "constantinople": "Turkey",
    "zurich": "Switzerland", "geneva": "Switzerland",
    "lagos": "Nigeria", "karachi": "Pakistan", "rawalpindi": "Pakistan",
    "calcutta": "India", "kolkata": "India", "mumbai": "India", "bombay": "India", "delhi": "India",
    "almaty": "Kazakhstan", "nur sultan": "Kazakhstan", "yangon": "Myanmar", "rangoon": "Myanmar",
    "auckland": "New Zealand", "shanghai": "China", "ho chi minh city": "Vietnam", "saigon": "Vietnam",
    "casablanca": "Morocco", "marrakech": "Morocco", "dar es salaam": "Tanzania", "bonn": "Germany",
    "the hague": "the Netherlands", "la paz": "Bolivia", "cape town": "South Africa",
    "bloemfontein": "South Africa", "johannesburg": "South Africa", "kyoto": "Japan", "edo": "Japan",
    "st petersburg": "Russia", "saint petersburg": "Russia", "turin": "Italy", "florence": "Italy",
    "toledo": "Spain", "belize city": "Belize", "abidjan": "Côte d'Ivoire",
}

# "Is the capital always the biggest city?"
NOT_ALWAYS_BIGGEST = (
    "No, not always. Many capitals are also the biggest city, like London, Paris, Tokyo and Mexico City, but "
    "plenty are not: Washington, D.C. (New York is bigger), Ottawa (Toronto), Canberra (Sydney), Brasília "
    "(São Paulo), Ankara (Istanbul) and Bern (Zurich). Those capitals were often picked as a compromise "
    "between rival cities or built somewhere more central.")
