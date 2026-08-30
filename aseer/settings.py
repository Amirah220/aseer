import os
from pathlib import Path

from dotenv import load_dotenv


# ==========================================================
# المسار الأساسي للمشروع
# ==========================================================
BASE_DIR = Path(__file__).resolve().parent.parent


# ==========================================================
# تحميل متغيرات البيئة من ملف .env
# ==========================================================
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)


# ==========================================================
# دوال مساعدة لقراءة متغيرات البيئة
# ==========================================================
def env_bool(name, default=False):
    """
    تحويل متغير البيئة إلى Boolean.
    """
    value = os.getenv(name)

    if value is None:
        return default

    return value.strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }


def env_list(name, default=""):
    """
    تحويل القيم المفصولة بفواصل إلى قائمة.
    """
    value = os.getenv(name, default)

    return [
        item.strip()
        for item in value.split(",")
        if item.strip()
    ]


def required_env(name):
    """
    التأكد من وجود متغير بيئة مطلوب.
    يستخدم خصوصًا في بيئة الإنتاج.
    """
    value = os.getenv(name)

    if not value:
        raise RuntimeError(
            f"متغير البيئة المطلوب غير موجود: {name}"
        )

    return value


# ==========================================================
# نوع البيئة
# ==========================================================
# development = SQLite + ملفات Media محلية
# production  = PostgreSQL + إعدادات الإنتاج
# ==========================================================
DJANGO_ENV = os.getenv(
    "DJANGO_ENV",
    "development",
).strip().lower()


IS_PRODUCTION = DJANGO_ENV == "production"


# ==========================================================
# مسارات مجلدات المشروع
# ==========================================================
TEMPLATES_DIR = BASE_DIR / "templates"

STATIC_DIR = BASE_DIR / "static"

STATIC_ROOT_DIR = BASE_DIR / "staticfiles"

MEDIA_DIR = BASE_DIR / "media"


# ==========================================================
# إعدادات الأمان
# ==========================================================
SECRET_KEY = os.getenv(
    "DJANGO_SECRET_KEY",
    "unsafe-development-key-change-me",
)


# ==========================================================
# DEBUG
# ==========================================================
# أثناء التطوير:
# True
#
# أثناء الإنتاج:
# False
# ==========================================================
if IS_PRODUCTION:
    DEBUG = False
else:
    DEBUG = env_bool(
        "DJANGO_DEBUG",
        True,
    )


# ==========================================================
# ALLOWED HOSTS
# ==========================================================
ALLOWED_HOSTS = env_list(
    "DJANGO_ALLOWED_HOSTS",
    "127.0.0.1,localhost",
)


# ==========================================================
# CSRF Trusted Origins
# ==========================================================
CSRF_TRUSTED_ORIGINS = env_list(
    "DJANGO_CSRF_TRUSTED_ORIGINS",
    "",
)


# ==========================================================
# التطبيقات المثبتة
# ==========================================================
INSTALLED_APPS = [
    # ------------------------------------------------------
    # تطبيقات Django الأساسية
    # ------------------------------------------------------
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # ------------------------------------------------------
    # Cloudinary
    # ------------------------------------------------------
    "cloudinary",

    # ------------------------------------------------------
    # تطبيقات منصة عسير السياحية
    # ------------------------------------------------------
    "accounts.apps.AccountsConfig",
    "places.apps.PlacesConfig",
    "vehicles.apps.VehiclesConfig",
    "bookings.apps.BookingsConfig",
    "reviews.apps.ReviewsConfig",
    "core.apps.CoreConfig",
]


# ==========================================================
# Middleware
# ==========================================================
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",

    "django.contrib.sessions.middleware.SessionMiddleware",

    # دعم اللغة
    "django.middleware.locale.LocaleMiddleware",

    "django.middleware.common.CommonMiddleware",

    # حماية CSRF
    "django.middleware.csrf.CsrfViewMiddleware",

    # المصادقة
    "django.contrib.auth.middleware.AuthenticationMiddleware",

    # الرسائل
    "django.contrib.messages.middleware.MessageMiddleware",

    # حماية Clickjacking
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# ==========================================================
# ملف الروابط الرئيسي
# ==========================================================
ROOT_URLCONF = "aseer.urls"


# ==========================================================
# إعدادات القوالب Templates
# ==========================================================
TEMPLATES = [
    {
        "BACKEND": (
            "django.template.backends.django."
            "DjangoTemplates"
        ),

        # --------------------------------------------------
        # C:\Users\sun com\aseer\templates
        # --------------------------------------------------
        "DIRS": [
            TEMPLATES_DIR,
        ],

        "APP_DIRS": True,

        "OPTIONS": {
            "context_processors": [
                (
                    "django.template."
                    "context_processors.request"
                ),
                (
                    "django.contrib.auth."
                    "context_processors.auth"
                ),
                (
                    "django.contrib.messages."
                    "context_processors.messages"
                ),
            ],
        },
    },
]


# ==========================================================
# WSGI
# ==========================================================
WSGI_APPLICATION = "aseer.wsgi.application"


# ==========================================================
# قاعدة البيانات
# ==========================================================
#
# التطوير:
# SQLite الحالية دون أي تغيير.
#
# الإنتاج:
# PostgreSQL باستخدام بيانات .env
#
# ==========================================================

