# Technology

Knowledge files in `pybot/knowledge/technology/`, one per sub-topic:

| file | covers |
|------|--------|
| `internet.py` | browsers, incognito, clearing data, HTTP(S), IP, DNS, URLs, Wi-Fi vs data, routers, cloud, cookies, VPN, censorship, speeds, fiber/5G, Bluetooth, search engines, email, building a website |
| `software.py` | word processors, office suites, spreadsheets, slides, apps that sync phone and computer, notes apps, OS, updates, photo/video editing, messaging and video-call apps, video-call tips |
| `programming.py` | which language (answer picks games / web / data / mobile / beginner from the user's words), learning to code, kids coding, building an app, algorithms |
| `computer_history.py` | first computer (Babbage, ENIAC), first PCs, ARPANET and TCP/IP, the web, first phones, first email |
| `security.py` | malware, virus protection and signs, antivirus, phone and computer hacking, hacked accounts, app safety, passwords, managers, 2FA, passkeys, phishing, scams, public and home Wi-Fi, video-call security, privacy, parental controls, webcams, backups |
| `social_media.py` | analytics, platforms, privacy settings, growing an audience, scrolling less (adults), cyberbullying, influencers, hashtags |
| `howto.py` | screenshots and screen recording, phone or laptop to TV, photos to computer, lost phone, uninstalling, shortcuts, Wi-Fi passwords, cleaning, sleep vs shut down, old devices, organizing files, eye strain, beginners and helping parents, pop-ups and ads, to-do apps, Linux |
| `ai_crypto.py` | AI and jobs, everyday AI use, AI risks and accuracy, how AI learns, crypto as an investment (definitions stay in the glossary) |
| `apps.py` | "popular X apps" from any area: fitness, learning or making music, music streaming, kids' learning, online courses (answer follows the subject), languages, meditation, recipes and learning to cook, travel, reading, shops for electronics; each needs the app word, the purpose and a recommendation ask. Shared lists and helpers for the files below |
| `apps_home.py` | pets (care, training, sitters, adoption, lost, GPS), baby trackers, pregnancy, babysitters, family calendars, location sharing, chores, home design and paint colors, plants and gardens, finding a home, handymen, co-parenting, making friends, meal kits, weddings |
| `apps_media.py` | podcasts, streaming films and TV, movie tickets, finding new music, singing and karaoke, news, radio, naming a song, tuners, photo prints, drawing, chess, fantasy sports |
| `apps_health.py` | period tracking, medication reminders, finding a doctor, mental health, quitting smoking, fasting, water reminders, sleep sounds, habit trackers, journaling |
| `apps_out.py` | birds, stars, trails and campsites, parking, public transit, rides, car sharing, severe weather alerts, fishing, golf, sports teams, translation, food delivery, secondhand, outfits |
| `apps_study.py` | flashcards and studying, homework help, typing, focus and blockers, time tracking |
| `troubleshooting.py` | video calls (connection, audio), slow computer/phone/internet, Wi-Fi drops, phone signal, battery, overheating, printers, freezes, won't turn on, storage, Bluetooth, passwords and passcodes, charging, water, cracked screens, restarts |
| `video_calls.py` | video-call etiquette (camera on, mute, eating, leaving early), crosstalk, fatigue, lighting, backgrounds, robotic audio, gatecrashers, recording consent, camera not working |
| `app_store.py` | app refunds, cancelling subscriptions and trials, kids' in-app purchases, publishing fees, which language apps use, no-code app and website builders |
| `social_aspects.py` | how often to post, video length, getting views, paid ads, which metrics matter (engagement rates: `entertainment/social_music_aspects.py`); comparing yourself, opening apps on autopilot, taking a break |
| `web_basics.py` | 404 and 5xx errors, what a server does, 2.4/5/6 GHz, censorship by country, what's blocked in China, what clearing cache or cookies does, punch cards, ENIAC, antivirus on a Mac |
| `security_aspects.py` | after clicking a suspicious link, browser-saved passwords, how often to change passwords, location permissions |
| `apps_aspects.py` | downloading music or shows to play offline, whether Google Docs is free |
| `label_asks.py` | label asks that had no entry (#860): LAN, FTP, how email travels, sponsored review videos, writing a review, "verified purchase", editing Reels/TikToks, faceless content, call gear, telling someone they're unmuted, talking over people, shopping-app notifications, app-only deals, network switches, MAC addresses, ports, webinar vs meeting, multitasking in meetings, phone plans, thumbnails, business post ideas, removing someone from a photo |

Devices (buying phones, laptops, cameras, wearables, smart home) are covered by the devices module: see "Devices" below.
Plain "what is X?" definitions usually go to the glossary module (`pybot/glossary/`, score
about 0.72), which outranks these entries (0.45 to 0.8); these entries answer the other asks
(how to, which one, is it safe, problem statements).

Patterns that worked (dev replies went from about 0.05 to 0.85-0.96):

- Lead with the fix or the answer, then two or three named steps, 300-450 characters.
- Troubleshooting: likely cause first ("choppy video is almost always the connection").
- Match the ask in `any`, the topic in `also`, and keep near misses out with `not`: flu virus,
  baking cookies, house windows, home alarm systems, life hacks, slow cookers, car batteries,
  connecting flights, wine pairing, "stuck on a level", "crash course".
- A phrase that already names the problem ("bad wifi", "wifi extender") goes in a sibling
  entry with no `also` group and the same answer, instead of adding loose words like "bad" or
  "better" to the topic entry's `also` group.
- Every extra `any` hit adds 0.1, so do not list nested synonyms ("web browser" and "browser")
  in a broad entry, or it will outrank the specific ones.

Tests: `tests/test_technology_knowledge.py` loads only the `technology.*` entries and checks
routing of invented phrasings and near misses, so other modules answering first does not break it.
Apps by purpose (`apps*.py`): each entry needs an app word (`APP`, or sites and services), a
purpose group and `LIST_ASK`, and leaves out `APP_TROUBLE` (crashes, cancelling, privacy, making an
app) and look-alike purposes (a BBQ smoker, a TV remote, "stars" of a movie, "good news" at work).
Where the topic words are broad (pets, plants), a third group lists the purposes the answers cover,
so "an app to keep my dog calm in storms" stays with the pet entries; an answer function that
returns "" would also drop every other knowledge entry for that message. `answer()` opens with
"Yes," for "is there / are there" asks. On the first eval these entries moved 1 val reply and no
dev reply: they are for gold-style asks that dev and val barely sample.
Budgeting apps are left out on purpose: on one val prompt the judge kept answering in prose
(the reference recommends Mint, which shut down in 2024) instead of a verdict, which fails the
whole eval. The eval is the end-to-end check: rebase right before `swarm eval`, or a merge landing mid-run
shows up as "worse" replies that are not yours.

## Devices

`pybot/modules/devices.py` answers questions about gadgets: what a device does, popular picks,
how to choose one, X-vs-Y pairs and narrow facets (ISO, always-listening speakers, how much RAM).
Its tables live in `pybot/knowledge/technology/devices/*.py` (cameras, wearables, smart_home,
phones, computers, audio_video, gaming) as
`DEVICES`, `PAIRS`, `FACETS` and `IGNORE`, with no `ENTRIES`, so the knowledge module skips them.
A new data file must be added to `DATA` in devices.py (the gate keeps importlib to the registry).
Internet, software, security and troubleshooting belong to other files in
`pybot/knowledge/technology/`.

### How a reply is chosen

1. The device is found anywhere in the message, longest name first, without overlaps:
   "smartphone camera" is `phone_camera`, not `smartphone` plus `camera`. `IGNORE` phrases
   ("phone call", "tv shows", "baby monitor") use up their words without naming a device.
2. The intent comes from the ask clause (`Turn.focus`), not the "I'm thinking of buying X"
   opener: `types`, `choose` (where to start, what to look for, "I need a new X"), `popular`
   (best, recommend, which one, "good X under 100?") or `about` (purpose, benefits, worth it,
   what is it, thoughts, "is X a good gift"). With no cue it falls back on `Turn.qtype`.
3. A `PAIR` whose two sides both appear wins when the message compares (score 0.82).
4. Then the first `FACET` whose groups all match (0.8), in file order.
5. "I just got a new X!" (a statement, or a vague ask for tips) gets the device's `tips` (0.7).
6. Otherwise the device's answer for the intent (0.74 with a cue, 0.66 from qtype alone), only if
   the device heads the subject of the ask: "good laptop for college" yes, "app for my laptop" or
   "phone case" no. A subject of filler words only ("is it worth it?") uses the topic, then the
   sentence before the ask. Problems ("keeps crashing", "cracked", "forgot my passcode") get
   nothing from this module: troubleshooting lives in `troubleshooting.py`.
7. The glossary scores 0.78 on a direct "what is X?", so plain definitions usually go there.

### Formats

```python
DEVICES = [{"id": "smartwatch", "names": ["smartwatch", "smart watch", "apple watch"],  # plurals automatic
            "not": [...],              # optional: words that rule this device out
            "about": "...", "popular": "...", "choose": "...", "types": "...", "tips": "..."}]  # any subset
PAIRS = [{"id": "camera.dslr_vs_mirrorless", "a": ["@dslr"], "b": ["@mirrorless"],
          "also": [[...]], "not": [...], "answers": ["..."]}]
FACETS = [{"id": "camera.iso", "any": ["iso"], "also": [["@camera", "photo", "settings"]],
           "intent": ["popular", "choose"],   # optional: only for these intents
           "skip_intent": ["popular"],        # optional: never for these
           "not": [...], "answers": ["..."]}]
```

`@id` in a group means "that device was named". Phrases are whole words on normalized text and
also match a plural ending, so a `not` entry "window" also blocks "windows".

### Notes

- Keep product names to lasting lines (iPhone, Galaxy S, Pixel, MacBook Air, Echo Dot), not model
  years or prices.
- `tests/test_devices.py` holds unseen phrasings and near misses (apple the fruit, smart clothes
  for an interview, TV shows, phone addiction, console as a verb, piano keyboards). Add both for
  every new entry.
- What won on dev (0.75 to 0.92 per reply): one short paragraph that answers in the first sentence
  with real product lines, numbers and one practical tip. Most dev/val device prompts are now
  covered; facets added for unseen asks (AirPods, eSIM, old phones) did not move dev or val, so
  bundle such additions with a fix that does.

## Usage hours, repairs, kinds and uses

- `modules/screen_hours.py`: "is N hours a day of social media / phone / screens / TV normal?" compares the
  number with averages (2 h 20 min social, about 4 h phone, close to 7 h all screens, 3 h TV). Kids, teens and
  gaming are left to Family and `hobbies.gaming.how_much`.
- `knowledge/technology/repair.py`: can I fix it myself (screen, battery), screen repair cost, repair or
  replace, broken keys. Answers follow the device named (phone, tablet, laptop).
- `knowledge/lists/tech_types.py`: kinds of computers, parts, app stores, software, networks, connections,
  storage, memory, cables, I/O devices, cyber attacks, AI, websites, robots, mice. Device `types` texts live
  in the devices tables; on their own they moved no dev or val reply (bundle such additions).
- `modules/tech_uses.py` + `knowledge/technology/tech_uses_data.py`: how a technology is used overall or in
  a field (a tech x field table). A field without a cell gets the overview at 0.6.

### Twins (aspect asks)

The `syn-` twins ask a practical aspect of a dev topic ("my smartwatch dies by noon, tips?"), not the
definition the real prompt asked for. Owners' asks sit at the top of each device file's `FACETS`, ahead
of the broad facets: freeze motion, stabilization, RAW editors, film cost and developing, lens adapters;
watch battery, sleep accuracy, glasses wearers, camera-glasses recording, washing smart clothing; smart
plug ideas, deleting voice recordings, devices dropping off Wi-Fi, bulb standby power and dimmers, devices
without internet, "is my phone listening for ads"; watches without a phone, swimming, display glasses for movies.
Camera owners' asks added in #860 (cameras.py): white balance, auto vs manual modes, weather sealing, fireworks,
night sky, camera as webcam, flip screens and vlog features, 4K vs 1080p (a camera pair ahead of the TV pair),
why people shoot film and its comeback, film stocks, disposables, sports-game features, film_camera picks, film
camera batteries, loading film and sending photos to a phone. Watch asks (wearables.py): steps with a still wrist
(stroller, cart), weightlifting, lifespan, calls and payments. Name only the product asked about:
the Alexa recordings reply scored 0.30 with the reference's own steps plus Google and Siri steps, and
0.75 once it covered Alexa alone.
