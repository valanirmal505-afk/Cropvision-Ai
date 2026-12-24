
from pathlib import Path

import torch
import timm
from torchvision import transforms
from PIL import Image

from cropvision_config import (
    AGRISMART_MODEL_PATH,
    DEVICE
)


class CropVisionModel:

    def __init__(self):

        self.device = torch.device(DEVICE)
        self.model = None
        self.labels = []

        self.image_size = 224

        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])

    def load_model(self):

        if not AGRISMART_MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model not found: {AGRISMART_MODEL_PATH}"
            )

        print("Loading AgriSmart checkpoint...")

        checkpoint = torch.load(
            AGRISMART_MODEL_PATH,
            map_location=self.device,
            weights_only=True
        )

        if checkpoint.get("backbone") != (
            "vit_base_patch14_dinov2.lvd142m"
        ):
            raise ValueError("Unexpected model backbone.")

        if checkpoint.get("img_size") != 224:
            raise ValueError("Unexpected model image size.")

        self.labels = checkpoint["labels"]

        self.model = timm.create_model(
            "vit_base_patch14_dinov2.lvd142m",
            pretrained=False,
            num_classes=len(self.labels),
            img_size=224
        )

        self.model.load_state_dict(
            checkpoint["state_dict"],
            strict=True
        )

        self.model.to(self.device)
        self.model.eval()

        print("AgriSmart model loaded successfully!")
        print("Output classes:", len(self.labels))

        return self.model

    def predict(self, image_path):

        if self.model is None:
            raise RuntimeError(
                "Model is not loaded. Call load_model() first."
            )

        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(image_path)

        image = Image.open(image_path).convert("RGB")

        tensor = self.transform(image)
        tensor = tensor.unsqueeze(0).to(self.device)

        with torch.inference_mode():
            outputs = self.model(tensor)
            probabilities = torch.softmax(outputs, dim=1)

            confidence, predicted_index = (
                torch.max(probabilities, dim=1)
            )

        index = predicted_index.item()

        return {
            "index": index,
            "label": self.labels[index],
            "confidence": float(confidence.item()),
            "probabilities": probabilities[0].cpu().tolist()
        }
