from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient

from .models import ContactMessage, Property, Wishlist


class PropertyApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.property = Property.objects.create(
            title="City View Apartment",
            description="Two bedroom apartment near transit.",
            property_type=Property.PropertyType.APARTMENT,
            location="Nashik",
            price="6500000.00",
            bedrooms=2,
            bathrooms=2,
            area_sqft=1100,
        )

    def test_property_list_returns_available_listings(self):
        response = self.client.get("/api/properties/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["title"], "City View Apartment")

    def test_property_filters_by_location_type_and_price(self):
        response = self.client.get("/api/properties/?location=nashik&type=apartment&max_price=7000000")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_invalid_price_filter_returns_400(self):
        response = self.client.get("/api/properties/?min_price=not-a-number")
        self.assertEqual(response.status_code, 400)

    def test_contact_message_is_validated_and_saved(self):
        response = self.client.post("/api/contact/", {
            "name": "Vaishnavi Test",
            "email": "test@example.com",
            "message": "I would like more details about this property.",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_short_contact_message_is_rejected(self):
        response = self.client.post("/api/contact/", {
            "name": "Asha", "email": "asha@example.com", "message": "Hi",
        }, format="json")
        self.assertEqual(response.status_code, 400)


class WishlistApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = get_user_model().objects.create_user(username="buyer", password="safe-test-password")
        self.property = Property.objects.create(
            title="Family House",
            property_type=Property.PropertyType.HOUSE,
            location="Pune",
            price="9500000.00",
        )

    def test_wishlist_requires_authentication(self):
        response = self.client.get("/api/wishlist/")
        self.assertEqual(response.status_code, 403)

    def test_authenticated_buyer_can_add_and_list_wishlist(self):
        self.client.force_authenticate(user=self.user)
        created = self.client.post("/api/wishlist/", {"property_id": self.property.id}, format="json")
        self.assertEqual(created.status_code, 201)
        self.assertEqual(Wishlist.objects.count(), 1)
        listed = self.client.get("/api/wishlist/")
        self.assertEqual(listed.status_code, 200)
        self.assertEqual(len(listed.data), 1)
