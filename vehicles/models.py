from django.conf import settings
from django.db import models


class RentalCompany(models.Model):
    """
    شركة تأجير السيارات.
    """

    class Status(models.TextChoices):
        PENDING = "pending", "بانتظار الاعتماد"
        ACTIVE = "active", "نشطة"
        INACTIVE = "inactive", "غير نشطة"
        REJECTED = "rejected", "مرفوضة"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="rental_companies",
        verbose_name="مقدم الخدمة",
    )

    name = models.CharField(
        max_length=200,
        verbose_name="اسم الشركة",
    )

    description = models.TextField(
        blank=True,
        verbose_name="الوصف",
    )

    city = models.CharField(
        max_length=100,
        default="أبها",
        verbose_name="المدينة",
    )

    address = models.CharField(
        max_length=255,
        verbose_name="العنوان",
    )

    phone = models.CharField(
        max_length=30,
        verbose_name="رقم التواصل",
    )

    email = models.EmailField(
        blank=True,
        verbose_name="البريد الإلكتروني",
    )

    logo = models.ImageField(
        upload_to="vehicles/companies/",
        blank=True,
        null=True,
        verbose_name="الشعار",
    )

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        blank=True,
        null=True,
        verbose_name="خط العرض",
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        blank=True,
        null=True,
        verbose_name="خط الطول",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="الحالة",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ الإضافة",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "شركة تأجير"
        verbose_name_plural = "شركات التأجير"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Vehicle(models.Model):
    """
    السيارات المتاحة للتأجير.
    """

    class Transmission(models.TextChoices):
        AUTOMATIC = "automatic", "أوتوماتيك"
        MANUAL = "manual", "عادي"

    class FuelType(models.TextChoices):
        PETROL = "petrol", "بنزين"
        DIESEL = "diesel", "ديزل"
        HYBRID = "hybrid", "هجين"
        ELECTRIC = "electric", "كهربائي"

    company = models.ForeignKey(
        RentalCompany,
        on_delete=models.CASCADE,
        related_name="vehicles",
        verbose_name="شركة التأجير",
    )

    brand = models.CharField(
        max_length=100,
        verbose_name="الشركة المصنعة",
    )

    model = models.CharField(
        max_length=100,
        verbose_name="الموديل",
    )

    year = models.PositiveIntegerField(
        verbose_name="سنة الصنع",
    )

    plate_number = models.CharField(
        max_length=30,
        unique=True,
        verbose_name="رقم اللوحة",
    )

    color = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="اللون",
    )

    seats = models.PositiveSmallIntegerField(
        default=5,
        verbose_name="عدد المقاعد",
    )

    transmission = models.CharField(
        max_length=20,
        choices=Transmission.choices,
        default=Transmission.AUTOMATIC,
        verbose_name="ناقل الحركة",
    )

    fuel_type = models.CharField(
        max_length=20,
        choices=FuelType.choices,
        default=FuelType.PETROL,
        verbose_name="نوع الوقود",
    )

    price_per_day = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="السعر لليوم",
    )

    main_image = models.ImageField(
        upload_to="vehicles/cars/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="الصورة الرئيسية",
    )

    is_available = models.BooleanField(
        default=True,
        verbose_name="متاحة",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ الإضافة",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "سيارة"
        verbose_name_plural = "السيارات"
        ordering = ["brand", "model"]
        indexes = [
            models.Index(fields=["company", "is_available"]),
        ]

    def __str__(self):
        return f"{self.brand} {self.model} - {self.plate_number}"


class VehicleImage(models.Model):
    vehicle = models.ForeignKey(
        Vehicle,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="السيارة",
    )

    image = models.ImageField(
        upload_to="vehicles/gallery/%Y/%m/",
        verbose_name="الصورة",
    )

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="الترتيب",
    )

    class Meta:
        verbose_name = "صورة سيارة"
        verbose_name_plural = "صور السيارات"
        ordering = ["sort_order", "id"]

    def __str__(self):
        return f"صورة - {self.vehicle}"