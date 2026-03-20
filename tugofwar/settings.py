import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-tug-of-war-math-game-secret-key-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['*']

# Allow WebSocket connections from any origin (needed for LAN / ngrok play)
CSRF_TRUSTED_ORIGINS = ['http://*', 'https://*']

INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'channels',
    'game',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.middleware.common.CommonMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
]

ROOT_URLCONF = 'tugofwar.urls'

TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.request',
    ]},
}]

ASGI_APPLICATION = 'tugofwar.asgi.application'

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels.layers.InMemoryChannelLayer',
    }
}

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'game' / 'static']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
STATIC_ROOT = BASE_DIR / 'staticfiles'          # ← new line
STATICFILES_STORAGE = 'whitenoise.storage.CompressedStaticFilesStorage'