"""
Configuração do Django Admin para o app de produtos.

Registra o model Product no painel administrativo do Django,
permitindo cadastro, edição, listagem e exclusão de produtos
diretamente pelo admin.
"""

from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Configuração da interface admin para o model Product.

    Exibe os campos mais relevantes na listagem e oferece
    filtros e busca para facilitar a navegação entre produtos.
    """

    # Colunas exibidas na listagem de produtos
    list_display = [
        "code",
        "description",
        "unit_price",
        "commission_rate",
        "created_at",
    ]

    # Campos habilitados para busca textual
    search_fields = [
        "code",
        "description",
    ]

    # Filtros laterais disponíveis na listagem
    list_filter = [
        "commission_rate",
    ]

    # Campos somente leitura no formulário de edição
    readonly_fields = [
        "created_at",
        "updated_at",
    ]

    # Organização dos campos no formulário de criação/edição
    fieldsets = [
        (
            "Identificação",
            {
                "fields": ["code", "description"],
            },
        ),
        (
            "Valores",
            {
                "fields": ["unit_price", "commission_rate"],
            },
        ),
        (
            "Datas",
            {
                "fields": ["created_at", "updated_at"],
                "classes": ["collapse"],
            },
        ),
    ]
