"""Configuração do app de vendas para o Django."""

from django.apps import AppConfig


class SalesConfig(AppConfig):
    """Configuração do app sales."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.sales"
    verbose_name = "Vendas"
