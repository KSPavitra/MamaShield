def calculate_risk(bp, fever, bleeding, symptoms):

    score = 0

    if bp >= 140:
        score += 30

    if fever:
        score += 15

    if bleeding:
        score += 40

    if "Dizziness" in symptoms:
        score += 10

    if "Severe Headache" in symptoms:
        score += 15

    if "Blurred Vision" in symptoms:
        score += 20

    if "Reduced Baby Movement" in symptoms:
        score += 30

    if score >= 70:
        return "High", score

    elif score >= 40:
        return "Moderate", score

    return "Low", score