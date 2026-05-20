"""
Models do app de pessoas.

Define as estruturas de dados para clientes e vendedores da papelaria.
Ambos compartilham os mesmos campos básicos (nome, e-mail e telefone),
por isso utilizam um model base abstrato para evitar repetição de código.
"""

from django.db import models


class Person(models.Model):
    """Model base abstrato para pessoas (clientes e vendedores).

    Define os campos comuns entre clientes e vendedores.
    Por ser abstrato, não gera tabela própria no banco de dados —
    seus campos são herdados pelos models concretos.

    Attributes:
        name: Nome completo da pessoa.
        email: Endereço de e-mail único da pessoa.
        phone: Número de telefone de contato.
        created_at: Data e hora de criação do registro.
        updated_at: Data e hora da última atualização do registro.
    """

    name = models.CharField(
        max_length=255,
        verbose_name="Nome",
        help_text="Nome completo da pessoa.",
    )

    email = models.EmailField(
        unique=True,
        verbose_name="E-mail",
        help_text="Endereço de e-mail único.",
    )

    phone = models.CharField(
        max_length=20,
        verbose_name="Telefone",
        help_text="Número de telefone de contato (ex: 11999999999).",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Criado em",
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Atualizado em",
    )

    class Meta:
        abstract = True
        ordering = ["name"]

    def __str__(self):
        """Retorna o nome da pessoa como representação textual."""
        return self.name


class Customer(Person):
    """Representa um cliente da papelaria.

    Herda todos os campos de Person. Pode ser expandido
    futuramente com campos específicos de clientes.

    Example:
        >>> customer = Customer(
        ...     name="Maria Silva",
        ...     email="maria@email.com",
        ...     phone="11988887777",
        ... )
    """

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["name"]


class Salesperson(Person):
    """Representa um vendedor da papelaria.

    Herda todos os campos de Person. Pode ser expandido
    futuramente com campos como metas e histórico de vendas.

    Example:
        >>> salesperson = Salesperson(
        ...     name="João Souza",
        ...     email="joao@papelaria.com",
        ...     phone="11977776666",
        ... )
    """

    class Meta:
        verbose_name = "Vendedor"
        verbose_name_plural = "Vendedores"
        ordering = ["name"]
