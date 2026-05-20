"""Configuração do app de pessoas para o Django."""

from django.apps import AppConfig


class PeopleConfig(AppConfig):
    """Configuração do app people."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.people"
    verbose_name = "Pessoas"
