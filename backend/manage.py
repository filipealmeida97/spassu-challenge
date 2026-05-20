#!/usr/bin/env python
"""
Utilitário de linha de comando do Django para tarefas administrativas.

Use este script para executar comandos como:
    - python manage.py runserver       — inicia o servidor de desenvolvimento
    - python manage.py migrate         — aplica as migrations no banco
    - python manage.py createsuperuser — cria um usuário administrador
    - python manage.py test            — executa os testes

Note:
    O ambiente padrão é ``development``. Para usar outro ambiente,
    defina a variável DJANGO_SETTINGS_MODULE antes de executar:
    DJANGO_SETTINGS_MODULE=core.settings.production python manage.py ...
"""

import os
import sys


def main():
    """Executa as tarefas administrativas do Django."""

    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE",
        "core.settings.development"
    )

    try:
        from django.core.management import execute_from_command_line
    except ImportError as error:
        raise ImportError(
            "Não foi possível importar o Django. "
            "Verifique se o Django está instalado e se o ambiente virtual "
            "está ativo. Consulte o README para instruções de instalação."
        ) from error

    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
