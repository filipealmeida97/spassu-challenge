# Spassu — Sistema de Vendas e Comissões

Sistema de gerenciamento de vendas e cálculo de comissões para uma papelaria,
desenvolvido como solução para o desafio da Spassu.

---

## Tecnologias Utilizadas

### Backend
| Tecnologia | Versão | Função |
|---|---|---|
| Python | 3.12 | Linguagem base |
| Django | 5.0 | Framework web |
| Django REST Framework | 3.15 | API REST |
| drf-spectacular | 0.27 | Documentação Swagger/OpenAPI |
| Gunicorn | 21.2 | Servidor WSGI de produção |
| SQLite | — | Banco de dados |
| pytest-django | 4.8 | Testes unitários |
| pdoc | 14.4 | Documentação de código |

### Frontend
| Tecnologia | Versão | Função |
|---|---|---|
| Node.js | 20 | Runtime |
| Next.js | 14.2.35 | Framework React com SSR |
| TypeScript | 5 | Tipagem estática |
| Axios | 1.7 | Requisições HTTP |
| React Hook Form | 7.51 | Gerenciamento de formulários |
| date-fns | 3.6 | Manipulação de datas |
| Vitest | 1.6 | Testes unitários |
| Testing Library | 16 | Testes de componentes |

### Infraestrutura
| Tecnologia | Função |
|---|---|
| Docker | Containerização |
| Docker Compose | Orquestração local |
| Nginx | Proxy reverso |

---

## Pré-requisitos

