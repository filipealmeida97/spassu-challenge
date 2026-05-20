"""
Testes unitários do CommissionService.

Cobre todas as regras de negócio relacionadas ao cálculo de comissões:
    - Aplicação do percentual do produto sem regras configuradas.
    - Clamp para o máximo quando o percentual do produto excede o limite.
    - Clamp para o mínimo quando o percentual do produto está abaixo do limite.
    - Cálculo correto do valor total de um item.
    - Cálculo correto do total de comissão de uma venda com múltiplos itens.
    - Agrupamento correto de comissões por vendedor no relatório de período.
"""

import pytest
from decimal import Decimal
from datetime import date, datetime, timezone

from apps.commissions.models import CommissionRule
from apps.commissions.services import CommissionService


@pytest.mark.django_db
class TestApplyWeekdayRule:
    """Testes para o método apply_weekday_rule do CommissionService.

    Verifica o comportamento do ajuste de percentual de comissão
    com base nas regras configuradas por dia da semana.
    """

    def test_sem_regra_para_o_dia_retorna_percentual_original(self):
        """Sem regra cadastrada para o dia, o percentual original é retornado."""

        # date(2024, 1, 15) é uma segunda-feira (weekday=0)
        # Não criamos regra para segunda, então o percentual deve ser mantido
        sale_date = date(2024, 1, 15)
        base_rate = Decimal("7.00")

        result = CommissionService.apply_weekday_rule(
            base_rate=base_rate,
            sale_date=sale_date,
        )

        assert result == Decimal("7.00")

    def test_percentual_acima_do_maximo_e_ajustado_para_o_maximo(self):
        """Percentual do produto acima do máximo da regra é limitado ao máximo."""

        # Segunda-feira com máximo de 5%
        CommissionRule.objects.create(weekday=0, min_rate=Decimal("3.00"), max_rate=Decimal("5.00"))

        sale_date = date(2024, 1, 15)   # segunda-feira
        base_rate = Decimal("10.00")    # 10% > máximo de 5%

        result = CommissionService.apply_weekday_rule(
            base_rate=base_rate,
            sale_date=sale_date,
        )

        assert result == Decimal("5.00")

    def test_percentual_abaixo_do_minimo_e_ajustado_para_o_minimo(self):
        """Percentual do produto abaixo do mínimo da regra é elevado ao mínimo."""

        # Segunda-feira com mínimo de 3%
        CommissionRule.objects.create(weekday=0, min_rate=Decimal("3.00"), max_rate=Decimal("5.00"))

        sale_date = date(2024, 1, 15)  # segunda-feira
        base_rate = Decimal("2.00")   # 2% < mínimo de 3%

        result = CommissionService.apply_weekday_rule(
            base_rate=base_rate,
            sale_date=sale_date,
        )

        assert result == Decimal("3.00")

    def test_percentual_dentro_dos_limites_nao_e_alterado(self):
        """Percentual dentro dos limites da regra não é alterado."""

        # Segunda-feira com min 3% e max 5%
        CommissionRule.objects.create(weekday=0, min_rate=Decimal("3.00"), max_rate=Decimal("5.00"))

        sale_date = date(2024, 1, 15)  # segunda-feira
        base_rate = Decimal("4.00")   # 4% está entre 3% e 5%

        result = CommissionService.apply_weekday_rule(
            base_rate=base_rate,
            sale_date=sale_date,
        )

        assert result == Decimal("4.00")

    def test_regra_de_outro_dia_nao_afeta_o_dia_atual(self):
        """Regra cadastrada para terça não deve afetar vendas de segunda."""

        # Regra apenas para terça-feira (weekday=1)
        CommissionRule.objects.create(weekday=1, min_rate=Decimal("3.00"), max_rate=Decimal("5.00"))

        sale_date = date(2024, 1, 15)  # segunda-feira (weekday=0)
        base_rate = Decimal("10.00")

        result = CommissionService.apply_weekday_rule(
            base_rate=base_rate,
            sale_date=sale_date,
        )

        # Sem regra para segunda, o percentual original deve ser mantido
        assert result == Decimal("10.00")


