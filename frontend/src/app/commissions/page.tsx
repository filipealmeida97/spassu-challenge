/**
 * Página de Comissões.
 *
 * Permite ao usuário selecionar um período de datas e consultar
 * o relatório de comissões por vendedor, exibindo o total a pagar
 * para cada um e o total geral do período.
 *
 * A lógica de estado está encapsulada no hook useCommissions.
 */

"use client";

import { useCommissions } from "@/hooks/useCommissions";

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
 * Componente da página de comissões.
 *
 * Renderiza o formulário de seleção de período e a tabela
 * de resultados com as comissões por vendedor.
 */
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

  return (
    <div>
      {/* Cabeçalho da página */}
      <div className="page-header">
        <h1 className="page-title">Comissões</h1>
      </div>

      {/* Cartão de seleção do período */}
      <div className="card" style={{ marginBottom: 24 }}>
        <h2 style={{ fontSize: 16, fontWeight: 600, marginBottom: 16 }}>
          Selecione o Período
        </h2>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr auto",
            gap: 16,
            alignItems: "end",
          }}
        >
          {/* Data de início */}
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label className="form-label">Data de Início</label>
            <input
              type="date"
              className="form-input"
              value={startDate}
              onChange={(e) => setStartDate(e.target.value)}
            />
          </div>

          {/* Data de fim */}
          <div className="form-group" style={{ marginBottom: 0 }}>
            <label className="form-label">Data de Fim</label>
            <input
              type="date"
              className="form-input"
              value={endDate}
              onChange={(e) => setEndDate(e.target.value)}
            />
          </div>

          {/* Botão de consulta */}
          <button
            className="btn btn-primary"
            onClick={handleFetchReport}
            disabled={isLoading}
          >
            {isLoading ? "Consultando..." : "Consultar"}
          </button>
        </div>

        {/* Mensagem de erro de validação ou de requisição */}
        {errorMessage && (
          <div
            style={{
              marginTop: 12,
              color: "var(--color-danger)",
              fontSize: 14,
            }}
          >
            {errorMessage}
          </div>
        )}
      </div>

      {/* Cartão de resultados — exibido apenas após a consulta */}
      {isLoading && (
        <div className="card">
          <div className="state-loading">Calculando comissões...</div>
        </div>
      )}

      {report && !isLoading && (
        <div className="card" style={{ padding: 0 }}>
          {/* Subtítulo com o período consultado */}
          <div style={{ padding: "16px 24px", borderBottom: "1px solid var(--color-border)" }}>
            <h2 style={{ fontSize: 16, fontWeight: 600 }}>
              Resultado do Período:{" "}
              <span style={{ color: "var(--color-text-muted)", fontWeight: 400 }}>
                {report.period.start_date} até {report.period.end_date}
              </span>
            </h2>
          </div>

          {report.commissions.length === 0 ? (
            <div className="state-empty">
              Nenhuma venda encontrada no período informado.
            </div>
          ) : (
            <div className="table-wrapper">
              <table className="table">
                <thead>
                  <tr>
                    <th>Vendedor</th>
                    <th>E-mail</th>
                    <th>Vendas no Período</th>
                    <th>Total de Comissão</th>
                  </tr>
                </thead>
                <tbody>
                  {/* Linhas de cada vendedor */}
                  {report.commissions.map((item) => (
                    <tr key={item.salesperson.id}>
                      <td>
                        <strong>{item.salesperson.name}</strong>
                      </td>
                      <td style={{ color: "var(--color-text-muted)" }}>
                        {item.salesperson.email}
                      </td>
                      <td>
                        <span className="badge badge-blue">
                          {item.sales_count}{" "}
                          {item.sales_count === 1 ? "venda" : "vendas"}
                        </span>
                      </td>
                      <td>
                        <strong style={{ color: "var(--color-success)" }}>
                          {formatCurrency(item.total_commission)}
                        </strong>
                      </td>
                    </tr>
                  ))}

                  {/* Linha de total geral — destaque visual diferenciado */}
                  <tr className="total-row">
                    <td colSpan={3}>
                      Total Geral de Comissões no Período
                    </td>
                    <td>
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
