from rest_framework import serializers


class WeatherAdviceSerializer(serializers.Serializer):
    city = serializers.CharField()
    temperature = serializers.FloatField()
    condition = serializers.CharField()
    advice = serializers.ListField(
        child=serializers.CharField()
    )