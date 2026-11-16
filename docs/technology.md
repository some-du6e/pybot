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
| `troubleshooting.py` | video calls (connection, audio), slow computer/phone/internet, Wi-Fi drops, phone signal, battery, overheating, printers, freezes, won't turn on, storage, Bluetooth, passwords and passcodes, charging, water, cracked screens, restarts |

Devices (buying phones, laptops, cameras, wearables, smart home) are a separate task.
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

Tests: `tests/test_technology_knowledge.py` (routing of invented phrasings and near misses).
