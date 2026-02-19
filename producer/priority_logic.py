def classify_priority(alert):
    weapons = alert.get("weapons_count", 0)
    distance = alert.get("distance_from_fence_m", 1000)
    people = alert.get("people_count", 0)
    v_type = alert.get("vehicle_type", "none")

    if weapons > 0 or distance < 50 or people >= 8 or v_type == "truck":
        return "URGENT"

    if (distance <= 150 and people >= 4) or (v_type == "jeep" and people >= 3):
        return "URGENT"

    return "NORMAL"
