/**
 * Tipos TypeScript centralizados do projeto Spassu.
 *
 * Define todas as interfaces que representam as entidades da API,
 * garantindo tipagem estática consistente em todo o frontend.
 */

// =============================================================================
// ENTIDADES BASE
// =============================================================================

/**
 * Representa um produto da papelaria.
 */
export interface Product {
  id: number;
  code: string;
  description: string;
  unit_price: string;
  commission_rate: string;
  created_at: string;
  updated_at: string;
}

/**
 * Representa um cliente da papelaria.
 */
export interface Customer {
  id: number;
  name: string;
  email: string;
  phone: string;
  created_at: string;
  updated_at: string;
}

/**
 * Representa um vendedor da papelaria.
 */
export interface Salesperson {
  id: number;
  name: string;
  email: string;
  phone: string;
  created_at: string;
  updated_at: string;
}

/**
 * Versão resumida do cliente, usada em listagens aninhadas.
 */
export interface CustomerSummary {
  id: number;
  name: string;
  email: string;
}

/**
 * Versão resumida do vendedor, usada em listagens aninhadas.
 */
export interface SalespersonSummary {
  id: number;
  name: string;
  email: string;
}

// =============================================================================
// VENDAS
// =============================================================================

/**
 * Representa um item de venda com dados completos do produto.
 * Usado na leitura de vendas via GET.
 */
export interface SaleItem {
  id: number;
  product: Product;
  quantity: number;
}

/**
 * Representa um item de venda para envio ao criar/editar.
 * Usa apenas o ID do produto, não o objeto completo.
 */
export interface SaleItemInput {
  product: number;
  quantity: number;
}

/**
 * Representa uma venda completa com dados aninhados.
 * Retornado pelos endpoints GET da API.
 */
export interface Sale {
  id: number;
  invoice_number: string;
  datetime: string;
  customer: CustomerSummary;
  salesperson: SalespersonSummary;
  items: SaleItem[];
  total_value: string;
  created_at: string;
  updated_at: string;
}

/**
 * Dados necessários para criar ou editar uma venda.
 * Usa IDs para os relacionamentos em vez de objetos completos.
 */
export interface SaleInput {
  invoice_number: string;
  datetime: string;
  customer: number;
  salesperson: number;
  items: SaleItemInput[];
}

// =============================================================================
// COMISSÕES
// =============================================================================

/**
 * Representa a comissão de um vendedor em um período.
 */
export interface CommissionReportItem {
  salesperson: SalespersonSummary;
  total_commission: string;
  sales_count: number;
}

/**
 * Resposta completa do endpoint de relatório de comissões.
 */
export interface CommissionReport {
  period: {
    start_date: string;
    end_date: string;
  };
  commissions: CommissionReportItem[];
  total_general_commission: string;
}

// =============================================================================
// PAGINAÇÃO
// =============================================================================

/**
 * Resposta paginada padrão do Django REST Framework.
 * Usada em todos os endpoints de listagem.
 *
 * @template T - Tipo dos itens da lista.
 */
export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

// =============================================================================
// ERROS DA API
// =============================================================================

/**
 * Estrutura de erro retornado pelo DRF em validações.
 * Os erros podem ser strings ou arrays de strings por campo.
 */
export interface ApiValidationError {
  [field: string]: string | string[];
}
