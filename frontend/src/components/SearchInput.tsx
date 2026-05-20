/**
 * Componente de campo de busca com debounce.
 *
 * Aguarda o usuário parar de digitar antes de disparar o callback
 * de busca, evitando requisições desnecessárias a cada tecla pressionada.
 */

"use client";

import { useState, useEffect } from "react";

/**
 * Props do componente SearchInput.
 */
interface SearchInputProps {
  /** Texto de placeholder exibido no campo vazio */
  placeholder?: string;
  /**
   * Callback chamado com o termo de busca após o debounce.
   * Só é chamado quando o usuário para de digitar por 400ms.
   */
  onSearch: (term: string) => void;
}

/** Tempo de espera em milissegundos antes de disparar a busca */
const DEBOUNCE_DELAY_MS = 400;

/**
 * Campo de busca com debounce integrado.
 *
 * Exibe um input de texto. Quando o usuário digita, aguarda
 * DEBOUNCE_DELAY_MS milissegundos de inatividade antes de
 * chamar o callback onSearch com o valor atual.
 */
export function SearchInput({ placeholder, onSearch }: SearchInputProps) {
  const [inputValue, setInputValue] = useState("");

  // Dispara o onSearch após o usuário parar de digitar
  useEffect(() => {
    const debounceTimer = setTimeout(() => {
      onSearch(inputValue);
    }, DEBOUNCE_DELAY_MS);

    // Cancela o timer se o usuário continuar digitando
    return () => clearTimeout(debounceTimer);
  }, [inputValue, onSearch]);

  return (
    <input
      type="text"
      className="form-input"
      placeholder={placeholder ?? "Buscar..."}
      value={inputValue}
      onChange={(e) => setInputValue(e.target.value)}
      style={{ maxWidth: 400 }}
    />
  );
}
