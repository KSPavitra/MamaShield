def calculate_score(hospital):

    score = 0

    # Core pregnancy facilities
    if hospital.get("gynecologist"):
        score += 20

    if hospital.get("nicu"):
        score += 20

    if hospital.get("ambulance"):
        score += 15

    if hospital.get("washroom"):
        score += 10

    if hospital.get("wheelchair"):
        score += 10

    if hospital.get("parking"):
        score += 10

    if hospital.get("pharmacy"):
        score += 10

    # Hospital Rating
    rating = hospital.get("rating", 0)

    if rating >= 4.5:
        score += 5

    # Crowd Factor
    crowd = hospital.get("crowd", "High")

    if crowd == "Low":
        score += 10

    elif crowd == "Medium":
        score += 5

    if score > 100:
        score = 100

    return score