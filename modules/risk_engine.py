def calculate_risk(domain, status, age_days):

    score = 0

    if "login" in domain:
        score += 30

    if "secure" in domain:
        score += 30

    if "support" in domain:
        score += 20

    if status == "Active":
        score += 40

    if age_days is not None:

        if age_days < 30:
            score += 30

        elif age_days < 90:
            score += 20

    if score >= 70:
        level = "High"

    elif score >= 40:
        level = "Medium"

    else:
        level = "Low"

    return score, level