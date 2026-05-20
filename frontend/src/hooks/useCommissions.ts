/**
 * Hook de gerenciamento de estado da página de comissões.
 *
 * Centraliza a lógica de busca do relatório de comissões por período,
 * incluindo validação das datas e controle de estados de carregamento.
 */

"use client";

import { useState } from "react";
import type { CommissionReport } from "@/types";
import { commissionService } from "@/services/api";

/**
 * Estado gerenciado pelo hook useCommissions.
 */
interface UseCommissionsState {
  /** Data de início do período selecionado */
  startDate: string;
  /** Data de fim do período selecionado */
  endDate: string;
  /** Dados do relatório de comissões retornado pela API */
  report: CommissionReport | null;
  /** Indica se a requisição está em andamento */
  isLoading: boolean;
  /** Mensagem de erro caso a requisição ou validação falhe */
  errorMessage: string | null;
}

/**
 * Ações retornadas pelo hook useCommissions.
 */
interface UseCommissionsActions {
  setStartDate: (date: string) => void;
  setEndDate: (date: string) => void;
  handleFetchReport: () => Promise<void>;
}

/**
 * Hook que encapsula toda a lógica da página de comissões.
 *
 * Responsável por:
 * - Armazenar as datas do período selecionado
 * - Validar as datas antes de enviar para a API
 * - Chamar o endpoint de relatório de comissões
 * - Gerenciar os estados de carregamento e erro
 *
 * @returns Objeto com o estado atual e as funções para manipulá-lo.
 */
export function useCommissions(): UseCommissionsState & UseCommissionsActions {
  const [startDate, setStartDate] = useState("");
  const [endDate, setEndDate] = useState("");
  const [report, setReport] = useState<CommissionReport | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  /**
   * Valida as datas informadas antes de enviar para a API.
   *
   * @returns Mensagem de erro se a validação falhar, ou null se estiver tudo certo.
   */
  const validateDates = (): string | null => {
    if (!startDate) {
      return "Informe a data de início do período.";
    }

    if (!endDate) {
      return "Informe a data de fim do período.";
    }

    if (startDate > endDate) {
      return "A data de início não pode ser posterior à data de fim.";
    }

    return null;
  };

  /**
   * Busca o relatório de comissões para o período selecionado.
   *
   * Valida as datas, exibe o estado de carregamento e atualiza
   * o relatório com os dados retornados pela API.
   */
  const handleFetchReport = async () => {
    // Limpa resultados anteriores e valida as datas
    setReport(null);
    setErrorMessage(null);

    const validationError = validateDates();

    if (validationError) {
      setErrorMessage(validationError);
      return;
    }

    setIsLoading(true);

    try {
      const response = await commissionService.getReport(startDate, endDate);
      setReport(response.data);
    } catch {
      setErrorMessage(
        "Não foi possível carregar o relatório. Tente novamente."
      );
    } finally {
      setIsLoading(false);
    }
  };

  return {
    startDate,
    endDate,
    report,
    isLoading,
    errorMessage,
    setStartDate,
    setEndDate,
    handleFetchReport,
  };
}
