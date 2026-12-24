
from pathlib import Path
import torch

# Locate the AgriSmart model
BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model.pt"

print("\n" + "=" * 55)
print("       CROPVISION AI 3.0 - MODEL INSPECTOR")
print("=" * 55)

if not MODEL_PATH.exists():
    print("\nERROR: model.pt was not found!")
    print("Place model.pt in the main project folder.")
    raise SystemExit(1)

print("\nLoading model checkpoint...")

try:
    checkpoint = torch.load(
        MODEL_PATH,
        map_location="cpu",
        weights_only=True
    )

    print("\nMODEL METADATA")
    print("-" * 55)

    for key in [
        "backbone",
        "img_size",
        "crop_classes",
        "mean",
        "std",
        "run"
    ]:
        print(f"{key}: {checkpoint.get(key, 'NOT FOUND')}")

    print("\nLABEL INFORMATION")
    print("-" * 55)

    labels = checkpoint.get("labels", [])

    print("Total output labels:", len(labels))

    if labels:
        print("\nFirst 10 labels:")
        for label in labels[:10]:
            print(" -", label)

        print("\nLast 10 labels:")
        for label in labels[-10:]:
            print(" -", label)

    print("\nMODEL STATE DICTIONARY")
    print("-" * 55)

    state_dict = checkpoint.get("state_dict", {})

    print("Total parameter tensors:", len(state_dict))

    for key in list(state_dict.keys())[:12]:
        print(f"{key}: {tuple(state_dict[key].shape)}")

    print("\n" + "=" * 55)
    print("MODEL INSPECTION COMPLETED")
    print("=" * 55)

except Exception as error:
    print("\nMODEL INSPECTION FAILED")
    print("Error:", error)
