from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from places.models import Place
from vehicles.models import Vehicle


class PlaceReview(models.Model):
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="place_reviews",
        verbose_name="العميل",
    )

    place = models.ForeignKey(
        Place,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="المكان",
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ],
        verbose_name="التقييم",
    )

    comment = models.TextField(
        blank=True,
        verbose_name="التعليق",
    )

    is_approved = models.BooleanField(
        default=True,
        verbose_name="ظاهر",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ التقييم",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "تقييم مكان"
        verbose_name_plural = "تقييمات الأماكن"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["customer", "place"],
                name="unique_customer_place_review",
            ),
        ]

    def __str__(self):
        return f"{self.customer} - {self.place} - {self.rating}/5"


class VehicleReview(models.Model):
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="vehicle_reviews",
        verbose_name="العميل",
    )

    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="reviews",
        verbose_name="السيارة",
    )

    rating = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ],
        verbose_name="التقييم",
    )

    comment = models.TextField(
        blank=True,
        verbose_name="التعليق",
    )

    is_approved = models.BooleanField(
        default=True,
        verbose_name="ظاهر",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ التقييم",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "تقييم سيارة"
        verbose_name_plural = "تقييمات السيارات"
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["customer", "vehicle"],
                name="unique_customer_vehicle_review",
            ),
        ]

    def __str__(self):
        return f"{self.customer} - {self.vehicle} - {self.rating}/5"