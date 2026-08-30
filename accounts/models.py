from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models


class Account(AbstractUser):
    """
    المستخدم الرئيسي للمنصة.
    يمكن أن يكون عميلاً أو مقدم خدمة.
    """

    class Role(models.TextChoices):
        CUSTOMER = "customer", "عميل"
        PROVIDER = "provider", "مقدم خدمة"

    phone_validator = RegexValidator(
        regex=r"^\+?[0-9]{9,15}$",
        message="رقم الجوال يجب أن يحتوي على أرقام صحيحة فقط.",
    )

    email = models.EmailField(
        unique=True,
        verbose_name="البريد الإلكتروني",
    )

    phone = models.CharField(
        max_length=16,
        blank=True,
        validators=[phone_validator],
        verbose_name="رقم الجوال",
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER,
        verbose_name="نوع الحساب",
    )

    profile_image = models.ImageField(
        upload_to="accounts/profiles/%Y/%m/",
        blank=True,
        null=True,
        verbose_name="الصورة الشخصية",
    )

    is_phone_verified = models.BooleanField(
        default=False,
        verbose_name="رقم الجوال موثق",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="تاريخ إنشاء الحساب",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="آخر تحديث",
    )

    class Meta:
        verbose_name = "حساب"
        verbose_name_plural = "الحسابات"
        ordering = ["-date_joined"]

    def __str__(self):
        return self.get_full_name() or self.username


class ProviderProfile(models.Model):
    """
    بيانات إضافية خاصة بمقدم الخدمة.
    """

    account = models.OneToOneField(
        Account,
        on_delete=models.CASCADE,
        related_name="provider_profile",
        verbose_name="الحساب",
    )

    business_name = models.CharField(
        max_length=200,
        verbose_name="اسم المنشأة",
    )

    commercial_registration = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="السجل التجاري",
    )

    description = models.TextField(
        blank=True,
        verbose_name="نبذة",
    )

    is_verified = models.BooleanField(
        default=False,
        verbose_name="معتمد من المنصة",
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
        verbose_name = "ملف مقدم خدمة"
        verbose_name_plural = "ملفات مقدمي الخدمات"

    def __str__(self):
        return self.business_name