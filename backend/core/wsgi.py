"""
Ponto de entrada WSGI para o servidor Gunicorn em produção.

Este módulo expõe o callable WSGI como uma variável de nível de módulo
chamada ``application``, que é utilizada pelo Gunicorn para servir
a aplicação Django.

Note:
    Em desenvolvimento, use o comando ``python manage.py runserver``.
    Em produção, o Gunicorn é iniciado com:
    ``gunicorn core.wsgi:application --bind 0.0.0.0:8000``
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "core.settings.development"
)

application = get_wsgi_application()
