/**
 * Página de Comissões.
 */

"use client";

import { useCommissions } from "@/hooks/useCommissions";

function formatCurrency(value: string): string {
  const numericValue = parseFloat(value);
  return numericValue.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL",
  });
}

export default function CommissionsPage() {
  const {
    startDate,
    endDate,
    report,
    isLoading,
    errorMessage,
    setStartDate,
    setEndDate,
    handleFetchReport,
  } = useCommissions();

  const inputBase =
    "w-full px-3 py-2 border border-gray-200 rounded-lg text-sm text-gray-900 bg-white transition-colors duration-150 focus:outline-none focus:border-blue-600 focus:ring-2 focus:ring-blue-600/10";

  return (
    <div>
      {/* Cabeçalho da página */}
      <div className="flex items-center justify-between mb-6">
        <h1 className="text-2xl font-bold text-gray-900">Comissões</h1>
      </div>

      {/* Card de seleção de período */}
      <div className="bg-white border border-gray-200 rounded-lg shadow-sm p-6 mb-6">
        <h2 className="text-base font-semibold mb-4">Selecione o Período</h2>

        <div className="grid gap-4 items-end" style={{ gridTemplateColumns: "1fr 1fr auto" }}>
          {/* Data de início */}
          <div className="flex flex-col gap-1">
            <label className="text-sm font-medium text-gray-900">Data de Início</label>
            <input
              type="date"
              className={inputBase}
              value={startDate}
              onChange={(e) => setStartDate(e.target.value)}
            />
          </div>

          {/* Data de fim */}
          <div className="flex flex-col gap-1">
            <label className="text-sm font-medium text-gray-900">Data de Fim</label>
            <input
              type="date"
              className={inputBase}
              value={endDate}
              onChange={(e) => setEndDate(e.target.value)}
            />
          </div>

          {/* Botão */}
          <button
            className="inline-flex items-center gap-1.5 px-4 py-2 rounded-lg text-sm font-medium cursor-pointer border-0 transition-colors duration-150 bg-blue-600 text-white hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
            onClick={handleFetchReport}
            disabled={isLoading}
          >
            {isLoading ? "Consultando..." : "Consultar"}
          </button>
        </div>

        {errorMessage && (
          <div className="mt-3 text-sm text-red-600">{errorMessage}</div>
        )}
      </div>

      {/* Loading */}
      {isLoading && (
        <div className="bg-white border border-gray-200 rounded-lg shadow-sm p-6">
          <div className="text-center py-12 text-gray-500">Calculando comissões...</div>
        </div>
      )}

      {/* Resultados */}
      {report && !isLoading && (
        <div className="bg-white border border-gray-200 rounded-lg shadow-sm" style={{ padding: 0 }}>
          <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-base font-semibold">
              Resultado do Período:{" "}
              <span className="text-gray-500 font-normal">
                {report.period.start_date} até {report.period.end_date}
              </span>
            </h2>
          </div>

          {report.commissions.length === 0 ? (
            <div className="text-center py-12 text-gray-500">
              Nenhuma venda encontrada no período informado.
            </div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full border-collapse text-sm">
                <thead>
                  <tr>
                    <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Vendedor</th>
                    <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">E-mail</th>
                    <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Vendas no Período</th>
                    <th className="text-left px-4 py-3 font-semibold text-gray-500 border-b-2 border-gray-200 whitespace-nowrap">Total de Comissão</th>
                  </tr>
                </thead>
                <tbody>
                  {report.commissions.map((item) => (
                    <tr key={item.salesperson.id} className="group">
                      <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                        <strong>{item.salesperson.name}</strong>
                      </td>
                      <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50 text-gray-500">
                        {item.salesperson.email}
                      </td>
                      <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                        <span className="inline-flex items-center px-2 py-0.5 rounded-full text-xs font-medium bg-blue-50 text-blue-600">
                          {item.sales_count}{" "}
                          {item.sales_count === 1 ? "venda" : "vendas"}
                        </span>
                      </td>
                      <td className="px-4 py-3 border-b border-gray-200 align-middle group-last:border-0 group-hover:bg-gray-50">
                        <strong className="text-green-600">
                          {formatCurrency(item.total_commission)}
                        </strong>
                      </td>
                    </tr>
                  ))}

                  {/* Linha de total geral */}
                  <tr className="font-bold bg-blue-50 text-blue-600">
                    <td className="px-4 py-3" colSpan={3}>
                      Total Geral de Comissões no Período
                    </td>
                    <td className="px-4 py-3">
                      {formatCurrency(report.total_general_commission)}
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
