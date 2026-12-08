# eligibility.py
# Job of this file: answer ONE question —
# "Does this student meet the basic requirements of this scholarship?"
# It returns True (yes) or False (no), plus a list of reasons.


def field_matches(student_field, scholarship_field):
    """A scholarship's field can be a specific subject, or "Any" (open to all subjects)."""
    if scholarship_field == "Any":
        return True
    return student_field == scholarship_field


def check_eligibility(student, scholarship):
    """
    student     -> a dictionary, e.g. {"percentage": 80, "degree": "Bachelor", ...}
    scholarship -> one row from the CSV file (also behaves like a dictionary)

    Returns: (is_eligible, reasons)
    """
    reasons = []

    # Rule 1: marks must be at least the minimum
    if student["percentage"] < scholarship["min_percentage"]:
        reasons.append(
            f"Needs at least {scholarship['min_percentage']}%, you have {student['percentage']}%."
        )

    # Rule 2: degree level must be the same (Bachelor / Master / PhD)
    if student["degree"] != scholarship["degree"]:
        reasons.append(f"This scholarship is for {scholarship['degree']} students.")

    # Rule 3: field of study must match (or the scholarship accepts "Any" field)
    if not field_matches(student["field"], scholarship["field"]):
        reasons.append(f"This scholarship is only for {scholarship['field']}.")

    # If there are no problems in the list, the student is eligible
    is_eligible = len(reasons) == 0
    return is_eligible, reasons