
import os
import uuid
from pathlib import Path

import pandas as pd
import torch
import threading

from flask import Flask, redirect, render_template, request, url_for
from PIL import Image
from torchvision import transforms
from werkzeug.utils import secure_filename

import CNN

from cropvision_web import cropvision_v3, get_supported_crops
from cropvision_weather_web import register_weather_route
from cropvision_chatbot_web import register_chatbot_route

# =====================================================
# 1. APP CONFIGURATION
# =====================================================

app = Flask(__name__)
register_weather_route(app)
register_chatbot_route(app)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024

BASE_DIR = Path(__file__).resolve().parent

UPLOAD_FOLDER = BASE_DIR / "static" / "uploads"
UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

# Register AgriSmart V3 routes.
app.register_blueprint(cropvision_v3)


# =====================================================
# 2. LOAD ORIGINAL DATASETS
# =====================================================

disease_info = pd.read_csv(
    BASE_DIR / "disease_info.csv",
    encoding="cp1252"
)

supplement_info = pd.read_csv(
    BASE_DIR / "supplement_info.csv",
    encoding="cp1252"
)



# =====================================================
# 3. LAZY LOAD ORIGINAL 39-CLASS CNN MODEL
# =====================================================

device = torch.device("cpu")

model = None
_model_lock = threading.Lock()

model_path = BASE_DIR / "plant_disease_model_1_latest.pt"


def get_original_model():
    """
    Load the original CNN only when the original
    prediction route needs it.
    """

    global model

    if model is None:
        with _model_lock:
            if model is None:
                app.logger.info(
                    "Loading original 39-class CNN model..."
                )

                loaded_model = CNN.CNN(39)

                state_dict = torch.load(
                    model_path,
                    map_location=device,
                    weights_only=True
                )

                loaded_model.load_state_dict(state_dict)
                loaded_model.to(device)
                loaded_model.eval()

                model = loaded_model

                del state_dict

                app.logger.info(
                    "Original CNN model loaded successfully."
                )

    return model

# =====================================================
# 4. ORIGINAL IMAGE PREPROCESSING
# =====================================================

inference_transform = transforms.Compose([
    transforms.Resize(255),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
])


# =====================================================
# 5. ORIGINAL PREDICTION FUNCTION
# =====================================================


def prediction(image_path, selected_crop):
    """
    Original 39-class CNN prediction.

    Load the model only when this function is called.
    """

    original_model = get_original_model()

    with Image.open(image_path) as image:
        image = image.convert("RGB")
        input_data = inference_transform(image).unsqueeze(0)

    input_data = input_data.to(device)

    with torch.inference_mode():
        output = original_model(input_data).squeeze(0)
        index = output.argmax(dim=0).item()

    class_name = CNN.idx_to_classes.get(index, "")

    predicted_crop = class_name.split("___", 1)[0]

    if normalize_crop_name(predicted_crop) == "background without leaves":
        predicted_crop = "background"

    return index, predicted_crop


# =====================================================
# 6. IMAGE PATH RESOLVER
# =====================================================

def resolve_image_url(value):

    if pd.isna(value):
        return None

    value = str(value).strip()

    if not value:
        return None

    if value.startswith(("http://", "https://", "data:image/")):
        return value

    value = value.replace("\\", "/")

    while value.startswith("./"):
        value = value[2:]

    if value.startswith("/static/"):
        return value

    if value.startswith("static/"):
        return url_for("static", filename=value[7:])

    candidate = Path(value)

    if candidate.is_absolute():
        try:
            relative_path = candidate.resolve().relative_to(
                (BASE_DIR / "static").resolve()
            )

            return url_for(
                "static",
                filename=relative_path.as_posix()
            )

        except ValueError:
            return value

    project_candidate = (BASE_DIR / value).resolve()

    try:
        relative_path = project_candidate.relative_to(
            (BASE_DIR / "static").resolve()
        )

        return url_for(
            "static",
            filename=relative_path.as_posix()
        )

    except ValueError:
        pass

    static_candidate = (BASE_DIR / "static" / value).resolve()

    try:
        relative_path = static_candidate.relative_to(
            (BASE_DIR / "static").resolve()
        )

        if static_candidate.is_file():
            return url_for(
                "static",
                filename=relative_path.as_posix()
            )

    except ValueError:
        pass

    return "/" + value.lstrip("/")


# =====================================================
# 7. FILE VALIDATION
# =====================================================

def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS
    )


# =====================================================
# 8. ORIGINAL ENGLISH / GUJARATI DIAGNOSIS CONTENT
# =====================================================

