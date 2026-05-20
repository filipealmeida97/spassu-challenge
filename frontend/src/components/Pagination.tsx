/**
 * Componente de paginação reutilizável.
 *
 * Exibe controles de navegação entre páginas de uma listagem,
 * mostrando a página atual, o total de páginas e botões
 * de anterior e próxima página.
 */

"use client";

/**
 * Props do componente Pagination.
 */
interface PaginationProps {
  /** Número da página atual (começa em 1) */
  currentPage: number;
  /** Total de páginas disponíveis */
  totalPages: number;
  /** Callback chamado quando o usuário navega para outra página */
  onPageChange: (page: number) => void;
}

/**
 * Componente de controles de paginação.
 *
 * Exibe botões de navegação anterior/próxima com o indicador
 * de página atual. Os botões são desabilitados nos limites
 * (primeira e última página).
 */
export function Pagination({ currentPage, totalPages, onPageChange }: PaginationProps) {
  const isFirstPage = currentPage === 1;
  const isLastPage = currentPage === totalPages;

  return (
    <div
      style={{
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        gap: 8,
      }}
    >
      <button
        className="btn btn-ghost"
        onClick={() => onPageChange(currentPage - 1)}
        disabled={isFirstPage}
      >
        ← Anterior
      </button>

      <span style={{ fontSize: 14, color: "var(--color-text-muted)" }}>
        Página {currentPage} de {totalPages}
      </span>

      <button
        className="btn btn-ghost"
        onClick={() => onPageChange(currentPage + 1)}
        disabled={isLastPage}
      >
        Próxima →
      </button>
    </div>
  );
}
