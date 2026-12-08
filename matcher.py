# matcher.py
# Job of this file: answer the question —
# "HOW GOOD is this scholarship for this student?" (a score out of 100)
#
# The 100-point system:
#   Academic requirement  30 points
#   Degree match          20 points
#   Field match           30 points
#   Funding preference    20 points

from eligibility import check_eligibility


def calculate_score(student, scholarship):
    """Returns (score, explanation_list) for one scholarship."""
    score = 0
    explanation = []

    # 1. Academic (30 points)
    if student["percentage"] >= scholarship["min_percentage"]:
        score += 30
        explanation.append(
            f"✅ Your {student['percentage']}% meets the {scholarship['min_percentage']}% requirement (+30)"
        )

    # 2. Degree (20 points)
    if student["degree"] == scholarship["degree"]:
        score += 20
        explanation.append(f"✅ It is for {scholarship['degree']} students (+20)")

    # 3. Field (30 points for exact match, 20 if the scholarship is open to any field)
    if scholarship["field"] == student["field"]:
        score += 30
        explanation.append(f"✅ It is specifically for {student['field']} (+30)")
    elif scholarship["field"] == "Any":
        score += 20
        explanation.append("✅ It is open to all fields, including yours (+20)")

    # 4. Funding (20 points)
    # "Fully Funded" also covers someone who only asked for "Full Tuition".
    funding = scholarship["funding"]
    wanted = student["funding"]
    if funding == wanted or (wanted == "Full Tuition" and funding == "Fully Funded"):
        score += 20
        explanation.append(f"✅ Funding is {funding}, which fits what you want (+20)")
    else:
        explanation.append(f"➖ Funding is {funding}, not {wanted} (+0)")

    return score, explanation


def match_label(score):
    """Turns a number into words."""
    if score >= 80:
        return "Excellent Match"
    elif score >= 60:
        return "Good Match"
    else:
        return "Possible Match"


def find_matches(student, scholarships):
    """
    scholarships -> a pandas table (DataFrame) loaded from the CSV.
    Returns a list of matching scholarships, best score first.
    """
    results = []

    # Look at every row (every scholarship) one by one
    for _, scholarship in scholarships.iterrows():
        eligible, _reasons = check_eligibility(student, scholarship)
        if not eligible:
            continue  # skip it, go to the next scholarship

        score, explanation = calculate_score(student, scholarship)
        results.append({
            "scholarship": scholarship,
            "score": score,
            "label": match_label(score),
            "explanation": explanation,
        })

    # Sort: highest score at the top
    results.sort(key=lambda r: r["score"], reverse=True)
    return results