DISEASE_GU = {
    "Apple : Scab": "સફરજનનો સ્કેબ રોગ",
    "Apple : Black Rot": "સફરજનનો બ્લેક રોટ રોગ",
    "Apple : Cedar rust": "સફરજનનો સીડર રસ્ટ રોગ",
    "Apple : Healthy": "સફરજનનું પાન સ્વસ્થ છે",
    "Background Without Leaves": "પાન વગરની પૃષ્ઠભૂમિ / સ્પષ્ટ પાન મળ્યું નથી",
    "Blueberry : Healthy": "બ્લૂબેરીનું પાન સ્વસ્થ છે",
    "Cherry : Powdery Mildew": "ચેરીનો પાવડરી મિલ્ડ્યુ રોગ",
    "Cherry : Healthy": "ચેરીનું પાન સ્વસ્થ છે",
    "Corn : Cercospora Leaf Spot | Gray Leaf Spot": "મકાઈનો સર્કોસ્પોરા / ગ્રે લીફ સ્પોટ રોગ",
    "Corn : Common Rust": "મકાઈનો સામાન્ય રસ્ટ રોગ",
    "Corn : Northern Leaf Blight": "મકાઈનો નોર્ધર્ન લીફ બ્લાઇટ રોગ",
    "Corn : Healthy": "મકાઈનું પાન સ્વસ્થ છે",
    "Grape : Black Rot": "દ્રાક્ષનો બ્લેક રોટ રોગ",
    "Grape : Esca | Black Measles": "દ્રાક્ષનો એસ્કા / બ્લેક મીઝલ્સ રોગ",
    "Grape : Leaf Blight | Isariopsis Leaf Spot": "દ્રાક્ષનો લીફ બ્લાઇટ રોગ",
    "Grape : Healthy": "દ્રાક્ષનું પાન સ્વસ્થ છે",
    "Orange : Haunglongbing | Citrus Greening": "સંતરાનો સિટ્રસ ગ્રીનિંગ રોગ",
    "Peach : Bacterial Spot": "પીચનો બેક્ટેરિયલ સ્પોટ રોગ",
    "Peach : Healthy": "પીચનું પાન સ્વસ્થ છે",
    "Pepper bell : Bacterial Spot": "કેપ્સિકમનો બેક્ટેરિયલ સ્પોટ રોગ",
    "Pepper bell : Healthy": "કેપ્સિકમનું પાન સ્વસ્થ છે",
    "Potato : Early Blight": "બટાકાનો પ્રારંભિક ઝાળ રોગ",
    "Potato : Late Blight": "બટાકાનો પાછોતરો ઝાળ રોગ",
    "Potato : Healthy": "બટાકાનું પાન સ્વસ્થ છે",
    "Raspberry : Healthy": "રાસબેરીનું પાન સ્વસ્થ છે",
    "Soybean : Healthy": "સોયાબીનનું પાન સ્વસ્થ છે",
    "Squash : Powdery Mildew": "સ્ક્વોશનો પાવડરી મિલ્ડ્યુ રોગ",
    "Strawberry : Leaf Scorch": "સ્ટ્રોબેરીનો લીફ સ્કોર્ચ રોગ",
    "Strawberry : Healthy": "સ્ટ્રોબેરીનું પાન સ્વસ્થ છે",
    "Tomato : Bacterial Spot": "ટામેટાનો બેક્ટેરિયલ સ્પોટ રોગ",
    "Tomato : Early Blight": "ટામેટાનો પ્રારંભિક ઝાળ રોગ",
    "Tomato : Late Blight": "ટામેટાનો પાછોતરો ઝાળ રોગ",
    "Tomato : Leaf Mold": "ટામેટાનો લીફ મોલ્ડ રોગ",
    "Tomato : Septoria Leaf Spot": "ટામેટાનો સેપ્ટોરિયા લીફ સ્પોટ રોગ",
    "Tomato : Spider Mites | Two-Spotted Spider Mite": "ટામેટામાં બે ડાઘવાળી સ્પાઇડર માઇટનો ઉપદ્રવ",
    "Tomato : Target Spot": "ટામેટાનો ટાર્ગેટ સ્પોટ રોગ",
    "Tomato : Yellow Leaf Curl Virus": "ટામેટાનો યેલો લીફ કર્લ વાયરસ",
    "Tomato : Mosaic Virus": "ટામેટાનો મોઝેક વાયરસ",
    "Tomato : Healthy": "ટામેટાનું પાન સ્વસ્થ છે",
}

HEALTHY_LABELS = {
    name for name in DISEASE_GU if "Healthy" in name
}

BACTERIAL_LABELS = {
    name for name in DISEASE_GU if "Bacterial" in name
}

