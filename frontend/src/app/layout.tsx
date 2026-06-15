/**
 * Layout raiz da aplicação Spassu.
 *
 * Define a estrutura HTML base que envolve todas as páginas,
 * incluindo o menu de navegação principal com as funcionalidades
 * de Vendas e Comissões.
 */

import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "Spassu — Vendas e Comissões",
  description: "Sistema de gerenciamento de vendas e comissões da papelaria.",
};

interface RootLayoutProps {
  children: React.ReactNode;
}

export default function RootLayout({ children }: RootLayoutProps) {
  return (
    <html lang="pt-BR">
      <body className="bg-gray-50 text-gray-900 leading-normal">
        {/* Header */}
        <header className="bg-white border-b border-gray-200 shadow-sm sticky top-0 z-50">
          <div className="max-w-[1200px] mx-auto px-6 h-16 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <span className="text-2xl">📋</span>
              <span className="text-xl font-bold text-blue-600">Spassu</span>
            </div>

            <nav className="flex gap-2">
              <Link
                href="/sales"
                className="no-underline text-gray-500 font-medium px-4 py-2 rounded-lg transition-colors duration-150 hover:bg-blue-50 hover:text-blue-600"
              >
                Vendas
              </Link>
              <Link
                href="/commissions"
                className="no-underline text-gray-500 font-medium px-4 py-2 rounded-lg transition-colors duration-150 hover:bg-blue-50 hover:text-blue-600"
              >
                Comissões
              </Link>
            </nav>
          </div>
        </header>

        {/* Main */}
        <main className="max-w-[1200px] mx-auto px-6 py-8">
          {children}
        </main>
      </body>
    </html>
  );
}
