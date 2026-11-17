"""Traffic tickets and car insurance (task #564): whether a speeding, stop-sign or other moving
ticket raises the premium, by how much and for how long, and why a parking ticket does not.

insurance.py's after_accident entry answers rates after a crash or a claim; this one answers the
ticket asks it also caught, which then opened with the accident figures."""


def _ticket_rates(turn, ctx):
    if "parking" in turn.wordset:
        return ("No: parking tickets aren't moving violations, so they don't go on your driving record or raise your "
                "insurance, as long as you pay them. Unpaid ones can still grow with late fees, go to collections or "
                "block your registration renewal.")
    return ("Most likely, yes: insurers typically add around 20 to 25% after a speeding ticket and 10 to 20% for a "
            "minor violation like a rolling stop, and the surcharge usually lasts three to five years, until the "
            "violation ages off your driving record. Some insurers overlook a first minor ticket, and in many states "
            "a defensive driving course clears the points and keeps your rate down.")


ENTRIES = [
    {"id": "vehicles.tickets.insurance_rates",
     "any": ["ticket", "tickets", "ticketed", "speeding ticket", "speeding tickets", "traffic ticket", "traffic tickets",
             "moving violation", "moving violations", "citation", "citations", "pulled over", "stop sign",
             "red light", "points on my license", "points on my licence", "points on my record", "caught speeding",
             "parking ticket", "parking tickets"],
     "also": [["insurance", "premium", "premiums", "rates", "rate", "insurer", "insurers", "policy"],
              ["go up", "goes up", "going up", "raise", "raises", "increase*", "rise", "higher", "affect", "affects",
               "hurt", "change", "how much", "how long", "stay on", "drop off", "count against"]],
     "not": ["accident", "accidents", "crash", "crashed", "collision", "fender bender*", "claim", "claims", "health",
             "travel insurance", "flight", "flights", "plane", "concert", "event", "lottery", "movie"],
     "answers": [_ticket_rates],
     "ask": ""},
]
