"""
Configurações específicas para o ambiente de produção.

Herda todas as configurações base e aplica configurações de segurança
adequadas para um ambiente de produção.

Note:
    Use este arquivo definindo a variável de ambiente:
    DJANGO_SETTINGS_MODULE=core.settings.production

Warning:
    Nunca execute com DEBUG=True em produção.
    Certifique-se de definir DJANGO_SECRET_KEY com um valor seguro.
"""

from .base import *  # noqa: F401, F403

# =============================================================================
# PRODUÇÃO — DEBUG DESATIVADO
# =============================================================================

DEBUG = False

# =============================================================================
# SEGURANÇA ADICIONAL EM PRODUÇÃO
# =============================================================================

# Garante que cookies de sessão só trafeguem via HTTPS
SESSION_COOKIE_SECURE = True

# Garante que o cookie CSRF só trafegue via HTTPS
CSRF_COOKIE_SECURE = True

# Redireciona requisições HTTP para HTTPS automaticamente
SECURE_SSL_REDIRECT = True

# Instrui o browser a sempre usar HTTPS (HSTS)
SECURE_HSTS_SECONDS = 31536000  # 1 ano
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