VIRAL_LABELS = {
    name for name in DISEASE_GU
    if "Virus" in name or "Greening" in name
}

PEST_LABELS = {
    name for name in DISEASE_GU if "Spider Mites" in name
}


def localized_disease_content(name, description, prevention, language):

    name = str(name).strip()

    if language != "gu":
        return name, str(description), str(prevention)

    gu_name = DISEASE_GU.get(name, name)

    if name in HEALTHY_LABELS:

        gu_description = (
            "AI મોડેલને અપલોડ કરેલી તસવીરમાં આ પાકનું પાન સ્વસ્થ દેખાતું "
            "હોવાનું અનુમાન મળ્યું છે. આ પરિણામ માત્ર તસવીર આધારિત છે."
        )

        gu_prevention = (
            "• નિયમિત રીતે પાનની બંને બાજુ તપાસો.\n"
            "• યોગ્ય પાણી અને સંતુલિત ખાતર આપો.\n"
            "• ખેતરમાં સ્વચ્છતા જાળવો."
        )

    elif name in BACTERIAL_LABELS:

        gu_description = (
            f"{gu_name} બેક્ટેરિયાથી થતો પાનનો રોગ છે. "
            "માત્ર તસવીર પરથી રોગની ખાતરી થઈ શકતી નથી."
        )

        gu_prevention = (
            "• રોગગ્રસ્ત પાન અને છોડના અવશેષો દૂર કરો.\n"
            "• ભીના છોડમાં કામ કરવાનું ટાળો.\n"
            "• સાધનો સાફ રાખો અને પાક ફેરબદલી અપનાવો.\n"
            "• કૃષિ નિષ્ણાતની સલાહ લો."
        )

    elif name in VIRAL_LABELS:

        gu_description = (
            f"{gu_name} વાયરસ સાથે સંબંધિત સ્થિતિ છે. "
            "યોગ્ય ઓળખ માટે નિષ્ણાતની સલાહ જરૂરી છે."
        )

        gu_prevention = (
            "• અસરગ્રસ્ત છોડને અલગ રાખો.\n"
            "• વાહક જીવાતોનું નિરીક્ષણ કરો.\n"
            "• સ્વસ્થ અને પ્રમાણિત રોપા વાપરો.\n"
            "• કૃષિ નિષ્ણાતની સલાહ લો."
        )

    elif name in PEST_LABELS:

        gu_description = (
            f"{gu_name} પાનનો રસ ચૂસતી સૂક્ષ્મ જીવાત છે."
        )

        gu_prevention = (
            "• પાનની નીચેની બાજુ નિયમિત તપાસો.\n"
            "• અસરગ્રસ્ત ભાગો દૂર કરો.\n"
            "• ઉપયોગી શિકારી જીવાતોનું સંરક્ષણ કરો.\n"
            "• નિષ્ણાતની સલાહ લો."
        )

    else:

        gu_description = (
            f"{gu_name} છોડના પાનને અસર કરતો રોગ છે. "
            "ચોક્કસ કારણ જાણવા અન્ય લક્ષણો પણ તપાસવા જરૂરી છે."
        )

        gu_prevention = (
            "• રોગગ્રસ્ત પાન અને પાકના અવશેષો દૂર કરો.\n"
            "• છોડ વચ્ચે હવાની અવરજવર જાળવો.\n"
            "• પાન લાંબા સમય સુધી ભીના ન રહે તેનું ધ્યાન રાખો.\n"
            "• કૃષિ નિષ્ણાતની સલાહ લો."
        )

    return gu_name, gu_description, gu_prevention


# =====================================================
# 9. LANGUAGE HANDLING
# =====================================================

def current_language():

    language = (
        request.form.get("lang")
        or request.args.get("lang")
        or "en"
    ).lower()

    return language if language in {"en", "gu"} else "en"


# =====================================================
# 10. HOME PAGE
# =====================================================

@app.route("/")
def home_page():

    return render_template("home.html")


# =====================================================
# 11. CONTACT PAGE
# =====================================================

@app.route("/contact")
def contact():

    return render_template("contact-us.html")


# =====================================================
# 12. AI SCANNER PAGE
# =====================================================

@app.route("/index")
def ai_engine_page():

    try:
        supported_crops = get_supported_crops()

    except Exception:
        app.logger.exception(
            "Could not load AgriSmart supported crops"
        )
        supported_crops = []

    return render_template(
        "index.html",
        supported_crops=supported_crops
    )


# =====================================================
# 13. MOBILE PAGE
# =====================================================

@app.route("/mobile-device")
def mobile_device_detected_page():

    return render_template("mobile_device.html")


