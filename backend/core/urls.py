"""
Configuração central de URLs do projeto Spassu.

Define as rotas principais da aplicação, incluindo o painel admin do Django,
os endpoints da API REST e a documentação interativa via Swagger.
"""

from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    # =========================================================================
    # ADMIN DO DJANGO
    # =========================================================================
    path(
        "admin/",
        admin.site.urls,
    ),

    # =========================================================================
    # ENDPOINTS DA API REST
    # =========================================================================
    path(
        "api/",
        include("core.api_urls"),
    ),

    # =========================================================================
    # DOCUMENTAÇÃO DA API — Swagger / OpenAPI
    # =========================================================================

    # Endpoint que retorna o schema OpenAPI em formato JSON/YAML
    path(
        "api/schema/",
        SpectacularAPIView.as_view(),
        name="schema",
    ),

    # Interface Swagger UI — documentação interativa para testar os endpoints
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),

    # Interface Redoc — alternativa ao Swagger, mais legível para leitura
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
]
