"""
Views do app de pessoas.

Expõe os endpoints REST para CRUD de clientes e vendedores.
"""

from rest_framework import viewsets
from rest_framework import filters
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view

from .models import Customer, Salesperson
from .serializers import CustomerSerializer, SalespersonSerializer


@extend_schema_view(
    list=extend_schema(summary="Listar clientes", tags=["Clientes"]),
    create=extend_schema(summary="Cadastrar cliente", tags=["Clientes"]),
    retrieve=extend_schema(summary="Detalhar cliente", tags=["Clientes"]),
    update=extend_schema(summary="Atualizar cliente", tags=["Clientes"]),
    partial_update=extend_schema(summary="Atualizar cliente parcialmente", tags=["Clientes"]),
    destroy=extend_schema(summary="Remover cliente", tags=["Clientes"]),
)
class CustomerViewSet(viewsets.ModelViewSet):
    """ViewSet para operações CRUD de clientes.

    Fornece os endpoints completos para gerenciar os clientes
    da papelaria, com suporte a busca e ordenação.

    Endpoints:
        GET    /api/customers/          — lista todos os clientes
        POST   /api/customers/          — cadastra um novo cliente
        GET    /api/customers/{id}/     — detalha um cliente
        PUT    /api/customers/{id}/     — atualiza um cliente
        PATCH  /api/customers/{id}/     — atualiza parcialmente
        DELETE /api/customers/{id}/     — remove um cliente
    """

    queryset = Customer.objects.all().order_by("name")
    serializer_class = CustomerSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = ["name", "email", "phone"]
    ordering_fields = ["name", "email", "created_at"]
    ordering = ["name"]


@extend_schema_view(
    list=extend_schema(summary="Listar vendedores", tags=["Vendedores"]),
    create=extend_schema(summary="Cadastrar vendedor", tags=["Vendedores"]),
    retrieve=extend_schema(summary="Detalhar vendedor", tags=["Vendedores"]),
    update=extend_schema(summary="Atualizar vendedor", tags=["Vendedores"]),
    partial_update=extend_schema(summary="Atualizar vendedor parcialmente", tags=["Vendedores"]),
    destroy=extend_schema(summary="Remover vendedor", tags=["Vendedores"]),
)
class SalespersonViewSet(viewsets.ModelViewSet):
    """ViewSet para operações CRUD de vendedores.

    Fornece os endpoints completos para gerenciar os vendedores
    da papelaria, com suporte a busca e ordenação.

    Endpoints:
        GET    /api/salespersons/          — lista todos os vendedores
        POST   /api/salespersons/          — cadastra um novo vendedor
        GET    /api/salespersons/{id}/     — detalha um vendedor
        PUT    /api/salespersons/{id}/     — atualiza um vendedor
        PATCH  /api/salespersons/{id}/     — atualiza parcialmente
        DELETE /api/salespersons/{id}/     — remove um vendedor
    """

    queryset = Salesperson.objects.all().order_by("name")
    serializer_class = SalespersonSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = ["name", "email", "phone"]
    ordering_fields = ["name", "email", "created_at"]
    ordering = ["name"]
