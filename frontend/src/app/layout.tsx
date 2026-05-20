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

/**
 * Props do componente de layout raiz.
 */
interface RootLayoutProps {
  children: React.ReactNode;
}

/**
 * Layout raiz que envolve todas as páginas da aplicação.
 *
 * Inclui o cabeçalho com navegação e o conteúdo principal.
 * O conteúdo de cada página é renderizado no lugar de {children}.
 */
export default function RootLayout({ children }: RootLayoutProps) {
  return (
    <html lang="pt-BR">
      <body>
        <header className="app-header">
          <div className="header-content">
            <div className="header-brand">
              <span className="brand-icon">📋</span>
              <span className="brand-name">Spassu</span>
            </div>

            <nav className="header-nav">
              <Link href="/sales" className="nav-link">
                Vendas
              </Link>
              <Link href="/commissions" className="nav-link">
                Comissões
              </Link>
            </nav>
          </div>
        </header>

        <main className="app-main">
          {children}
        </main>
      </body>
    </html>
  );
}
