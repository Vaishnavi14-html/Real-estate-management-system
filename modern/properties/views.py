from decimal import Decimal, InvalidOperation

from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import BuyerProfile, ContactMessage, Property, Wishlist
from .serializers import ContactMessageSerializer, PropertySerializer, WishlistSerializer


class HealthView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        return Response({"status": "ok", "service": "real-estate-api"})


class PropertyListView(generics.ListAPIView):
    serializer_class = PropertySerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Property.objects.filter(status=Property.ListingStatus.AVAILABLE)
        property_type = self.request.query_params.get("type")
        location = self.request.query_params.get("location")
        minimum = self.request.query_params.get("min_price")
        maximum = self.request.query_params.get("max_price")
        if property_type:
            valid_types = {choice[0] for choice in Property.PropertyType.choices}
            if property_type not in valid_types:
                raise ValidationError({"type": "Unsupported property type."})
            queryset = queryset.filter(property_type=property_type)
        if location:
            queryset = queryset.filter(location__icontains=location.strip())
        try:
            min_value = Decimal(minimum) if minimum else None
            max_value = Decimal(maximum) if maximum else None
        except InvalidOperation:
            raise ValidationError({"price": "Price filters must be valid decimal numbers."})
        if min_value is not None and min_value < 0:
            raise ValidationError({"min_price": "Minimum price cannot be negative."})
        if max_value is not None and max_value < 0:
            raise ValidationError({"max_price": "Maximum price cannot be negative."})
        if min_value is not None and max_value is not None and min_value > max_value:
            raise ValidationError({"price": "min_price cannot exceed max_price."})
        if min_value is not None:
            queryset = queryset.filter(price__gte=min_value)
        if max_value is not None:
            queryset = queryset.filter(price__lte=max_value)
        return queryset


class PropertyDetailView(generics.RetrieveAPIView):
    queryset = Property.objects.filter(status=Property.ListingStatus.AVAILABLE)
    serializer_class = PropertySerializer
    permission_classes = [permissions.AllowAny]


class ContactMessageCreateView(generics.CreateAPIView):
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer
    permission_classes = [permissions.AllowAny]
    throttle_scope = "contact"


class WishlistListCreateView(generics.ListCreateAPIView):
    serializer_class = WishlistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Wishlist.objects.filter(buyer__user=self.request.user).select_related("property")

    def perform_create(self, serializer):
        buyer, _ = BuyerProfile.objects.get_or_create(user=self.request.user)
        serializer.save(buyer=buyer)


class WishlistDeleteView(generics.DestroyAPIView):
    serializer_class = WishlistSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Wishlist.objects.filter(buyer__user=self.request.user)


class ContactMessageStatusView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, pk):
        try:
            message = ContactMessage.objects.get(pk=pk)
        except ContactMessage.DoesNotExist:
            return Response({"detail": "Message not found."}, status=404)
        message.is_read = bool(request.data.get("is_read", True))
        message.save(update_fields=["is_read"])
        return Response({"id": message.id, "is_read": message.is_read})
