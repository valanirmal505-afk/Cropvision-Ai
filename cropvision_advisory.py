
from cropvision_labels import parse_label


GENERAL_ADVISORY = {
    "en": {
        "review": (
            "Review the affected leaves carefully. "
            "Compare the result with reliable agricultural guidance."
        ),
        "isolate": (
            "Where practical, avoid moving potentially affected "
            "plant material between healthy and affected areas."
        ),
        "expert": (
            "Consult a qualified agricultural expert before "
            "choosing a treatment."
        ),
        "disclaimer": (
            "AI predictions are screening assistance, not a "
            "confirmed plant disease diagnosis."
        )
    },

    "gu": {
        "review": (
            "અસરગ્રસ્ત પાંદડાંની કાળજીપૂર્વક તપાસ કરો અને "
            "વિશ્વસનીય કૃષિ માર્ગદર્શન સાથે પરિણામ સરખાવો."
        ),
        "isolate": (
            "શક્ય હોય ત્યાં સુધી સંભવિત અસરગ્રસ્ત છોડની "
            "સામગ્રીને તંદુરસ્ત છોડથી અલગ રાખો."
        ),
        "expert": (
            "કોઈપણ સારવાર પસંદ કરતાં પહેલાં કૃષિ નિષ્ણાતની "
            "સલાહ લો."
        ),
        "disclaimer": (
            "AI પરિણામ માત્ર પ્રાથમિક માર્ગદર્શન છે, "
            "રોગનું અંતિમ નિદાન નથી."
        )
    }
}


def get_advisory(crop, disease, language="en"):
    language = language if language in GENERAL_ADVISORY else "en"

    parsed_crop, parsed_disease = parse_label(
        f"{crop}::{disease}"
    )

    messages = GENERAL_ADVISORY[language]

    return {
        "crop": parsed_crop,
        "disease": parsed_disease,
        "language": language,
        "recommendations": [
            messages["review"],
            messages["isolate"],
            messages["expert"]
        ],
        "disclaimer": messages["disclaimer"]
    }
