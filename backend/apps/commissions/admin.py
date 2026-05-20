"""
Configuração do Django Admin para o app de comissões.

Registra o model CommissionRule no painel administrativo,
permitindo configurar os limites de comissão por dia da semana.
"""

from django.contrib import admin
from .models import CommissionRule


@admin.register(CommissionRule)
class CommissionRuleAdmin(admin.ModelAdmin):
    """Configuração da interface admin para o model CommissionRule.

    Permite que administradores configurem os limites mínimos e máximos
    de comissão para cada dia da semana diretamente pelo painel admin.
    """

    list_display = [
        "get_weekday_display",
        "min_rate",
        "max_rate",
    ]

    # Não faz sentido ter busca textual aqui — são apenas 7 dias possíveis
    ordering = ["weekday"]
