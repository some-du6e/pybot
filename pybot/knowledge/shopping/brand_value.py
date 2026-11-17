"""Whether a name brand is worth paying more for (electronics, appliances, clothes) and whether
pricier brands last longer.

Store-brand groceries are food.grocery.store_brands, store-brand medicine is shopping.generic_meds,
and laptop makers are modules/laptop_brands.py.
"""

ENTRIES = [
    {"id": "shopping.brand_value.name_brand_worth",
     "any": ["name brand", "name brands", "brand name", "brand names", "big brands", "big brand", "famous brands",
             "expensive brands", "expensive brand", "premium brands", "premium brand", "designer brands", "pricier brands",
             "paying more for the brand", "pay more for the brand", "pay for the brand", "paying for the name",
             "pay for the name", "the brand matter", "does brand matter", "brand really matter"],
     "also": [["worth", "worth it", "matter", "better", "last longer", "lasts longer", "quality", "really", "difference",
               "pay extra", "paying extra", "pay more", "paying more"]],
     "not": ["medicine*", "medication*", "drug", "drugs", "pill", "pills", "cereal", "groceries", "grocery", "food",
             "laptop", "laptops", "dog food", "cat food", "build a brand", "personal brand", "my brand", "logo",
             "start a brand"],
     "answers": ["Sometimes. For things that can break or need support, like appliances, tools, phones and TVs, a known "
                 "brand often buys better parts, a real warranty and repairs, so check reliability ratings for that "
                 "product type. For simple goods like cables, basic T-shirts, cleaning products and kitchen staples, "
                 "you mostly pay for the logo, and the store brand does the same job."],
     "ask": ""},
]
