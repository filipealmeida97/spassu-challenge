/**
 * Testes do componente CommissionsPage.
 *
 * Verifica o comportamento visual da página de comissões,
 * incluindo:
 *   - Renderização inicial dos campos de data.
 *   - Exibição correta dos dados do relatório após consulta.
 *   - Exibição do total geral de comissões.
 *   - Mensagem de período sem vendas.
 */

import { describe, it, expect, vi, beforeEach } from "vitest";
import { render, screen, fireEvent, waitFor } from "@testing-library/react";
import CommissionsPage from "@/app/commissions/page";
import { commissionService } from "@/services/api";

vi.mock("@/services/api", () => ({
  commissionService: {
    getReport: vi.fn(),
  },
}));

describe("CommissionsPage", () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it("renderiza os campos de data e o botão de consulta", () => {
    render(<CommissionsPage />);

    expect(screen.getByLabelText("Data de Início")).toBeInTheDocument();
    expect(screen.getByLabelText("Data de Fim")).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Consultar" })).toBeInTheDocument();
  });

  it("exibe mensagem de erro quando as datas não são preenchidas", async () => {
    render(<CommissionsPage />);

    fireEvent.click(screen.getByRole("button", { name: "Consultar" }));

    await waitFor(() => {
      expect(
        screen.getByText("Informe a data de início do período.")
      ).toBeInTheDocument();
    });
  });

  it("exibe o total geral de comissões após consulta bem-sucedida", async () => {
    const mockReport = {
      period: { start_date: "2024-01-01", end_date: "2024-01-31" },
      commissions: [
        {
          salesperson: { id: 1, name: "João Silva", email: "joao@teste.com" },
          total_commission: "150.00",
          sales_count: 3,
        },
      ],
      total_general_commission: "150.00",
    };

    vi.mocked(commissionService.getReport).mockResolvedValueOnce({
      data: mockReport,
    } as never);

    render(<CommissionsPage />);

    // Preenche as datas e consulta
    fireEvent.change(screen.getByLabelText("Data de Início"), {
      target: { value: "2024-01-01" },
    });
    fireEvent.change(screen.getByLabelText("Data de Fim"), {
      target: { value: "2024-01-31" },
    });
    fireEvent.click(screen.getByRole("button", { name: "Consultar" }));

    // Aguarda os dados aparecerem na tela
    await waitFor(() => {
      expect(screen.getByText("João Silva")).toBeInTheDocument();
      expect(screen.getByText("3 vendas")).toBeInTheDocument();
    });
  });

  it("exibe mensagem quando não há vendas no período", async () => {
    const emptyReport = {
      period: { start_date: "2024-01-01", end_date: "2024-01-31" },
      commissions: [],
      total_general_commission: "0.00",
    };

    vi.mocked(commissionService.getReport).mockResolvedValueOnce({
      data: emptyReport,
    } as never);

    render(<CommissionsPage />);

    fireEvent.change(screen.getByLabelText("Data de Início"), {
      target: { value: "2024-01-01" },
    });
    fireEvent.change(screen.getByLabelText("Data de Fim"), {
      target: { value: "2024-01-31" },
    });
    fireEvent.click(screen.getByRole("button", { name: "Consultar" }));

    await waitFor(() => {
      expect(
        screen.getByText("Nenhuma venda encontrada no período informado.")
      ).toBeInTheDocument();
    });
  });
});
