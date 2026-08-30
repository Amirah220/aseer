from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Account, ProviderProfile


class ProviderProfileInline(admin.StackedInline):
    model = ProviderProfile
    extra = 0
    can_delete = False
    verbose_name = "ملف مقدم الخدمة"
    verbose_name_plural = "بيانات مقدم الخدمة"


@admin.register(Account)
class AccountAdmin(UserAdmin):
    inlines = [ProviderProfileInline]

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "role",
        "phone",
        "is_active",
        "is_staff",
        "date_joined",
    )

    list_filter = (
        "role",
        "is_active",
        "is_staff",
        "is_superuser",
        "is_phone_verified",
        "date_joined",
    )

    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
        "phone",
    )

    ordering = ("-date_joined",)

    readonly_fields = (
        "created_at",
        "updated_at",
        "last_login",
        "date_joined",
    )

    fieldsets = (
        (
            "بيانات الدخول",
            {
                "fields": (
                    "username",
                    "password",
                )
            },
        ),
        (
            "البيانات الشخصية",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "email",
                    "phone",
                    "profile_image",
                )
            },
        ),
        (
            "نوع الحساب",
            {
                "fields": (
                    "role",
                    "is_phone_verified",
                )
            },
        ),
        (
            "الصلاحيات",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        (
            "التواريخ",
            {
                "fields": (
                    "last_login",
                    "date_joined",
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )

    add_fieldsets = (
        (
            "إنشاء حساب جديد",
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "phone",
                    "role",
                    "password1",
                    "password2",
                    "is_active",
                    "is_staff",
                ),
            },
        ),
    )


@admin.register(ProviderProfile)
class ProviderProfileAdmin(admin.ModelAdmin):
    list_display = (
        "business_name",
        "account",
        "commercial_registration",
        "is_verified",
        "created_at",
    )

    list_filter = (
        "is_verified",
        "created_at",
    )

    search_fields = (
        "business_name",
        "commercial_registration",
        "account__username",
        "account__email",
        "account__phone",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    autocomplete_fields = (
        "account",
    )