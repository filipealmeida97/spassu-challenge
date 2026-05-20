"""
Views do app de vendas.

Expõe os endpoints REST para CRUD de vendas, usando serializers
diferentes para leitura (dados aninhados) e escrita (IDs).
"""

from rest_framework import viewsets
from rest_framework import filters
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view

from .models import Sale
from .serializers import SaleReadSerializer, SaleWriteSerializer


@extend_schema_view(
    list=extend_schema(summary="Listar vendas", tags=["Vendas"]),
    create=extend_schema(summary="Registrar venda", tags=["Vendas"]),
    retrieve=extend_schema(summary="Detalhar venda", tags=["Vendas"]),
    update=extend_schema(summary="Atualizar venda", tags=["Vendas"]),
    partial_update=extend_schema(summary="Atualizar venda parcialmente", tags=["Vendas"]),
    destroy=extend_schema(summary="Remover venda", tags=["Vendas"]),
)
class SaleViewSet(viewsets.ModelViewSet):
    """ViewSet para operações CRUD de vendas.

    Utiliza serializers diferentes para leitura e escrita:
    - Leitura (GET): retorna dados aninhados de cliente, vendedor e itens.
    - Escrita (POST/PUT/PATCH): recebe apenas IDs de cliente, vendedor e produtos.

    Endpoints:
        GET    /api/sales/          — lista todas as vendas
        POST   /api/sales/          — registra uma nova venda
        GET    /api/sales/{id}/     — detalha uma venda
        PUT    /api/sales/{id}/     — atualiza uma venda
        PATCH  /api/sales/{id}/     — atualiza parcialmente
        DELETE /api/sales/{id}/     — remove uma venda
    """

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "invoice_number",
        "customer__name",
        "salesperson__name",
    ]

    filterset_fields = [
        "salesperson",
        "customer",
    ]

    ordering_fields = [
        "datetime",
        "invoice_number",
        "created_at",
    ]

    ordering = ["-datetime"]

    def get_queryset(self):
        """Retorna o queryset de vendas com todos os relacionamentos pré-carregados.

        Usa select_related para cliente e vendedor (ForeignKey) e
        prefetch_related para os itens e seus produtos (M2M reverso),
        evitando o problema de N+1 queries.

        Returns:
            Queryset de Sale com todos os dados necessários pré-carregados.
        """

        return (
            Sale.objects
            .select_related("customer", "salesperson")
            .prefetch_related("items__product")
            .order_by("-datetime")
        )

    def get_serializer_class(self):
        """Retorna o serializer adequado para a operação atual.

        Para operações de leitura (GET), retorna o SaleReadSerializer
        que inclui dados aninhados. Para escrita (POST, PUT, PATCH),
        retorna o SaleWriteSerializer que recebe apenas IDs.

        Returns:
            A classe de serializer adequada para a ação atual.
        """

        # Ações de leitura usam o serializer com dados aninhados
        if self.action in ["list", "retrieve"]:
            return SaleReadSerializer

        # Ações de escrita usam o serializer simplificado com IDs
        return SaleWriteSerializer

    def create(self, request, *args, **kwargs):
        """Cria uma nova venda e retorna os dados completos com aninhamento.

        Após criar com o SaleWriteSerializer, retorna a resposta
        usando o SaleReadSerializer para exibir os dados completos.

        Args:
            request: Requisição HTTP com os dados da nova venda.

        Returns:
            Response com os dados completos da venda criada (HTTP 201).
        """

        write_serializer = SaleWriteSerializer(data=request.data)
        write_serializer.is_valid(raise_exception=True)

        sale = write_serializer.save()

        # Recarrega a instância com todos os relacionamentos para a resposta
        sale_with_relations = (
            Sale.objects
            .select_related("customer", "salesperson")
            .prefetch_related("items__product")
            .get(pk=sale.pk)
        )

        read_serializer = SaleReadSerializer(sale_with_relations)

        return Response(read_serializer.data, status=status.HTTP_201_CREATED)

    def update(self, request, *args, **kwargs):
        """Atualiza uma venda e retorna os dados completos com aninhamento.

        Args:
            request: Requisição HTTP com os dados atualizados.

        Returns:
            Response com os dados completos da venda atualizada (HTTP 200).
        """

        partial = kwargs.pop("partial", False)
        instance = self.get_object()

        write_serializer = SaleWriteSerializer(
            instance,
            data=request.data,
            partial=partial,
        )
        write_serializer.is_valid(raise_exception=True)

        sale = write_serializer.save()

        # Recarrega a instância com todos os relacionamentos para a resposta
        sale_with_relations = (
            Sale.objects
            .select_related("customer", "salesperson")
            .prefetch_related("items__product")
            .get(pk=sale.pk)
        )

        read_serializer = SaleReadSerializer(sale_with_relations)

        return Response(read_serializer.data, status=status.HTTP_200_OK)
