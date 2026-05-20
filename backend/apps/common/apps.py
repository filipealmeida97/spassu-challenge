"""Configuração do app core para o Django."""

from django.apps import AppConfig


class CommonConfig(AppConfig):
    """Configuração do app common.

    Este app não possui models próprios. Sua função é abrigar
    os management commands compartilhados entre os demais apps,
    como o comando seed para popular o banco de dados.
    """

    default_auto_field = "django.db.models.BigAutoField"
    name = "apps.common"
    verbose_name = "Common"