from django.contrib import admin

from .models import (
    RentalCompany,
    Vehicle,
    VehicleImage,
)


class VehicleInline(admin.TabularInline):
    model = Vehicle
    extra = 0

    fields = (
        "brand",
        "model",
        "year",
        "plate_number",
        "price_per_day",
        "is_available",
    )


@admin.register(RentalCompany)
class RentalCompanyAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "owner",
        "city",
        "phone",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "city",
        "created_at",
    )

    search_fields = (
        "name",
        "phone",
        "email",
        "address",
        "owner__username",
        "owner__email",
    )

    autocomplete_fields = (
        "owner",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = [
        VehicleInline,
    ]


class VehicleImageInline(admin.TabularInline):
    model = VehicleImage
    extra = 1

    fields = (
        "image",
        "sort_order",
    )


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = (
        "brand",
        "model",
        "year",
        "company",
        "plate_number",
        "seats",
        "price_per_day",
        "is_available",
    )

    list_filter = (
        "company",
        "transmission",
        "fuel_type",
        "is_available",
        "year",
    )

    search_fields = (
        "brand",
        "model",
        "plate_number",
        "company__name",
    )

    autocomplete_fields = (
        "company",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    inlines = [
        VehicleImageInline,
    ]


@admin.register(VehicleImage)
class VehicleImageAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "sort_order",
    )

    search_fields = (
        "vehicle__brand",
        "vehicle__model",
        "vehicle__plate_number",
    )

    autocomplete_fields = (
        "vehicle",
    )