import os
import sys
import urllib.parse
from pathlib import Path
import dj_database_url
from django.core.exceptions import ImproperlyConfigured
from django.core.management.utils import get_random_secret_key
from dotenv import load_dotenv

# Загружаем переменные окружения из .env / .env.local
load_dotenv()
load_dotenv('.env.local')

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Папка с начальными данными (fixtures)
FIXTURE_DIRS = [BASE_DIR / 'fixtures']

IS_RUNSERVER = 'runserver' in sys.argv
DEBUG = IS_RUNSERVER or os.environ.get('DJANGO_DEBUG', 'False') == 'True'

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY')
if not SECRET_KEY:
    if DEBUG or 'test' in sys.argv:
        SECRET_KEY = get_random_secret_key()
    else:
        raise ImproperlyConfigured(
            'Set DJANGO_SECRET_KEY in the environment before running outside development.'
        )


def _split_csv(value):
    return [x.strip() for x in value.split(',') if x.strip()]


# Список хостов через запятую (DJANGO_ALLOWED_HOSTS)
ALLOWED_HOSTS = _split_csv(
    os.environ.get('DJANGO_ALLOWED_HOSTS', '127.0.0.1,localhost,.vercel.app')
)


def _origin_for_host(host):
    if host.startswith('.'):
        return f'https://*{host}'
    if host in ('127.0.0.1', 'localhost'):
        return f'http://{host}'
    return f'https://{host}'


CSRF_TRUSTED_ORIGINS = [_origin_for_host(h) for h in ALLOWED_HOSTS]

# --- Telegram уведомления ---
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '')
TELEGRAM_ADMIN_IDS = [
    int(x.strip())
    for x in os.environ.get('TELEGRAM_ADMIN_IDS', '1258249360,8436370827').split(',')
    if x.strip().isdigit()
]

# Application definition
INSTALLED_APPS = [
    'jazzmin', 
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sitemaps',
    'cloudinary_storage',
    'rest_framework',
    
    'cloudinary',
    
    # Библиотеки редактора
    'ckeditor',
    'ckeditor_uploader',
    
    # Ваше приложение
    'main',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

if not DEBUG and 'test' not in sys.argv:
    MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')

ROOT_URLCONF = 'music.urls'

# --- Настройки Jazzmin ---
JAZZMIN_SETTINGS = {
    "site_title": "Школа им. С. Бекмуратова",
    "site_header": "Бекмуратов",
    "site_brand": "Админка Школы",
    "welcome_sign": "Панель управления музыкальной школой",
    "copyright": "Музыкальная школа им. С. Бекмуратова",
    "search_model": ["auth.user", "main.event"],
    "show_sidebar": True,
    "navigation_expanded": True,
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.user": "fas fa-user",
        "auth.group": "fas fa-users",
        "main.application": "fas fa-envelope-open-text",
        "main.department": "fas fa-music",
        "main.event": "fas fa-calendar-alt",
        "main.galleryimage": "fas fa-images",
        "main.review": "fas fa-star",
        "main.reward": "fas fa-trophy",
        "main.sitesettings": "fas fa-cogs",
        "main.teacher": "fas fa-chalkboard-teacher",
    },
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",
}

JAZZMIN_UI_TWEAKS = {
    "theme": "flatly",
    "navbar_fixed": True,
    "sidebar_fixed": True,
}

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'music.wsgi.application'

# Database Connection (Neon PostgreSQL / SQLite)
DATABASE_URL = os.environ.get('DATABASE_URL')

if not DATABASE_URL and not DEBUG and 'test' not in sys.argv:
    raise ImproperlyConfigured(
        'Set DATABASE_URL to a persistent PostgreSQL database before running in production.'
    )

if DATABASE_URL:
    DATABASES = {
        'default': dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=600,
            ssl_require=True
        )
    }
else:
    # Локальная разработка (SQLite, если DATABASE_URL не передан)
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Asia/Bishkek'
USE_I18N = True
USE_TZ = True

# --- Статические и медиа файлы ---
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static'] if (BASE_DIR / 'static').is_dir() else []
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# --- Настройки Cloudinary ---
CLOUDINARY_STORAGE = {
    'CLOUD_NAME': os.environ.get('CLOUDINARY_CLOUD_NAME'),
    'API_KEY': os.environ.get('CLOUDINARY_API_KEY'),
    'API_SECRET': os.environ.get('CLOUDINARY_API_SECRET'),
}

cloudinary_values = tuple(CLOUDINARY_STORAGE.values())
if any(cloudinary_values) and not all(cloudinary_values):
    raise ImproperlyConfigured(
        'Set CLOUDINARY_CLOUD_NAME, CLOUDINARY_API_KEY, and CLOUDINARY_API_SECRET together.'
    )

if not DEBUG and 'test' not in sys.argv and not all(cloudinary_values):
    raise ImproperlyConfigured(
        'Set all Cloudinary credentials in production to persist uploaded media.'
    )

if all(cloudinary_values):
    STORAGES = {
        "default": {
            "BACKEND": "cloudinary_storage.storage.MediaCloudinaryStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }
else:
    STORAGES = {
        "default": {
            "BACKEND": "django.core.files.storage.FileSystemStorage",
        },
        "staticfiles": {
            "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
        },
    }

# --- Настройки CKEditor ---
CKEDITOR_UPLOAD_PATH = "uploads/"
CKEDITOR_IMAGE_BACKEND = "pillow"

CKEDITOR_CONFIGS = {
    'default': {
        'skin': 'moono-lisa',
        'toolbar': 'full',
        'height': 300,
        'width': '100%',
        'extraPlugins': ','.join([
            'uploadimage',
            'codesnippet',
            'widget',
            'dialog',
        ]),
    },
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# --- Безопасность в продакшене ---
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

if not DEBUG:
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    # Vercel сам разруливает SSL перенаправления, отключаем локальный редирект Django во избежание бесконечных цикла редиректов
    redirect_default = 'False' if os.environ.get('VERCEL') or 'test' in sys.argv else 'True'
    SECURE_SSL_REDIRECT = os.environ.get('DJANGO_SECURE_SSL_REDIRECT', redirect_default) == 'True'
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_REFERRER_POLICY = 'strict-origin-when-cross-origin'