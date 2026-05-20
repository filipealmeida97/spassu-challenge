# =============================================================================
# Dockerfile do Backend — Django + Gunicorn
# =============================================================================
#
# Estágios:
#   - base: dependências comuns a todos os ambientes
#   - development: executa com runserver do Django (auto reload)
#   - production: executa com Gunicorn
#
# Para desenvolvimento (docker-compose sobe este estágio por padrão):
#   docker build --target development -t spassu-backend .
#
# Para produção:
#   docker build --target production -t spassu-backend .

FROM python:3.12-slim AS base

# Evita que o Python gere arquivos .pyc desnecessários
ENV PYTHONDONTWRITEBYTECODE=1

# Garante que os logs apareçam imediatamente no terminal (sem buffer)
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia apenas o requirements.txt primeiro para aproveitar o cache do Docker
# Se o requirements.txt não mudar, esta camada não é reprocessada
COPY requirements.txt .

# Instala as dependências Python
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copia o restante do código da aplicação
COPY . .

# =============================================================================
# ESTÁGIO DE DESENVOLVIMENTO
# =============================================================================
FROM base AS development

# Em desenvolvimento, usa as configurações de desenvolvimento do Django
ENV DJANGO_SETTINGS_MODULE=core.settings.development

# Porta padrão do servidor de desenvolvimento do Django
EXPOSE 8000

# Inicia o servidor de desenvolvimento do Django com auto-reload
# O auto-reload detecta mudanças nos arquivos e reinicia automaticamente,
# eliminando a necessidade de reiniciar o container manualmente
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

# =============================================================================
# ESTÁGIO DE PRODUÇÃO
# =============================================================================
FROM base AS production

# Em produção, usa as configurações de produção do Django
ENV DJANGO_SETTINGS_MODULE=core.settings.production

# Porta padrão do Gunicorn
EXPOSE 8000

# Inicia o Gunicorn como servidor WSGI de produção
# --workers 3: 3 processos worker (regra geral: 2 * CPUs + 1)
# --bind: escuta em todas as interfaces na porta 8000
# --access-logfile -: envia logs de acesso para stdout
# --error-logfile -: envia logs de erro para stderr
CMD ["gunicorn", "core.wsgi:application", \
     "--workers", "3", \
     "--bind", "0.0.0.0:8000", \
     "--access-logfile", "-", \
     "--error-logfile", "-"]