@pytest.mark.django_db
class TestCalculateItemCommission:
    """Testes para o método calculate_item_commission do CommissionService.

    Verifica o cálculo correto da comissão de itens individuais,
    incluindo a aplicação das regras de dia da semana.
    """

    def test_calculo_basico_sem_regra_de_dia(self):
        """Cálculo correto de comissão sem regra de dia da semana.

        100 reais * 2 unidades = 200 reais
        200 reais * 5% = 10 reais de comissão
        """

        sale_date = date(2024, 1, 15)  # segunda-feira sem regra

        result = CommissionService.calculate_item_commission(
            unit_price=Decimal("100.00"),
            quantity=2,
            commission_rate=Decimal("5.00"),
            sale_date=sale_date,
        )

        assert result == Decimal("10.00")

    def test_calculo_com_regra_de_dia_aplicando_maximo(self):
        """Comissão calculada com percentual ajustado ao máximo da regra.

        Produto com 10%, segunda com máximo de 5%:
        100 reais * 3 unidades = 300 reais
        300 reais * 5% (ajustado) = 15 reais
        """

        CommissionRule.objects.create(weekday=0, min_rate=Decimal("3.00"), max_rate=Decimal("5.00"))

        sale_date = date(2024, 1, 15)  # segunda-feira

        result = CommissionService.calculate_item_commission(
            unit_price=Decimal("100.00"),
            quantity=3,
            commission_rate=Decimal("10.00"),
            sale_date=sale_date,
        )

        assert result == Decimal("15.00")

    def test_resultado_arredondado_em_duas_casas_decimais(self):
        """O resultado é sempre arredondado em 2 casas decimais."""

        sale_date = date(2024, 1, 15)

        result = CommissionService.calculate_item_commission(
            unit_price=Decimal("10.00"),
            quantity=1,
            commission_rate=Decimal("3.33"),
            sale_date=sale_date,
        )

        # 10 * 3.33% = 0.333 → arredondado para 0.33
        assert result == Decimal("0.33")


@pytest.mark.django_db
class TestGetCommissionsByPeriod:
    """Testes para o método get_commissions_by_period do CommissionService.

    Verifica o agrupamento e cálculo correto de comissões por vendedor
    em um período específico.
    """

    def _create_sale_with_items(self, invoice_number, salesperson, customer, product, quantity, sale_datetime):
        """Helper para criar uma venda com um item para uso nos testes."""

        from apps.sales.models import Sale, SaleItem

        sale = Sale.objects.create(
            invoice_number=invoice_number,
            datetime=sale_datetime,
            customer=customer,
            salesperson=salesperson,
        )

        SaleItem.objects.create(
            sale=sale,
            product=product,
            quantity=quantity,
        )

        return sale

    def test_retorna_lista_vazia_quando_nao_ha_vendas_no_periodo(
        self, salesperson_factory, customer_factory
    ):
        """Retorna lista vazia quando não há vendas no período informado."""

        result = CommissionService.get_commissions_by_period(
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 31),
        )

        assert result == []

    def test_agrupa_vendas_do_mesmo_vendedor(
        self, salesperson_factory, customer_factory, product_factory
    ):
        """Comissões de múltiplas vendas do mesmo vendedor são somadas."""

        salesperson = salesperson_factory(name="Vendedor A")
        customer = customer_factory()
        # Produto com 10% de comissão, sem regra de dia
        product = product_factory(unit_price=Decimal("100.00"), commission_rate=Decimal("10.00"))

        # Duas vendas do mesmo vendedor em janeiro
        self._create_sale_with_items(
            invoice_number="NF-001",
            salesperson=salesperson,
            customer=customer,
            product=product,
            quantity=1,
            sale_datetime=datetime(2024, 1, 10, 10, 0, tzinfo=timezone.utc),
        )
        self._create_sale_with_items(
            invoice_number="NF-002",
            salesperson=salesperson,
            customer=customer,
            product=product,
            quantity=1,
            sale_datetime=datetime(2024, 1, 20, 10, 0, tzinfo=timezone.utc),
        )

        result = CommissionService.get_commissions_by_period(
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 31),
        )

        # 1 vendedor com 2 vendas de 10 reais de comissão cada = 20 reais total
        assert len(result) == 1
        assert result[0]["total_commission"] == Decimal("20.00")
        assert result[0]["sales_count"] == 2

    def test_nao_inclui_vendas_fora_do_periodo(
        self, salesperson_factory, customer_factory, product_factory
    ):
        """Vendas fora do período informado não são incluídas no relatório."""

        salesperson = salesperson_factory()
        customer = customer_factory()
        product = product_factory(unit_price=Decimal("100.00"), commission_rate=Decimal("10.00"))

        # Venda em fevereiro — fora do período de janeiro
        self._create_sale_with_items(
            invoice_number="NF-001",
            salesperson=salesperson,
            customer=customer,
            product=product,
            quantity=1,
            sale_datetime=datetime(2024, 2, 5, 10, 0, tzinfo=timezone.utc),
        )

        result = CommissionService.get_commissions_by_period(
            start_date=date(2024, 1, 1),
            end_date=date(2024, 1, 31),
        )

        assert result == []
