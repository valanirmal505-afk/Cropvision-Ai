
import uuid
from pathlib import Path

import torch
from flask import Blueprint, current_app, redirect, render_template, request, url_for
from werkzeug.utils import secure_filename

from cropvision_config import AGRISMART_MODEL_PATH, UPLOAD_FOLDER
from cropvision_labels import get_crop_list
from cropvision_services import analyze_leaf


cropvision_v3 = Blueprint("cropvision_v3", __name__)

_model_labels = None


def get_supported_crops():
    """Load and cache the AgriSmart crop labels."""
    global _model_labels

    if _model_labels is None:
        if not AGRISMART_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"AgriSmart checkpoint not found: {AGRISMART_MODEL_PATH}"
            )

        checkpoint = torch.load(
            AGRISMART_MODEL_PATH,
            map_location="cpu",
            weights_only=True
        )

        _model_labels = checkpoint["labels"]

    return get_crop_list(_model_labels)


@cropvision_v3.route("/analyze-v3", methods=["POST"])
def analyze_v3():
    if "image" not in request.files:
        return "No image file was received.", 400

    image = request.files["image"]

    if not image.filename:
        return "Please select an image.", 400

    extension = Path(image.filename).suffix.lower().lstrip(".")

    if extension not in {"jpg", "jpeg", "png", "webp"}:
        return "Please upload JPG, JPEG, PNG, or WEBP.", 400

    selected_crop = request.form.get("crop", "").strip().lower()
    language = request.form.get("lang", "en").lower()

    if language not in {"en", "gu"}:
        language = "en"

    try:
        supported_crops = get_supported_crops()
    except Exception as error:
        current_app.logger.exception("Could not load AgriSmart crop labels")
        return "The AgriSmart model could not be loaded. Check the server terminal.", 500

    if selected_crop not in supported_crops:
        return "Please select a supported crop.", 400

    safe_name = secure_filename(image.filename)

    if not safe_name:
        return "Invalid image filename.", 400

    filename = f"{uuid.uuid4().hex}.{extension}"
    file_path = UPLOAD_FOLDER / filename

    try:
        image.save(str(file_path))

        result = analyze_leaf(
            image_path=str(file_path),
            selected_crop=selected_crop,
            image_filename=filename,
            language=language,
            top_k=3
        )

        uploaded_image_url = url_for(
            "static",
            filename=f"uploads/{filename}"
        )

        return render_template(
            "submit_v3.html",
            result=result,
            uploaded_image_url=uploaded_image_url,
            language=language
        )

    except Exception:
        file_path.unlink(missing_ok=True)
        current_app.logger.exception("CropVision AI 3.0 analysis failed")
        return (
            "An error occurred during AI analysis. "
            "Please check the VS Code terminal.",
            500
        )