if IS_PRODUCTION:

    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",

            "NAME": required_env(
                "PROD_DB_NAME"
            ),

            "USER": required_env(
                "PROD_DB_USER"
            ),

            "PASSWORD": required_env(
                "PROD_DB_PASSWORD"
            ),

            "HOST": required_env(
                "PROD_DB_HOST"
            ),

            "PORT": os.getenv(
                "PROD_DB_PORT",
                "5432",
            ),

            # ----------------------------------------------
            # الاحتفاظ بالاتصال لفترة لتحسين الأداء
            # ----------------------------------------------
            "CONN_MAX_AGE": int(
                os.getenv(
                    "PROD_DB_CONN_MAX_AGE",
                    "60",
                )
            ),

            # ----------------------------------------------
            # فحص صحة الاتصال قبل إعادة استخدامه
            # ----------------------------------------------
            "CONN_HEALTH_CHECKS": True,

            # ----------------------------------------------
            # SSL لقاعدة الإنتاج
            # ----------------------------------------------
            "OPTIONS": {
                "sslmode": os.getenv(
                    "PROD_DB_SSLMODE",
                    "require",
                ),
            },
        }
    }

else:

    # ======================================================
    # قاعدة بيانات التطوير الحالية
    # ======================================================
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",

            "NAME": BASE_DIR / "db.sqlite3",
        }
    }


# ==========================================================
# نموذج المستخدم المخصص
# ==========================================================
AUTH_USER_MODEL = "accounts.Account"


# ==========================================================
# التحقق من كلمات المرور
# ==========================================================
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "UserAttributeSimilarityValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "MinimumLengthValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "CommonPasswordValidator"
        ),
    },
    {
        "NAME": (
            "django.contrib.auth.password_validation."
            "NumericPasswordValidator"
        ),
    },
]


# ==========================================================
# اللغة
# ==========================================================
LANGUAGE_CODE = "ar"

LANGUAGES = [
    ("ar", "العربية"),
]


# ==========================================================
# المنطقة الزمنية
# ==========================================================
TIME_ZONE = "Asia/Riyadh"

USE_I18N = True

USE_TZ = True


# ==========================================================
# الملفات الثابتة Static Files
# ==========================================================
STATIC_URL = "/static/"


# ==========================================================
# ملفات Static أثناء التطوير
# ==========================================================
STATICFILES_DIRS = [
    STATIC_DIR,
]


# ==========================================================
# مجلد collectstatic
# ==========================================================
STATIC_ROOT = STATIC_ROOT_DIR


# ==========================================================
# ملفات Media أثناء التطوير
# ==========================================================
MEDIA_URL = "/media/"

MEDIA_ROOT = MEDIA_DIR


# ==========================================================
# Cloudinary
# ==========================================================
#
# Cloudinary يستخدم CLOUDINARY_URL الموجود في .env
#
# مثال الصيغة:
#
# cloudinary://API_KEY:API_SECRET@CLOUD_NAME
#
# لا نضع المفتاح أو السر هنا.
# ==========================================================
CLOUDINARY_URL = os.getenv(
    "CLOUDINARY_URL",
    "",
)


# ==========================================================
# التحقق من Cloudinary في الإنتاج
# ==========================================================
if IS_PRODUCTION and not CLOUDINARY_URL:
    raise RuntimeError(
        "CLOUDINARY_URL غير موجود في متغيرات البيئة."
    )


# ==========================================================
# إعدادات تسجيل الدخول والخروج
# ==========================================================
LOGIN_URL = "/accounts/login/"

LOGIN_REDIRECT_URL = "/"

LOGOUT_REDIRECT_URL = "/"


# ==========================================================
# إعدادات الجلسات والكوكيز
# ==========================================================
SESSION_COOKIE_HTTPONLY = True

CSRF_COOKIE_HTTPONLY = False

SESSION_COOKIE_SAMESITE = "Lax"

CSRF_COOKIE_SAMESITE = "Lax"


# ==========================================================
# الأمان حسب البيئة
# ==========================================================
if IS_PRODUCTION:

    # إجبار HTTPS
    SECURE_SSL_REDIRECT = env_bool(
        "DJANGO_SECURE_SSL_REDIRECT",
        True,
    )

    # Cookies عبر HTTPS فقط
    SESSION_COOKIE_SECURE = True

    CSRF_COOKIE_SECURE = True

    # HSTS
    SECURE_HSTS_SECONDS = int(
        os.getenv(
            "DJANGO_SECURE_HSTS_SECONDS",
            "31536000",
        )
    )

    SECURE_HSTS_INCLUDE_SUBDOMAINS = True

    SECURE_HSTS_PRELOAD = True

    # منع MIME sniffing
    SECURE_CONTENT_TYPE_NOSNIFF = True

    # عند العمل خلف Proxy مثل Render / Railway / Nginx
    SECURE_PROXY_SSL_HEADER = (
        "HTTP_X_FORWARDED_PROTO",
        "https",
    )

else:

    # ======================================================
    # التطوير المحلي
    # ======================================================
    SECURE_SSL_REDIRECT = False

    SESSION_COOKIE_SECURE = False

    CSRF_COOKIE_SECURE = False

    SECURE_HSTS_SECONDS = 0


# ==========================================================
# حماية Clickjacking
# ==========================================================
X_FRAME_OPTIONS = "DENY"


# ==========================================================
# المفتاح الافتراضي للنماذج
# ==========================================================
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"