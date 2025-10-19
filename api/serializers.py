from rest_framework import serializers

class TripPlanSerializer(serializers.Serializer):
    current_location = serializers.DictField(
        child=serializers.FloatField(), 
        help_text="Latitude and longitude"
    )
    pickup_location = serializers.DictField(
        child=serializers.FloatField(), 
        help_text="Latitude and longitude"
    )
    dropoff_location = serializers.DictField(
        child=serializers.FloatField(), 
        help_text="Latitude and longitude"
    )
    cycle_used = serializers.FloatField(min_value=0, max_value=70)
