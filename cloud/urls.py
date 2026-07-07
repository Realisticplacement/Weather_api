from django.urls import path
from .views import WeatherAdviceView

urlpatterns = [
    path("weather-advice",WeatherAdviceView.as_view(),name="weather-advice"),
]