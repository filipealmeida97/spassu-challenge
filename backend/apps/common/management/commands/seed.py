"""
Management command para popular o banco de dados com dados fictícios.

Este comando cria um conjunto de dados de exemplo para facilitar
o desenvolvimento e os testes manuais da aplicação, sem necessidade
de cadastrar dados manualmente pelo Django Admin.

Usage:
    python manage.py seed

    # Para limpar os dados existentes antes de popular:
    python manage.py seed --clear

Note:
    Este comando é destinado apenas para uso em desenvolvimento.
    Não execute em ambiente de produção.
"""

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from decimal import Decimal

from apps.products.models import Product
from apps.people.models import Customer, Salesperson
from apps.sales.models import Sale, SaleItem
from apps.commissions.models import CommissionRule


# =============================================================================
# DADOS FICTÍCIOS — Produtos
# =============================================================================

PRODUCTS_DATA = [
    {
        "code": "PAPEL-A4-500",
        "description": "Resma de Papel A4 500 folhas 75g",
        "unit_price": Decimal("25.90"),
        "commission_rate": Decimal("4.00"),
    },
    {
        "code": "PAPEL-A4-1000",
        "description": "Resma de Papel A4 1000 folhas 75g",
        "unit_price": Decimal("48.50"),
        "commission_rate": Decimal("4.00"),
    },
    {
        "code": "CANETA-AZU-BIC",
        "description": "Caneta Esferográfica Azul BIC caixa com 50",
        "unit_price": Decimal("35.00"),
        "commission_rate": Decimal("6.00"),
    },
    {
        "code": "CANETA-VRM-BIC",
        "description": "Caneta Esferográfica Vermelha BIC caixa com 50",
        "unit_price": Decimal("35.00"),
        "commission_rate": Decimal("6.00"),
    },
    {
        "code": "CADERNO-96",
        "description": "Caderno Universitário 96 folhas capa dura",
        "unit_price": Decimal("18.90"),
        "commission_rate": Decimal("8.00"),
    },
    {
        "code": "CADERNO-200",
        "description": "Caderno Universitário 200 folhas espiral",
        "unit_price": Decimal("32.50"),
        "commission_rate": Decimal("8.00"),
    },
    {
        "code": "PASTA-AZ-LG",
        "description": "Pasta AZ Lombo Largo com alavanca",
        "unit_price": Decimal("22.00"),
        "commission_rate": Decimal("5.00"),
    },
    {
        "code": "POST-IT-100",
        "description": "Bloco de Notas Adesivas Post-it 100 folhas",
        "unit_price": Decimal("12.90"),
        "commission_rate": Decimal("7.00"),
    },
    {
        "code": "GRAMPEADOR-26",
        "description": "Grampeador de Mesa 26/6 capacidade 30 folhas",
        "unit_price": Decimal("45.00"),
        "commission_rate": Decimal("3.00"),
    },
    {
        "code": "TONER-HP-85A",
        "description": "Toner HP 85A Preto Original",
        "unit_price": Decimal("189.90"),
        "commission_rate": Decimal("2.00"),
    },
]

# =============================================================================
# DADOS FICTÍCIOS — Clientes
# =============================================================================

CUSTOMERS_DATA = [
    {
        "name": "Empresa ABC Ltda",
        "email": "compras@empresaabc.com.br",
        "phone": "1133334444",
    },
    {
        "name": "Colégio São Paulo",
        "email": "secretaria@colegiosaopaulo.edu.br",
        "phone": "1155556666",
    },
    {
        "name": "Escritório Central S/A",
        "email": "administrativo@escritoriocentral.com.br",
        "phone": "1177778888",
    },
    {
        "name": "Maria Fernanda Silva",
        "email": "mariafernanda@gmail.com",
        "phone": "11988887777",
    },
    {
        "name": "João Carlos Oliveira",
        "email": "joaocarlos@hotmail.com",
        "phone": "11977776666",
    },
    {
        "name": "Clínica Saúde Total",
        "email": "recepcao@clinicasaudetotal.com.br",
        "phone": "1199998888",
    },
]

# =============================================================================
# DADOS FICTÍCIOS — Vendedores
# =============================================================================

