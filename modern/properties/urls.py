from django.urls import path
from .views import (
    ContactMessageCreateView, ContactMessageStatusView, HealthView,
    PropertyDetailView, PropertyListView, WishlistDeleteView, WishlistListCreateView,
)

urlpatterns = [
    path("health/", HealthView.as_view(), name="api-health"),
    path("properties/", PropertyListView.as_view(), name="property-list"),
    path("properties/<int:pk>/", PropertyDetailView.as_view(), name="property-detail"),
    path("contact/", ContactMessageCreateView.as_view(), name="contact-create"),
    path("wishlist/", WishlistListCreateView.as_view(), name="wishlist-list-create"),
    path("wishlist/<int:pk>/", WishlistDeleteView.as_view(), name="wishlist-delete"),
    path("admin/contact/<int:pk>/", ContactMessageStatusView.as_view(), name="contact-status"),
]
