"""
Serializers do app de vendas.

Gerencia a conversão de vendas e itens entre Python e JSON,
incluindo a lógica de criação e atualização de itens aninhados.
"""

from decimal import Decimal
from rest_framework import serializers

from apps.people.serializers import CustomerSummarySerializer, SalespersonSummarySerializer
from apps.products.serializers import ProductSerializer
from .models import Sale, SaleItem


class SaleItemReadSerializer(serializers.ModelSerializer):
    """Serializer de leitura para um item de venda.

    Exibe os dados completos do produto aninhado para facilitar
    a exibição no frontend sem necessidade de requisições adicionais.

    Attributes:
        product: Dados completos do produto vendido.
    """

    product = ProductSerializer(read_only=True)

    class Meta:
        model = SaleItem
        fields = [
            "id",
            "product",
            "quantity",
        ]


class SaleItemWriteSerializer(serializers.ModelSerializer):
    """Serializer de escrita para um item de venda.

    Recebe apenas o ID do produto e a quantidade para criar/atualizar
    itens. A validação garante que a quantidade seja positiva.

    Attributes:
        product: ID do produto a ser vinculado ao item.
        quantity: Quantidade de unidades vendidas.
    """

    class Meta:
        model = SaleItem
        fields = [
            "id",
            "product",
            "quantity",
        ]

    def validate_quantity(self, value):
        """Valida que a quantidade é maior que zero.

        Args:
            value: Quantidade informada.

        Returns:
            O valor validado caso seja positivo.

        Raises:
            serializers.ValidationError: Se a quantidade for zero ou negativa.
        """

        if value <= 0:
            raise serializers.ValidationError(
                "A quantidade deve ser maior que zero."
            )

        return value


class SaleReadSerializer(serializers.ModelSerializer):
    """Serializer de leitura para uma venda completa.

    Exibe os dados aninhados de cliente, vendedor e itens para
    facilitar a exibição no frontend. Também inclui os valores
    calculados de total e comissão da venda.

    Attributes:
        customer: Dados resumidos do cliente.
        salesperson: Dados resumidos do vendedor.
        items: Lista de itens com dados completos dos produtos.
        total_value: Valor total calculado da venda.
    """

    customer = CustomerSummarySerializer(read_only=True)
    salesperson = SalespersonSummarySerializer(read_only=True)
    items = SaleItemReadSerializer(many=True, read_only=True)

    # Campo calculado — não existe no banco, é gerado pelo serializer
    total_value = serializers.SerializerMethodField()

    class Meta:
        model = Sale
        fields = [
            "id",
            "invoice_number",
            "datetime",
            "customer",
            "salesperson",
            "items",
            "total_value",
            "created_at",
            "updated_at",
        ]

    def get_total_value(self, sale_instance) -> str:
        """Calcula e retorna o valor total da venda.

        Soma os valores de todos os itens (quantidade * valor unitário)
        sem aplicar as regras de comissão.

        Args:
            sale_instance: Instância do model Sale sendo serializada.

        Returns:
            Valor total da venda formatado como string decimal.
        """

        total = Decimal("0.00")

        for item in sale_instance.items.all():
            item_total = item.product.unit_price * item.quantity
            total += item_total

        return str(total.quantize(Decimal("0.01")))


class SaleWriteSerializer(serializers.ModelSerializer):
    """Serializer de escrita para criação e atualização de vendas.

    Recebe os IDs de cliente e vendedor, além da lista de itens
    com IDs de produtos e quantidades. Gerencia a criação e
    atualização dos itens aninhados automaticamente.

    Attributes:
        items: Lista de itens a serem criados/atualizados junto com a venda.
    """

    items = SaleItemWriteSerializer(many=True)

    class Meta:
        model = Sale
        fields = [
            "id",
            "invoice_number",
            "datetime",
            "customer",
            "salesperson",
            "items",
        ]

    def validate_items(self, items):
        """Valida que a venda possui pelo menos um item.

        Args:
            items: Lista de itens informados na requisição.

        Returns:
            A lista validada caso contenha pelo menos um item.

        Raises:
            serializers.ValidationError: Se a lista de itens estiver vazia.
        """

        if not items:
            raise serializers.ValidationError(
                "A venda deve ter pelo menos um item."
            )

        return items

    def create(self, validated_data):
        """Cria uma nova venda com seus itens de forma atômica.

        Extrai os itens dos dados validados, cria a venda e depois
        cria cada item vinculado à venda recém-criada.

        Args:
            validated_data: Dados validados pelo serializer.

        Returns:
            A instância de Sale criada com todos os itens.
        """

        # Extrai os itens antes de criar a venda
        items_data = validated_data.pop("items")

        # Cria a venda sem os itens
        sale = Sale.objects.create(**validated_data)

        # Cria cada item vinculado à venda
        for item_data in items_data:
            SaleItem.objects.create(sale=sale, **item_data)

        return sale

    def update(self, instance, validated_data):
        """Atualiza uma venda existente e substitui seus itens.

        Atualiza os campos da venda e substitui completamente a lista
        de itens pelos novos itens informados.

        Args:
            instance: Instância de Sale a ser atualizada.
            validated_data: Dados validados pelo serializer.

        Returns:
            A instância de Sale atualizada com os novos itens.
        """

        # Extrai os itens antes de atualizar a venda
        items_data = validated_data.pop("items")

        # Atualiza os campos da venda
        instance.invoice_number = validated_data.get("invoice_number", instance.invoice_number)
        instance.datetime = validated_data.get("datetime", instance.datetime)
        instance.customer = validated_data.get("customer", instance.customer)
        instance.salesperson = validated_data.get("salesperson", instance.salesperson)
        instance.save()

        # Remove todos os itens antigos e cria os novos
        instance.items.all().delete()

        for item_data in items_data:
            SaleItem.objects.create(sale=instance, **item_data)

        return instance
