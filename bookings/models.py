import uuid

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from places.models import Place, Room
from vehicles.models import Vehicle


class Booking(models.Model):
    """
    البيانات المشتركة لكل أنواع الحجوزات.
    """

    class BookingType(models.TextChoices):
        HOTEL = "hotel", "فندق"
        VEHICLE = "vehicle", "سيارة"
        TABLE = "table", "مطعم / كافيه"

    class Status(models.TextChoices):
        PENDING = "pending", "بانتظار التأكيد"
        CONFIRMED = "confirmed", "مؤكد"
        COMPLETED = "completed", "مكتمل"
        CANCELLED = "cancelled", "ملغي"
        REJECTED = "rejected", "مرفوض"

    reference = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        verbose_name="رقم الحجز",
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="bookings",
        verbose_name="العميل",
    )

    booking_type = models.CharField(
        max_length=20,
        choices=BookingType.choices,
        verbose_name="نوع الحجز",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="حالة الحجز",
    )

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        verbose_name="المبلغ",
    )

    discount_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        verbose_name="الخصم",
    )

    total_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        verbose_name="الإجمالي",
    )

    customer_notes = models.TextField(
        blank=True,
        verbose_name="ملاحظات العميل",
    )

    cancellation_reason = models.TextField(
        blank=True,
        verbose_name="سبب الإلغاء",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ الحجز",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "حجز"
        verbose_name_plural = "الحجوزات"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["customer", "status"]),
            models.Index(fields=["booking_type", "status"]),
        ]

    def __str__(self):
        return f"{self.reference} - {self.customer}"


class HotelBooking(models.Model):
    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name="hotel_booking",
        verbose_name="الحجز",
    )

    room = models.ForeignKey(
        Room,
        on_delete=models.PROTECT,
        related_name="hotel_bookings",
        verbose_name="الغرفة",
    )

    check_in = models.DateField(
        verbose_name="تاريخ الدخول",
    )

    check_out = models.DateField(
        verbose_name="تاريخ الخروج",
    )

    guests = models.PositiveSmallIntegerField(
        default=1,
        verbose_name="عدد النزلاء",
    )

    rooms_count = models.PositiveSmallIntegerField(
        default=1,
        verbose_name="عدد الغرف",
    )

    price_per_night = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="سعر الليلة عند الحجز",
    )

    def clean(self):
        super().clean()

        if self.check_out <= self.check_in:
            raise ValidationError(
                {"check_out": "تاريخ الخروج يجب أن يكون بعد تاريخ الدخول."}
            )

        if self.guests < 1:
            raise ValidationError(
                {"guests": "يجب أن يكون عدد النزلاء شخصاً واحداً على الأقل."}
            )

        if self.room_id and self.guests > self.room.capacity * self.rooms_count:
            raise ValidationError(
                {"guests": "عدد النزلاء أكبر من سعة الغرف المحددة."}
            )

    class Meta:
        verbose_name = "حجز فندق"
        verbose_name_plural = "حجوزات الفنادق"

    def __str__(self):
        return f"{self.booking.reference} - {self.room}"


class VehicleBooking(models.Model):
    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name="vehicle_booking",
        verbose_name="الحجز",
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.PROTECT,
        related_name="vehicle_bookings",
        verbose_name="السيارة",
    )

    pickup_datetime = models.DateTimeField(
        verbose_name="موعد الاستلام",
    )

    return_datetime = models.DateTimeField(
        verbose_name="موعد الإرجاع",
    )

    pickup_location = models.CharField(
        max_length=255,
        verbose_name="مكان الاستلام",
    )

    return_location = models.CharField(
        max_length=255,
        verbose_name="مكان الإرجاع",
    )

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="سعر اليوم عند الحجز",
    )

    def clean(self):
        super().clean()

        if self.return_datetime <= self.pickup_datetime:
            raise ValidationError(
                {
                    "return_datetime":
                    "موعد الإرجاع يجب أن يكون بعد موعد الاستلام."
                }
            )

    class Meta:
        verbose_name = "حجز سيارة"
        verbose_name_plural = "حجوزات السيارات"

    def __str__(self):
        return f"{self.booking.reference} - {self.vehicle}"


class TableBooking(models.Model):
    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name="table_booking",
        verbose_name="الحجز",
    )

    place = models.ForeignKey(
        Place,
        on_delete=models.PROTECT,
        related_name="table_bookings",
        verbose_name="المطعم أو الكافيه",
    )

    reservation_date = models.DateField(
        verbose_name="تاريخ الحجز",
    )

    reservation_time = models.TimeField(
        verbose_name="وقت الحجز",
    )

    guests = models.PositiveSmallIntegerField(
        default=2,
        verbose_name="عدد الأشخاص",
    )

    special_requests = models.TextField(
        blank=True,
        verbose_name="طلبات خاصة",
    )

    def clean(self):
        super().clean()

        if self.place_id and self.place.place_type not in {
            Place.PlaceType.RESTAURANT,
            Place.PlaceType.CAFE,
        }:
            raise ValidationError(
                {"place": "الحجز يجب أن يكون لمطعم أو كافيه."}
            )

        if self.reservation_date < timezone.localdate():
            raise ValidationError(
                {"reservation_date": "لا يمكن اختيار تاريخ سابق."}
            )

    class Meta:
        verbose_name = "حجز طاولة"
        verbose_name_plural = "حجوزات المطاعم والكافيهات"

    def __str__(self):
        return f"{self.booking.reference} - {self.place}"