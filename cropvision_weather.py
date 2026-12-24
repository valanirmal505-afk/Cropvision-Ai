
import requests


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: ("Clear sky", "સ્વચ્છ આકાશ"),
    1: ("Mainly clear", "મુખ્યત્વે સ્વચ્છ"),
    2: ("Partly cloudy", "આંશિક વાદળછાયું"),
    3: ("Overcast", "વાદળછાયું"),
    45: ("Fog", "ધુમ્મસ"),
    48: ("Depositing rime fog", "ધુમ્મસ"),
    51: ("Light drizzle", "હળવો ઝરમર વરસાદ"),
    53: ("Moderate drizzle", "મધ્યમ ઝરમર વરસાદ"),
    55: ("Dense drizzle", "ભારે ઝરમર વરસાદ"),
    61: ("Slight rain", "હળવો વરસાદ"),
    63: ("Moderate rain", "મધ્યમ વરસાદ"),
    65: ("Heavy rain", "ભારે વરસાદ"),
    71: ("Slight snowfall", "હળવો હિમવર્ષા"),
    73: ("Moderate snowfall", "મધ્યમ હિમવર્ષા"),
    75: ("Heavy snowfall", "ભારે હિમવર્ષા"),
    80: ("Rain showers", "વરસાદી ઝાપટાં"),
    81: ("Moderate rain showers", "મધ્યમ વરસાદી ઝાપટાં"),
    82: ("Violent rain showers", "ભારે વરસાદી ઝાપટાં"),
    95: ("Thunderstorm", "વાવાઝોડું"),
    96: ("Thunderstorm with hail", "કરા સાથે વાવાઝોડું"),
    99: ("Severe thunderstorm with hail", "ભારે કરા સાથે વાવાઝોડું")
}


def get_weather_condition(code, language="en"):
    english, gujarati = WEATHER_CODES.get(
        code,
        ("Unknown conditions", "અજ્ઞાત હવામાન")
    )

    return gujarati if language == "gu" else english


def find_city(city_name):
    city_name = city_name.strip()

    if not city_name:
        raise ValueError("Please enter a city name.")

    response = requests.get(
        GEOCODING_URL,
        params={
            "name": city_name,
            "count": 1,
            "language": "en",
            "format": "json"
        },
        timeout=12
    )

    response.raise_for_status()

    data = response.json()
    results = data.get("results", [])

    if not results:
        raise ValueError("City not found. Please try another city.")

    city = results[0]

    return {
        "name": city.get("name", city_name),
        "country": city.get("country", ""),
        "latitude": city["latitude"],
        "longitude": city["longitude"],
        "timezone": city.get("timezone", "auto")
    }


def get_weather(city_name, language="en"):
    language = language if language in {"en", "gu"} else "en"

    city = find_city(city_name)

    response = requests.get(
        WEATHER_URL,
        params={
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "current": (
                "temperature_2m,"
                "relative_humidity_2m,"
                "apparent_temperature,"
                "precipitation,"
                "rain,"
                "weather_code,"
                "wind_speed_10m,"
                "wind_direction_10m"
            ),
            "daily": (
                "weather_code,"
                "temperature_2m_max,"
                "temperature_2m_min,"
                "precipitation_probability_max,"
                "precipitation_sum,"
                "sunrise,"
                "sunset"
            ),
            "forecast_days": 3,
            "timezone": city["timezone"]
        },
        timeout=12
    )

    response.raise_for_status()

    data = response.json()
    current = data.get("current", {})
    daily = data.get("daily", {})

    if not current:
        raise ValueError("Weather information is currently unavailable.")

    forecast = []

    dates = daily.get("time", [])

    for index, date in enumerate(dates):
        code = daily["weather_code"][index]

        forecast.append({
            "date": date,
            "condition": get_weather_condition(code, language),
            "temperature_max": daily["temperature_2m_max"][index],
            "temperature_min": daily["temperature_2m_min"][index],
            "rain_probability": daily["precipitation_probability_max"][index],
            "rainfall": daily["precipitation_sum"][index],
            "sunrise": daily["sunrise"][index],
            "sunset": daily["sunset"][index]
        })

    return {
        "city": city["name"],
        "country": city["country"],
        "temperature": current.get("temperature_2m"),
        "feels_like": current.get("apparent_temperature"),
        "humidity": current.get("relative_humidity_2m"),
        "wind_speed": current.get("wind_speed_10m"),
        "wind_direction": current.get("wind_direction_10m"),
        "rain": current.get("rain"),
        "precipitation": current.get("precipitation"),
        "condition": get_weather_condition(
            current.get("weather_code"),
            language
        ),
        "time": current.get("time"),
        "timezone": data.get("timezone"),
        "forecast": forecast
    }
