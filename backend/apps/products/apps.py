"""Configuração do app de produtos para o Django."""

from django.apps import AppConfig


class ProductsConfig(AppConfig):
    """Configuração do app products."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.products"
    verbose_name = "Produtos"
