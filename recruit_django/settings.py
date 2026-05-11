import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-diploma-key-replace-it'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'agency',  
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

ROOT_URLCONF = 'recruit_django.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'recruit_django.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

LANGUAGE_CODE = 'uk'

TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

JAZZMIN_SETTINGS = {
    "topmenu_links": [
        {"name": "Головна", "url": "index", "icon": "fas fa-home"},
        {"name": "Користувачі", "model": "auth.User", "icon": "fas fa-users"},
        # {"model": "auth.User"},
    ],
    "site_title": "Recruit Admin",
    "site_header": "Recruit Agency",
    "site_brand": "Recruit Pro",
    "welcome_sign": "Вітаємо в системі!",
    "copyright": "Recruit Agency Ltd",
    # "search_model": ["agency.Vacancy", "agency.Candidate"],
    "show_ui_builder": False,
    "custom_js": None,  # На всякий случай сбрасываем кастомные скрипты
    "use_google_fonts_cdn": True,
    "show_sidebar": True,
    "navigation_expanded": True,

    # ИСПРАВЛЕНИЕ: Добавь это, если карандаши все еще видны
    "related_modal_active": False,
    "changeform_format": "horizontal_tabs",

    "icons": {
        "auth": "fas fa-users-cog",
        "agency.Vacancy": "fas fa-briefcase",
        "agency.Application": "fas fa-file-signature",
        "agency.Candidate": "fas fa-user-graduate",
        "agency.Invoice": "fas fa-wallet",
    },

    # ПРЯМАЯ НАСТРОЙКА ЦВЕТОВ (на уровне ядра)
    "theme": "flatly",
    "dark_mode_theme": None,
    "navbar_small_text": True,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-navy",
    "accent": "accent-primary",
    "navbar": "navbar-navy",
    "no_navbar_border": False,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_hover_elevation": 4,
    "sidebar_panel_auto_height": False,
    "hide_dot_fields": True,
    
}


import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')