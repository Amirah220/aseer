from django.db import models


class SiteSettings(models.Model):
    """
    إعدادات عامة للمنصة.
    يفضل الاحتفاظ بسجل واحد فقط.
    """

    site_name = models.CharField(
        max_length=150,
        default="منصة عسير السياحية",
        verbose_name="اسم المنصة",
    )

    slogan = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="الشعار النصي",
    )

    logo = models.ImageField(
        upload_to="core/logo/",
        blank=True,
        null=True,
        verbose_name="الشعار",
    )

    favicon = models.ImageField(
        upload_to="core/favicon/",
        blank=True,
        null=True,
        verbose_name="أيقونة الموقع",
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

    address = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="العنوان",
    )

    about = models.TextField(
        blank=True,
        verbose_name="عن المنصة",
    )

    instagram_url = models.URLField(
        blank=True,
        verbose_name="إنستغرام",
    )

    x_url = models.URLField(
        blank=True,
        verbose_name="X",
    )

    snapchat_url = models.URLField(
        blank=True,
        verbose_name="سناب شات",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "إعدادات الموقع"
        verbose_name_plural = "إعدادات الموقع"

    def __str__(self):
        return self.site_name


class HeroSlide(models.Model):
    """
    شرائح البانر في الصفحة الرئيسية.
    """

    title = models.CharField(
        max_length=200,
        verbose_name="العنوان",
    )

    subtitle = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="النص الفرعي",
    )

    image = models.ImageField(
        upload_to="core/hero/%Y/%m/",
        verbose_name="الصورة",
    )

    button_text = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="نص الزر",
    )

    button_url = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="رابط الزر",
    )

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="ترتيب العرض",
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="نشط",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ الإضافة",
    )

    class Meta:
        verbose_name = "بانر رئيسي"
        verbose_name_plural = "البانرات الرئيسية"
        ordering = ["sort_order", "-created_at"]

    def __str__(self):
        return self.title


class Announcement(models.Model):
    title = models.CharField(
        max_length=200,
        verbose_name="العنوان",
    )

    content = models.TextField(
        verbose_name="المحتوى",
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="نشط",
    )

    starts_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name="يبدأ في",
    )

    ends_at = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name="ينتهي في",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ الإضافة",
    )

    class Meta:
        verbose_name = "إعلان"
        verbose_name_plural = "الإعلانات"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title


class FAQ(models.Model):
    question = models.CharField(
        max_length=255,
        verbose_name="السؤال",
    )

    answer = models.TextField(
        verbose_name="الإجابة",
    )

    sort_order = models.PositiveIntegerField(
        default=0,
        verbose_name="الترتيب",
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="نشط",
    )

    class Meta:
        verbose_name = "سؤال شائع"
        verbose_name_plural = "الأسئلة الشائعة"
        ordering = ["sort_order", "id"]

    def __str__(self):
        return self.question