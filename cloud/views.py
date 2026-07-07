from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .service import WeatherService, generate_advice, InvalidCityError


class WeatherAdviceView(APIView):

    def get(self, request):
        city = request.query_params.get("city")

        if not city:
            return Response(
                {"error": "city parameter is required"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if  not city.isalpha():
            return Response(
                {"error": "city name must contain only letters"},
                status=status.HTTP_422_BAD_REQUEST
        )


        try:
            weather_data = WeatherService.get_weather(city)

            temperature = weather_data["main"]["temp"]
            condition = weather_data["weather"][0]["main"]
            wind_speed = weather_data["wind"]["speed"]

            advice = generate_advice(
                temperature,
                condition,
                wind_speed
            )

            result = {
                "city": weather_data["name"],
                "temperature": temperature,
                "condition": condition,
                "advice": advice
            }

            return Response(result)
        
        except InvalidCityError as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_502_BAD_GATEWAY
            )


