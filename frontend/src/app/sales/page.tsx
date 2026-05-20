/**
 * Página de Vendas.
 *
 * Exibe a listagem de vendas registradas com data/hora, cliente,
 * vendedor e valor total. Permite criar, editar e excluir vendas.
 *
 * Toda a lógica de estado está encapsulada no hook useSales,
 * mantendo este componente focado apenas na renderização.
 */

"use client";

import { useSales } from "@/hooks/useSales";
import { SaleFormModal } from "./SaleFormModal";
import { DeleteConfirmModal } from "@/components/DeleteConfirmModal";
import { SalesTable } from "./SalesTable";
import { Pagination } from "@/components/Pagination";
import { SearchInput } from "@/components/SearchInput";

const PAGE_SIZE = 20;

/**
 * Componente da página de vendas.
 *
 * Orquestra todos os sub-componentes da funcionalidade de vendas,
 * delegando o estado ao hook useSales e passando os dados e handlers
 * para cada componente filho.
 */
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
      {/* Cabeçalho da página com título e botão de nova venda */}
      <div className="page-header">
        <h1 className="page-title">Vendas</h1>
        <button className="btn btn-primary" onClick={openCreateModal}>
          + Nova Venda
        </button>
      </div>

      {/* Mensagem de erro global, exibida acima da tabela */}
      {errorMessage && (
        <div
          className="card"
          style={{ marginBottom: 16, color: "var(--color-danger)", backgroundColor: "var(--color-danger-light)" }}
        >
          {errorMessage}
        </div>
      )}

      {/* Barra de busca */}
      <div style={{ marginBottom: 16 }}>
        <SearchInput
          placeholder="Buscar por nota fiscal, cliente ou vendedor..."
          onSearch={handleSearch}
        />
      </div>

      {/* Cartão principal com a tabela de vendas */}
      <div className="card" style={{ padding: 0 }}>
        {isLoading ? (
          <div className="state-loading">Carregando vendas...</div>
        ) : sales.length === 0 ? (
          <div className="state-empty">
            Nenhuma venda encontrada.{" "}
            <button
              className="btn btn-primary"
              style={{ marginTop: 16 }}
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

      {/* Paginação — exibida apenas se houver mais de uma página */}
      {totalPages > 1 && (
        <div style={{ marginTop: 16 }}>
          <Pagination
            currentPage={currentPage}
            totalPages={totalPages}
            onPageChange={handlePageChange}
          />
        </div>
      )}

      {/* Modal de criação/edição de venda */}
      {isFormModalOpen && (
        <SaleFormModal
          sale={selectedSale}
          onSubmit={handleCreateOrUpdate}
          onClose={closeFormModal}
        />
      )}

      {/* Modal de confirmação de exclusão */}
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
