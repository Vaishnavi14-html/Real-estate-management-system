from rest_framework import serializers
from .models import ContactMessage, Property, Wishlist


class PropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = [
            "id", "title", "description", "property_type", "location",
            "price", "bedrooms", "bathrooms", "area_sqft", "status",
            "created_at", "updated_at",
        ]


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["id", "name", "email", "message", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_name(self, value):
        value = value.strip()
        if len(value) < 2:
            raise serializers.ValidationError("Name must contain at least 2 characters.")
        return value

    def validate_message(self, value):
        value = value.strip()
        if len(value) < 10:
            raise serializers.ValidationError("Message must contain at least 10 characters.")
        return value


class WishlistSerializer(serializers.ModelSerializer):
    property_details = PropertySerializer(source="property", read_only=True)
    property_id = serializers.PrimaryKeyRelatedField(
        source="property", queryset=Property.objects.filter(status=Property.ListingStatus.AVAILABLE),
        write_only=True,
    )

    class Meta:
        model = Wishlist
        fields = ["id", "property_id", "property_details", "created_at"]
        read_only_fields = ["id", "created_at"]
