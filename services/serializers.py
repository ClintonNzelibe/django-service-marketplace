from rest_framework import serializers
from .models import Service


class ServiceSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.id")

    class Meta:
        model = Service
        fields = [
            "id",
            "name",
            "description",
            "price",
            "created_by",
            "is_active",
            "created_at",
        ]