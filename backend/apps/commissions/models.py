"""
Models do app de comissões.

Define a estrutura de dados para as regras de comissão configuráveis
por dia da semana, com percentuais mínimos e máximos.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class CommissionRule(models.Model):
    """Representa uma regra de comissão para um dia da semana específico.

    Permite configurar limites mínimos e máximos de percentual de comissão
    para cada dia da semana. Quando uma venda é realizada em um dia que
    possui regra cadastrada, o percentual do produto é ajustado para
    respeitar esses limites.

    Regra de negócio:
        - Se o percentual do produto for maior que o máximo configurado,
          usa-se o máximo.
        - Se o percentual do produto for menor que o mínimo configurado,
          usa-se o mínimo.
        - Se não houver regra para o dia da venda, usa-se o percentual
          original do produto.

    Attributes:
        weekday: Dia da semana (0=Segunda, 1=Terça, ..., 6=Domingo).
        min_rate: Percentual mínimo de comissão permitido neste dia.
        max_rate: Percentual máximo de comissão permitido neste dia.

    Example:
        >>> rule = CommissionRule(
        ...     weekday=0,          # Segunda-feira
        ...     min_rate=3.00,      # mínimo 3%
        ...     max_rate=5.00,      # máximo 5%
        ... )
        >>> # Produto com comissão de 10% vendido na segunda pagaria 5%
        >>> # Produto com comissão de 2% vendido na segunda pagaria 3%
    """

    # Mapeamento dos dias da semana seguindo a convenção do Python:
    # date.weekday() retorna 0 para segunda-feira e 6 para domingo.
    WEEKDAY_CHOICES = [
        (0, "Segunda-Feira"),
        (1, "Terça-Feira"),
        (2, "Quarta-Feira"),
        (3, "Quinta-Feira"),
        (4, "Sexta-Feira"),
        (5, "Sábado"),
        (6, "Domingo"),
    ]

    weekday = models.IntegerField(
        choices=WEEKDAY_CHOICES,
        unique=True,
        verbose_name="Dia da Semana",
        help_text="Dia da semana ao qual esta regra se aplica.",
    )

    min_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10),
        ],
        verbose_name="Comissão Mínima (%)",
        help_text="Percentual mínimo de comissão para este dia. Entre 0% e 10%.",
    )

    max_rate = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(10),
        ],
        verbose_name="Comissão Máxima (%)",
        help_text="Percentual máximo de comissão para este dia. Entre 0% e 10%.",
    )

    class Meta:
        verbose_name = "Regra de Comissão"
        verbose_name_plural = "Regras de Comissão"
        ordering = ["weekday"]

    def __str__(self):
        """Retorna a descrição da regra com o dia e os percentuais configurados."""
        day_name = dict(self.WEEKDAY_CHOICES).get(self.weekday, "Dia desconhecido")
        return f"{day_name}: mín {self.min_rate}% / máx {self.max_rate}%"
