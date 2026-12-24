
import os
import re
import unicodedata

from groq import Groq
from dotenv import load_dotenv

from cropvision_labels import get_crop_list, get_diseases_for_crop
from cropvision_advisory import get_advisory

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)

_client = None

MAX_HISTORY_MESSAGES = 16


# =====================================================
# GROQ CLIENT
# =====================================================

def get_client():
    global _client

    if _client is None:
        if not GROQ_API_KEY:
            raise RuntimeError(
                "GROQ_API_KEY is missing from your .env file."
            )

        _client = Groq(api_key=GROQ_API_KEY)

    return _client


# =====================================================
# SYSTEM PROMPT
# =====================================================

SYSTEM_PROMPT = """
You are CropVision AI, an intelligent agricultural assistant.

You help users with:
- Crop diseases and symptoms.
- Plant health and crop care.
- Prevention and general agricultural education.
- CropVision AI scanner instructions.
- Understanding AI prediction results.
- Weather-related crop guidance.

LANGUAGE:
- Understand English and Gujarati.
- Reply in the language used by the user.
- If the user writes Gujarati, respond naturally in Gujarati.
- If the user writes English, respond in English.
- Understand mixed Gujarati-English messages.

BEHAVIOUR:
- Be friendly, natural, useful and conversational.
- Avoid repeating the same generic response.
- Give clear explanations with practical steps.
- Ask a short clarification question when necessary.
- Do not claim to have inspected an image unless image data was actually provided.

AGRICULTURAL SAFETY:
- AI predictions are screening results, not confirmed diagnoses.
- Never invent pesticide doses or chemical mixing instructions.
- Do not recommend unverified treatments.
- Recommend a qualified agricultural expert for serious crop problems.
- Distinguish general educational advice from confirmed diagnosis.

CROPVISION AI:
- Explain how to open the AI Scanner.
- Explain how to select a crop and upload a leaf photograph.
- Explain confidence scores in simple language.

Keep answers organized and reasonably concise.
"""


# =====================================================
# CHAT HISTORY
# =====================================================

def create_chat_history():
    return [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]


def add_message(history, role, content):
    if not isinstance(history, list):
        history = create_chat_history()

    if not history or history[0].get("role") != "system":
        history = create_chat_history()

    history.append({
        "role": role,
        "content": str(content)
    })

    return [
        history[0],
        *history[1:][-MAX_HISTORY_MESSAGES:]
    ]


# =====================================================
# TEXT HELPERS
# =====================================================

def normalize_text(text):
    text = str(text or "").lower().strip()
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[^\w\s]", " ", text)
    return re.sub(r"\s+", " ", text)


def detect_language(message, requested="auto"):
    if requested in ("en", "gu"):
        return requested

    if re.search(r"[\u0A80-\u0AFF]", str(message)):
        return "gu"

    return "en"


# =====================================================
# CROP CONTEXT
# =====================================================

def get_crop_context(labels=None):
    if labels is None:
        return ""

    try:
        crops = get_crop_list(labels)

        if not crops:
            return ""

        result = ["Supported crops:"]

        for crop in crops:
            result.append(f"- {crop}")

            try:
                diseases = get_diseases_for_crop(labels, crop)

                for disease in diseases:
                    name = disease.get("disease", "")

                    if name:
                        result.append(f"  - {name}")

            except Exception:
                continue

        return "\n".join(result)

    except Exception:
        return ""


def get_disease_context(message, labels=None, selected_crop=None):
    if labels is None:
        return ""

    text = normalize_text(message)

    try:
        crops = get_crop_list(labels)
    except Exception:
        return ""

    matched_crop = None

    if selected_crop:
        matched_crop = next(
            (
                crop for crop in crops
                if normalize_text(crop) == normalize_text(selected_crop)
            ),
            None
        )

    if not matched_crop:
        for crop in sorted(crops, key=len, reverse=True):
            if normalize_text(crop) in text:
                matched_crop = crop
                break

    if not matched_crop:
        return ""

    try:
        diseases = get_diseases_for_crop(labels, matched_crop)

        disease_names = [
            item.get("disease", "")
            for item in diseases
            if item.get("disease")
        ]

        return (
            f"Relevant crop: {matched_crop}\n"
            f"Available disease labels: {', '.join(disease_names)}"
        )

    except Exception:
        return ""


# =====================================================
# GROQ RESPONSE
# =====================================================

def chatbot_response(
    message,
    labels=None,
    language="auto",
    selected_crop=None,
    history=None,
    prediction_context=None
):
    message = str(message or "").strip()

    if not message:
        return (
            "Please enter a question."
            if language != "gu"
            else "કૃપા કરીને તમારો પ્રશ્ન લખો."
        )

    if len(message) > 4000:
        return (
            "Your message is too long. Please shorten it."
            if language != "gu"
            else "તમારો સંદેશ ખૂબ લાંબો છે. કૃપા કરીને ટૂંકો કરો."
        )

    detected_language = detect_language(message, language)

    if history is None:
        history = create_chat_history()

    if not isinstance(history, list) or not history:
        history = create_chat_history()

    if history[0].get("role") != "system":
        history = create_chat_history()

    crop_context = get_crop_context(labels)
    disease_context = get_disease_context(
        message,
        labels,
        selected_crop
    )

    context_parts = []

    if crop_context:
        context_parts.append(crop_context)

    if disease_context:
        context_parts.append(disease_context)

    if prediction_context:
        context_parts.append(
            "User's prediction context:\n" + str(prediction_context)
        )

    context = "\n\n".join(context_parts)

    user_content = (
        f"Preferred response language: {detected_language}\n"
        f"User question: {message}"
    )

    if context:
        user_content += (
            "\n\nCropVision project information:\n" + context
        )

    messages = [
        history[0],
        *history[1:][-MAX_HISTORY_MESSAGES:],
        {
            "role": "user",
            "content": user_content
        }
    ]

    try:
        client = get_client()

        completion = client.chat.completions.create(
            model=GROQ_MODEL,
            messages=messages,
            temperature=0.65,
            max_tokens=1000,
            top_p=0.9
        )

        answer = completion.choices[0].message.content

        if not answer:
            raise RuntimeError("Empty response from Groq.")

        return answer.strip()

    except Exception as error:
        print("Groq chatbot error:", error)

        if detected_language == "gu":
            return (
                "માફ કરશો! હાલમાં AI Assistant સાથે કનેક્શન થઈ શક્યું નથી. "
                "થોડી વાર પછી ફરી પ્રયાસ કરો."
            )

        return (
            "Sorry! I couldn't connect to the AI assistant right now. "
            "Please try again in a moment."
        )


# =====================================================
# WELCOME MESSAGE
# =====================================================

def get_chatbot_welcome(language="en"):
    if language == "gu":
        return (
            "નમસ્તે! હું CropVision AI Assistant છું. "
            "પાક, રોગ, ખેતી અને છોડની સંભાળ વિશે મને પૂછો."
        )

    return (
        "Hello! I am CropVision AI Assistant. "
        "Ask me about crops, plant diseases, crop care, "
        "or your CropVision AI results."
    )
