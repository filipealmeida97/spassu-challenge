"""
Serializers do app de comissões.

Converte os dados de entrada (período) e saída (relatório de comissões)
entre os formatos Python e JSON.
"""

from rest_framework import serializers
from apps.people.serializers import SalespersonSummarySerializer


class CommissionPeriodSerializer(serializers.Serializer):
    """Serializer para validar o período informado na consulta de comissões.

    Valida que as datas de início e fim foram fornecidas e que
    a data de início não é posterior à data de fim.

    Attributes:
        start_date: Data de início do período (obrigatória).
        end_date: Data de fim do período (obrigatória).
    """

    start_date = serializers.DateField(
        required=True,
        help_text="Data de início do período no formato YYYY-MM-DD.",
    )

    end_date = serializers.DateField(
        required=True,
        help_text="Data de fim do período no formato YYYY-MM-DD.",
    )

    def validate(self, data):
        """Valida que a data de início não é posterior à data de fim.

        Args:
            data: Dicionário com start_date e end_date já validados.

        Returns:
            Os dados validados caso as datas estejam na ordem correta.

        Raises:
            serializers.ValidationError: Se start_date for posterior a end_date.
        """

        if data["start_date"] > data["end_date"]:
            raise serializers.ValidationError(
                "A data de início não pode ser posterior à data de fim."
            )

        return data


class CommissionReportItemSerializer(serializers.Serializer):
    """Serializer para um item do relatório de comissões.

    Representa os dados de um vendedor e o total de comissões
    a ser pago no período consultado.

    Attributes:
        salesperson: Dados resumidos do vendedor.
        total_commission: Valor total de comissão do vendedor no período.
        sales_count: Quantidade de vendas realizadas no período.
    """

    salesperson = SalespersonSummarySerializer()

    total_commission = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        help_text="Valor total de comissão a ser pago ao vendedor no período.",
    )

    sales_count = serializers.IntegerField(
        help_text="Quantidade de vendas realizadas pelo vendedor no período.",
    )
