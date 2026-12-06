from django.contrib import admin
from .models import BuyerProfile, ContactMessage, Property, Wishlist


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("title", "property_type", "location", "price", "status", "created_at")
    list_filter = ("property_type", "status", "location")
    search_fields = ("title", "location", "description")


@admin.register(BuyerProfile)
class BuyerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "city")
    search_fields = ("user__username", "user__email", "city")


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ("buyer", "property", "created_at")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "is_read", "created_at")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "message")
