from django.contrib import admin

from .models import (
    DiningDetails,
    HotelDetails,
    Place,
    PlaceImage,
    Room,
)


class PlaceImageInline(admin.TabularInline):
    model = PlaceImage
    extra = 1

    fields = (
        "image",
        "alt_text",
        "sort_order",
    )


class HotelDetailsInline(admin.StackedInline):
    model = HotelDetails
    extra = 0
    max_num = 1


class DiningDetailsInline(admin.StackedInline):
    model = DiningDetails
    extra = 0
    max_num = 1


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "place_type",
        "city",
        "owner",
        "status",
        "is_featured",
        "created_at",
    )

    list_filter = (
        "place_type",
        "status",
        "is_featured",
        "city",
        "created_at",
    )

    search_fields = (
        "name",
        "description",
        "city",
        "district",
        "address",
        "phone",
        "email",
        "owner__username",
        "owner__email",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    autocomplete_fields = (
        "owner",
    )

    inlines = [
        PlaceImageInline,
        HotelDetailsInline,
        DiningDetailsInline,
    ]

    fieldsets = (
        (
            "المعلومات الأساسية",
            {
                "fields": (
                    "owner",
                    "name",
                    "place_type",
                    "description",
                )
            },
        ),
        (
            "الموقع",
            {
                "fields": (
                    "city",
                    "district",
                    "address",
                    "latitude",
                    "longitude",
                )
            },
        ),
        (
            "بيانات التواصل",
            {
                "fields": (
                    "phone",
                    "email",
                    "website",
                )
            },
        ),
        (
            "الصور والحالة",
            {
                "fields": (
                    "cover_image",
                    "status",
                    "is_featured",
                )
            },
        ),
        (
            "التواريخ",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(PlaceImage)
class PlaceImageAdmin(admin.ModelAdmin):
    list_display = (
        "place",
        "sort_order",
        "created_at",
    )

    search_fields = (
        "place__name",
        "alt_text",
    )

    list_filter = (
        "created_at",
    )

    autocomplete_fields = (
        "place",
    )


class RoomInline(admin.TabularInline):
    model = Room
    extra = 1

    fields = (
        "name",
        "room_type",
        "capacity",
        "quantity",
        "price_per_night",
        "is_active",
    )


@admin.register(HotelDetails)
class HotelDetailsAdmin(admin.ModelAdmin):
    list_display = (
        "place",
        "stars",
        "check_in_time",
        "check_out_time",
        "has_parking",
        "has_wifi",
        "has_pool",
    )

    list_filter = (
        "stars",
        "has_parking",
        "has_wifi",
        "has_pool",
        "has_breakfast",
    )

    search_fields = (
        "place__name",
        "place__city",
    )

    autocomplete_fields = (
        "place",
    )

    inlines = [
        RoomInline,
    ]


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "hotel",
        "room_type",
        "capacity",
        "quantity",
        "price_per_night",
        "is_active",
    )

    list_filter = (
        "room_type",
        "is_active",
        "capacity",
    )

    search_fields = (
        "name",
        "hotel__place__name",
    )

    autocomplete_fields = (
        "hotel",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )


@admin.register(DiningDetails)
class DiningDetailsAdmin(admin.ModelAdmin):
    list_display = (
        "place",
        "cuisine",
        "opening_time",
        "closing_time",
        "table_count",
        "accepts_reservations",
    )

    list_filter = (
        "accepts_reservations",
        "family_section",
        "outdoor_seating",
    )

    search_fields = (
        "place__name",
        "cuisine",
    )

    autocomplete_fields = (
        "place",
    )