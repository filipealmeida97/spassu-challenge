"""
Serializers do app de produtos.

Responsáveis por converter os objetos Product entre os formatos
Python (ORM) e JSON (API REST), incluindo validação dos dados
recebidos nas requisições.
"""

from rest_framework import serializers
from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    """Serializer completo do model Product.

    Utilizado nas operações de leitura (GET) e escrita (POST, PUT, PATCH)
    dos endpoints de produtos. Inclui validação do percentual de comissão
    para garantir que esteja entre 0% e 10%.

    Attributes:
        Meta.model: Model associado ao serializer.
        Meta.fields: Campos incluídos na serialização.
    """

    class Meta:
        model = Product
        fields = [
            "id",
            "code",
            "description",
            "unit_price",
            "commission_rate",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate_commission_rate(self, value):
        """Valida que o percentual de comissão está entre 0% e 10%.

        Args:
            value: Valor do percentual de comissão informado.

        Returns:
            O valor validado caso esteja no intervalo permitido.

        Raises:
            serializers.ValidationError: Se o valor estiver fora do intervalo.
        """

        if value < 0 or value > 10:
            raise serializers.ValidationError(
                "O percentual de comissão deve estar entre 0% e 10%."
            )

        return value

    def validate_unit_price(self, value):
        """Valida que o valor unitário é positivo.

        Args:
            value: Valor unitário informado.

        Returns:
            O valor validado caso seja positivo.

        Raises:
            serializers.ValidationError: Se o valor for negativo ou zero.
        """

        if value <= 0:
            raise serializers.ValidationError(
                "O valor unitário deve ser maior que zero."
            )

        return value
