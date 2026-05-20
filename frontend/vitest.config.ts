/**
 * Configuração do Vitest para os testes do frontend.
 *
 * Define o ambiente de teste como jsdom para simular o browser,
 * e configura os globals do Testing Library.
 */

import { defineConfig } from "vitest/config";
import react from "@vitejs/plugin-react";
import path from "path";

export default defineConfig({
  plugins: [react()],
  test: {
    // Simula o ambiente do browser durante os testes
    environment: "jsdom",
    // Disponibiliza os matchers do jest-dom globalmente (ex: toBeInTheDocument)
    setupFiles: ["./src/__tests__/setup.ts"],
    globals: true,
  },
  resolve: {
    alias: {
      // Replica o alias @/ configurado no tsconfig.json
      "@": path.resolve(__dirname, "./src"),
    },
  },
});
