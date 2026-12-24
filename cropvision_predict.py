

from pathlib import Path

import torch
import timm
from PIL import Image

from cropvision_model import CropVisionModel


def normalize_crop_name(value):
    """Normalize crop names for reliable comparison."""
    return " ".join(
        str(value).strip().lower().replace("_", " ").replace("-", " ").split()
    )


class CropVisionPredictor:

    def __init__(self):

        self.engine = CropVisionModel()
        self.model = self.engine.load_model()
        self.labels = self.engine.labels

        checkpoint = torch.load(
            self.engine_path(),
            map_location="cpu",
            weights_only=True
        )

        self.crop_classes = checkpoint["crop_classes"]
        self.device = self.engine.device

        # Original AgriSmart preprocessing
        self.transform = timm.data.create_transform(
            input_size=224,
            interpolation="bicubic",
            mean=[0.485, 0.456, 0.406],
            std=[0.229, 0.224, 0.225],
            crop_pct=0.9
        )

        # Normalized name -> original checkpoint crop key
        self.crop_lookup = {
            normalize_crop_name(crop): crop
            for crop in self.crop_classes
        }

    def engine_path(self):
        from cropvision_config import AGRISMART_MODEL_PATH
        return AGRISMART_MODEL_PATH

    def predict(self, image_path, selected_crop=None, top_k=3):

        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(image_path)

        if top_k < 1:
            raise ValueError("top_k must be at least 1.")

        if selected_crop:
            normalized_selected = normalize_crop_name(selected_crop)

            if normalized_selected not in self.crop_lookup:
                raise ValueError(
                    f"Unsupported crop: {selected_crop}"
                )

            selected_crop = self.crop_lookup[normalized_selected]

        else:
            selected_crop = None

        image = Image.open(image_path).convert("RGB")

        tensor = self.transform(image).unsqueeze(0).to(
            self.device
        )

        # Predict across ALL model classes first.
        with torch.inference_mode():

            probabilities = self.model(tensor).softmax(dim=1)

            # Original AgriSmart horizontal-flip TTA
            flipped = torch.flip(tensor, dims=[3])

            flipped_probabilities = (
                self.model(flipped).softmax(dim=1)
            )

            probabilities = (
                probabilities + flipped_probabilities
            ) / 2

        probabilities = probabilities[0]

        # -------------------------------------------------
        # STEP 1: Calculate probability for each crop.
        # -------------------------------------------------

        crop_probabilities = {}

        for crop, class_indices in self.crop_classes.items():

            indices = torch.as_tensor(
                class_indices,
                dtype=torch.long,
                device=probabilities.device
            )

            crop_probabilities[crop] = probabilities[indices].sum().item()

        if not crop_probabilities:
            raise ValueError("The model has no crop classes.")

        detected_crop = max(
            crop_probabilities,
            key=crop_probabilities.get
        )

        detected_crop_confidence = round(
            crop_probabilities[detected_crop] * 100,
            2
        )

        # -------------------------------------------------
        # STEP 2: Stop if selected crop doesn't match.
        # -------------------------------------------------

        if (
            selected_crop
            and normalize_crop_name(detected_crop)
            != normalize_crop_name(selected_crop)
        ):

            return {
                "selected_crop": selected_crop,
                "detected_crop": detected_crop,
                "detected_crop_confidence": detected_crop_confidence,
                "crop_mismatch": True,
                "predictions": [],
                "top_prediction": None
            }

        # -------------------------------------------------
        # STEP 3: Continue normal selected-crop prediction.
        # -------------------------------------------------

        if selected_crop:

            indices = self.crop_classes[selected_crop]

            mask = torch.zeros_like(probabilities)
            mask[indices] = 1.0

            probabilities = probabilities * mask

            total = probabilities.sum()

            if total <= 0:
                raise ValueError(
                    "No valid prediction was produced for the selected crop."
                )

            probabilities = probabilities / total

        count = min(top_k, len(self.labels))

        values, indices = torch.topk(
            probabilities,
            k=count
        )

        results = []

        for confidence, index in zip(
            values.tolist(),
            indices.tolist()
        ):

            label = self.labels[index]

            crop, disease = label.split("::", 1)

            results.append({
                "index": index,
                "crop": crop,
                "disease": disease,
                "full_label": label,
                "confidence": round(confidence * 100, 2)
            })

        return {
            "selected_crop": selected_crop,
            "detected_crop": detected_crop,
            "detected_crop_confidence": detected_crop_confidence,
            "crop_mismatch": False,
            "predictions": results,
            "top_prediction": results[0]
        }
