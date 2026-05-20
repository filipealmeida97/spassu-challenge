# =============================================================================
# Dockerfile do Frontend — Next.js
# =============================================================================
#
# Estágios:
#   - deps:        instala as dependências npm
#   - development: executa o servidor de desenvolvimento com hot reload
#   - builder:     compila o projeto para produção
#   - production:  executa o servidor Next.js otimizado
#
# Para desenvolvimento (docker-compose sobe este estágio por padrão):
#   docker build --target development -t spassu-frontend .
#
# Para produção:
#   docker build --target production -t spassu-frontend .

FROM node:20-alpine AS deps

WORKDIR /app

# Copia apenas os arquivos de dependências para aproveitar o cache do Docker
COPY package.json package-lock.json* ./

# Instala as dependências
RUN npm ci

# =============================================================================
# ESTÁGIO DE DESENVOLVIMENTO
# =============================================================================
FROM node:20-alpine AS development

WORKDIR /app

# Copia as dependências instaladas no estágio anterior
COPY --from=deps /app/node_modules ./node_modules

# Copia o restante do código
COPY . .

# Porta padrão do servidor de desenvolvimento do Next.js
EXPOSE 3000

# Inicia o servidor de desenvolvimento com hot reload
# O volume montado no docker-compose garante que as mudanças
# de código sejam refletidas em tempo real
CMD ["npm", "run", "dev"]

# =============================================================================
# ESTÁGIO DE BUILD (para produção)
# =============================================================================
FROM node:20-alpine AS builder

WORKDIR /app

COPY --from=deps /app/node_modules ./node_modules
COPY . .

# Compila a aplicação Next.js para produção
RUN npm run build

# =============================================================================
# ESTÁGIO DE PRODUÇÃO
# =============================================================================
FROM node:20-alpine AS production

WORKDIR /app

ENV NODE_ENV=production

# Copia apenas os arquivos necessários para execução em produção
COPY --from=builder /app/public ./public
COPY --from=builder /app/.next/standalone ./
COPY --from=builder /app/.next/static ./.next/static

EXPOSE 3000

# Inicia o servidor Next.js otimizado para produção
CMD ["node", "server.js"]
