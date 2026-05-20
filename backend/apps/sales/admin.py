"""
Configuração do Django Admin para o app de vendas.

Registra os models Sale e SaleItem no painel administrativo,
com SaleItem configurado como inline dentro de Sale para
facilitar o cadastro de vendas com seus itens em uma única tela.
"""

from django.contrib import admin
from .models import Sale, SaleItem


class SaleItemInline(admin.TabularInline):
    """Inline para cadastro de itens dentro da tela de venda.

    Permite adicionar, editar e remover itens de uma venda
    diretamente na tela de criação/edição da venda.
    """

    model = SaleItem
    extra = 1  # Exibe 1 linha em branco para adicionar novo item
    min_num = 1  # Exige pelo menos 1 item por venda

    fields = [
        "product",
        "quantity",
    ]


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    """Configuração da interface admin para o model Sale.

    Inclui os itens da venda como inline, permitindo cadastrar
    a venda completa em uma única tela do admin.
    """

    inlines = [SaleItemInline]

    list_display = [
        "invoice_number",
        "datetime",
        "customer",
        "salesperson",
        "created_at",
    ]

    search_fields = [
        "invoice_number",
        "customer__name",
        "salesperson__name",
    ]

    list_filter = [
        "salesperson",
        "datetime",
    ]

    readonly_fields = [
        "created_at",
        "updated_at",
    ]

    autocomplete_fields = [
        "customer",
        "salesperson",
    ]

    fieldsets = [
        (
            "Dados da Venda",
            {
                "fields": [
                    "invoice_number",
                    "datetime",
                    "customer",
                    "salesperson",
                ],
            },
        ),
        (
            "Datas do Sistema",
            {
                "fields": ["created_at", "updated_at"],
                "classes": ["collapse"],
            },
        ),
    ]
