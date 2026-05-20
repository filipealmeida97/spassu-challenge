"""Configuração do app de comissões para o Django."""

from django.apps import AppConfig


class CommissionsConfig(AppConfig):
    """Configuração do app commissions."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.commissions"
    verbose_name = "Comissões"
