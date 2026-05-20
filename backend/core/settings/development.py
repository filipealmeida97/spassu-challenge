"""
Configurações específicas para o ambiente de desenvolvimento.

Herda todas as configurações base e sobrescreve apenas o necessário
para facilitar o desenvolvimento local.

Note:
    Use este arquivo definindo a variável de ambiente:
    DJANGO_SETTINGS_MODULE=core.settings.development
"""

from .base import *  # noqa: F401, F403

# =============================================================================
# DESENVOLVIMENTO — DEBUG ATIVO
# =============================================================================

# Em desenvolvimento, o DEBUG exibe erros detalhados no browser
DEBUG = True

# =============================================================================
# HOSTS PERMITIDOS EM DESENVOLVIMENTO
# =============================================================================

ALLOWED_HOSTS = [
    "localhost",
    "127.0.0.1",
    "0.0.0.0",
]

# =============================================================================
# APPS ADICIONAIS EM DESENVOLVIMENTO
# =============================================================================

# Adiciona o BrowsableAPI do DRF para facilitar testes manuais dos endpoints
REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] += [  # noqa: F405
    "rest_framework.renderers.BrowsableAPIRenderer",
]

# =============================================================================
# CORS EM DESENVOLVIMENTO — aceita qualquer origem local
# =============================================================================

CORS_ALLOW_ALL_ORIGINS = True
