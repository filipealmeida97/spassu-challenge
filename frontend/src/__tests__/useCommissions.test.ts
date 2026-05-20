/**
 * Testes unitários do hook useCommissions.
 *
 * Verifica o comportamento do hook responsável pelo estado
 * da página de comissões, incluindo:
 *   - Validação de datas ausentes ou invertidas.
 *   - Chamada correta ao serviço de API.
 *   - Atualização correta do estado após a resposta.
 *   - Tratamento de erros de requisição.
 */

import { describe, it, expect, vi, beforeEach } from "vitest";
import { renderHook, act } from "@testing-library/react";
import { useCommissions } from "@/hooks/useCommissions";
import { commissionService } from "@/services/api";

// Mocka o módulo de serviços para controlar as respostas da API
vi.mock("@/services/api", () => ({
  commissionService: {
    getReport: vi.fn(),
  },
}));

describe("useCommissions", () => {
  beforeEach(() => {
    // Limpa os mocks entre cada teste para evitar contaminação
    vi.clearAllMocks();
  });

  it("inicia com valores padrão corretos", () => {
    const { result } = renderHook(() => useCommissions());

    expect(result.current.startDate).toBe("");
    expect(result.current.endDate).toBe("");
    expect(result.current.report).toBeNull();
    expect(result.current.isLoading).toBe(false);
    expect(result.current.errorMessage).toBeNull();
  });

  it("exibe erro quando a data de início não está preenchida", async () => {
    const { result } = renderHook(() => useCommissions());

    await act(async () => {
      result.current.setEndDate("2024-01-31");
      await result.current.handleFetchReport();
    });

    expect(result.current.errorMessage).toBe(
      "Informe a data de início do período."
    );
    expect(commissionService.getReport).not.toHaveBeenCalled();
  });

  it("exibe erro quando a data de fim não está preenchida", async () => {
    const { result } = renderHook(() => useCommissions());

    await act(async () => {
      result.current.setStartDate("2024-01-01");
      await result.current.handleFetchReport();
    });

    expect(result.current.errorMessage).toBe(
      "Informe a data de fim do período."
    );
    expect(commissionService.getReport).not.toHaveBeenCalled();
  });

  it("exibe erro quando a data de início é posterior à de fim", async () => {
    const { result } = renderHook(() => useCommissions());

    await act(async () => {
      result.current.setStartDate("2024-02-01");
      result.current.setEndDate("2024-01-01");
      await result.current.handleFetchReport();
    });

    expect(result.current.errorMessage).toBe(
      "A data de início não pode ser posterior à data de fim."
    );
    expect(commissionService.getReport).not.toHaveBeenCalled();
  });

  it("chama a API com as datas corretas quando o período é válido", async () => {
    // Simula uma resposta bem-sucedida da API
    const mockReport = {
      period: { start_date: "2024-01-01", end_date: "2024-01-31" },
      commissions: [],
      total_general_commission: "0.00",
    };

    vi.mocked(commissionService.getReport).mockResolvedValueOnce({
      data: mockReport,
    } as never);

    const { result } = renderHook(() => useCommissions());

    await act(async () => {
      result.current.setStartDate("2024-01-01");
      result.current.setEndDate("2024-01-31");
      await result.current.handleFetchReport();
    });

    expect(commissionService.getReport).toHaveBeenCalledWith(
      "2024-01-01",
      "2024-01-31"
    );
    expect(result.current.report).toEqual(mockReport);
    expect(result.current.errorMessage).toBeNull();
  });

  it("exibe mensagem de erro quando a API falha", async () => {
    // Simula uma falha na requisição
    vi.mocked(commissionService.getReport).mockRejectedValueOnce(
      new Error("Network error")
    );

    const { result } = renderHook(() => useCommissions());

    await act(async () => {
      result.current.setStartDate("2024-01-01");
      result.current.setEndDate("2024-01-31");
      await result.current.handleFetchReport();
    });

    expect(result.current.errorMessage).toBe(
      "Não foi possível carregar o relatório. Tente novamente."
    );
    expect(result.current.report).toBeNull();
  });
});
