import requests
from django.conf import settings

OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"


class InvalidCityError(Exception):
    pass


class WeatherService:

    @staticmethod
    def get_weather(city):
        try:
            response = requests.get(
                OPENWEATHER_URL,
                params={
                    "q": city,
                    "appid": settings.OPENWEATHER_API_KEY,
                    "units": "metric"
                },
                timeout=10
            )
            

            response.raise_for_status()

            return response.json()

        except requests.exceptions.Timeout:
            raise Exception("Weather service timeout")

        except requests.exceptions.HTTPError as e:
            if e.response is not None and e.response.status_code == 404:
                raise InvalidCityError("City not found")
            raise Exception("Invalid city or weather service error")

        except requests.exceptions.RequestException:
            raise Exception("Unable to connect to weather service")
        

def generate_advice(temperature, condition, wind_speed):
    advice = []

    condition = condition.lower()

    if temperature > 30:
        advice.append(
            "Stay hydrated and avoid prolonged exposure to the sun."
        )
        advice.append("Wear light clothing.")

    elif temperature < 15:
        advice.append("Wear warm clothes.")

    if "rain" in condition:
        advice.append("Carry an umbrella.")

    if wind_speed > 10:
        advice.append("Be cautious when driving due to strong winds.")

    if not advice:
        advice.append("Weather conditions look comfortable today.")

    return advice