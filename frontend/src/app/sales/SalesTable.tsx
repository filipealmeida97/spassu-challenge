/**
 * Componente de tabela de vendas.
 *
 * Renderiza a lista de vendas em formato tabular, exibindo
 * data/hora, cliente, vendedor e valor total de cada venda,
 * com botões de edição e exclusão por linha.
 */

"use client";

import { format } from "date-fns";
import { ptBR } from "date-fns/locale";
import type { Sale } from "@/types";

/**
 * Props do componente SalesTable.
 */
interface SalesTableProps {
  /** Lista de vendas a serem exibidas na tabela */
  sales: Sale[];
  /** Callback chamado quando o usuário clica em editar uma venda */
  onEdit: (sale: Sale) => void;
  /** Callback chamado quando o usuário clica em excluir uma venda */
  onDelete: (sale: Sale) => void;
}

/**
 * Formata uma string de data e hora ISO para o padrão brasileiro.
 *
 * @param datetimeString - Data no formato ISO (ex: "2024-01-15T10:30:00Z").
 * @returns Data formatada (ex: "15/01/2024 07:30").
 */
function formatDateTime(datetimeString: string): string {
  const date = new Date(datetimeString);
  return format(date, "dd/MM/yyyy HH:mm", { locale: ptBR });
}

/**
 * Formata um valor decimal como moeda brasileira.
 *
 * @param value - Valor como string decimal (ex: "1500.00").
 * @returns Valor formatado (ex: "R$ 1.500,00").
 */
function formatCurrency(value: string): string {
  const numericValue = parseFloat(value);
  return numericValue.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

/**
 * Componente de tabela que exibe a lista de vendas.
 *
 * Cada linha da tabela representa uma venda e exibe seus dados
 * principais, além de botões de ação para editar e excluir.
 */
export function SalesTable({ sales, onEdit, onDelete }: SalesTableProps) {
  return (
    <div className="table-wrapper">
      <table className="table">
        <thead>
          <tr>
            <th>Nota Fiscal</th>
            <th>Data / Hora</th>
            <th>Cliente</th>
            <th>Vendedor</th>
            <th>Valor Total</th>
            <th>Ações</th>
          </tr>
        </thead>
        <tbody>
          {sales.map((sale) => (
            <tr key={sale.id}>
              <td>
                <span className="badge badge-blue">{sale.invoice_number}</span>
              </td>
              <td>{formatDateTime(sale.datetime)}</td>
              <td>{sale.customer.name}</td>
              <td>{sale.salesperson.name}</td>
              <td>
                <strong>{formatCurrency(sale.total_value)}</strong>
              </td>
              <td>
                <div style={{ display: "flex", gap: 8 }}>
                  <button
                    className="btn btn-ghost"
                    onClick={() => onEdit(sale)}
                    title="Editar venda"
                  >
                    ✏️ Editar
                  </button>
                  <button
                    className="btn btn-danger"
                    onClick={() => onDelete(sale)}
                    title="Excluir venda"
                  >
                    🗑️ Excluir
                  </button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
