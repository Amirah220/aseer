from django.db import models

# Create your models here.
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Place(models.Model):
    """
    النموذج الأساسي لجميع المنشآت والأماكن السياحية.
    """

    class PlaceType(models.TextChoices):
        HOTEL = "hotel", "فندق"
        RESTAURANT = "restaurant", "مطعم"
        CAFE = "cafe", "كافيه"
        RESORT = "resort", "منتجع"
        ATTRACTION = "attraction", "مكان سياحي"

    class Status(models.TextChoices):
        PENDING = "pending", "بانتظار الاعتماد"
        ACTIVE = "active", "نشط"
        INACTIVE = "inactive", "غير نشط"
        REJECTED = "rejected", "مرفوض"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="places",
        verbose_name="مقدم الخدمة",
    )

    name = models.CharField(
        max_length=200,
        verbose_name="اسم المكان",
    )

    place_type = models.CharField(
        max_length=20,
        choices=PlaceType.choices,
        verbose_name="نوع المكان",
    )

    description = models.TextField(
        verbose_name="الوصف",
    )

    city = models.CharField(
        max_length=100,
        default="أبها",
        verbose_name="المدينة",
    )

    district = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="الحي",
    )

    address = models.CharField(
        max_length=255,
        verbose_name="العنوان",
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

    phone = models.CharField(
        max_length=30,
        blank=True,
        verbose_name="رقم التواصل",
    )

    email = models.EmailField(
        blank=True,
        verbose_name="البريد الإلكتروني",
    )

    website = models.URLField(
        blank=True,
        verbose_name="الموقع الإلكتروني",
    )

    cover_image = models.ImageField(
        upload_to="places/covers/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="صورة الغلاف",
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
        verbose_name="الحالة",
    )

    is_featured = models.BooleanField(
        default=False,
        verbose_name="مكان مميز",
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
        verbose_name = "مكان"
        verbose_name_plural = "الأماكن"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["place_type", "status"]),
            models.Index(fields=["city"]),
        ]

    def __str__(self):
        return self.name


class PlaceImage(models.Model):
    place = models.ForeignKey(
        Place,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="المكان",
    )

    image = models.ImageField(
        upload_to="places/gallery/%Y/%m/",
        verbose_name="الصورة",
    )

    alt_text = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="النص البديل",
    )

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="ترتيب العرض",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ الإضافة",
    )

    class Meta:
        verbose_name = "صورة مكان"
        verbose_name_plural = "صور الأماكن"
        ordering = ["sort_order", "id"]

    def __str__(self):
        return f"صورة - {self.place.name}"


class HotelDetails(models.Model):
    """
    معلومات خاصة بالفنادق والمنتجعات.
    """

    place = models.OneToOneField(
        Place,
        on_delete=models.CASCADE,
        related_name="hotel_details",
        verbose_name="الفندق",
    )

    stars = models.PositiveSmallIntegerField(
        default=3,
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ],
        verbose_name="عدد النجوم",
    )

    check_in_time = models.TimeField(
        blank=True,
        null=True,
        verbose_name="وقت الدخول",
    )

    check_out_time = models.TimeField(
        blank=True,
        null=True,
        verbose_name="وقت الخروج",
    )

    has_parking = models.BooleanField(
        default=False,
        verbose_name="مواقف سيارات",
    )

    has_wifi = models.BooleanField(
        default=False,
        verbose_name="واي فاي",
    )

    has_pool = models.BooleanField(
        default=False,
        verbose_name="مسبح",
    )

    has_breakfast = models.BooleanField(
        default=False,
        verbose_name="إفطار",
    )

    class Meta:
        verbose_name = "تفاصيل فندق"
        verbose_name_plural = "تفاصيل الفنادق"

    def __str__(self):
        return self.place.name


class Room(models.Model):
    """
    غرف الفنادق والمنتجعات.
    """

    class RoomType(models.TextChoices):
        SINGLE = "single", "مفردة"
        DOUBLE = "double", "مزدوجة"
        TWIN = "twin", "سريران"
        SUITE = "suite", "جناح"
        FAMILY = "family", "عائلية"

    hotel = models.ForeignKey(
        HotelDetails,
        on_delete=models.CASCADE,
        related_name="rooms",
        verbose_name="الفندق",
    )

    name = models.CharField(
        max_length=150,
        verbose_name="اسم الغرفة",
    )

    room_type = models.CharField(
        max_length=20,
        choices=RoomType.choices,
        verbose_name="نوع الغرفة",
    )

    description = models.TextField(
        blank=True,
        verbose_name="الوصف",
    )

    capacity = models.PositiveSmallIntegerField(
        default=2,
        verbose_name="عدد الأشخاص",
    )

    quantity = models.PositiveIntegerField(
        default=1,
        verbose_name="عدد الغرف من هذا النوع",
    )

    price_per_night = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="السعر لليلة",
    )

    image = models.ImageField(
        upload_to="rooms/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="صورة الغرفة",
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="متاحة للحجز",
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
        verbose_name = "غرفة"
        verbose_name_plural = "الغرف"
        ordering = ["hotel", "price_per_night"]

    def __str__(self):
        return f"{self.hotel.place.name} - {self.name}"


class DiningDetails(models.Model):
    """
    تفاصيل المطاعم والكافيهات.
    """

    place = models.OneToOneField(
        Place,
        on_delete=models.CASCADE,
        related_name="dining_details",
        verbose_name="المطعم أو الكافيه",
    )

    cuisine = models.CharField(
        max_length=150,
        blank=True,
        verbose_name="نوع المأكولات",
    )

    opening_time = models.TimeField(
        blank=True,
        null=True,
        verbose_name="وقت الفتح",
    )

    closing_time = models.TimeField(
        blank=True,
        null=True,
        verbose_name="وقت الإغلاق",
    )

    table_count = models.PositiveIntegerField(
        default=0,
        verbose_name="عدد الطاولات",
    )

    accepts_reservations = models.BooleanField(
        default=True,
        verbose_name="يقبل الحجوزات",
    )

    family_section = models.BooleanField(
        default=True,
        verbose_name="قسم عائلات",
    )

    outdoor_seating = models.BooleanField(
        default=False,
        verbose_name="جلسات خارجية",
    )

    class Meta:
        verbose_name = "تفاصيل مطعم أو كافيه"
        verbose_name_plural = "تفاصيل المطاعم والكافيهات"

    def __str__(self):
        return self.place.name