SALESPERSONS_DATA = [
    {
        "name": "Ana Paula Souza",
        "email": "ana.souza@spassu.com.br",
        "phone": "11911112222",
    },
    {
        "name": "Bruno Henrique Costa",
        "email": "bruno.costa@spassu.com.br",
        "phone": "11922223333",
    },
    {
        "name": "Carla Beatriz Santos",
        "email": "carla.santos@spassu.com.br",
        "phone": "11933334444",
    },
]

# =============================================================================
# DADOS FICTÍCIOS — Regras de Comissão por Dia da Semana
# =============================================================================

COMMISSION_RULES_DATA = [
    {
        "weekday": 0,  # Segunda-Feira
        "min_rate": Decimal("3.00"),
        "max_rate": Decimal("5.00"),
    },
    {
        "weekday": 4,  # Sexta-Feira
        "min_rate": Decimal("4.00"),
        "max_rate": Decimal("7.00"),
    },
    {
        "weekday": 5,  # Sábado
        "min_rate": Decimal("2.00"),
        "max_rate": Decimal("4.00"),
    },
]


class Command(BaseCommand):
    """Comando para popular o banco de dados com dados fictícios.

    Cria produtos, clientes, vendedores, regras de comissão e vendas
    com itens variados, cobrindo diferentes dias da semana para que
    as regras de comissão possam ser testadas.

    Attributes:
        help: Descrição exibida ao rodar python manage.py help seed.
    """

    help = (
        "Popula o banco de dados com dados fictícios para desenvolvimento. "
        "Use --clear para limpar os dados existentes antes de popular."
    )

    def add_arguments(self, parser):
        """Adiciona os argumentos aceitos pelo comando.

        Args:
            parser: Parser de argumentos da linha de comando.
        """

        parser.add_argument(
            "--clear",
            action="store_true",
            help="Limpa todos os dados existentes antes de popular o banco.",
        )

    def handle(self, *args, **options):
        """Executa o comando de seed.

        Orquestra a criação de todos os dados fictícios na ordem correta,
        respeitando as dependências entre os models.

        Args:
            args: Argumentos posicionais (não utilizados).
            options: Opções da linha de comando, incluindo --clear.
        """

        if options["clear"]:
            self._clear_data()

        self.stdout.write("\n🌱 Iniciando seed do banco de dados...\n")

        products = self._create_products()
        customers = self._create_customers()
        salespersons = self._create_salespersons()
        self._create_commission_rules()
        self._create_sales(products, customers, salespersons)

        self.stdout.write(
            self.style.SUCCESS(
                "\n✅ Seed concluído com sucesso! "
                "Acesse http://localhost/admin para visualizar os dados.\n"
            )
        )

    def _clear_data(self):
        """Remove todos os dados existentes dos models do projeto.

        A ordem de remoção respeita as dependências entre os models
        para evitar erros de integridade referencial.
        """

        self.stdout.write("🗑️  Limpando dados existentes...")

        SaleItem.objects.all().delete()
        Sale.objects.all().delete()
        CommissionRule.objects.all().delete()
        Customer.objects.all().delete()
        Salesperson.objects.all().delete()
        Product.objects.all().delete()

        self.stdout.write(self.style.WARNING("   Dados removidos.\n"))

    def _create_products(self):
        """Cria os produtos fictícios no banco de dados.

        Usa get_or_create para não duplicar produtos caso o seed
        seja executado mais de uma vez sem o --clear.

        Returns:
            Lista de instâncias de Product criadas ou recuperadas.
        """

        self.stdout.write("📦 Criando produtos...")
        products = []

        for product_data in PRODUCTS_DATA:
            product, created = Product.objects.get_or_create(
                code=product_data["code"],
                defaults=product_data,
            )
            products.append(product)

            status = "criado" if created else "já existia"
            self.stdout.write(f"   {product.code} — {status}")

        self.stdout.write(
            self.style.SUCCESS(f"   ✓ {len(products)} produtos processados.\n")
        )

        return products

    def _create_customers(self):
        """Cria os clientes fictícios no banco de dados.

        Usa get_or_create para não duplicar clientes caso o seed
        seja executado mais de uma vez sem o --clear.

        Returns:
            Lista de instâncias de Customer criadas ou recuperadas.
        """

        self.stdout.write("👥 Criando clientes...")
        customers = []

        for customer_data in CUSTOMERS_DATA:
            customer, created = Customer.objects.get_or_create(
                email=customer_data["email"],
                defaults=customer_data,
            )
            customers.append(customer)

            status = "criado" if created else "já existia"
            self.stdout.write(f"   {customer.name} — {status}")

        self.stdout.write(
            self.style.SUCCESS(f"   ✓ {len(customers)} clientes processados.\n")
        )

        return customers

    def _create_salespersons(self):
        """Cria os vendedores fictícios no banco de dados.

        Usa get_or_create para não duplicar vendedores caso o seed
        seja executado mais de uma vez sem o --clear.

        Returns:
            Lista de instâncias de Salesperson criadas ou recuperadas.
        """

        self.stdout.write("🧑‍💼 Criando vendedores...")
        salespersons = []

        for salesperson_data in SALESPERSONS_DATA:
            salesperson, created = Salesperson.objects.get_or_create(
                email=salesperson_data["email"],
                defaults=salesperson_data,
            )
            salespersons.append(salesperson)

            status = "criado" if created else "já existia"
            self.stdout.write(f"   {salesperson.name} — {status}")

        self.stdout.write(
            self.style.SUCCESS(f"   ✓ {len(salespersons)} vendedores processados.\n")
        )

        return salespersons

    def _create_commission_rules(self):
        """Cria as regras de comissão por dia da semana.

        Usa get_or_create para não duplicar regras caso o seed
        seja executado mais de uma vez sem o --clear.
        """

        self.stdout.write("📊 Criando regras de comissão...")

        weekday_names = {
            0: "Segunda-Feira",
            1: "Terça-Feira",
            2: "Quarta-Feira",
            3: "Quinta-Feira",
            4: "Sexta-Feira",
            5: "Sábado",
            6: "Domingo",
        }

        for rule_data in COMMISSION_RULES_DATA:
            rule, created = CommissionRule.objects.get_or_create(
                weekday=rule_data["weekday"],
                defaults=rule_data,
            )

            day_name = weekday_names[rule_data["weekday"]]
            status = "criada" if created else "já existia"
            self.stdout.write(
                f"   {day_name}: mín {rule.min_rate}% / máx {rule.max_rate}% — {status}"
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"   ✓ {len(COMMISSION_RULES_DATA)} regras processadas.\n"
            )
        )

    def _create_sales(self, products, customers, salespersons):
        """Cria as vendas fictícias com itens variados.

        Gera vendas distribuídas nos últimos 30 dias, em diferentes
        dias da semana, para que as regras de comissão sejam aplicadas
        e possam ser testadas no relatório de comissões.

        Cada venda é criada apenas se o número da nota fiscal ainda
        não existir no banco.

        Args:
            products: Lista de instâncias de Product disponíveis.
            customers: Lista de instâncias de Customer disponíveis.
            salespersons: Lista de instâncias de Salesperson disponíveis.
        """

        self.stdout.write("🛒 Criando vendas...")

        # Referências rápidas por índice para montar as vendas abaixo
        # Índices baseados na ordem de PRODUCTS_DATA, CUSTOMERS_DATA e SALESPERSONS_DATA
        p = products   # atalho para products
        c = customers  # atalho para customers
        s = salespersons  # atalho para salespersons

        # Data base: hoje — as vendas serão distribuídas nos últimos 30 dias
        today = timezone.now()

        # Definição das vendas fictícias
        # Cada entrada representa uma venda com seus itens
        # Os dias são escolhidos para cobrir segunda (0), sexta (4) e sábado (5),
        # que possuem regras de comissão configuradas
        sales_data = [
            {
                "invoice_number": "NF-2024-001",
                # Segunda-feira — regra: mín 3% / máx 5%
                "datetime": today - timedelta(days=28),
                "customer": c[0],
                "salesperson": s[0],
                "items": [
                    {"product": p[0], "quantity": 10},  # Papel A4 500
                    {"product": p[2], "quantity": 5},   # Caneta Azul
                ],
            },
            {
                "invoice_number": "NF-2024-002",
                # Terça-feira — sem regra, usa percentual do produto
                "datetime": today - timedelta(days=27),
                "customer": c[1],
                "salesperson": s[1],
                "items": [
                    {"product": p[4], "quantity": 30},  # Caderno 96
                    {"product": p[7], "quantity": 10},  # Post-it
                ],
            },
            {
                "invoice_number": "NF-2024-003",
                # Sexta-feira — regra: mín 4% / máx 7%
                "datetime": today - timedelta(days=23),
                "customer": c[2],
                "salesperson": s[2],
                "items": [
                    {"product": p[9], "quantity": 2},   # Toner HP
                    {"product": p[6], "quantity": 4},   # Pasta AZ
                ],
            },
            {
                "invoice_number": "NF-2024-004",
                # Sábado — regra: mín 2% / máx 4%
                "datetime": today - timedelta(days=22),
                "customer": c[3],
                "salesperson": s[0],
                "items": [
                    {"product": p[5], "quantity": 2},   # Caderno 200
                    {"product": p[3], "quantity": 1},   # Caneta Vermelha
                ],
            },
            {
                "invoice_number": "NF-2024-005",
                # Segunda-feira — regra: mín 3% / máx 5%
                "datetime": today - timedelta(days=21),
                "customer": c[4],
                "salesperson": s[1],
                "items": [
                    {"product": p[1], "quantity": 5},   # Papel A4 1000
                    {"product": p[8], "quantity": 2},   # Grampeador
                ],
            },
            {
                "invoice_number": "NF-2024-006",
                # Quarta-feira — sem regra, usa percentual do produto
                "datetime": today - timedelta(days=19),
                "customer": c[5],
                "salesperson": s[2],
                "items": [
                    {"product": p[0], "quantity": 20},  # Papel A4 500
                    {"product": p[4], "quantity": 15},  # Caderno 96
                    {"product": p[7], "quantity": 5},   # Post-it
                ],
            },
            {
                "invoice_number": "NF-2024-007",
                # Sexta-feira — regra: mín 4% / máx 7%
                "datetime": today - timedelta(days=16),
                "customer": c[0],
                "salesperson": s[0],
                "items": [
                    {"product": p[9], "quantity": 3},   # Toner HP
                ],
            },
            {
                "invoice_number": "NF-2024-008",
                # Terça-feira — sem regra
                "datetime": today - timedelta(days=13),
                "customer": c[1],
                "salesperson": s[1],
                "items": [
                    {"product": p[2], "quantity": 3},   # Caneta Azul
                    {"product": p[3], "quantity": 3},   # Caneta Vermelha
                    {"product": p[6], "quantity": 6},   # Pasta AZ
                ],
            },
            {
                "invoice_number": "NF-2024-009",
                # Sábado — regra: mín 2% / máx 4%
                "datetime": today - timedelta(days=8),
                "customer": c[2],
                "salesperson": s[2],
                "items": [
                    {"product": p[5], "quantity": 4},   # Caderno 200
                    {"product": p[8], "quantity": 1},   # Grampeador
                ],
            },
            {
                "invoice_number": "NF-2024-010",
                # Segunda-feira — regra: mín 3% / máx 5%
                "datetime": today - timedelta(days=7),
                "customer": c[3],
                "salesperson": s[0],
                "items": [
                    {"product": p[1], "quantity": 8},   # Papel A4 1000
                    {"product": p[4], "quantity": 20},  # Caderno 96
                    {"product": p[7], "quantity": 15},  # Post-it
                ],
            },
        ]

        sales_created = 0

        for sale_data in sales_data:
            # Verifica se a venda já existe para não duplicar
            if Sale.objects.filter(invoice_number=sale_data["invoice_number"]).exists():
                self.stdout.write(
                    f"   {sale_data['invoice_number']} — já existia"
                )
                continue

            # Extrai os itens antes de criar a venda
            items_data = sale_data.pop("items")

            # Cria a venda
            sale = Sale.objects.create(**sale_data)

            # Cria cada item vinculado à venda
            for item_data in items_data:
                SaleItem.objects.create(
                    sale=sale,
                    product=item_data["product"],
                    quantity=item_data["quantity"],
                )

            sales_created += 1
            self.stdout.write(
                f"   {sale.invoice_number} — "
                f"{sale.customer.name} / {sale.salesperson.name} — criada"
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"   ✓ {sales_created} vendas criadas, "
                f"{len(sales_data) - sales_created} já existiam.\n"
            )
        )