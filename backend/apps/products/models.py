"""
Models do app de produtos.

Define a estrutura de dados para os produtos comercializados pela papelaria,
incluindo código, descrição, valor unitário e percentual de comissão.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Product(models.Model):
    """Representa um produto vendido pela papelaria.

    Cada produto possui um código único, uma descrição, um valor unitário
    e um percentual de comissão que será aplicado ao calcular a comissão
    do vendedor que realizou a venda.

    Attributes:
        code: Código único de identificação do produto.
        description: Descrição legível do produto.
        unit_price: Valor unitário do produto em reais.
        commission_rate: Percentual de comissão do produto (entre 0% e 10%).
        created_at: Data e hora de criação do registro.
        updated_at: Data e hora da última atualização do registro.

    Example:
        >>> product = Product(
        ...     code="PAPEL-A4",
        ...     description="Resma de papel A4 500 folhas",
        ...     unit_price=25.90,
        ...     commission_rate=5.00,
        ... )
    """

    code = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Código",
        help_text="Código único de identificação do produto.",
    )

    description = models.CharField(
        max_length=255,
        verbose_name="Descrição",
        help_text="Descrição legível do produto.",
    )

    unit_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        verbose_name="Valor Unitário",
        help_text="Preço unitário do produto em reais.",
    )

    commission_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10),
        ],
        verbose_name="Percentual de Comissão (%)",
        help_text="Percentual de comissão do produto. Deve ser entre 0% e 10%.",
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
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"
        ordering = ["code"]

    def __str__(self):
        """Retorna a representação textual do produto."""
        return f"{self.code} — {self.description}"
