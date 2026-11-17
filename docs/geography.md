# Geography

- `modules/capitals.py` answers "What is the capital of X?" (and "X's capital", "Is Y the capital
  of X?", "Is the capital of X Y?", "Y is the capital of which country?", "the capitals of X and
  Y") from `knowledge/geography/capitals.py`: every country, US state, Canadian province and
  territory, Australian state and UK nation, with a short note when the capital is not the largest
  city or is split. Score 0.92.
- It fires only when "capital of <known place>" is the whole ask (filler such as "for my homework"
  is allowed), so "What is the capital of France known for?" and "venture capital" pass through.
- Shared names: "Georgia" is the US state (the reply names Tbilisi too); "the country of Georgia"
  is the country. "Congo" names both Congos.
- A capital ask is about a tie with a one-line reference (train-2045 scored 0.55): the facts must be
  right, and a short note is enough.
