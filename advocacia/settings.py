import os
from pathlib import Path

# ---------------------------
# BASE_DIR (ajustado para exe ou script)
# ---------------------------
if 'BASE_DIR' in os.environ:
    # Quando rodando via runserver.exe (PyInstaller)
    BASE_DIR = Path(os.environ['BASE_DIR'])
else:
    # Quando rodando como script Python normal
    BASE_DIR = Path(__file__).resolve().parent.parent

# ---------------------------
# CONFIGURAÇÕES GERAIS
# ---------------------------

SECRET_KEY = 'sua_chave_secreta_aqui'  # Troque para produção

DEBUG = True
ALLOWED_HOSTS = []  # Localhost permitido

# ---------------------------
# APPS INSTALADOS
# ---------------------------

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Nossos apps
    'agenda',
    'processos',
    'financeiro',
    'clientes',
]

# ---------------------------
# MIDDLEWARE
# ---------------------------

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'advocacia.urls'

# ---------------------------
# TEMPLATES
# ---------------------------

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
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

WSGI_APPLICATION = 'advocacia.wsgi.application'

# ---------------------------
# BANCO DE DADOS
# ---------------------------

import os
from pathlib import Path

BASE_DIR = Path(os.environ.get('BASE_DIR', Path(__file__).resolve().parent.parent))

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'advocacia.db'),  # Banco será criado aqui
    }
}


# ---------------------------
# SENHAS
# ---------------------------

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',},
]

# ---------------------------
# LOCALIZAÇÃO
# ---------------------------

LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True

# ---------------------------
# ARQUIVOS ESTÁTICOS
# ---------------------------

STATIC_URL = 'static/'

# ---------------------------
# CONFIGURAÇÕES ADICIONAIS
# ---------------------------

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
