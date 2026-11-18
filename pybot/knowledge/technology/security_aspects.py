"""Everyday security asks beyond the primers in security.py: what to do after clicking a suspicious
link, whether to let the browser save passwords, how often to change them, and location permissions."""

ENTRIES = [
    {"id": "technology.security_aspects.clicked_link",
     "any": ["clicked a link", "clicked on a link", "clicked the link", "clicked on the link", "tapped a link",
             "tapped on a link", "tapped the link", "opened a link", "opened the link", "clicked a suspicious",
             "clicked on a suspicious", "clicked something", "clicked on something", "opened an attachment",
             "opened the attachment", "downloaded an attachment", "clicked a scam", "clicked a phishing"],
     "also": [["text", "texts", "message", "messages", "email", "emails", "scam", "phishing", "weird", "suspicious",
               "fake", "strange", "spam", "dodgy", "sketchy", "random", "unknown", "dm"]],
     "answers": ["Just opening a link rarely infects a phone, so don't panic. If you typed nothing, close the page "
                 "and install any pending updates. If you entered a password or card details, change that password "
                 "right away (and anywhere you reuse it), turn on two-factor authentication, ask your bank to block "
                 "the card, and watch your accounts for odd charges. Report scam texts by forwarding them to 7726."],
     "ask": ""},
    {"id": "technology.security_aspects.browser_passwords",
     "any": ["save my passwords", "save passwords", "saving passwords", "saved passwords", "saving my passwords",
             "store my passwords", "storing my passwords", "storing passwords", "remember my passwords",
             "remember passwords", "password saving", "keep my passwords", "save all my passwords"],
     "also": [["chrome", "browser", "browsers", "safari", "firefox", "edge", "google", "icloud keychain", "keychain",
               "samsung pass"]],
     "answers": ["Yes, for most people: Chrome, Safari (iCloud Keychain) and Edge encrypt saved passwords, sync them "
                 "across your devices and warn you about reused or leaked ones, which beats reusing a few you can "
                 "remember. Protect that Google, Apple or Microsoft account with a strong password and two-factor "
                 "authentication, and lock your computer when you step away. A manager like Bitwarden or 1Password "
                 "adds sharing and works in every browser."],
     "ask": ""},
    {"id": "technology.security_aspects.change_passwords",
     "any": ["how often should i change", "how often do i need to change", "how often to change", "how often should you change",
             "change my passwords", "change my password", "changing my passwords", "change passwords",
             "update my passwords", "changing passwords"],
     "also": [["often", "every", "regularly", "how long", "should i", "need to", "do i have to", "routinely",
               "every few months", "every month", "every year"],
              # "How often should I change my guitar strings / the sheets / my sponge?" is not about logins.
              ["password*", "passcode*", "passphrase*", "pin", "pins", "pin code*", "login*", "log in", "credential*"]],
     "not": ["forgot", "forgotten", "reset", "how do i change", "how to change", "how can i change", "hacked",
             "breach", "breached", "wifi", "wi fi", "router", "oil", "tire", "tires", "filter", "filters", "brake",
             "brakes", "wiper*", "toothbrush*", "sheets", "pillow*", "mattress*", "litter", "battery", "batteries",
             "contacts", "contact lens*", "razor*", "diaper*", "car", "bike", "chain"],
     "answers": ["Only when there's a reason: security agencies such as the US NIST now advise against changing "
                 "strong passwords on a schedule, since it pushes people toward weak, predictable ones. Change one "
                 "right away if the site reports a breach, you get a login alert you don't recognize or you've "
                 "reused it elsewhere, and let a password manager plus two-factor authentication keep each one long "
                 "and unique."],
     "ask": ""},
    {"id": "technology.security_aspects.location_permissions",
     "any": ["location", "location access", "location services", "access my location", "track my location",
             "location all the time", "precise location", "location permission", "location permissions"],
     "also": [["app", "apps", "permission", "permissions"],
              ["should i", "safe", "is it ok", "is it okay", "all the time", "always", "while using", "privacy",
               "risk", "risky", "dangerous", "allow", "let"]],
     "not": ["share my location with", "sharing my location with", "find my", "life360", "kid", "kids", "child",
             "children", "teen", "teenager", "family", "friends", "lost phone", "find my phone", "partner",
             "boyfriend", "girlfriend", "husband", "wife", "dating", "business location", "store location"],
     "answers": ["Give apps your location only \"while using\" the app, and only the ones that need it, like maps, "
                 "ride-hailing, weather and delivery. \"Always\" access lets an app log where you go even when it's "
                 "closed, and many share that data with advertisers. Review it under Settings > Privacy & Security > "
                 "Location Services on iPhone or Settings > Location > App permissions on Android, and turn off "
                 "precise location for apps that only need your city."],
     "ask": ""},
]
