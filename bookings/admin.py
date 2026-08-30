from django.contrib import admin

from .models import (
    Booking,
    HotelBooking,
    TableBooking,
    VehicleBooking,
)


class HotelBookingInline(admin.StackedInline):
    model = HotelBooking
    extra = 0
    max_num = 1

    autocomplete_fields = (
        "room",
    )


class VehicleBookingInline(admin.StackedInline):
    model = VehicleBooking
    extra = 0
    max_num = 1

    autocomplete_fields = (
        "vehicle",
    )


class TableBookingInline(admin.StackedInline):
    model = TableBooking
    extra = 0
    max_num = 1

    autocomplete_fields = (
        "place",
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "reference",
        "customer",
        "booking_type",
        "status",
        "total_amount",
        "created_at",
    )

    list_filter = (
        "booking_type",
        "status",
        "created_at",
    )

    search_fields = (
        "reference",
        "customer__username",
        "customer__email",
        "customer__phone",
    )

    autocomplete_fields = (
        "customer",
    )

    readonly_fields = (
        "reference",
        "created_at",
        "updated_at",
    )

    date_hierarchy = "created_at"

    inlines = [
        HotelBookingInline,
        VehicleBookingInline,
        TableBookingInline,
    ]

    fieldsets = (
        (
            "بيانات الحجز",
            {
                "fields": (
                    "reference",
                    "customer",
                    "booking_type",
                    "status",
                )
            },
        ),
        (
            "المبالغ",
            {
                "fields": (
                    "subtotal",
                    "discount_amount",
                    "total_amount",
                )
            },
        ),
        (
            "الملاحظات",
            {
                "fields": (
                    "customer_notes",
                    "cancellation_reason",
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


@admin.register(HotelBooking)
class HotelBookingAdmin(admin.ModelAdmin):
    list_display = (
        "booking",
        "room",
        "check_in",
        "check_out",
        "guests",
        "rooms_count",
        "price_per_night",
    )

    list_filter = (
        "check_in",
        "check_out",
    )

    search_fields = (
        "booking__reference",
        "booking__customer__username",
        "room__name",
        "room__hotel__place__name",
    )

    autocomplete_fields = (
        "booking",
        "room",
    )


@admin.register(VehicleBooking)
class VehicleBookingAdmin(admin.ModelAdmin):
    list_display = (
        "booking",
        "vehicle",
        "pickup_datetime",
        "return_datetime",
        "price_per_day",
    )

    list_filter = (
        "pickup_datetime",
        "return_datetime",
    )

    search_fields = (
        "booking__reference",
        "booking__customer__username",
        "vehicle__brand",
        "vehicle__model",
        "vehicle__plate_number",
    )

    autocomplete_fields = (
        "booking",
        "vehicle",
    )


@admin.register(TableBooking)
class TableBookingAdmin(admin.ModelAdmin):
    list_display = (
        "booking",
        "place",
        "reservation_date",
        "reservation_time",
        "guests",
    )

    list_filter = (
        "reservation_date",
    )

    search_fields = (
        "booking__reference",
        "booking__customer__username",
        "place__name",
    )

    autocomplete_fields = (
        "booking",
        "place",
    )