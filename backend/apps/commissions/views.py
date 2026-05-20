"""
Views do app de comissões.

Expõe o endpoint de relatório de comissões por período,
utilizando o CommissionService para o cálculo.
"""

from decimal import Decimal

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiParameter
from drf_spectacular.types import OpenApiTypes

from .serializers import CommissionPeriodSerializer, CommissionReportItemSerializer
from .services import CommissionService


class CommissionReportView(APIView):
    """View para o relatório de comissões por período.

    Recebe um intervalo de datas via query params e retorna
    a lista de vendedores com o total de comissões a pagar,
    além do total geral de comissões do período.

    Endpoint:
        GET /api/commissions/?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD
    """

    @extend_schema(
        summary="Relatório de comissões por período",
        description=(
            "Retorna a lista de vendedores com o total de comissões a pagar "
            "com base nas vendas realizadas no período informado. "
            "Também inclui o total geral de comissões do período."
        ),
        tags=["Comissões"],
        parameters=[
            OpenApiParameter(
                name="start_date",
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                required=True,
                description="Data de início do período (YYYY-MM-DD).",
            ),
            OpenApiParameter(
                name="end_date",
                type=OpenApiTypes.DATE,
                location=OpenApiParameter.QUERY,
                required=True,
                description="Data de fim do período (YYYY-MM-DD).",
            ),
        ],
        responses={200: CommissionReportItemSerializer(many=True)},
    )
    def get(self, request):
        """Processa a requisição e retorna o relatório de comissões.

        Args:
            request: Requisição HTTP com start_date e end_date nos query params.

        Returns:
            Response com a lista de vendedores e comissões, mais o total geral.
            HTTP 400 se os parâmetros forem inválidos ou ausentes.
        """

        # Valida os parâmetros recebidos via query string
        period_serializer = CommissionPeriodSerializer(data=request.query_params)

        if not period_serializer.is_valid():
            return Response(
                period_serializer.errors,
                status=status.HTTP_400_BAD_REQUEST,
            )

        start_date = period_serializer.validated_data["start_date"]
        end_date = period_serializer.validated_data["end_date"]

        # Delega o cálculo para o serviço de comissões
        commission_data = CommissionService.get_commissions_by_period(
            start_date=start_date,
            end_date=end_date,
        )

        # Serializa os dados calculados para o formato de resposta
        report_serializer = CommissionReportItemSerializer(
            commission_data,
            many=True,
        )

        # Calcula o total geral de comissões do período
        total_general_commission = sum(
            entry["total_commission"] for entry in commission_data
        ) if commission_data else Decimal("0.00")

        response_data = {
            "period": {
                "start_date": str(start_date),
                "end_date": str(end_date),
            },
            "commissions": report_serializer.data,
            "total_general_commission": str(total_general_commission),
        }

        return Response(response_data, status=status.HTTP_200_OK)
