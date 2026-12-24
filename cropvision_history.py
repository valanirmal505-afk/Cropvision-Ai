
from cropvision_database import (
    get_prediction_history,
    get_prediction_by_id,
    delete_prediction
)


def get_recent_predictions(limit=10):
    """Return the most recent prediction records."""
    return get_prediction_history(limit=limit)


def get_prediction_details(prediction_id):
    """Return one prediction by its database ID."""
    return get_prediction_by_id(prediction_id)


def remove_prediction(prediction_id):
    """Delete a prediction history record."""
    return delete_prediction(prediction_id)


def get_history_statistics():
    """Return basic statistics from prediction history."""
    history = get_prediction_history(limit=100000)

    total = len(history)
    crop_counts = {}
    disease_counts = {}

    for record in history:
        crop = record["crop"]
        disease = record["disease"]

        crop_counts[crop] = crop_counts.get(crop, 0) + 1
        disease_counts[disease] = disease_counts.get(disease, 0) + 1

    return {
        "total_predictions": total,
        "crop_counts": crop_counts,
        "disease_counts": disease_counts
    }
