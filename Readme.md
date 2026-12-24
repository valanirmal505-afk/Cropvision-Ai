# CropVision AI — Crop Disease Detection

A Flask application that uses a trained PyTorch CNN to classify plant-leaf images into 39 supported classes and show related reference information.

## Features

- Upload a JPG, JPEG, PNG, or WEBP leaf image (maximum 10 MB).
- Run the existing 39-class CNN model and show the uploaded image alongside a disease reference image.
- Browse the disease description and prevention/care guidance supplied with the project.
- View the related product/resource image, name, and source purchase link from the supplied dataset.
- Switch the interface between **English and Gujarati**. The selected language is saved in the browser and remains selected while navigating between pages.
- Gujarati diagnosis output includes localized labels, a concise explanation, and practical general care guidance for each supported class. English mode retains the full original disease descriptions and prevention text from the source CSV. Product and brand names are intentionally kept in their original form.

## Important accuracy and safety note

The CNN output is a prediction, not a confirmed diagnosis. It may be incorrect, especially for blurry images, non-leaf images, unfamiliar varieties, or field conditions that differ from the training data. Gujarati disease explanations are concise built-in summaries, not literal translations of every sentence in the source CSV. Product entries are dataset references, not endorsements or prescriptions. Confirm the disease and product suitability with a qualified local agricultural expert and follow the product label and local regulations before treatment.

## Project structure

```text
CropDiseaseDetection-1.0.0/
├── app.py                         # Flask routes, prediction and bilingual content
├── CNN.py                         # CNN architecture and class index mapping
├── plant_disease_model_1_latest.pt # Existing trained model weights
├── disease_info.csv               # Disease descriptions, care steps and reference images
├── supplement_info.csv            # Product/resource names, images and links
├── requirements.txt               # Python dependencies
├── templates/                     # Flask HTML templates
└── static/
    ├── css/                       # Stylesheets
    ├── js/language.js              # English/Gujarati language system
    └── uploads/                   # Uploaded leaf images
```

## Run locally

Use Python 3.10–3.12 where compatible PyTorch and TorchVision wheels are available. PyTorch and TorchVision must be installed as a compatible pair for your operating system and hardware.

### 1. Create and activate a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the pinned PyTorch packages are unavailable for your Python/platform combination, install a matching `torch` and `torchvision` pair from the official PyTorch installation selector, then install the remaining requirements.

### 3. Start the application

```bash
python app.py
```

Open <http://127.0.0.1:5000> in your browser. Select English or ગુજરાતી using the language buttons, then open the AI Scanner and upload a leaf image.

## Language behavior

- The language choice is stored in browser `localStorage` under `cropvision_language`.
- Static interface text is translated using the bundled `static/js/language.js` file; no translation API or internet connection is required for the built-in text.
- All 39 supported disease names have Gujarati labels. Gujarati diagnosis pages show a concise Gujarati description and care guidance; English mode shows the original CSV text.
- Scientific class names, product/brand names, and external purchase URLs are retained where translation could make them ambiguous.

## Model notes

The model architecture and checkpoint are retained from the uploaded project. Input images are converted to RGB, resized, center-cropped to 224 × 224, and passed to the existing CNN. The predicted class index is matched to the corresponding row in the 39-row CSV datasets.


## Bilingual interface (English / Gujarati)

Use the **EN** and **ગુજરાતી** buttons in the navigation bar. Your selection is
saved in the browser and is carried through the image-analysis form, so the
diagnosis report opens in the same language. Gujarati pages use the Noto Sans
Gujarati font. The language/UI changes do not alter the trained model, CNN
layers, image preprocessing, model weights, or prediction logic.

### Run locally

1. Open this folder in VS Code or a terminal.
2. Create and activate a Python virtual environment (recommended).
3. Install the packages listed in `requirements.txt`.
4. Run `python app.py`.
5. Open `http://127.0.0.1:5000` in your browser.

The model file `plant_disease_model_1_latest.pt` must remain beside `app.py`.
