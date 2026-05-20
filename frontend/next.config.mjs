/**
 * Configuração do Next.js.
 *
 * Define as opções de build e runtime da aplicação Next.js.
 *
 * Note:
 *     O Next.js 14 não suporta next.config.ts — use .mjs ou .js.
 *     Suporte a TypeScript no config só foi adicionado no Next.js 15.
 */

/** @type {import('next').NextConfig} */
const nextConfig = {
  // Habilita o React Strict Mode para detectar problemas em desenvolvimento
  reactStrictMode: true,
  output: 'standalone', // Gera uma build standalone para produção
};

export default nextConfig;