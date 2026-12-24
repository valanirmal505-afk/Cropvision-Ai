
from cropvision_predict import CropVisionPredictor
from cropvision_database import save_prediction
from cropvision_advisory import get_advisory
from cropvision_history import (
    get_recent_predictions,
    get_prediction_details,
    remove_prediction,
    get_history_statistics
)


# Load the AI model only once when first needed.
_predictor = None


def get_predictor():
    global _predictor

    if _predictor is None:
        _predictor = CropVisionPredictor()

    return _predictor


def analyze_leaf(
    image_path,
    selected_crop=None,
    image_filename=None,
    language="en",
    top_k=3
):
    """
    Analyze a leaf image, check crop mismatch,
    save valid predictions, and prepare advisory.
    """

    predictor = get_predictor()

    result = predictor.predict(
        image_path=image_path,
        selected_crop=selected_crop,
        top_k=top_k
    )

    # Stop BEFORE advisory and history saving.
    if result.get("crop_mismatch"):

        return {
            "crop_mismatch": True,
            "selected_crop": result["selected_crop"],
            "detected_crop": result["detected_crop"],
            "detected_crop_confidence": result[
                "detected_crop_confidence"
            ]
        }

    top_prediction = result["top_prediction"]

    advisory = get_advisory(
        crop=top_prediction["crop"],
        disease=top_prediction["disease"],
        language=language
    )

    prediction_id = save_prediction(
        crop=top_prediction["crop"],
        disease=top_prediction["disease"],
        confidence=top_prediction["confidence"],
        image_filename=image_filename,
        predictions=result["predictions"],
        language=language
    )

    return {
        "crop_mismatch": False,
        "prediction_id": prediction_id,
        "selected_crop": result["selected_crop"],
        "predictions": result["predictions"],
        "top_prediction": top_prediction,
        "advisory": advisory
    }
    


def get_dashboard_data():
    """Prepare data for the future dashboard."""

    return {
        "recent_predictions": get_recent_predictions(limit=10),
        "statistics": get_history_statistics()
    }


def get_history_record(prediction_id):
    return get_prediction_details(prediction_id)


def delete_history_record(prediction_id):
    return remove_prediction(prediction_id)
