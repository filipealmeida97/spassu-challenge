"""
Fixtures compartilhadas para os testes do projeto Spassu.

Define factories reutilizáveis para criação de objetos de teste,
seguindo o padrão de fixtures do pytest-django.
"""

import pytest
from decimal import Decimal
from apps.people.models import Customer, Salesperson
from apps.products.models import Product


@pytest.fixture
def customer_factory():
    """Factory para criação de clientes nos testes.

    Returns:
        Função que cria e retorna uma instância de Customer.
        Aceita kwargs para sobrescrever os valores padrão.

    Example:
        >>> customer = customer_factory(name="Maria Silva")
        >>> customer.name
        'Maria Silva'
    """

    def make_customer(**kwargs):
        defaults = {
            "name": "Cliente Teste",
            "email": f"cliente_{Customer.objects.count()}@teste.com",
            "phone": "11999999999",
        }
        defaults.update(kwargs)
        return Customer.objects.create(**defaults)

    return make_customer


@pytest.fixture
def salesperson_factory():
    """Factory para criação de vendedores nos testes.

    Returns:
        Função que cria e retorna uma instância de Salesperson.
        Aceita kwargs para sobrescrever os valores padrão.

    Example:
        >>> salesperson = salesperson_factory(name="João Souza")
        >>> salesperson.name
        'João Souza'
    """

    def make_salesperson(**kwargs):
        defaults = {
            "name": "Vendedor Teste",
            "email": f"vendedor_{Salesperson.objects.count()}@teste.com",
            "phone": "11988888888",
        }
        defaults.update(kwargs)
        return Salesperson.objects.create(**defaults)

    return make_salesperson


@pytest.fixture
def product_factory():
    """Factory para criação de produtos nos testes.

    Returns:
        Função que cria e retorna uma instância de Product.
        Aceita kwargs para sobrescrever os valores padrão.

    Example:
        >>> product = product_factory(unit_price=Decimal("50.00"), commission_rate=Decimal("5.00"))
        >>> product.unit_price
        Decimal('50.00')
    """

    def make_product(**kwargs):
        defaults = {
            "code": f"PROD-{Product.objects.count():04d}",
            "description": "Produto de Teste",
            "unit_price": Decimal("100.00"),
            "commission_rate": Decimal("5.00"),
        }
        defaults.update(kwargs)
        return Product.objects.create(**defaults)

    return make_product
