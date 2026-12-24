
from flask import render_template, request

from cropvision_weather import get_weather


def register_weather_route(app):

    def weather_page():
        city = request.form.get("city", "").strip()
        language = request.form.get("lang", "en").lower()

        if language not in {"en", "gu"}:
            language = "en"

        weather = None
        error = None

        if request.method == "POST":
            if not city:
                error = (
                    "Please enter a city name."
                    if language == "en"
                    else "કૃપા કરીને શહેરનું નામ દાખલ કરો."
                )
            else:
                try:
                    weather = get_weather(
                        city_name=city,
                        language=language
                    )

                except ValueError as exc:
                    error = str(exc)

                except Exception:
                    app.logger.exception("Weather service error")

                    error = (
                        "Weather information is temporarily unavailable. Please try again."
                        if language == "en"
                        else "હવામાનની માહિતી હાલમાં ઉપલબ્ધ નથી. કૃપા કરીને ફરી પ્રયાસ કરો."
                    )

        return render_template(
            "weather.html",
            weather=weather,
            city=city,
            language=language,
            error=error
        )

    app.add_url_rule(
        "/weather",
        endpoint="weather_page",
        view_func=weather_page,
        methods=["GET", "POST"]
    )
