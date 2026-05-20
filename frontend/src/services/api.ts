/**
 * Camada de acesso à API REST do backend Django.
 *
 * Centraliza todas as requisições HTTP em um único módulo,
 * evitando que URLs e lógica de requisição fiquem espalhadas
 * pelos componentes do frontend.
 *
 * Todos os serviços utilizam a instância configurada do axios
 * com a URL base definida nas variáveis de ambiente.
 */

import axios from "axios";
import type {
  Product,
  Customer,
  Salesperson,
  Sale,
  SaleInput,
  CommissionReport,
  PaginatedResponse,
} from "@/types";

// =============================================================================
// INSTÂNCIA DO AXIOS
// =============================================================================

/**
 * Instância do axios configurada com a URL base da API.
 *
 * A variável NEXT_PUBLIC_API_URL deve estar definida no arquivo .env
 * e aponta para o backend Django (ex: http://localhost/api).
 */
const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// =============================================================================
// SERVIÇO DE PRODUTOS
// =============================================================================

/**
 * Serviço de acesso aos endpoints de produtos.
 */
export const productService = {
  /**
   * Busca a lista paginada de produtos.
   *
   * @param params - Parâmetros opcionais de filtro e paginação.
   * @returns Promise com a resposta paginada de produtos.
   */
  list: (params?: Record<string, string | number>) =>
    apiClient.get<PaginatedResponse<Product>>("/products/", { params }),

  /**
   * Busca um produto específico pelo ID.
   *
   * @param id - ID do produto a ser buscado.
   * @returns Promise com os dados do produto.
   */
  retrieve: (id: number) =>
    apiClient.get<Product>(`/products/${id}/`),
};

// =============================================================================
// SERVIÇO DE CLIENTES
// =============================================================================

/**
 * Serviço de acesso aos endpoints de clientes.
 */
export const customerService = {
  /**
   * Busca a lista paginada de clientes.
   *
   * @param params - Parâmetros opcionais de filtro e paginação.
   * @returns Promise com a resposta paginada de clientes.
   */
  list: (params?: Record<string, string | number>) =>
    apiClient.get<PaginatedResponse<Customer>>("/customers/", { params }),
};

// =============================================================================
// SERVIÇO DE VENDEDORES
// =============================================================================

/**
 * Serviço de acesso aos endpoints de vendedores.
 */
export const salespersonService = {
  /**
   * Busca a lista paginada de vendedores.
   *
   * @param params - Parâmetros opcionais de filtro e paginação.
   * @returns Promise com a resposta paginada de vendedores.
   */
  list: (params?: Record<string, string | number>) =>
    apiClient.get<PaginatedResponse<Salesperson>>("/salespersons/", { params }),
};

// =============================================================================
// SERVIÇO DE VENDAS
// =============================================================================

/**
 * Serviço de acesso aos endpoints de vendas.
 */
export const saleService = {
  /**
   * Busca a lista paginada de vendas.
   *
   * @param params - Parâmetros opcionais de filtro e paginação.
   * @returns Promise com a resposta paginada de vendas.
   */
  list: (params?: Record<string, string | number>) =>
    apiClient.get<PaginatedResponse<Sale>>("/sales/", { params }),

  /**
   * Busca uma venda específica pelo ID.
   *
   * @param id - ID da venda a ser buscada.
   * @returns Promise com os dados completos da venda.
   */
  retrieve: (id: number) =>
    apiClient.get<Sale>(`/sales/${id}/`),

  /**
   * Cria uma nova venda com seus itens.
   *
   * @param data - Dados da nova venda a ser criada.
   * @returns Promise com os dados da venda criada.
   */
  create: (data: SaleInput) =>
    apiClient.post<Sale>("/sales/", data),

  /**
   * Atualiza completamente uma venda existente.
   *
   * @param id - ID da venda a ser atualizada.
   * @param data - Novos dados completos da venda.
   * @returns Promise com os dados atualizados da venda.
   */
  update: (id: number, data: SaleInput) =>
    apiClient.put<Sale>(`/sales/${id}/`, data),

  /**
   * Remove uma venda pelo ID.
   *
   * @param id - ID da venda a ser removida.
   * @returns Promise sem conteúdo (HTTP 204).
   */
  remove: (id: number) =>
    apiClient.delete(`/sales/${id}/`),
};

// =============================================================================
// SERVIÇO DE COMISSÕES
// =============================================================================

/**
 * Serviço de acesso ao endpoint de relatório de comissões.
 */
export const commissionService = {
  /**
   * Busca o relatório de comissões por período.
   *
   * @param startDate - Data de início no formato YYYY-MM-DD.
   * @param endDate - Data de fim no formato YYYY-MM-DD.
   * @returns Promise com o relatório de comissões por vendedor.
   */
  getReport: (startDate: string, endDate: string) =>
    apiClient.get<CommissionReport>("/commissions/", {
      params: {
        start_date: startDate,
        end_date: endDate,
      },
    }),
};
