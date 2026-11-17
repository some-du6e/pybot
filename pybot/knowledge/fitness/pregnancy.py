"""Exercise during pregnancy and after having a baby. Answers stay mainstream (ACOG and NHS
guidance) and send anything unusual to a doctor or midwife."""

from ._shared import EXERCISE

ENTRIES = [
    {"id": "fitness.pregnancy.exercise",
     "any": ["pregnant", "pregnancy", "expecting a baby", "first trimester", "second trimester", "third trimester",
             "while expecting", "prenatal", "bump"],
     "also": [EXERCISE + ["active", "run", "running", "jog", "jogging", "swim", "swimming", "lift", "lifting", "yoga",
                          "pilates", "walk", "walking", "abs", "core", "squats", "cardio"]],
     "not": ["dog", "dogs", "cat", "cats", "after having", "after giving birth", "after the baby", "postpartum",
             "post partum", "after pregnancy", "baby weight", "my wife", "my partner", "my sister", "my daughter",
             "my friend", "gift", "pain", "bleeding", "contractions", "dizzy"],
     "answers": ["For most healthy pregnancies, staying active is safe and helps: aim for about 150 minutes a week of "
                 "moderate exercise, like walking, swimming, prenatal yoga or Pilates, a stationary bike and light "
                 "strength work. Avoid contact sports, anything with a fall risk, hot yoga and lying flat on your back "
                 "for long after the first trimester, stay cool and hydrated, and check your plan with your doctor or "
                 "midwife."]},

    {"id": "fitness.pregnancy.after_baby",
     "any": ["after having a baby", "after having my baby", "after giving birth", "after the baby", "after my baby",
             "after pregnancy", "postpartum", "post partum", "since having a baby", "since having my baby",
             "after childbirth", "new mom", "new mum", "after a c section", "after my c section"],
     "also": [EXERCISE + ["get back in shape", "back in shape", "shape", "lose the baby weight", "baby weight", "run",
                          "running", "abs", "core", "tummy", "stomach"]],
     "not": ["dog", "dogs", "puppy"],
     "answers": ["Get your doctor's okay first, usually at your six-week check, then start with daily walks with the "
                 "stroller and gentle pelvic floor and deep core work like Kegels, glute bridges and heel slides. Build "
                 "up to full-body strength and cardio over the next few months, and see a physio if you notice leaking, "
                 "pain or a gap down the middle of your stomach muscles."]}
]
