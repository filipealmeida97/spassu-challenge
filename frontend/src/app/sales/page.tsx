/**
 * Página de Vendas.
 *
 * Exibe a listagem de vendas registradas com data/hora, cliente,
 * vendedor e valor total. Permite criar, editar e excluir vendas.
 */

"use client";

import { useSales } from "@/hooks/useSales";
import { SaleFormModal } from "./SaleFormModal";
import { DeleteConfirmModal } from "@/components/DeleteConfirmModal";
import { SalesTable } from "./SalesTable";
import { Pagination } from "@/components/Pagination";
import { SearchInput } from "@/components/SearchInput";

const PAGE_SIZE = 20;

export default function SalesPage() {
  const {
    sales,
    totalCount,
    currentPage,
    isLoading,
    errorMessage,
    selectedSale,
    isFormModalOpen,
    isDeleteModalOpen,
    saleToDelete,
    openCreateModal,
    openEditModal,
    openDeleteModal,
    closeFormModal,
    closeDeleteModal,
    handleCreateOrUpdate,
    handleDelete,
    handlePageChange,
    handleSearch,
  } = useSales();

  const totalPages = Math.ceil(totalCount / PAGE_SIZE);

  return (
    <div>
      {/* Cabeçalho da página */}
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Vendas</h1>
        <button
          className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium cursor-pointer border-0 transition-colors duration-150 bg-blue-600 text-white hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
          onClick={openCreateModal}
        >
          + Nova Venda
        </button>
      </div>

      {/* Mensagem de erro global */}
      {errorMessage && (
        <div className="bg-red-50 border border-red-200 rounded-lg shadow-sm p-6 mb-4 text-red-600">
          {errorMessage}
        </div>
      )}

      {/* Barra de busca */}
      <div className="mb-4">
        <SearchInput
          placeholder="Buscar por nota fiscal, cliente ou vendedor..."
          onSearch={handleSearch}
        />
      </div>

      {/* Tabela de vendas */}
      <div className="bg-white border border-gray-200 rounded-lg shadow-sm">
        {isLoading ? (
          <div className="text-center py-12 text-gray-500">Carregando vendas...</div>
        ) : (sales ?? []).length === 0 ? (
          <div className="text-center py-12 text-gray-500">
            Nenhuma venda encontrada.{" "}
            <button
              className="inline-flex items-center gap-1.5 px-4 py-2 mt-4 rounded-lg text-sm font-medium cursor-pointer border-0 transition-colors duration-150 bg-blue-600 text-white hover:bg-blue-700"
              onClick={openCreateModal}
            >
              Registrar primeira venda
            </button>
          </div>
        ) : (
          <SalesTable
            sales={sales}
            onEdit={openEditModal}
            onDelete={openDeleteModal}
          />
        )}
      </div>

      {/* Paginação */}
      {totalPages > 1 && (
        <div className="mt-4">
          <Pagination
            currentPage={currentPage}
            totalPages={totalPages}
            onPageChange={handlePageChange}
          />
        </div>
      )}

      {isFormModalOpen && (
        <SaleFormModal
          sale={selectedSale}
          onSubmit={handleCreateOrUpdate}
          onClose={closeFormModal}
        />
      )}

      {isDeleteModalOpen && saleToDelete && (
        <DeleteConfirmModal
          title="Excluir Venda"
          message={`Tem certeza que deseja excluir a venda ${saleToDelete.invoice_number}? Esta ação não pode ser desfeita.`}
          onConfirm={handleDelete}
          onCancel={closeDeleteModal}
        />
      )}
    </div>
  );
}
