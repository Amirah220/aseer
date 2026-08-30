from django.contrib import admin

from .models import (
    PlaceReview,
    VehicleReview,
)


@admin.register(PlaceReview)
class PlaceReviewAdmin(admin.ModelAdmin):
    list_display = (
        "place",
        "customer",
        "rating",
        "is_approved",
        "created_at",
    )

    list_filter = (
        "rating",
        "is_approved",
        "created_at",
    )

    search_fields = (
        "place__name",
        "customer__username",
        "customer__email",
        "comment",
    )

    autocomplete_fields = (
        "customer",
        "place",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


@admin.register(VehicleReview)
class VehicleReviewAdmin(admin.ModelAdmin):
    list_display = (
        "vehicle",
        "customer",
        "rating",
        "is_approved",
        "created_at",
    )

    list_filter = (
        "rating",
        "is_approved",
        "created_at",
    )

    search_fields = (
        "vehicle__brand",
        "vehicle__model",
        "vehicle__plate_number",
        "customer__username",
        "customer__email",
        "comment",
    )

    autocomplete_fields = (
        "customer",
        "vehicle",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )