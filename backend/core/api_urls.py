"""
Roteamento central da API REST.

Centraliza todas as rotas dos apps em um único arquivo,
facilitando a visualização e manutenção dos endpoints disponíveis.

Endpoints disponíveis:
    - /api/products/       — CRUD de produtos
    - /api/customers/      — CRUD de clientes
    - /api/salespersons/   — CRUD de vendedores
    - /api/sales/          — CRUD de vendas
    - /api/commissions/    — Relatório de comissões por período
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from apps.products.views import ProductViewSet
from apps.people.views import CustomerViewSet, SalespersonViewSet
from apps.sales.views import SaleViewSet
from apps.commissions.views import CommissionReportView

# O DefaultRouter cria automaticamente as rotas padrão de CRUD:
# GET /resource/          — lista todos
# POST /resource/         — cria novo
# GET /resource/{id}/     — detalha um
# PUT /resource/{id}/     — atualiza completamente
# PATCH /resource/{id}/   — atualiza parcialmente
# DELETE /resource/{id}/  — remove
router = DefaultRouter()

router.register(
    prefix="products",
    viewset=ProductViewSet,
    basename="product",
)

router.register(
    prefix="customers",
    viewset=CustomerViewSet,
    basename="customer",
)

router.register(
    prefix="salespersons",
    viewset=SalespersonViewSet,
    basename="salesperson",
)

router.register(
    prefix="sales",
    viewset=SaleViewSet,
    basename="sale",
)

urlpatterns = [
    # Todas as rotas do router (CRUD automático)
    path("", include(router.urls)),

    # Rota manual para o relatório de comissões — não é um CRUD padrão,
    # por isso não usa o router e tem sua própria view
    path(
        "commissions/",
        CommissionReportView.as_view(),
        name="commission-report",
    ),
]
