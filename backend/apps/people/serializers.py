"""
Serializers do app de pessoas.

Converte os objetos Customer e Salesperson entre Python e JSON,
incluindo validação dos dados recebidos nas requisições.
"""

from rest_framework import serializers
from .models import Customer, Salesperson


class CustomerSerializer(serializers.ModelSerializer):
    """Serializer completo do model Customer.

    Utilizado nas operações de leitura e escrita dos endpoints
    de clientes.

    Attributes:
        Meta.model: Model associado ao serializer.
        Meta.fields: Campos incluídos na serialização.
    """

    class Meta:
        model = Customer
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class SalespersonSerializer(serializers.ModelSerializer):
    """Serializer completo do model Salesperson.

    Utilizado nas operações de leitura e escrita dos endpoints
    de vendedores.

    Attributes:
        Meta.model: Model associado ao serializer.
        Meta.fields: Campos incluídos na serialização.
    """

    class Meta:
        model = Salesperson
        fields = [
            "id",
            "name",
            "email",
            "phone",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class SalespersonSummarySerializer(serializers.ModelSerializer):
    """Serializer resumido de Salesperson para uso em listagens aninhadas.

    Usado nos endpoints de vendas e comissões, onde não é necessário
    exibir todos os campos do vendedor — apenas os dados essenciais
    de identificação.

    Attributes:
        Meta.model: Model associado ao serializer.
        Meta.fields: Apenas id e name para manter a resposta enxuta.
    """

    class Meta:
        model = Salesperson
        fields = [
            "id",
            "name",
            "email",
        ]


class CustomerSummarySerializer(serializers.ModelSerializer):
    """Serializer resumido de Customer para uso em listagens aninhadas.

    Usado no endpoint de vendas, onde apenas os dados essenciais
    do cliente precisam ser exibidos.

    Attributes:
        Meta.model: Model associado ao serializer.
        Meta.fields: Apenas id, name e email.
    """

    class Meta:
        model = Customer
        fields = [
            "id",
            "name",
            "email",
        ]
