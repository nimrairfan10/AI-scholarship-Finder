# test_matcher.py
# A quick way to test your logic WITHOUT the website.
# Run it with:  py test_matcher.py

import pandas as pd
from matcher import find_matches

student = {
    "percentage": 80,
    "degree": "Bachelor",
    "field": "Computer Science",
    "funding": "Fully Funded",
}

scholarships = pd.read_csv("Data/scholarships.csv")
results = find_matches(student, scholarships)

print(f"Found {len(results)} matches:\n")
for r in results:
    print(f"{r['score']}/100  {r['label']:16}  {r['scholarship']['name']}")