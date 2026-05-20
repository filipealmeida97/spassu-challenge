"""
Models do app de vendas.

Define as estruturas de dados para vendas e itens de venda da papelaria.
Uma venda possui um cabeçalho (nota fiscal, data, cliente, vendedor)
e uma lista de itens (produto + quantidade).
"""

from django.db import models
from apps.people.models import Customer, Salesperson
from apps.products.models import Product


class Sale(models.Model):
    """Representa uma venda realizada na papelaria.

    Uma venda é composta por um cabeçalho com informações gerais
    e por uma lista de itens (SaleItem) que indicam quais produtos
    foram vendidos e em quais quantidades.

    Attributes:
        invoice_number: Número único da nota fiscal.
        datetime: Data e hora em que a venda foi realizada.
        customer: Cliente que realizou a compra.
        salesperson: Vendedor responsável pela venda.
        created_at: Data e hora de criação do registro.
        updated_at: Data e hora da última atualização.

    Example:
        >>> sale = Sale(
        ...     invoice_number="NF-001",
        ...     datetime=datetime(2024, 1, 15, 10, 30),
        ...     customer=customer,
        ...     salesperson=salesperson,
        ... )
    """

    invoice_number = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Número da Nota Fiscal",
        help_text="Número único de identificação da nota fiscal.",
    )

    datetime = models.DateTimeField(
        verbose_name="Data e Hora",
        help_text="Data e hora em que a venda foi realizada.",
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="sales",
        verbose_name="Cliente",
        help_text="Cliente que realizou a compra.",
    )

    salesperson = models.ForeignKey(
        Salesperson,
        on_delete=models.PROTECT,
        related_name="sales",
        verbose_name="Vendedor",
        help_text="Vendedor responsável pela venda.",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Atualizado em",
    )

    class Meta:
        verbose_name = "Venda"
        verbose_name_plural = "Vendas"
        ordering = ["-datetime"]

    def __str__(self):
        """Retorna a representação textual da venda com número e data."""
        return f"Venda {self.invoice_number} — {self.datetime.strftime('%d/%m/%Y %H:%M')}"


class SaleItem(models.Model):
    """Representa um item de uma venda (produto + quantidade).

    Cada item está vinculado a uma venda específica e a um produto.
    A quantidade indica quantas unidades do produto foram vendidas.

    Attributes:
        sale: Venda à qual este item pertence.
        product: Produto vendido neste item.
        quantity: Quantidade de unidades vendidas do produto.

    Example:
        >>> item = SaleItem(
        ...     sale=sale,
        ...     product=product,
        ...     quantity=3,
        ... )
    """

    sale = models.ForeignKey(
        Sale,
        on_delete=models.CASCADE,
        related_name="items",
        verbose_name="Venda",
        help_text="Venda à qual este item pertence.",
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="sale_items",
        verbose_name="Produto",
        help_text="Produto vendido neste item.",
    )

    quantity = models.PositiveIntegerField(
        verbose_name="Quantidade",
        help_text="Quantidade de unidades vendidas do produto.",
    )

    class Meta:
        verbose_name = "Item da Venda"
        verbose_name_plural = "Itens da Venda"

    def __str__(self):
        """Retorna a representação textual do item com produto e quantidade."""
        return f"{self.quantity}x {self.product.description}"
