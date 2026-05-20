"""
Configuração do Django Admin para o app de pessoas.

Registra os models Customer e Salesperson no painel administrativo,
permitindo cadastro e gerenciamento de clientes e vendedores.
"""

from django.contrib import admin
from .models import Customer, Salesperson


class PersonAdmin(admin.ModelAdmin):
    """Configuração base de admin compartilhada entre Customer e Salesperson.

    Define a listagem, busca e campos somente leitura comuns
    para clientes e vendedores.
    """

    list_display = [
        "name",
        "email",
        "phone",
        "created_at",
    ]

    search_fields = [
        "name",
        "email",
        "phone",
    ]

    readonly_fields = [
        "created_at",
        "updated_at",
    ]

    fieldsets = [
        (
            "Dados Pessoais",
            {
                "fields": ["name", "email", "phone"],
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


@admin.register(Customer)
class CustomerAdmin(PersonAdmin):
    """Configuração do admin para o model Customer."""
    pass


@admin.register(Salesperson)
class SalespersonAdmin(PersonAdmin):
    """Configuração do admin para o model Salesperson."""
    pass