# =====================================================
# 14. ORIGINAL 39-CLASS IMAGE SUBMISSION
# =====================================================

@app.route("/submit", methods=["GET", "POST"])
def submit():

    if request.method == "GET":
        return redirect(url_for("ai_engine_page"))

    if "image" not in request.files:
        return "No image file was received.", 400

    image = request.files["image"]

    if image.filename == "":
        return "No image selected.", 400

    if not allowed_file(image.filename):
        return "Please upload a JPG, JPEG, PNG, or WEBP image.", 400

    original_filename = secure_filename(image.filename)

    if not original_filename or "." not in original_filename:
        return "Invalid filename.", 400

    extension = original_filename.rsplit(".", 1)[1].lower()

    filename = f"{uuid.uuid4().hex}.{extension}"

    file_path = UPLOAD_FOLDER / filename

    image.save(str(file_path))

    selected_crop = request.form.get("crop", "").strip()

    crop_labels = {
        "apple", "blueberry", "grape", "orange", "peach",
        "potato", "raspberry", "soybean", "squash", "tomato"
    }

    if selected_crop not in crop_labels:
        file_path.unlink(missing_ok=True)
        return "Please select a supported crop before analyzing the image.", 400

    try:

        pred, predicted_crop = prediction(
            str(file_path),
            selected_crop
        )

        if normalize_crop_name(predicted_crop) != normalize_crop_name(selected_crop):

            file_path.unlink(missing_ok=True)

            crop_names = {
                "apple": "Apple",
                "blueberry": "Blueberry",
                "grape": "Grape",
                "orange": "Orange",
                "peach": "Peach",
                "potato": "Potato",
                "raspberry": "Raspberry",
                "soybean": "Soybean",
                "squash": "Squash",
                "tomato": "Tomato",
            }

            selected_label = crop_names.get(
                selected_crop,
                selected_crop.title()
            )

            predicted_label = (
                "the image could not be identified as a supported crop"
                if predicted_crop == "background"
                else crop_names.get(
                    normalize_crop_name(predicted_crop),
                    predicted_crop.replace("_", " ").title()
                )
            )

            return render_template(
                "crop_mismatch.html",
                language=current_language(),
                selected_crop=selected_label,
                predicted_crop=predicted_label,
            ), 400

        if pred < 0 or pred >= len(disease_info):
            return "Prediction index does not match the disease dataset.", 500

        if pred >= len(supplement_info):
            return "Prediction index does not match the supplement dataset.", 500

        # Disease information

        source_title = disease_info["disease_name"].iloc[pred]

        source_description = disease_info["description"].iloc[pred]

        source_prevent = disease_info["Possible Steps"].iloc[pred]

        language = current_language()

        title, description, prevent = localized_disease_content(
            source_title,
            source_description,
            source_prevent,
            language
        )

        image_url = resolve_image_url(
            disease_info["image_url"].iloc[pred]
        )

        # Supplement information

        supplement_name = supplement_info[
            "supplement name"
        ].iloc[pred]

        supplement_image_url = resolve_image_url(
            supplement_info["supplement image"].iloc[pred]
        )

        supplement_buy_link = supplement_info[
            "buy link"
        ].iloc[pred]

        # Uploaded image URL

        uploaded_image_url = url_for(
            "static",
            filename=f"uploads/{filename}"
        )

        return render_template(
            "submit.html",

            title=title,
            desc=description,
            prevent=prevent,
            image_url=image_url,
            pred=pred,
            sname=supplement_name,
            simage=supplement_image_url,
            buy_link=supplement_buy_link,

            uploaded_image_url=uploaded_image_url,
            language=language,

            source_title=source_title,
            source_description=source_description,
            source_prevent=source_prevent
        )

    except Exception:

        file_path.unlink(missing_ok=True)

        app.logger.exception(
            "Original CNN prediction failed"
        )

        return (
            "An error occurred while processing the image. "
            "Please check the server terminal.",
            500
        )


# =====================================================
# 15. MARKET PAGE
# =====================================================

@app.route("/market", methods=["GET", "POST"])
def market():

    supplement_images = [
        resolve_image_url(value)
        for value in supplement_info["supplement image"]
    ]

    disease_names = list(
        disease_info["disease_name"]
    )

    disease_names_gu = [
        DISEASE_GU.get(str(name).strip(), str(name))
        for name in disease_names
    ]

    return render_template(
        "market.html",

        supplement_image=supplement_images,

        supplement_name=list(
            supplement_info["supplement name"]
        ),

        disease=disease_names,

        disease_gu=disease_names_gu,

        buy=list(
            supplement_info["buy link"]
        )
    )


# =====================================================
# 16. RUN APPLICATION
# =====================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
