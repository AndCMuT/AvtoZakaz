from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Car, Order

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + ( # pyright: ignore
        ("Дополнительные данные", {"fields": ("full_name", "phone")}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Дополнительные данные", {"fields": ("full_name", "phone")}),
    )

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "car_class", "type")
    list_display_links = ("name",)
    list_filter = ("car_class", "type",)
    ordering = ("name",)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "car__name", "status", "take_method", "payment_method",)
    list_display_links = ("id", "car__name",)
    list_filter = ("status",)
    ordering = ("-id",)

