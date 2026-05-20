"""
Configurações base do Django compartilhadas entre todos os ambientes.

Este módulo define as configurações que são comuns ao ambiente de
desenvolvimento e produção. Configurações específicas de cada ambiente
devem ser feitas nos arquivos development.py e production.py.

Note:
    Este arquivo não deve ser usado diretamente. Use development.py ou
    production.py conforme o ambiente de execução.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Carrega as variáveis do arquivo .env para o ambiente de execução
load_dotenv()

# =============================================================================
# DIRETÓRIOS BASE
# =============================================================================

# Raiz do projeto backend — dois níveis acima deste arquivo
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# =============================================================================
# SEGURANÇA
# =============================================================================

SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "chave-insegura-apenas-para-desenvolvimento")

DEBUG = False

ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost").split(",")

# =============================================================================
# APLICAÇÕES INSTALADAS
# =============================================================================

DJANGO_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]

THIRD_PARTY_APPS = [
    # Django REST Framework — API REST
    "rest_framework",
    # Filtros via query params para o DRF
    "django_filters",
    # Suporte a CORS para o frontend Next.js
    "corsheaders",
    # Geração automática de documentação OpenAPI / Swagger
    "drf_spectacular",
]

LOCAL_APPS = [
    # App base — abriga management commands compartilhados (ex: seed)
    "apps.common",
    # Cadastro de produtos da papelaria
    "apps.products",
    # Cadastro de clientes e vendedores
    "apps.people",
    # Registro de vendas e itens de venda
    "apps.sales",
    # Regras e cálculo de comissão por dia da semana
    "apps.commissions",
]

INSTALLED_APPS = DJANGO_APPS + THIRD_PARTY_APPS + LOCAL_APPS

# =============================================================================
# MIDDLEWARES
# =============================================================================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    # O CorsMiddleware deve vir antes de CommonMiddleware
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# =============================================================================
# URLs E WSGI
# =============================================================================

ROOT_URLCONF = "core.urls"

WSGI_APPLICATION = "core.wsgi.application"

# =============================================================================
# TEMPLATES
# =============================================================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# =============================================================================
# BANCO DE DADOS
# =============================================================================

# SQLite como padrão — simples, sem necessidade de serviço externo
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# =============================================================================
# VALIDAÇÃO DE SENHAS
# =============================================================================

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# =============================================================================
# INTERNACIONALIZAÇÃO
# =============================================================================

LANGUAGE_CODE = "pt-br"

TIME_ZONE = "America/Sao_Paulo"

USE_I18N = True

USE_TZ = True

# =============================================================================
# ARQUIVOS ESTÁTICOS
# =============================================================================

STATIC_URL = "/static/"

STATIC_ROOT = BASE_DIR / "staticfiles"

# =============================================================================
# CAMPO PADRÃO PARA CHAVES PRIMÁRIAS
# =============================================================================

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# =============================================================================
# CONFIGURAÇÕES DO DJANGO REST FRAMEWORK
# =============================================================================

REST_FRAMEWORK = {
    # Retorna JSON por padrão em todas as respostas da API
    "DEFAULT_RENDERER_CLASSES": [
        "rest_framework.renderers.JSONRenderer",
    ],
    # Permite visualização via browser em desenvolvimento
    "DEFAULT_PARSER_CLASSES": [
        "rest_framework.parsers.JSONParser",
    ],
    # Paginação padrão para listagens
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
    # Filtros via query params habilitados globalmente
    "DEFAULT_FILTER_BACKENDS": [
        "django_filters.rest_framework.DjangoFilterBackend",
        "rest_framework.filters.SearchFilter",
        "rest_framework.filters.OrderingFilter",
    ],
    # Integração com drf-spectacular para geração do schema OpenAPI
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
}

# =============================================================================
# CONFIGURAÇÕES DO SWAGGER / OPENAPI (drf-spectacular)
# =============================================================================

SPECTACULAR_SETTINGS = {
    "TITLE": "Spassu - API de Vendas e Comissões",
    "DESCRIPTION": (
        "API REST para gerenciamento de vendas e cálculo de comissões "
        "de vendedores de uma papelaria. "
        "Desenvolvida com Django REST Framework."
    ),
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}

# =============================================================================
# CONFIGURAÇÕES DO CORS
# =============================================================================

CORS_ALLOWED_ORIGINS = os.getenv(
    "CORS_ALLOWED_ORIGINS",
    "http://localhost:3000"
).split(",")
