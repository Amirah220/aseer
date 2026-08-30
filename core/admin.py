from django.contrib import admin

from .models import (
    Announcement,
    FAQ,
    HeroSlide,
    SiteSettings,
)


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = (
        "site_name",
        "phone",
        "email",
        "updated_at",
    )

    readonly_fields = (
        "updated_at",
    )

    fieldsets = (
        (
            "بيانات المنصة",
            {
                "fields": (
                    "site_name",
                    "slogan",
                    "about",
                )
            },
        ),
        (
            "الهوية",
            {
                "fields": (
                    "logo",
                    "favicon",
                )
            },
        ),
        (
            "التواصل",
            {
                "fields": (
                    "phone",
                    "email",
                    "address",
                )
            },
        ),
        (
            "وسائل التواصل الاجتماعي",
            {
                "fields": (
                    "instagram_url",
                    "x_url",
                    "snapchat_url",
                )
            },
        ),
        (
            "التحديث",
            {
                "fields": (
                    "updated_at",
                )
            },
        ),
    )


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "sort_order",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "created_at",
    )

    search_fields = (
        "title",
        "subtitle",
    )

    ordering = (
        "sort_order",
        "-created_at",
    )


@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "is_active",
        "starts_at",
        "ends_at",
        "created_at",
    )

    list_filter = (
        "is_active",
        "starts_at",
        "ends_at",
    )

    search_fields = (
        "title",
        "content",
    )

    readonly_fields = (
        "created_at",
    )


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = (
        "question",
        "sort_order",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "question",
        "answer",
    )

    ordering = (
        "sort_order",
        "id",
    )