- [Docker](https://docs.docker.com/get-docker/) 24+
- [Docker Compose](https://docs.docker.com/compose/install/) 2.24+

Para execução local sem Docker:
- Python 3.12+
- Node.js 20+

---

## Instalação e Execução com Docker (recomendado)

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/spassu-challenge.git
cd spassu-challenge
```

### 2. Configure as variáveis de ambiente

```bash
cp .env.example .env
```

Edite o arquivo `.env` e preencha a `DJANGO_SECRET_KEY` com uma string segura.
Gere uma chave com o comando abaixo (não é necessário ter Django instalado localmente):

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Os demais valores do `.env` já funcionam para desenvolvimento local sem alteração.

### 3. Suba os containers

```bash
docker compose up --build
```

Na primeira execução:
- As migrations do Django são aplicadas automaticamente
- As dependências do frontend são instaladas automaticamente

> **Nota:** O Nginx pode reiniciar uma vez enquanto aguarda o frontend ficar pronto. Isso é esperado — aguarde alguns segundos até o Next.js terminar de iniciar.

### 4. Gere as migrations dos apps

Na primeira execução, é necessário criar as migrations dos apps do projeto:

```bash
docker compose exec backend python manage.py makemigrations products people sales commissions
docker compose exec backend python manage.py migrate
```

### 5. Crie o superusuário do Django Admin

```bash
docker compose exec backend python manage.py createsuperuser
```

### 6. Popule o banco com dados fictícios (opcional)

```bash
docker compose exec backend python manage.py seed
```

Isso cria automaticamente:
- 10 produtos (papel, caneta, caderno, toner, etc.)
- 6 clientes
- 3 vendedores
- 3 regras de comissão (segunda, sexta e sábado)
- 10 vendas com itens variados distribuídas nos últimos 30 dias

Para limpar e recriar os dados do zero:

```bash
docker compose exec backend python manage.py seed --clear
```

### 7. Acesse a aplicação

| Serviço | URL |
|---|---|
| Frontend (Next.js) | http://localhost |
| Django Admin | http://localhost/admin |
| Swagger UI | http://localhost/api/docs |
| Redoc | http://localhost/api/redoc |
| API (direto) | http://localhost:8000/api |

---

## Execução Local sem Docker

### Backend

```bash
cd backend

# Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instale as dependências
pip install -r requirements.txt

# Configure o ambiente
cp ../.env.example ../.env
# Edite o .env e preencha o DJANGO_SECRET_KEY

# Gere e aplique as migrations
python manage.py makemigrations products people sales commissions
python manage.py migrate

# Crie o superusuário
python manage.py createsuperuser

# Inicie o servidor de desenvolvimento (com auto-reload)
python manage.py runserver
```

O backend estará disponível em http://localhost:8000

### Frontend

```bash
cd frontend

# Instale as dependências
npm install

# Configure as variáveis de ambiente
echo "NEXT_PUBLIC_API_URL=http://localhost:8000/api" > .env.local

# Inicie o servidor de desenvolvimento
npm run dev
```

O frontend estará disponível em http://localhost:3000

---

## Executando os Testes

### Testes do Backend

```bash
# Com Docker
docker compose exec backend pytest

# Com relatório de cobertura
docker compose exec backend pytest --cov=apps --cov-report=term-missing

# Localmente
cd backend
pytest
```

### Testes do Frontend

```bash
# Com Docker
docker compose exec frontend npm test

# Com interface visual
docker compose exec frontend npm run test:ui

# Com relatório de cobertura
docker compose exec frontend npm run test:coverage

# Localmente
cd frontend
npm test
```

---

## Gerando a Documentação de Código

O projeto usa **pdoc** para gerar documentação HTML a partir das docstrings (Google Style).

```bash
# Com Docker
docker compose exec backend pdoc apps --output-dir docs

# Localmente
cd backend
pdoc apps --output-dir docs
```

A documentação será gerada na pasta `backend/docs/`.

---

## Estrutura do Projeto

```
spassu-challenge/
├── .env.example              # Variáveis de ambiente (modelo)
├── .gitignore
├── docker-compose.yml        # Orquestração dos serviços (desenvolvimento)
│
├── backend/
│   ├── apps/
│   │   ├── products/         # CRUD de produtos
│   │   ├── people/           # CRUD de clientes e vendedores
│   │   ├── sales/            # CRUD de vendas e itens
│   │   └── commissions/      # Regras e cálculo de comissão
│   ├── core/
│   │   ├── settings/
│   │   │   ├── base.py       # Configurações compartilhadas
│   │   │   ├── development.py
│   │   │   └── production.py
│   │   ├── urls.py           # URLs principais
│   │   └── api_urls.py       # Rotas da API
│   ├── tests/                # Testes unitários
│   ├── manage.py
│   ├── requirements.txt
│   ├── pytest.ini
│   └── Dockerfile            # Multi-stage: development (runserver) e production (gunicorn)
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── sales/        # Página de vendas
│   │   │   ├── commissions/  # Página de comissões
│   │   │   ├── layout.tsx    # Layout com menu de navegação
│   │   │   └── globals.css
│   │   ├── components/       # Componentes reutilizáveis
│   │   ├── hooks/            # Hooks de gerenciamento de estado
│   │   ├── services/         # Camada de acesso à API
│   │   ├── types/            # Tipos TypeScript
│   │   └── __tests__/        # Testes do frontend
│   ├── package.json
│   ├── package-lock.json     # Lockfile commitado para reprodutibilidade
│   ├── tsconfig.json
│   ├── next.config.mjs       # Configuração do Next.js
│   ├── vitest.config.ts
│   └── Dockerfile            # Multi-stage: development (next dev) e production (next start)
│
└── nginx/
    └── nginx.conf            # Configuração do proxy reverso
```

---

## Endpoints da API

| Método | Endpoint | Descrição |
|---|---|---|
| GET/POST | `/api/products/` | Listar e cadastrar produtos |
| GET/PUT/PATCH/DELETE | `/api/products/{id}/` | Operações em produto específico |
| GET/POST | `/api/customers/` | Listar e cadastrar clientes |
| GET/PUT/PATCH/DELETE | `/api/customers/{id}/` | Operações em cliente específico |
| GET/POST | `/api/salespersons/` | Listar e cadastrar vendedores |
| GET/PUT/PATCH/DELETE | `/api/salespersons/{id}/` | Operações em vendedor específico |
| GET/POST | `/api/sales/` | Listar e registrar vendas |
| GET/PUT/PATCH/DELETE | `/api/sales/{id}/` | Operações em venda específica |
| GET | `/api/commissions/?start_date=&end_date=` | Relatório de comissões por período |

Todos os endpoints de listagem suportam:
- `?search=` — busca textual
- `?ordering=` — ordenação por campo
- `?page=` — paginação (20 itens por página)

A documentação interativa completa está disponível em http://localhost/api/docs após subir os containers.

---

## Regra de Negócio — Cálculo de Comissão

1. A comissão de um item é calculada como: `quantidade × valor_unitário × (percentual / 100)`
2. Se houver uma regra configurada para o dia da semana da venda, o percentual do produto é ajustado:
   - Se o percentual for maior que o máximo configurado, usa-se o máximo
   - Se o percentual for menor que o mínimo configurado, usa-se o mínimo
3. A comissão total da venda é a soma das comissões de todos os itens
4. As regras de comissão por dia da semana são configuráveis pelo Django Admin em http://localhost/admin

**Exemplo:**
- Segunda-feira configurada com mín 3% e máx 5%
- Produto com comissão de 10% vendido na segunda → paga 5% (limitado ao máximo)
- Produto com comissão de 2% vendido na segunda → paga 3% (elevado ao mínimo)

---

## Resumo do Desenvolvimento

### O que foi implementado

- API REST completa com CRUD de produtos, clientes, vendedores e vendas
- Regra de comissão com clamp por dia da semana, isolada em camada de serviço
- Django Admin configurado para todos os models, com inline de itens na venda
- Documentação automática da API via Swagger (drf-spectacular)
- Documentação de código via pdoc com docstrings Google Style
- Frontend com Next.js 14 (App Router) e TypeScript
- Separação clara entre lógica de estado (hooks) e interface (componentes)
- Testes unitários no backend (CommissionService) e no frontend (hook e página)
- Docker Compose com Nginx, separando os ambientes de dev e prod nos Dockerfiles

### O que eu implementaria com mais tempo

- **Autenticação**: JWT para proteger os endpoints da API e o frontend (djangorestframework_simplejwt)
- **Cobertura de testes mais ampla**: testes para serializers, views e todos os hooks
- **Filtros avançados no frontend**: filtro por vendedor, cliente e período na listagem de vendas
- **Dashboard**: gráficos de evolução de vendas e comissões por período
- **Infra como código**: Terraform com ECS + ECR + RDS + Load Balancer + Route 53 na AWS
- **CI/CD**: GitHub Actions com pipeline de lint, testes e deploy automático
- **IaC**: Adicionar infraestrutura como código utilizando o Terraform, para versionamento, automação e escalabilidade.