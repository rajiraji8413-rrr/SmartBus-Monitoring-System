
def predict_crowd(passengers, capacity):
    """
    Simple rule-based short-term crowd estimate.
    This is a demo prediction, not a trained ML model.
    """

    if capacity <= 0:
        return {
            "predicted_passengers": passengers,
            "predicted_occupancy": 0,
            "predicted_crowd_status": "Unknown",
            "prediction_message": "Bus capacity unavailable"
        }

    # Estimate a small increase in passengers
    predicted_passengers = min(
        capacity,
        passengers + max(1, round(passengers * 0.10))
    )

    predicted_percentage = (
        predicted_passengers / capacity
    ) * 100

    if predicted_percentage <= 40:
        status = "Low"
        message = "Crowd is expected to remain low"

    elif predicted_percentage <= 75:
        status = "Medium"
        message = "Moderate crowd expected"

    else:
        status = "High"
        message = "Heavy crowd expected. Plan your travel."

    return {
        "predicted_passengers": predicted_passengers,
        "predicted_occupancy": round(predicted_percentage, 1),
        "predicted_crowd_status": status,
        "prediction_message": message
    }
