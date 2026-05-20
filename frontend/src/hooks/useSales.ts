/**
 * Hook de gerenciamento de estado da página de vendas.
 *
 * Centraliza toda a lógica de estado, chamadas de API e handlers
 * da funcionalidade de vendas, separando completamente a lógica
 * de negócio dos componentes de interface.
 */

"use client";

import { useState, useEffect, useCallback } from "react";
import type { Sale, SaleInput } from "@/types";
import { saleService } from "@/services/api";

/**
 * Estado gerenciado pelo hook useSales.
 */
interface UseSalesState {
  /** Lista de vendas carregadas da API */
  sales: Sale[];
  /** Total de vendas disponíveis na API (para paginação) */
  totalCount: number;
  /** Página atual da listagem */
  currentPage: number;
  /** Indica se os dados estão sendo carregados */
  isLoading: boolean;
  /** Mensagem de erro caso a requisição falhe */
  errorMessage: string | null;
  /** Venda sendo editada no momento (null se estiver criando) */
  selectedSale: Sale | null;
  /** Controla a visibilidade do modal de criação/edição */
  isFormModalOpen: boolean;
  /** Controla a visibilidade do modal de confirmação de exclusão */
  isDeleteModalOpen: boolean;
  /** Venda que o usuário quer excluir */
  saleToDelete: Sale | null;
  /** Termo de busca atual */
  searchTerm: string;
}

/**
 * Ações e handlers retornados pelo hook useSales.
 */
interface UseSalesActions {
  openCreateModal: () => void;
  openEditModal: (sale: Sale) => void;
  openDeleteModal: (sale: Sale) => void;
  closeFormModal: () => void;
  closeDeleteModal: () => void;
  handleCreateOrUpdate: (data: SaleInput) => Promise<void>;
  handleDelete: () => Promise<void>;
  handlePageChange: (page: number) => void;
  handleSearch: (term: string) => void;
}

/**
 * Hook que encapsula toda a lógica de estado da página de vendas.
 *
 * Responsável por:
 * - Carregar a lista de vendas da API com paginação e busca
 * - Controlar os modais de criação, edição e exclusão
 * - Executar as operações CRUD via API
 * - Gerenciar estados de carregamento e erro
 *
 * @returns Objeto com o estado atual e as funções para manipulá-lo.
 */
export function useSales(): UseSalesState & UseSalesActions {
  const [sales, setSales] = useState<Sale[]>([]);
  const [totalCount, setTotalCount] = useState(0);
  const [currentPage, setCurrentPage] = useState(1);
  const [isLoading, setIsLoading] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [selectedSale, setSelectedSale] = useState<Sale | null>(null);
  const [isFormModalOpen, setIsFormModalOpen] = useState(false);
  const [isDeleteModalOpen, setIsDeleteModalOpen] = useState(false);
  const [saleToDelete, setSaleToDelete] = useState<Sale | null>(null);
  const [searchTerm, setSearchTerm] = useState("");

  /**
   * Carrega a lista de vendas da API com os filtros e página atuais.
   */
  const loadSales = useCallback(async () => {
    setIsLoading(true);
    setErrorMessage(null);

    try {
      const response = await saleService.list({
        page: currentPage,
        search: searchTerm,
      });

      setSales(response.data.results);
      setTotalCount(response.data.count);
    } catch {
      setErrorMessage("Não foi possível carregar as vendas. Tente novamente.");
    } finally {
      setIsLoading(false);
    }
  }, [currentPage, searchTerm]);

  // Recarrega as vendas sempre que a página ou o termo de busca mudar
  useEffect(() => {
    loadSales();
  }, [loadSales]);

  /**
   * Abre o modal de criação de nova venda.
   * Limpa a seleção atual para indicar que é uma criação, não edição.
   */
  const openCreateModal = () => {
    setSelectedSale(null);
    setIsFormModalOpen(true);
  };

  /**
   * Abre o modal de edição com a venda selecionada pré-carregada.
   *
   * @param sale - Venda a ser editada.
   */
  const openEditModal = (sale: Sale) => {
    setSelectedSale(sale);
    setIsFormModalOpen(true);
  };

  /**
   * Abre o modal de confirmação de exclusão.
   *
   * @param sale - Venda que o usuário deseja excluir.
   */
  const openDeleteModal = (sale: Sale) => {
    setSaleToDelete(sale);
    setIsDeleteModalOpen(true);
  };

  /**
   * Fecha o modal de criação/edição e limpa a seleção.
   */
  const closeFormModal = () => {
    setIsFormModalOpen(false);
    setSelectedSale(null);
  };

  /**
   * Fecha o modal de confirmação de exclusão e limpa a seleção.
   */
  const closeDeleteModal = () => {
    setIsDeleteModalOpen(false);
    setSaleToDelete(null);
  };

  /**
   * Cria uma nova venda ou atualiza uma existente.
   *
   * Determina se é criação ou edição com base na presença de selectedSale.
   * Após a operação, recarrega a lista e fecha o modal.
   *
   * @param data - Dados da venda a ser criada ou atualizada.
   */
  const handleCreateOrUpdate = async (data: SaleInput) => {
    try {
      if (selectedSale) {
        await saleService.update(selectedSale.id, data);
      } else {
        await saleService.create(data);
      }

      await loadSales();
      closeFormModal();
    } catch {
      setErrorMessage("Não foi possível salvar a venda. Verifique os dados e tente novamente.");
    }
  };

  /**
   * Exclui a venda selecionada para exclusão.
   *
   * Após a exclusão, recarrega a lista e fecha o modal de confirmação.
   */
  const handleDelete = async () => {
    if (!saleToDelete) return;

    try {
      await saleService.remove(saleToDelete.id);
      await loadSales();
      closeDeleteModal();
    } catch {
      setErrorMessage("Não foi possível excluir a venda. Tente novamente.");
    }
  };

  /**
   * Muda a página atual da listagem.
   *
   * @param page - Número da nova página.
   */
  const handlePageChange = (page: number) => {
    setCurrentPage(page);
  };

  /**
   * Atualiza o termo de busca e volta para a primeira página.
   *
   * @param term - Novo termo de busca.
   */
  const handleSearch = (term: string) => {
    setSearchTerm(term);
    setCurrentPage(1);
  };

  return {
    sales,
    totalCount,
    currentPage,
    isLoading,
    errorMessage,
    selectedSale,
    isFormModalOpen,
    isDeleteModalOpen,
    saleToDelete,
    searchTerm,
    openCreateModal,
    openEditModal,
    openDeleteModal,
    closeFormModal,
    closeDeleteModal,
    handleCreateOrUpdate,
    handleDelete,
    handlePageChange,
    handleSearch,
  };
}
