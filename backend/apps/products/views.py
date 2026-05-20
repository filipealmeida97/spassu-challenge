"""
Views do app de produtos.

Expõe os endpoints REST para operações de CRUD (criar, listar,
detalhar, atualizar e remover) de produtos da papelaria.
"""

from rest_framework import viewsets
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view

from .models import Product
from .serializers import ProductSerializer


@extend_schema_view(
    list=extend_schema(
        summary="Listar produtos",
        description="Retorna a lista paginada de todos os produtos cadastrados.",
        tags=["Produtos"],
    ),
    create=extend_schema(
        summary="Cadastrar produto",
        description="Cadastra um novo produto na papelaria.",
        tags=["Produtos"],
    ),
    retrieve=extend_schema(
        summary="Detalhar produto",
        description="Retorna os dados completos de um produto específico.",
        tags=["Produtos"],
    ),
    update=extend_schema(
        summary="Atualizar produto",
        description="Atualiza todos os dados de um produto específico.",
        tags=["Produtos"],
    ),
    partial_update=extend_schema(
        summary="Atualizar produto parcialmente",
        description="Atualiza apenas os campos informados de um produto.",
        tags=["Produtos"],
    ),
    destroy=extend_schema(
        summary="Remover produto",
        description="Remove um produto do sistema.",
        tags=["Produtos"],
    ),
)
class ProductViewSet(viewsets.ModelViewSet):
    """ViewSet para operações CRUD de produtos.

    Fornece os endpoints completos para gerenciar os produtos
    da papelaria, com suporte a busca, filtro e ordenação.

    Endpoints:
        GET    /api/products/          — lista todos os produtos
        POST   /api/products/          — cadastra um novo produto
        GET    /api/products/{id}/     — detalha um produto
        PUT    /api/products/{id}/     — atualiza um produto
        PATCH  /api/products/{id}/     — atualiza parcialmente
        DELETE /api/products/{id}/     — remove um produto
    """

    queryset = Product.objects.all().order_by("code")
    serializer_class = ProductSerializer

    # Habilita busca por código e descrição via ?search=
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "code",
        "description",
    ]

    # Campos disponíveis para filtro exato via query param
    filterset_fields = [
        "commission_rate",
    ]

    # Campos disponíveis para ordenação via ?ordering=
    ordering_fields = [
        "code",
        "unit_price",
        "commission_rate",
    ]

    ordering = ["code"]
