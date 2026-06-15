/**
 * Componente de tabela de vendas.
 */

"use client";

import { format } from "date-fns";
import { ptBR } from "date-fns/locale";
import type { Sale } from "@/types";

interface SalesTableProps {
  sales: Sale[];
  onEdit: (sale: Sale) => void;
  onDelete: (sale: Sale) => void;
}

function formatDateTime(datetimeString: string): string {
  const date = new Date(datetimeString);
  return format(date, "dd/MM/yyyy HH:mm", { locale: ptBR });
}

function formatCurrency(value: string): string {
  const numericValue = parseFloat(value);
  return numericValue.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

export function SalesTable({ sales, onEdit, onDelete }: SalesTableProps) {
  return (
    <div className="overflow-x-auto">
      <table className="w-full border-collapse text-sm">
        <thead>
          <tr>
            <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Nota Fiscal</th>
            <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Data / Hora</th>
            <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Cliente</th>
            <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Vendedor</th>
            <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Valor Total</th>
            <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Ações</th>
          </tr>
        </thead>
        <tbody>
          {sales.map((sale) => (
            <tr key={sale.id} className="group">
              <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-blue-50 text-blue-600">
                  {sale.invoice_number}
                </span>
              </td>
              <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                {formatDateTime(sale.datetime)}
              </td>
              <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                {sale.customer.name}
              </td>
              <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                {sale.salesperson.name}
              </td>
              <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                <strong>{formatCurrency(sale.total_value)}</strong>
              </td>
              <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                <div className="flex gap-2">
                  <button
                    className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium cursor-pointer transition-colors duration-150 bg-transparent text-gray-500 border border-gray-200 hover:bg-gray-50 disabled:opacity-50 disabled:cursor-not-allowed"
                    onClick={() => onEdit(sale)}
                    title="Editar venda"
                  >
                    ✏️ Editar
                  </button>
                  <button
                    className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium cursor-pointer border-0 transition-colors duration-150 bg-red-600 text-white hover:bg-red-700 disabled:opacity-50 disabled:cursor-not-allowed"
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
