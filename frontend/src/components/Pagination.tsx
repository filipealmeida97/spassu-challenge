/**
 * Componente de paginação reutilizável.
 */

"use client";

interface PaginationProps {
  currentPage: number;
  totalPages: number;
  onPageChange: (page: number) => void;
}

export function Pagination({ currentPage, totalPages, onPageChange }: PaginationProps) {
  const isFirstPage = currentPage === 1;
  const isLastPage = currentPage === totalPages;

  const btnGhost =
    "inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium cursor-pointer transition-colors duration-150 bg-transparent text-gray-500 border border-gray-200 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed";

  return (
    <div className="flex items-center justify-center gap-2">
      <button
        className={btnGhost}
        onClick={() => onPageChange(currentPage - 1)}
        disabled={isFirstPage}
      >
        ← Anterior
      </button>

      <span className="text-sm text-gray-500">
        Página {currentPage} de {totalPages}
      </span>

      <button
        className={btnGhost}
        onClick={() => onPageChange(currentPage + 1)}
        disabled={isLastPage}
      >
        Próxima →
      </button>
    </div>
  );
}
