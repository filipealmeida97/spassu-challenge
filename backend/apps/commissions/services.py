"""
Serviço de cálculo de comissões.

Contém toda a lógica de negócio relacionada ao cálculo de comissões,
isolada das views e dos models para facilitar testes e manutenção.

Este módulo implementa as seguintes regras de negócio:
    1. A comissão de um item é calculada aplicando o percentual do produto
       ao valor total do item (quantidade * valor unitário).
    2. Se existir uma regra para o dia da semana da venda, o percentual
       do produto é ajustado para respeitar os limites mínimo e máximo.
    3. A comissão total de uma venda é a soma das comissões de todos os itens.
    4. O relatório de comissões por período agrupa os totais por vendedor.
"""

from decimal import Decimal
from datetime import date

from apps.commissions.models import CommissionRule


class CommissionService:
    """Serviço responsável por calcular comissões de vendas.

    Separa a lógica de cálculo das views, facilitando testes unitários
    e futuras alterações nas regras de negócio sem impactar a API.
    """

    @staticmethod
    def apply_weekday_rule(base_rate: Decimal, sale_date: date) -> Decimal:
        """Aplica a regra do dia da semana ao percentual de comissão.

        Verifica se existe uma regra cadastrada para o dia da semana
        da venda. Se existir, ajusta o percentual para que fique dentro
        dos limites mínimo e máximo configurados.

        Args:
            base_rate: Percentual de comissão original do produto.
            sale_date: Data da venda para identificar o dia da semana.

        Returns:
            O percentual ajustado respeitando a regra do dia, ou o
            percentual original caso não haja regra cadastrada para o dia.

        Example:
            >>> rule = CommissionRule(weekday=0, min_rate=3, max_rate=5)
            >>> # Percentual 10% na segunda → ajustado para 5% (máximo)
            >>> CommissionService.apply_weekday_rule(Decimal('10'), segunda)
            Decimal('5')
            >>> # Percentual 2% na segunda → ajustado para 3% (mínimo)
            >>> CommissionService.apply_weekday_rule(Decimal('2'), segunda)
            Decimal('3')
        """

        # weekday() retorna 0 para segunda-feira e 6 para domingo
        day_of_week = sale_date.weekday()

        rule = CommissionRule.objects.filter(weekday=day_of_week).first()

        # Se não há regra para este dia, usa o percentual original do produto
        if rule is None:
            return base_rate

        # Garante que o percentual fique dentro dos limites configurados
        adjusted_rate = max(rule.min_rate, min(rule.max_rate, base_rate))

        return adjusted_rate

    @staticmethod
    def calculate_item_commission(
        unit_price: Decimal,
        quantity: int,
        commission_rate: Decimal,
        sale_date: date,
    ) -> Decimal:
        """Calcula a comissão de um item de venda.

        Aplica o percentual de comissão (ajustado pela regra do dia)
        ao valor total do item (quantidade * valor unitário).

        Args:
            unit_price: Valor unitário do produto.
            quantity: Quantidade vendida do produto.
            commission_rate: Percentual de comissão original do produto.
            sale_date: Data da venda para aplicar regras do dia da semana.

        Returns:
            Valor da comissão do item, arredondado em 2 casas decimais.

        Example:
            >>> CommissionService.calculate_item_commission(
            ...     unit_price=Decimal('100.00'),
            ...     quantity=2,
            ...     commission_rate=Decimal('5.00'),
            ...     sale_date=date(2024, 1, 15),
            ... )
            Decimal('10.00')  # 200 * 5% = 10.00
        """

        # Valor total bruto do item antes da comissão
        item_total_value = unit_price * quantity

        # Percentual ajustado pela regra do dia da semana (se houver)
        adjusted_rate = CommissionService.apply_weekday_rule(
            base_rate=commission_rate,
            sale_date=sale_date,
        )

        # Comissão = valor total do item * percentual / 100
        item_commission = item_total_value * adjusted_rate / Decimal("100")

        return item_commission.quantize(Decimal("0.01"))

    @staticmethod
    def calculate_sale_total_value(sale) -> Decimal:
        """Calcula o valor total de uma venda somando todos os itens.

        Args:
            sale: Instância do model Sale com itens pré-carregados.

        Returns:
            Soma do valor total de todos os itens da venda.
        """

        total = Decimal("0.00")

        for item in sale.items.all():
            item_total = item.product.unit_price * item.quantity
            total += item_total

        return total.quantize(Decimal("0.01"))

    @staticmethod
    def calculate_sale_total_commission(sale) -> Decimal:
        """Calcula o total de comissão de uma venda.

        Soma as comissões individuais de cada item da venda,
        respeitando as regras de dia da semana.

        Args:
            sale: Instância do model Sale com itens e produtos
                  pré-carregados via select_related/prefetch_related.

        Returns:
            Valor total da comissão da venda, arredondado em 2 casas decimais.
        """

        sale_date = sale.datetime.date()
        total_commission = Decimal("0.00")

        for item in sale.items.all():
            item_commission = CommissionService.calculate_item_commission(
                unit_price=item.product.unit_price,
                quantity=item.quantity,
                commission_rate=item.product.commission_rate,
                sale_date=sale_date,
            )
            total_commission += item_commission

        return total_commission.quantize(Decimal("0.01"))

    @staticmethod
    def get_commissions_by_period(start_date: date, end_date: date) -> list:
        """Calcula o total de comissões por vendedor em um período.

        Busca todas as vendas realizadas no período informado e agrupa
        o total de comissões por vendedor.

        Args:
            start_date: Data de início do período (inclusiva).
            end_date: Data de fim do período (inclusiva).

        Returns:
            Lista de dicionários com os dados de cada vendedor e o
            total de comissões a pagar. Exemplo:
            [
                {
                    "salesperson": <Salesperson>,
                    "total_commission": Decimal("150.00"),
                    "sales_count": 3,
                },
                ...
            ]
        """

        # Importação local para evitar importação circular entre os apps
        from apps.sales.models import Sale

        # Busca as vendas do período com todos os relacionamentos necessários
        # para evitar múltiplas queries ao banco (N+1)
        sales_in_period = (
            Sale.objects
            .filter(datetime__date__range=(start_date, end_date))
            .select_related("salesperson")
            .prefetch_related("items__product")
        )

        # Agrupa os totais por vendedor usando um dicionário
        # A chave é o ID do vendedor para garantir unicidade
        commissions_by_salesperson = {}

        for sale in sales_in_period:
            salesperson = sale.salesperson
            sale_commission = CommissionService.calculate_sale_total_commission(sale)

            if salesperson.id not in commissions_by_salesperson:
                commissions_by_salesperson[salesperson.id] = {
                    "salesperson": salesperson,
                    "total_commission": Decimal("0.00"),
                    "sales_count": 0,
                }

            commissions_by_salesperson[salesperson.id]["total_commission"] += sale_commission
            commissions_by_salesperson[salesperson.id]["sales_count"] += 1

        # Retorna os valores ordenados pelo nome do vendedor
        result = sorted(
            commissions_by_salesperson.values(),
            key=lambda entry: entry["salesperson"].name,
        )

        return result
