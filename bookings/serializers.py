from rest_framework import serializers
from .models import Booking
from services.models import Service
from accounts.models import User

class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "customer", "worker", "service", "status", "price", "created_at"]
        read_only_fields = ["customer","status", "price", "created_at"]

    def create(self, validated_data):
        # Copy price from the service automatically
        service = validated_data["service"]
        validated_data["price"] = service.price
        return super().create(validated_data)